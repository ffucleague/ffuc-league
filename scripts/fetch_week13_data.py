import urllib.request
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEAGUE_ID = "1389724575532613632"
PICKEM_ID = "1402701854898450432"

def fetch_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode('utf-8'))

with open(os.path.join(BASE_DIR, "config.json"), "r", encoding="utf-8") as f:
    config = json.load(f)
with open(os.path.join(BASE_DIR, "players_cache.json"), "r", encoding="utf-8") as f:
    players_cache = json.load(f)

print("Fetching Week 13 league data from Sleeper API...")
users = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/users")
rosters = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/rosters")
league = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}")
matchups13 = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/matchups/13")

print(f"League Status: {league.get('status')}, Week leg: {league.get('settings', {}).get('leg')}")

user_map = {}
for u in users:
    uid = u["user_id"]
    team_name = (u.get("metadata", {}).get("team_name") or u.get("display_name")).replace('\u200b', '').strip()
    user_map[uid] = {
        "display_name": u.get("display_name"),
        "team_name": team_name,
        "avatar": u.get("avatar")
    }

roster_map = {}
for r in rosters:
    rid = r["roster_id"]
    u = user_map.get(r["owner_id"], {})
    mgr_info = config.get("managers", {}).get(str(rid), {})
    fpts_int = r.get("settings", {}).get("fpts", 0)
    fpts_dec = r.get("settings", {}).get("fpts_decimal", 0)
    fpts_against_int = r.get("settings", {}).get("fpts_against", 0)
    fpts_against_dec = r.get("settings", {}).get("fpts_against_decimal", 0)
    fpts = float(f"{fpts_int}.{fpts_dec:02d}") if isinstance(fpts_dec, int) else float(f"{fpts_int}.{fpts_dec}")
    fpts_against = float(f"{fpts_against_int}.{fpts_against_dec:02d}") if isinstance(fpts_against_dec, int) else float(f"{fpts_against_int}.{fpts_against_dec}")
    
    waiver_budget = r.get("settings", {}).get("waiver_budget_used", 0)
    faab_remaining = 100 - waiver_budget
    
    roster_map[rid] = {
        "roster_id": rid,
        "owner_id": r["owner_id"],
        "manager_name": mgr_info.get("name", u.get("display_name")),
        "team_name": u.get("team_name"),
        "username": u.get("display_name"),
        "wins": r.get("settings", {}).get("wins", 0),
        "losses": r.get("settings", {}).get("losses", 0),
        "ties": r.get("settings", {}).get("ties", 0),
        "fpts": fpts,
        "fpts_against": fpts_against,
        "waiver_budget_used": waiver_budget,
        "faab_remaining": faab_remaining,
        "starters": r.get("starters", []),
        "players": r.get("players", [])
    }

# WEEK 13 MATCHUPS
matchup_groups = {}
for m in matchups13:
    mid = m["matchup_id"]
    if mid not in matchup_groups:
        matchup_groups[mid] = []
    rid = m["roster_id"]
    r_info = roster_map[rid]
    matchup_groups[mid].append({
        "roster_id": rid,
        "manager_name": r_info["manager_name"],
        "team_name": r_info["team_name"],
        "points": m.get("points", 0.0),
        "starters": m.get("starters", []),
        "starters_points": m.get("starters_points", []),
        "players": m.get("players", []),
        "players_points": m.get("players_points", {})
    })

matchup_results = []
for mid, teams in matchup_groups.items():
    if len(teams) == 2:
        t1, t2 = teams[0], teams[1]
        diff = abs(t1["points"] - t2["points"])
        if t1["points"] > t2["points"]:
            winner, loser = t1, t2
        else:
            winner, loser = t2, t1
        matchup_results.append({
            "matchup_id": mid,
            "winner": winner,
            "loser": loser,
            "margin": round(diff, 2)
        })

print("\n=== WEEK 13 MATCHUP RESULTS ===")
for res in sorted(matchup_results, key=lambda x: x["margin"]):
    w = res["winner"]
    l = res["loser"]
    print(f"Matchup {res['matchup_id']}: {w['manager_name']} ({w['points']:.2f}) def. {l['manager_name']} ({l['points']:.2f}) by {res['margin']:.2f} pts")

# STANDINGS
standings = sorted(roster_map.values(), key=lambda x: (x["wins"], x["fpts"]), reverse=True)
print("\n=== STANDINGS THROUGH WEEK 13 ===")
for rank, s in enumerate(standings, 1):
    print(f"#{rank:2d} {s['manager_name']:10} ({s['team_name']:25}) : {s['wins']}-{s['losses']} | {s['fpts']:.2f} PF | {s['fpts_against']:.2f} PA | FAAB: ${s['faab_remaining']}")

# AWARDS
all_scores = []
for res in matchup_results:
    all_scores.append((res["winner"]["manager_name"], res["winner"]["team_name"], res["winner"]["points"], res["winner"]["roster_id"], True))
    all_scores.append((res["loser"]["manager_name"], res["loser"]["team_name"], res["loser"]["points"], res["loser"]["roster_id"], False))

