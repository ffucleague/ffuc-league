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
    pcache = json.load(f)

print("Fetching Sleeper Week 15 / Postseason data...")
league = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}")
users = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/users")
rosters = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/rosters")
matchups15 = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/matchups/15")
matchups16 = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/matchups/16")
winners_bracket = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/winners_bracket")
losers_bracket = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/losers_bracket")

print(f"League Status: {league.get('status')}, Week leg: {league.get('settings', {}).get('leg')}")

user_map = {}
for u in users:
    uid = u["user_id"]
    team_name = (u.get("metadata", {}).get("team_name") or u.get("display_name")).replace('\u200b', '').strip()
    user_map[uid] = {"display_name": u.get("display_name"), "team_name": team_name}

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
        "username": u.get("display_name"),
        "wins": r.get("settings", {}).get("wins", 0),
        "losses": r.get("settings", {}).get("losses", 0),
        "fpts": fpts,
        "fpts_against": fpts_against,
        "faab_remaining": 100 - waiver_budget
    }

def parse_matchups(m_list, label):
    groups = {}
    byes = []
    for m in m_list:
        mid = m.get("matchup_id")
        rid = m["roster_id"]
        r_info = roster_map[rid]
        entry = {
            "roster_id": rid,
            "manager_name": r_info["manager_name"],
            "team_name": r_info["team_name"],
            "points": m.get("points", 0.0),
            "starters": m.get("starters", []),
            "starters_points": m.get("starters_points", [])
        }
        if mid is None:
            byes.append(entry)
        else:
            groups.setdefault(mid, []).append(entry)
    results = []
    print(f"\n=== {label} ===")
    for b in byes:
        print(f"  [BYE] {b['manager_name']:10} ({b['team_name']}): {b['points']:.2f} PTS")
    for mid, teams in sorted(groups.items()):
        if len(teams) == 2:
            t1, t2 = teams[0], teams[1]
            diff = abs(t1["points"] - t2["points"])
            winner, loser = (t1, t2) if t1["points"] >= t2["points"] else (t2, t1)
            results.append({"matchup_id": mid, "winner": winner, "loser": loser, "margin": round(diff, 2)})
            print(f"  Matchup {mid}: {winner['manager_name']} ({winner['points']:.2f}) def. {loser['manager_name']} ({loser['points']:.2f}) by {diff:.2f} pts")
            for side, t in [("WIN", winner), ("LOSS", loser)]:
                top3 = []
                for pid, pts in zip(t["starters"], t["starters_points"]):
                    p = pcache.get(pid, {})
                    is_def = (len(pid) <= 3 and pid.isalpha()) or p.get("position") == "DEF"
                    name = p.get("full_name") or (f"{pid} DEF" if is_def else pid)
                    top3.append((name, pts))
                top3.sort(key=lambda x: x[1], reverse=True)
                print(f"    {side} {t['manager_name']}: " + ", ".join([f"{n} ({pt:.1f})" for n, pt in top3[:4]]))
    return results, byes

w15_results, w15_byes = parse_matchups(matchups15, "WEEK 15 RESULTS (PLAYOFF ROUND 1 & TOILET BOWL ROUND 1)")
w16_results, w16_byes = parse_matchups(matchups16, "WEEK 16 MATCHUPS (SEMIFINALS & TOILET BOWL FINALS)")

print("\n=== WINNERS BRACKET ===")
for b in winners_bracket:
    t1 = roster_map.get(b.get("t1"), {}).get("manager_name", b.get("t1"))
    t2 = roster_map.get(b.get("t2"), {}).get("manager_name", b.get("t2"))
    w = roster_map.get(b.get("w"), {}).get("manager_name", b.get("w"))
    l = roster_map.get(b.get("l"), {}).get("manager_name", b.get("l"))
    print(f"  R{b.get('r')} M{b.get('m')}: {t1} vs {t2} | W={w}, L={l} | from={b.get('t1_from')}/{b.get('t2_from')}")

