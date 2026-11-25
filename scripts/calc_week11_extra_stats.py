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

# 1. PICK-EM STANDINGS THROUGH WEEK 11
print("--- FETCHING PICK-EM DATA ---")
pickem_users = fetch_json(f"https://api.sleeper.app/v1/league/{PICKEM_ID}/users")
pickem_rosters = fetch_json(f"https://api.sleeper.app/v1/league/{PICKEM_ID}/rosters")

user_to_mgr = {}
for rid, m in config.get("managers", {}).items():
    user_to_mgr[m["username"].lower()] = m["name"]

pickem_user_map = {u["user_id"]: u for u in pickem_users}
pickem_standings = []
for r in pickem_rosters:
    uid = r["owner_id"]
    u = pickem_user_map.get(uid, {})
    uname = u.get("display_name", "")
    mgr_name = user_to_mgr.get(uname.lower(), uname)
    meta = r.get("metadata") or {}
    points_by_leg = meta.get("points_by_leg") or {}
    
    weeks = [float(points_by_leg.get(f"v1:regular:{w}", 0)) for w in range(1, 12)]
    total = sum(weeks)
    team_name = (u.get("metadata", {}).get("team_name") or uname).replace('\u200b', '').strip()
    
    pickem_standings.append({
        "manager": mgr_name,
        "username": uname,
        "team_name": team_name,
        "total": total,
        "w11": weeks[10] if len(weeks) > 10 else 0,
        "weeks": weeks
    })

pickem_standings.sort(key=lambda x: x["total"], reverse=True)
print("\n=== PICK-EM STANDINGS THROUGH WEEK 11 ===")
for i, p in enumerate(pickem_standings, 1):
    breakdown = " ".join([f"W{w}:{v:.0f}" for w, v in enumerate(p['weeks'], 1)])
    print(f"{i:2d}. {p['manager']:10} ({p['username']:15}) | TOTAL: {p['total']:4.1f} pts | W11: {p['w11']:4.1f} | Breakdown: {breakdown}")

with open(os.path.join(BASE_DIR, "scripts", "pickem_standings_w11.json"), "w", encoding="utf-8") as f:
    json.dump(pickem_standings, f, indent=2)

# 2. ALL-PLAY & LUCK INDEX THROUGH WEEK 11
print("\n--- CALCULATING ALL-PLAY & LUCK INDEX ---")
users = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/users")
rosters = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/rosters")

user_map = {}
for u in users:
    uid = u["user_id"]
    team_name = (u.get("metadata", {}).get("team_name") or u.get("display_name")).replace('\u200b', '').strip()
    user_map[uid] = {
        "display_name": u.get("display_name"),
        "team_name": team_name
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
    
    roster_map[rid] = {
        "roster_id": rid,
        "manager_name": mgr_info.get("name", u.get("display_name")),
        "team_name": u.get("team_name"),
        "wins": r.get("settings", {}).get("wins", 0),
        "losses": r.get("settings", {}).get("losses", 0),
        "fpts": fpts,
        "fpts_against": fpts_against,
        "faab_remaining": 100 - waiver_budget,
        "scores": []
    }

weekly_matchups = {}
for w in range(1, 12):
    m_list = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/matchups/{w}")
    weekly_matchups[w] = m_list
    for m in m_list:
        rid = m["roster_id"]
        roster_map[rid]["scores"].append(m.get("points", 0.0))

all_play_records = {rid: {"wins": 0, "losses": 0, "ties": 0} for rid in roster_map}

for w in range(1, 12):
    w_scores = [(m["roster_id"], m.get("points", 0.0)) for m in weekly_matchups[w]]
    for rid1, s1 in w_scores:
        for rid2, s2 in w_scores:
            if rid1 == rid2: continue
            if s1 > s2:
                all_play_records[rid1]["wins"] += 1
            elif s1 < s2:
                all_play_records[rid1]["losses"] += 1
            else:
                all_play_records[rid1]["ties"] += 1

luck_data = []
for rid, r in roster_map.items():
    ap = all_play_records[rid]
    ap_total = ap["wins"] + ap["losses"] + ap["ties"]
    ap_pct = ap["wins"] / ap_total if ap_total > 0 else 0.0
    expected_wins = ap_pct * 11.0
    actual_wins = r["wins"]
    luck_diff = actual_wins - expected_wins
    luck_data.append({
        "roster_id": rid,
        "manager_name": r["manager_name"],
        "team_name": r["team_name"],
        "actual_record": f"{r['wins']}-{r['losses']}",
        "all_play_record": f"{ap['wins']}-{ap['losses']}",
        "all_play_pct": round(ap_pct, 4),
        "expected_wins": round(expected_wins, 2),
        "actual_wins": actual_wins,
        "luck_diff": round(luck_diff, 2),
        "fpts": r["fpts"],
        "fpts_against": r["fpts_against"],
        "faab_remaining": r["faab_remaining"]
    })

luck_data.sort(key=lambda x: x["luck_diff"], reverse=True)
print("\n=== LUCK INDEX THROUGH WEEK 11 ===")
for l in luck_data:
    sign = "+" if l["luck_diff"] > 0 else ""
    print(f"{l['manager_name']:10} | Actual: {l['actual_record']} | All-Play: {l['all_play_record']} ({l['all_play_pct']*100:.1f}%) | Exp: {l['expected_wins']} | Luck: {sign}{l['luck_diff']} | PF: {l['fpts']}")

with open(os.path.join(BASE_DIR, "scripts", "luck_index_w11.json"), "w", encoding="utf-8") as f:
    json.dump(luck_data, f, indent=2)

# 3. WEEK 12 MATCHUPS LOOKAHEAD
print("\n--- FETCHING WEEK 12 MATCHUPS ---")
matchups12 = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/matchups/12")
m12_groups = {}
for m in matchups12:
    mid = m["matchup_id"]
    if mid not in m12_groups:
        m12_groups[mid] = []
    rid = m["roster_id"]
    r_info = roster_map[rid]
    m12_groups[mid].append({
        "roster_id": rid,
        "manager_name": r_info["manager_name"],
        "team_name": r_info["team_name"],
        "wins": r_info["wins"],
        "losses": r_info["losses"],
        "fpts": r_info["fpts"]
    })

w12_matchups = []
for mid, teams in m12_groups.items():
    if len(teams) == 2:
        w12_matchups.append({
            "matchup_id": mid,
            "team1": teams[0],
            "team2": teams[1]
        })

print("\n=== WEEK 12 MATCHUPS ===")
for m in w12_matchups:
    t1, t2 = m["team1"], m["team2"]
    print(f"Matchup {m['matchup_id']}: {t1['manager_name']} ({t1['wins']}-{t1['losses']}) vs {t2['manager_name']} ({t2['wins']}-{t2['losses']})")

with open(os.path.join(BASE_DIR, "scripts", "week12_matchups.json"), "w", encoding="utf-8") as f:
    json.dump(w12_matchups, f, indent=2)

# 4. TRANSACTIONS / WAIVERS WEEK 11
print("\n--- FETCHING WEEK 11 TRANSACTIONS ---")
transactions11 = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/transactions/11")
with open(os.path.join(BASE_DIR, "scripts", "waivers_w11.json"), "w", encoding="utf-8") as f:
    json.dump(transactions11, f, indent=2)
print(f"Saved {len(transactions11)} transactions for Week 11.")

print("\nAll extra stats fetched and calculated successfully.")