all_scores.sort(key=lambda x: x[2], reverse=True)
high_roller = all_scores[0]
low_score = all_scores[-1]

losing_scores = [s for s in all_scores if not s[4]]
losing_scores.sort(key=lambda x: x[2], reverse=True)
heartbreak = losing_scores[0]

print(f"\n🏆 HIGH ROLLER: {high_roller[0]} ({high_roller[1]}) - {high_roller[2]:.2f} PTS")
print(f"💔 HEARTBREAK: {heartbreak[0]} ({heartbreak[1]}) - {heartbreak[2]:.2f} PTS (L)")
print(f"🚽 5K TOILET RUNNER: {low_score[0]} ({low_score[1]}) - {low_score[2]:.2f} PTS")

# ALL PLAYERS & DEF BOUNTY (Week 13 Bounty: Highest Scoring DEF)
all_player_scores = []
for res in matchup_results:
    for team in [res["winner"], res["loser"]]:
        mgr = team["manager_name"]
        starters = team["starters"]
        starters_pts = team["starters_points"]
        for pid, pts in zip(starters, starters_pts):
            p = players_cache.get(pid, {})
            is_def = (len(pid) <= 3 and pid.isalpha()) or p.get("position") == "DEF"
            name = p.get("full_name") or f"{p.get('first_name', '')} {p.get('last_name', '')}".strip() or f"{pid} DEF"
            pos = "DEF" if is_def else p.get("position", "FLEX")
            team_code = pid if is_def else (p.get("team") or "FA")
            all_player_scores.append({
                "pid": pid,
                "name": name,
                "pos": pos,
                "team": team_code,
                "pts": pts,
                "manager": mgr,
                "starter": True
            })
        bench = [p for p in team.get("players", []) if p not in starters]
        for pid in bench:
            pts = team.get("players_points", {}).get(pid, 0.0)
            p = players_cache.get(pid, {})
            is_def = (len(pid) <= 3 and pid.isalpha()) or p.get("position") == "DEF"
            name = p.get("full_name") or f"{p.get('first_name', '')} {p.get('last_name', '')}".strip() or f"{pid} DEF"
            pos = "DEF" if is_def else p.get("position", "BN")
            team_code = pid if is_def else (p.get("team") or "FA")
            all_player_scores.append({
                "pid": pid,
                "name": name,
                "pos": pos,
                "team": team_code,
                "pts": pts,
                "manager": mgr,
                "starter": False
            })

starting_defs = [p for p in all_player_scores if p["pos"] == "DEF" and p["starter"]]
starting_defs.sort(key=lambda x: x["pts"], reverse=True)
print("\n=== TOP 5 DEFs OF WEEK 13 (STARTERS) ===")
for i, p in enumerate(starting_defs[:5], 1):
    print(f"{i}. {p['name']:24} ({p['team']}) - {p['manager']:10}: {p['pts']:.2f} PTS")

def_bounty_winner = starting_defs[0] if starting_defs else None
if def_bounty_winner:
    print(f"\n⚡ $10 DEF BOUNTY WINNER: {def_bounty_winner['manager']} ({def_bounty_winner['name']} - {def_bounty_winner['pts']:.2f} PTS)")

starters_only = [p for p in all_player_scores if p["starter"]]
print("\n=== TOP 8 BOOMS (STARTERS) ===")
for p in sorted(starters_only, key=lambda x: x["pts"], reverse=True)[:8]:
    print(f"  {p['name']:24} ({p['pos']:3}, {p['team']}) - {p['manager']:10}: {p['pts']:.2f} PTS")

print("\n=== TOP 8 BUSTS (STARTERS) ===")
for p in sorted(starters_only, key=lambda x: x["pts"])[:8]:
    print(f"  {p['name']:24} ({p['pos']:3}, {p['team']}) - {p['manager']:10}: {p['pts']:.2f} PTS")

w13_data = {
    "matchup_results": matchup_results,
    "standings": standings,
    "high_roller": {
        "manager": high_roller[0],
        "team": high_roller[1],
        "points": high_roller[2],
        "roster_id": high_roller[3]
    },
    "heartbreak": {
        "manager": heartbreak[0],
        "team": heartbreak[1],
        "points": heartbreak[2],
        "roster_id": heartbreak[3]
    },
    "toilet_runner": {
        "manager": low_score[0],
        "team": low_score[1],
        "points": low_score[2],
        "roster_id": low_score[3]
    },
    "def_bounty": def_bounty_winner,
    "top_defs": starting_defs[:5],
    "all_player_scores": all_player_scores
}

with open(os.path.join(BASE_DIR, "scripts", "week13_data.json"), "w", encoding="utf-8") as f:
    json.dump(w13_data, f, indent=2)

print("Saved week13_data.json successfully.")