print("\n=== LOSERS BRACKET ===")
for b in losers_bracket:
    t1 = roster_map.get(b.get("t1"), {}).get("manager_name", b.get("t1"))
    t2 = roster_map.get(b.get("t2"), {}).get("manager_name", b.get("t2"))
    w = roster_map.get(b.get("w"), {}).get("manager_name", b.get("w"))
    l = roster_map.get(b.get("l"), {}).get("manager_name", b.get("l"))
    print(f"  R{b.get('r')} M{b.get('m')}: {t1} vs {t2} | W={w}, L={l} | from={b.get('t1_from')}/{b.get('t2_from')}")

# PICK-EM THROUGH WEEK 15 (check if W16 has any points yet too!)
pickem_users = fetch_json(f"https://api.sleeper.app/v1/league/{PICKEM_ID}/users")
pickem_rosters = fetch_json(f"https://api.sleeper.app/v1/league/{PICKEM_ID}/rosters")
user_to_mgr = {m["username"].lower(): m["name"] for m in config.get("managers", {}).values()}
pickem_user_map = {u["user_id"]: u for u in pickem_users}
pickem_standings = []
for r in pickem_rosters:
    u = pickem_user_map.get(r["owner_id"], {})
    uname = u.get("display_name", "")
    mgr_name = user_to_mgr.get(uname.lower(), uname)
    pbl = (r.get("metadata") or {}).get("points_by_leg") or {}
    weeks = [float(pbl.get(f"v1:regular:{w}", 0)) for w in range(1, 17)]
    total15 = sum(weeks[:15])
    total16 = sum(weeks[:16])
    pickem_standings.append({
        "manager": mgr_name, "username": uname,
        "total15": total15, "w15": weeks[14], "w16": weeks[15], "total16": total16, "weeks": weeks
    })
pickem_standings.sort(key=lambda x: x["total15"], reverse=True)
print("\n=== PICK-EM STANDINGS THROUGH WEEK 15 ===")
for i, p in enumerate(pickem_standings, 1):
    print(f"  {i:2d}. {p['manager']:10} | Thru W15: {p['total15']:5.1f} (W15: +{p['w15']:.0f}) | W16 so far: +{p['w16']:.0f}")

# WAIVERS W15 & W16
for wk in [15, 16]:
    txs = fetch_json(f"https://api.sleeper.app/v1/league/{LEAGUE_ID}/transactions/{wk}")
    with open(os.path.join(BASE_DIR, "scripts", f"waivers_w{wk}.json"), "w", encoding="utf-8") as f:
        json.dump(txs, f, indent=2)
    print(f"\n=== WEEK {wk} TRANSACTIONS ({len(txs)}) ===")
    for t in txs:
        if t.get("status") == "complete" and t.get("type") in ("waiver", "trade"):
            bid = (t.get("settings") or {}).get("waiver_bid", 0)
            rid = t["roster_ids"][0]
            mgr = roster_map[rid]["manager_name"]
            adds = [pcache.get(p, {}).get("full_name", p) for p in (t.get("adds") or {})]
            drops = [pcache.get(p, {}).get("full_name", p) for p in (t.get("drops") or {})]
            print(f"  [{t.get('type')}] {mgr:10} | ${bid:2} | +{adds} / -{drops}")

# Save all data
w15_data = {
    "leg": league.get("settings", {}).get("leg"),
    "standings": sorted(roster_map.values(), key=lambda x: (x["wins"], x["fpts"]), reverse=True),
    "w15_results": w15_results,
    "w15_byes": w15_byes,
    "w16_results": w16_results,
    "w16_byes": w16_byes,
    "winners_bracket": winners_bracket,
    "losers_bracket": losers_bracket,
    "pickem": pickem_standings
}
with open(os.path.join(BASE_DIR, "scripts", "week15_data.json"), "w", encoding="utf-8") as f:
    json.dump(w15_data, f, indent=2)
print("\nSaved week15_data.json successfully.")
