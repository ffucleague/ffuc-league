import re
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_PATH = os.path.join(BASE_DIR, "index.html")

with open(os.path.join(BASE_DIR, "scripts", "week14_data.json"), "r", encoding="utf-8") as f:
    w14 = json.load(f)
with open(os.path.join(BASE_DIR, "scripts", "luck_index_w14.json"), "r", encoding="utf-8") as f:
    luck_data = json.load(f)
with open(os.path.join(BASE_DIR, "scripts", "pickem_standings_w14.json"), "r", encoding="utf-8") as f:
    pickem_data = json.load(f)
with open(os.path.join(BASE_DIR, "players_cache.json"), "r", encoding="utf-8") as f:
    pcache = json.load(f)

standings = w14["standings"]
matchups = sorted(w14["matchup_results"], key=lambda x: x["margin"])
losing_scores = w14["losing_scores"]

def get_player_label(pid):
    p = pcache.get(pid, {})
    is_def = (len(pid) <= 3 and pid.isalpha()) or p.get("position") == "DEF"
    name = p.get("full_name") or f"{p.get('first_name', '')} {p.get('last_name', '')}".strip() or (f"{pid} DEF" if is_def else pid)
    pos = "DEF" if is_def else p.get("position", "FLEX")
    team = pid if is_def else (p.get("team") or "FA")
    return name, pos, team

# -------------------------------------------------------------
# 1. NEW NAV PILLS (11 SLIDES FOR WEEK 14 / PLAYOFFS KICKOFF!)
# -------------------------------------------------------------
new_nav_pills = """<nav class="flex items-center gap-1.5 sm:gap-2 overflow-x-auto no-scrollbar py-1">
        <button onclick="goToSlide(0)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-amber-500 text-slate-950 font-bold">1. 🏆 Awards</button>
        <button onclick="goToSlide(1)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">2. 🏛️ Final Standings</button>
        <button onclick="goToSlide(2)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">3. 💵 $10 Bounty</button>
        <button onclick="goToSlide(3)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">4. 🍻 Official 5K Loser</button>
        <button onclick="goToSlide(4)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">5. 🍀 Season Luck</button>
        <button onclick="goToSlide(5)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">6. 📈 Playoff Power</button>
        <button onclick="goToSlide(6)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">7. 💰 Playoff FAAB</button>
        <button onclick="goToSlide(7)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">8. 🎯 $45 Champ: iRob</button>
        <button onclick="goToSlide(8)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">9. 💥 Booms & Busts</button>
        <button onclick="goToSlide(9)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">10. ⚔️ Wk 14 Finals</button>
        <button onclick="goToSlide(10)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">11. 🏆 PLAYOFF BRACKET</button>
      </nav>"""

# -------------------------------------------------------------
# SLIDE 0: HARDWARE & ROASTS (PLAYOFFS KICKOFF EDITION!)
# -------------------------------------------------------------
slide_0 = """      <!-- SLIDE 0: HARDWARE & ROASTS -->
      <section id="wk14-slide-0" class="slide active space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/25 via-slate-900 to-emerald-500/20 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              🏆 IT'S PLAYOFFS WEEK! • WEEK 14 FINALE &amp; BRACKET LOCKED
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🏆 Playoff Kickoff &amp; Finale Honors</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Arnulfo (#1) &amp; iRob (#2) lock Byes, iRob wins the $45 Pick-Em Crown, Pedro is officially the 5K Runner, and Round 1 begins!</p>
          </div>
          <button onclick="goToSlide(10)" class="text-xs bg-amber-500 hover:bg-amber-400 text-slate-950 font-mono font-black px-3.5 py-2 rounded-lg shadow transition whitespace-nowrap">
            🏆 View Playoff Bracket ➔
          </button>
        </div>

        <!-- FFUC AI BROADCAST PLAYER -->
        <div class="bg-gradient-to-r from-slate-900 via-indigo-950/70 to-slate-900 border-2 border-indigo-500/40 rounded-2xl p-4 shadow-xl">
          <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div class="flex items-center gap-3.5">
              <button id="broadcastPlayBtn" onclick="toggleBroadcastAudio()" class="w-12 h-12 rounded-full bg-gradient-to-tr from-amber-500 to-yellow-400 text-slate-950 flex items-center justify-center font-black shadow-lg shadow-amber-500/30 hover:scale-105 active:scale-95 transition flex-shrink-0">
                <span id="playIcon" class="text-lg ml-0.5">▶</span>
                <span id="pauseIcon" class="text-lg hidden">⏸</span>
              </button>
              <div>
                <div class="flex items-center gap-2">
                  <span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-mono font-bold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">
                    <span id="audioPulseRing" class="w-1.5 h-1.5 rounded-full bg-indigo-400 hidden"></span>
                    FFUC Radio Network • Playoffs Kickoff
                  </span>
                  <span class="text-[10px] font-mono text-slate-400 hidden sm:inline">AllTalk XTTSv2 Neural Voice</span>
                </div>
                <h3 id="broadcastTitleText" class="text-base sm:text-lg font-black text-white mt-0.5 tracking-tight">2026 Playoff Kickoff Broadcast: Bracket Locked, $45 Pick-Em Champ &amp; 5K Verdict</h3>
                <p id="broadcastDescText" class="text-xs text-slate-300">Official audio recap of Week 14 finale fireworks, iRob's $45 Pick-Em title, and Round 1 playoff matchups.</p>
              </div>
            </div>

            <!-- Progress & Controls -->
            <div class="flex items-center gap-3 w-full md:w-64 flex-shrink-0">
              <div onclick="seekBroadcastAudio(event)" class="flex-1 bg-slate-950/80 rounded-full h-2.5 overflow-hidden border border-slate-800 cursor-pointer">
                <div id="audioProgressBar" class="bg-gradient-to-r from-amber-500 to-indigo-500 h-full w-0 transition-all duration-200"></div>
              </div>
              <span id="audioCurrentTime" class="text-xs font-mono text-slate-400 font-bold min-w-[32px]">0:00</span>
              <span class="text-xs text-slate-600 font-mono">/</span>
              <span id="audioDuration" class="text-xs font-mono text-slate-400 font-bold min-w-[32px]">1:25</span>
            </div>
          </div>

          <div class="mt-3 pt-2.5 border-t border-slate-800/60 flex items-center justify-between text-xs text-slate-400">
            <div class="flex items-center gap-2">
              <span class="text-amber-400 font-bold">🎙️ Lead Anchor:</span>
              <span>Sports Radio Host (Voice: male_01.wav)</span>
            </div>
            <div class="flex items-center gap-3">
              <div class="flex items-center gap-1 opacity-40" id="audioWaveform">
                <span class="w-1 h-2 bg-indigo-500 rounded-full"></span>
                <span class="w-1 h-3 bg-indigo-500 rounded-full"></span>
                <span class="w-1 h-4 bg-indigo-500 rounded-full"></span>
                <span class="w-1 h-2 bg-indigo-500 rounded-full"></span>
              </div>
              <span class="text-[10px] text-slate-500 font-mono">Natural Voice Broadcast • Click to stream</span>
            </div>
          </div>
          <audio id="broadcastAudio" src="assets/audio/wk14_recap.mp3" preload="metadata" ontimeupdate="updateBroadcastProgress()" onended="onBroadcastAudioEnded()"></audio>
        </div>

        <!-- AWARDS GRID -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Award 1: High Roller Champion (Robert) -->
          <div class="bg-gradient-to-br from-amber-950/40 via-slate-900 to-slate-900 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-amber-500 text-slate-950 px-2.5 py-0.5 rounded">👑 Week 14 High Roller Champion</span>
              <span class="text-xl font-athletic font-bold text-amber-400">163.04 PTS</span>
            </div>
            <h3 class="text-xl font-black text-white">WE NOT GOIN' BACK 2 BACK <span class="text-amber-400 text-sm font-semibold">(Robert)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              GOING OUT LIKE A CHAMPION! Defending champ Robert detonated for a league-high 163.04 points in the regular season finale, outdueling Eric 163.04 to 149.64 behind Jared Goff (25.84), Drake London (22.60), Tony Pollard (22.30), and the Seahawks DEF (18.00)! Robert finishes 6-8—missing the #6 playoff seed to Franky solely on the PF tiebreaker!
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-amber-500/40 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/robert_high_roller_wk14.gif">
                <source src="assets/video/robert_high_roller_wk14.mp4" type="video/mp4">
                <img src="assets/video/robert_high_roller_wk14.gif" alt="Robert Paid Off High Roller" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">Week 14 High Score: 163.04 PTS</span>
              <span class="text-amber-400 font-bold font-mono">Finished 6-8 (#7 Seed)</span>
            </div>
          </div>

          <!-- Award 2: Final $10 Weekly Bounty (Most Points in a Loss - Eric) -->
          <div class="bg-gradient-to-br from-emerald-950/40 via-slate-900 to-slate-900 border-2 border-emerald-500/50 rounded-2xl p-5 shadow-xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-emerald-500 text-slate-950 px-2.5 py-0.5 rounded">⚡ Final $10 Bounty: Most Pts in Loss</span>
              <span class="text-xl font-athletic font-bold text-emerald-400">149.64 PTS (L)</span>
            </div>
            <h3 class="text-xl font-black text-white">Show me dem TDs <span class="text-emerald-400 text-sm font-semibold">(Eric)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              SILVER LINING CASH! Eric erupted for 149.64 points—the 3rd highest total across the entire league in Week 14—behind Josh Allen (36.14), Jameson Williams (28.50), Jonathan Taylor (21.50), and Evan McPherson (16.00), only to lose to Robert's 163.04! Eric easily beats runner-up Franky (109.96) by nearly 40 points to claim the final $10 weekly bounty of 2026!
            </p>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">Highest Losing Score: 149.64 PTS</span>
              <span class="text-emerald-400 font-bold font-mono">Eric: $10 Direct Bounty</span>
            </div>
          </div>

          <!-- Award 3: Heartbreak Bad Beat (Eric) -->
          <div class="bg-gradient-to-br from-rose-950/40 via-slate-900 to-slate-900 border border-rose-500/40 rounded-2xl p-5 shadow-xl">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-bold uppercase tracking-wider bg-rose-950 text-rose-300 border border-rose-800 px-2.5 py-0.5 rounded">💔 Heartbreak of the Week</span>
              <span class="text-lg font-athletic font-bold text-rose-400">149.64 PTS (L)</span>
            </div>
            <h3 class="text-xl font-black text-white">Show me dem TDs <span class="text-rose-400 text-sm font-semibold">(Eric)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              SHOOTOUT AGONY! Eric would have annihilated 7 of the other 8 teams in Week 14—including every single playoff team except iRob—with his 149.64-point explosion, yet ran headfirst into Robert's 163.04 clinic! At least the $10 bounty softens the blow as Eric finishes 5-9 (#9 overall, safely ahead of Pedro's 5K punishment)!
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-rose-500/40 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/eric_heartbreak_wk14.gif">
                <source src="assets/video/eric_heartbreak_wk14.mp4" type="video/mp4">
                <img src="assets/video/eric_heartbreak_wk14.gif" alt="Eric Walter White Collapse Heartbreak" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">Defeated by: Robert (163.04 PTS)</span>
              <span class="text-rose-400 font-bold font-mono">3rd Highest Score in League • $10 Consolation</span>
            </div>
          </div>

          <!-- Award 4: 5K Toilet Runner: Low Score of Week 14 (Joey) -->
          <div class="bg-gradient-to-br from-red-950/40 via-slate-900 to-slate-900 border-2 border-red-600/70 rounded-2xl p-5 shadow-2xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-red-600 text-white px-2.5 py-0.5 rounded shadow">🚽 Wk 14 Low Score: Playoff Limp</span>
              <span class="text-lg font-athletic font-bold text-red-400">73.04 PTS (-54.84)</span>
            </div>
            <h3 class="text-xl font-black text-white">TheGreatSwagsby <span class="text-red-400 text-sm font-semibold">(Joey)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              STUMBLING INTO ROUND 1! Already clinched, Joey rested his entire offense in Week 14—posting a league-low 73.04 points in a 54.84-point rout by Alex (127.88)! Joey drops to the #5 seed (7-7) and draws #1-scoring Herrador (1,836.92 PF) in Round 1 of the Playoffs! Meanwhile, Pedro's 4-10 finish OFFICIALLY crowns Pedro as the 2026 5K Runner!
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-red-500/50 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/joey_toilet_runner_wk14.gif">
                <source src="assets/video/joey_toilet_runner_wk14.mp4" type="video/mp4">
                <img src="assets/video/joey_toilet_runner_wk14.gif" alt="Joey Phoebe Running Toilet Runner" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-red-400 font-mono font-bold">Week 14 Low Score: 73.04 PTS</span>
              <span class="text-red-400 font-bold font-mono">#5 Playoff Seed • Faces #4 Herrador</span>
            </div>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 1: FINAL REGULAR SEASON STANDINGS (14 OF 14 COMPLETE)
# -------------------------------------------------------------
standings_rows = []
for rank, s in enumerate(standings, 1):
    if rank <= 2:
        badge = f'<span class="px-2 py-0.5 rounded bg-amber-500 text-slate-950 font-mono text-[10px] font-black">#{rank} BYE</span>'
        row_bg = "bg-amber-950/25"
    elif rank <= 6:
        badge = f'<span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-400 border border-emerald-500/40 font-mono text-[10px] font-black">#{rank} PLAYOFFS</span>'
        row_bg = "bg-emerald-950/15"
    elif rank <= 9:
        badge = '<span class="px-2 py-0.5 rounded bg-slate-800 text-slate-400 font-mono text-[10px] font-bold">CONSOLATION</span>'
        row_bg = ""
    else:
        badge = '<span class="px-2 py-0.5 rounded bg-red-600 text-white font-mono text-[10px] font-black">OFFICIAL 5K LOSER</span>'
        row_bg = "bg-red-950/35"
    standings_rows.append(f"""                <tr class="border-b border-slate-800/60 {row_bg} hover:bg-slate-800/40 transition">
                  <td class="py-2.5 px-3 font-mono font-black text-amber-400">#{rank}</td>
                  <td class="py-2.5 px-3"><span class="font-bold text-white block">{s['team_name']}</span><span class="text-[11px] text-slate-400">{s['manager_name']}</span></td>
                  <td class="py-2.5 px-3 font-mono font-bold text-white text-center">{s['wins']}-{s['losses']}</td>
                  <td class="py-2.5 px-3 font-mono text-emerald-400 font-bold text-right">{s['fpts']:.2f}</td>
                  <td class="py-2.5 px-3 font-mono text-slate-400 text-right hidden sm:table-cell">{s['fpts_against']:.2f}</td>
                  <td class="py-2.5 px-3 font-mono text-amber-300 text-right hidden md:table-cell">${s['faab_remaining']}</td>
                  <td class="py-2.5 px-3 text-right">{badge}</td>
                </tr>""")

slide_1 = f"""      <!-- SLIDE 1: FINAL REGULAR SEASON STANDINGS -->
      <section id="wk14-slide-1" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-blue-950/80 via-slate-900 to-indigo-950/80 border border-blue-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-blue-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              2026 REGULAR SEASON FINAL • 14 OF 14 WEEKS COMPLETE
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🏛️ Final Regular Season Standings</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Arnulfo (11-3) &amp; iRob (10-4) earn Byes, Franky sneaks into #6 over Robert &amp; Alex on PF, and Pedro officially claims #10!</p>
          </div>
          <span class="text-xs bg-amber-500/20 border border-amber-500/40 text-amber-300 font-mono font-black px-3 py-1 rounded-lg">POSTSEASON LIVE</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="px-4 py-3 border-b border-slate-800 flex items-center justify-between">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Final 2026 FFUC Regular Season Table</h3>
            <span class="text-[11px] text-slate-400 font-mono">Top 6 = Playoffs • #10 = Official 5K Runner</span>
          </div>
          <div class="overflow-x-auto">
            <table class="w-full text-xs">
              <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
                <tr>
                  <th class="py-2.5 px-3 text-left">Seed</th>
                  <th class="py-2.5 px-3 text-left">Franchise</th>
                  <th class="py-2.5 px-3 text-center">Final</th>
                  <th class="py-2.5 px-3 text-right">PF</th>
                  <th class="py-2.5 px-3 text-right hidden sm:table-cell">PA</th>
                  <th class="py-2.5 px-3 text-right hidden md:table-cell">FAAB</th>
                  <th class="py-2.5 px-3 text-right">Outcome</th>
                </tr>
              </thead>
              <tbody>
{chr(10).join(standings_rows)}
              </tbody>
            </table>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 2: FINAL $10 WEEKLY BOUNTY (MOST POINTS IN A LOSS)
# -------------------------------------------------------------
loss_rows = []
for idx, ls in enumerate(losing_scores, 1):
    hi = "bg-emerald-950/40 border-l-2 border-emerald-400" if idx == 1 else ""
    badge = '<span class="px-2 py-0.5 rounded bg-emerald-500 text-slate-950 font-black text-[10px]">$10 WINNER</span>' if idx == 1 else f'<span class="text-slate-500 font-mono">#{idx}</span>'
    loss_rows.append(f"""                <tr class="border-b border-slate-800/60 {hi}">
                  <td class="py-2.5 px-3 font-mono font-bold">{badge}</td>
                  <td class="py-2.5 px-3 font-bold text-white">{ls['team']}</td>
                  <td class="py-2.5 px-3 text-slate-300">{ls['manager']}</td>
                  <td class="py-2.5 px-3 font-mono font-black text-emerald-400 text-right">{ls['points']:.2f} PTS</td>
                </tr>""")

slide_2 = f"""      <!-- SLIDE 2: FINAL $10 WEEKLY BOUNTY -->
      <section id="wk14-slide-2" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/80 via-slate-900 to-teal-950/60 border border-emerald-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-emerald-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              FINAL REGULAR SEASON BOUNTY • MOST POINTS IN A LOSS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💵 $10 Bounty: Eric Cashes on 149.64-PT Heartbreak!</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Eric's 149.64 losing score laps the field by 39.68 points to win the final weekly cash bounty of 2026!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-emerald-500/30 text-emerald-400 font-mono font-bold px-3 py-1 rounded-lg">14 of 14 Bounties Paid!</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="px-4 py-3 border-b border-slate-800 flex items-center justify-between">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Week 14 Losing Scores Leaderboard</h3>
            <span class="text-xs text-emerald-400 font-mono font-bold">Eric Wins by +39.68 PTS</span>
          </div>
          <table class="w-full text-xs">
            <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
              <tr>
                <th class="py-2.5 px-3 text-left">Rank</th>
                <th class="py-2.5 px-3 text-left">Franchise</th>
                <th class="py-2.5 px-3 text-left">Manager</th>
                <th class="py-2.5 px-3 text-right">Losing Score</th>
              </tr>
            </thead>
            <tbody>
{chr(10).join(loss_rows)}
            </tbody>
          </table>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 3: OFFICIAL 2026 5K OPEN BAR PUNISHMENT VERDICT (PEDRO!)
# -------------------------------------------------------------
slide_3 = """      <!-- SLIDE 3: OFFICIAL 2026 5K BAR TAB VERDICT -->
      <section id="wk14-slide-3" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-red-950/90 via-slate-900 to-orange-950/70 border-2 border-red-500/70 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-red-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              🚨 IT'S OFFICIAL • 2026 LAST-PLACE PUNISHMENT CROWNED
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🍻 Official 2026 5K Runner: PEDRO!</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Finishing 4-10 with 1,344.36 PF (-272.08 behind 9th), Pedro officially owes the league a 5K run AND an open bar tab!</p>
          </div>
          <span class="text-xs bg-red-600 text-white font-mono font-black px-3 py-1 rounded-lg">100% OFFICIAL</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="bg-slate-900 border-2 border-red-600/70 rounded-2xl p-5 shadow-xl space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-black uppercase bg-red-600 text-white px-2.5 py-0.5 rounded">🏃 OFFICIAL 5K RUNNER</span>
              <span class="text-xl font-athletic font-bold text-red-400">4-10 • 1,344.36 PF</span>
            </div>
            <h3 class="text-xl font-black text-white">I Didn't Hear No Bell <span class="text-red-400 text-sm font-semibold">(Pedro)</span></h3>
            <p class="text-xs text-slate-300 leading-relaxed">
              THE BELL HAS RUNG! Pedro officially finishes 10th overall in the 2026 F.F.U.C. regular season (4-10, 1,344.36 PF, 27-99 All-Play, $0 FAAB). Per league bylaws, Pedro must lace up for the 5K while his 9 thirsty league mates drink on his open bar tab until he crosses the finish line!
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-red-500/50 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/pedro_5k_runner.gif">
                <source src="assets/video/pedro_5k_runner.mp4" type="video/mp4">
                <img src="assets/video/pedro_5k_runner.gif" alt="Pedro 5K Toilet Runner Sprint" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
          </div>

          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 shadow-xl space-y-4">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Final Bottom-4 Regular Season Finish</h3>
            <div class="space-y-2.5 text-xs">
              <div class="p-3 rounded-xl bg-red-950/40 border border-red-500/60 flex items-center justify-between">
                <div><span class="font-black text-white">#10 Pedro</span> <span class="text-red-300 font-bold">(4-10 • OFFICIAL 5K LOSER)</span></div>
                <span class="font-mono font-black text-red-400">1,344.36 PF</span>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between">
                <div><span class="font-bold text-white">#9 Eric</span> <span class="text-slate-400">(5-9 • Safe)</span></div>
                <span class="font-mono font-bold text-emerald-400">1,616.44 PF (+272.08)</span>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between">
                <div><span class="font-bold text-white">#8 Alex</span> <span class="text-slate-400">(6-8 • Safe)</span></div>
                <span class="font-mono font-bold text-emerald-400">1,689.94 PF</span>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between">
                <div><span class="font-bold text-white">#7 Robert</span> <span class="text-slate-400">(6-8 • Safe)</span></div>
                <span class="font-mono font-bold text-emerald-400">1,729.42 PF</span>
              </div>
            </div>
            <button onclick="switchPortalTab('bartab')" class="w-full py-2.5 rounded-xl bg-amber-500 hover:bg-amber-400 text-slate-950 font-extrabold text-xs transition shadow">
              🍻 Calculate Pedro's Official 5K Bar Tab ➔
            </button>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 4: FINAL REGULAR SEASON LUCK INDEX (WEEKS 1-14)
# -------------------------------------------------------------
luck_rows = []
for l in luck_data:
    diff = l["luck_diff"]
    sign = "+" if diff > 0 else ""
    color = "text-emerald-400" if diff > 0.5 else ("text-rose-400" if diff < -0.5 else "text-slate-300")
    tag = "🍀 CHARMED" if diff >= 1.0 else ("💀 CURSED" if diff <= -1.0 else "⚖️ FAIR")
    luck_rows.append(f"""                <tr class="border-b border-slate-800/60 hover:bg-slate-800/30">
                  <td class="py-2.5 px-3 font-bold text-white">{l['manager_name']} <span class="text-[10px] text-slate-400 block sm:inline">({l['team_name']})</span></td>
                  <td class="py-2.5 px-3 font-mono text-center text-white font-bold">{l['actual_record']}</td>
                  <td class="py-2.5 px-3 font-mono text-center text-slate-300">{l['all_play_record']} ({l['all_play_pct']*100:.1f}%)</td>
                  <td class="py-2.5 px-3 font-mono text-right text-slate-400">{l['expected_wins']:.2f}</td>
                  <td class="py-2.5 px-3 font-mono font-black text-right {color}">{sign}{diff:.2f}</td>
                  <td class="py-2.5 px-3 text-right text-[10px] font-mono">{tag}</td>
                </tr>""")

slide_4 = f"""      <!-- SLIDE 4: FINAL SEASON LUCK INDEX -->
      <section id="wk14-slide-4" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-purple-950/80 via-slate-900 to-fuchsia-950/60 border border-purple-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-purple-500 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              FINAL 2026 ALL-PLAY AUDIT • WEEKS 1–14
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🍀 Final Regular Season Luck Index</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Herrador finishes #1 in All-Play (80-46, 63.5%), Franky suffers -2.56 luck yet still sneaks into #6, and Arnulfo rides +2.33 to #1!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-purple-500/30 text-purple-300 font-mono font-bold px-3 py-1 rounded-lg">126 All-Play Matchups</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="overflow-x-auto">
            <table class="w-full text-xs">
              <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
                <tr>
                  <th class="py-2.5 px-3 text-left">Manager</th>
                  <th class="py-2.5 px-3 text-center">Final</th>
                  <th class="py-2.5 px-3 text-center">All-Play</th>
                  <th class="py-2.5 px-3 text-right">Exp W</th>
                  <th class="py-2.5 px-3 text-right">Luck Diff</th>
                  <th class="py-2.5 px-3 text-right">Verdict</th>
                </tr>
              </thead>
              <tbody>
{chr(10).join(luck_rows)}
              </tbody>
            </table>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 5: PLAYOFF POWER RANKINGS (6 PLAYOFF CONTENDERS + ELIMINATED)
# -------------------------------------------------------------
luck_by_mgr = {l["manager_name"]: l for l in luck_data}
pr_list = []
for s in standings:
    l = luck_by_mgr[s["manager_name"]]
    in_playoffs = 1 if s["manager_name"] in ("Arnulfo", "iRob", "Mark", "Herrador", "Joey", "Franky") else 0
    score = (in_playoffs * 100.0) + (l["all_play_pct"] * 50.0) + (s["wins"] / 14.0 * 30.0) + ((s["fpts"] - 1300) / 600.0 * 20.0)
    pr_list.append((score, s, l, in_playoffs))
pr_list.sort(key=lambda x: x[0], reverse=True)

pr_blurbs = {
    "Arnulfo": "#1 Overall Seed (11-3, 1,825.36 PF) with a First-Round Bye and a 4-game winning streak. The road to the FFUC Championship runs through Arnulfo.",
    "iRob": "#2 Seed (10-4, 1,805.00 PF) with a First-Round Bye, fresh off a 156.48-pt demolition AND winning the $45 Pick-Em Championship!",
    "Herrador": "#4 Seed (7-7) — but #1 IN TOTAL POINTS (1,836.92 PF) and #1 IN ALL-PLAY (80-46)! Faces #5 Joey in Round 1 as the scariest non-bye juggernaut.",
    "Franky": "#6 Seed (6-8) — but #3 IN ALL-PLAY (77-49) and 1,802.26 PF! Do NOT let the 6-8 record fool you; Franky is a nightmare Round 1 draw for #3 Mark.",
    "Mark": "#3 Seed (8-6, 1,646.90 PF). Grabbed Baker Mayfield ($10) and Anthony Richardson for playoff QB insurance heading into a massive Round 1 clash vs Franky.",
    "Joey": "#5 Seed (7-7, 1,587.48 PF). Needs a complete reset after a 73.04-pt Week 14 dud before facing #1-scoring Herrador in Round 1.",
    "Robert": "Eliminated (#7, 6-8, 1,729.42 PF). Went out swinging with a 163.04 High Roller win—just 72.84 PF short of Franky's #6 seed!",
    "Alex": "Eliminated (#8, 6-8, 1,689.94 PF). Closed with a 54-pt blowout over Joey behind Jordan Love (29.28) to finish comfortably out of 5K danger.",
    "Eric": "Eliminated (#9, 5-9, 1,616.44 PF). Won the final $10 bounty with 149.64 PTS in a loss and avoided the 5K by 272+ PF.",
    "Pedro": "Eliminated (#10, 4-10, 1,344.36 PF). Officially crowned the 2026 FFUC 5K Runner & Open Bar Tab sponsor!"
}

pr_cards = []
for idx, (score, s, l, in_po) in enumerate(pr_list, 1):
    tier = "🏆 PLAYOFF BYE" if idx <= 2 else ("⚔️ PLAYOFF CONTENDER" if in_po else ("CONSOLATION" if idx <= 9 else "🚽 OFFICIAL 5K LOSER"))
    t_color = "text-amber-400" if idx <= 2 else ("text-emerald-400" if in_po else ("text-slate-400" if idx <= 9 else "text-red-400"))
    pr_cards.append(f"""          <div class="bg-slate-900 border border-slate-800 rounded-xl p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div class="flex items-start gap-3">
              <span class="w-8 h-8 rounded-lg bg-slate-950 border border-slate-700 flex items-center justify-center font-mono font-black text-amber-400 flex-shrink-0">#{idx}</span>
              <div>
                <div class="flex flex-wrap items-center gap-2">
                  <h3 class="font-black text-white text-sm">{s['team_name']} <span class="text-slate-400 font-semibold">({s['manager_name']})</span></h3>
                  <span class="text-[10px] font-mono font-bold {t_color}">{tier}</span>
                </div>
                <p class="text-xs text-slate-300 mt-1 leading-relaxed">{pr_blurbs.get(s['manager_name'], '')}</p>
              </div>
            </div>
            <div class="flex sm:flex-col items-end justify-between text-right font-mono text-[11px] flex-shrink-0 border-t sm:border-t-0 border-slate-800 pt-2 sm:pt-0">
              <span class="text-white font-bold">{s['wins']}-{s['losses']} ({s['fpts']:.1f} PF)</span>
              <span class="text-slate-400">All-Play: {l['all_play_record']}</span>
            </div>
          </div>""")

slide_5 = f"""      <!-- SLIDE 5: PLAYOFF POWER RANKINGS -->
      <section id="wk14-slide-5" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-950/70 via-slate-900 to-orange-950/50 border border-amber-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              POSTSEASON POWER INDEX • PLAYOFFS KICKOFF
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">📈 Playoff Power Rankings</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Ranking the 6 remaining Championship Contenders (plus consolation finishers) entering Round 1!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-amber-500/30 text-amber-400 font-mono font-bold px-3 py-1 rounded-lg">Updated Dec 16, 2026</span>
        </div>

        <div class="space-y-2.5">
{chr(10).join(pr_cards)}
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 6: PLAYOFF FAAB WAR CHESTS & WAIVER RECEIPTS
# -------------------------------------------------------------
faab_sorted = sorted(standings, key=lambda x: x["faab_remaining"], reverse=True)
faab_bars = []
for s in faab_sorted:
    rem = s["faab_remaining"]
    bar_color = "bg-emerald-500" if rem >= 25 else ("bg-amber-500" if rem >= 6 else "bg-red-500")
    po_tag = "🏆" if s["manager_name"] in ("Arnulfo", "iRob", "Mark", "Herrador", "Joey", "Franky") else ""
    faab_bars.append(f"""              <div class="space-y-1">
                <div class="flex justify-between text-xs font-mono">
                  <span class="font-bold text-white">{po_tag} {s['manager_name']} <span class="text-slate-500 font-normal">({s['team_name']})</span></span>
                  <span class="font-bold {'text-red-400' if rem == 0 else 'text-emerald-400'}">${rem} / $100</span>
                </div>
                <div class="w-full bg-slate-950 rounded-full h-2 border border-slate-800 overflow-hidden">
                  <div class="{bar_color} h-full rounded-full" style="width: {rem}%"></div>
                </div>
              </div>""")

slide_6 = f"""      <!-- SLIDE 6: PLAYOFF FAAB WAR CHESTS -->
      <section id="wk14-slide-6" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/70 via-slate-900 to-cyan-950/60 border border-emerald-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-emerald-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              POSTSEASON WAIVER WIRE • PLAYOFF WAR CHESTS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💰 Playoff FAAB War Chests &amp; Moves</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Among playoff teams (🏆), Herrador ($29) dominates the waiver wire, while Mark ($10) &amp; iRob ($6) just loaded up!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-emerald-500/30 text-emerald-400 font-mono font-bold px-3 py-1 rounded-lg">Wk 14-15 Moves Logged</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-3 shadow-xl">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Remaining FAAB (🏆 = In Playoffs)</h3>
{chr(10).join(faab_bars)}
          </div>

          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-3 shadow-xl">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Key Pre-Playoff Waiver Receipts</h3>
            <div class="space-y-2.5 text-xs">
              <div class="p-3 rounded-xl bg-slate-950 border border-amber-500/30">
                <div class="flex justify-between font-bold text-white"><span>iRob • Aaron Jones</span><span class="text-amber-400 font-mono">$20 FAAB</span></div>
                <p class="text-slate-400 mt-0.5">Big $20 RB splash heading into the #2 Bye, leaving $6 for the semifinals.</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-emerald-500/30">
                <div class="flex justify-between font-bold text-white"><span>Mark • Baker Mayfield ($10) &amp; Audric Estime ($5)</span><span class="text-emerald-400 font-mono">$15 FAAB</span></div>
                <p class="text-slate-400 mt-0.5">Mark reloaded at QB &amp; RB (plus $0 Anthony Richardson) for Round 1 vs Franky!</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="flex justify-between font-bold text-white"><span>Joey • Cade Otton</span><span class="text-slate-300 font-mono">$3 FAAB</span></div>
                <p class="text-slate-400 mt-0.5">Upgraded TE (dropped Tucker Kraft) leaving $2 in the tank for Round 1.</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-cyan-500/30">
                <div class="flex justify-between font-bold text-white"><span>🏆 Herrador Owns the Postseason Wire</span><span class="text-cyan-400 font-mono">$29 LEFT</span></div>
                <p class="text-slate-400 mt-0.5">Herrador ($29) has MORE FAAB than all 5 other playoff teams COMBINED ($21 total)!</p>
              </div>
            </div>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 7: OFFICIAL $45 NFL PICK-EM CHAMPION — iRob!
# -------------------------------------------------------------
pickem_rows = []
for idx, p in enumerate(pickem_data, 1):
    hi = "bg-amber-950/40 border-l-2 border-amber-400" if idx == 1 else ""
    w14_badge = f'<span class="text-emerald-400 font-black">+{p["w14"]:.0f} 🔥</span>' if p["w14"] >= 13 else f'+{p["w14"]:.0f}'
    gap = '<span class="px-2 py-0.5 rounded bg-amber-500 text-slate-950 font-black text-[10px]">👑 $45 CHAMP</span>' if idx == 1 else f"-{pickem_data[0]['total'] - p['total']:.0f}"
    pickem_rows.append(f"""                <tr class="border-b border-slate-800/60 {hi}">
                  <td class="py-2.5 px-3 font-mono font-black text-amber-400">#{idx}</td>
                  <td class="py-2.5 px-3 font-bold text-white">{p['manager']} <span class="text-slate-500 font-normal text-[11px]">({p['username']})</span></td>
                  <td class="py-2.5 px-3 font-mono text-center text-slate-300">{w14_badge}</td>
                  <td class="py-2.5 px-3 font-mono font-black text-amber-400 text-right">{p['total']:.1f}</td>
                  <td class="py-2.5 px-3 font-mono text-right text-slate-400">{gap}</td>
                </tr>""")

slide_7 = f"""      <!-- SLIDE 7: OFFICIAL $45 PICK-EM CHAMPION -->
      <section id="wk14-slide-7" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/25 via-slate-900 to-yellow-500/15 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              👑 OFFICIAL 2026 PICK-EM CHAMPION CROWNED • $45 POT
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🎯 $45 Pick-Em Champion: iRob (141.0 PTS)!</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">iRob closes with 11 correct picks in Week 14 to win the $45 regular-season crown by 4 points over Robert (137.0)!</p>
          </div>
          <span class="text-xs bg-amber-500 text-slate-950 font-mono font-black px-3 py-1 rounded-lg">iRob WINS $45!</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <table class="w-full text-xs">
            <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
              <tr>
                <th class="py-2.5 px-3 text-left">Final</th>
                <th class="py-2.5 px-3 text-left">Manager</th>
                <th class="py-2.5 px-3 text-center">Wk 14</th>
                <th class="py-2.5 px-3 text-right">Season Total</th>
                <th class="py-2.5 px-3 text-right">Status</th>
              </tr>
            </thead>
            <tbody>
{chr(10).join(pickem_rows)}
            </tbody>
          </table>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 8: WEEK 14 BOOMS & BUSTS
# -------------------------------------------------------------
starters_only = [p for p in w14["all_player_scores"] if p["starter"]]
booms = sorted(starters_only, key=lambda x: x["pts"], reverse=True)[:8]
busts = sorted(starters_only, key=lambda x: x["pts"])[:8]

boom_cards = "\n".join([f"""            <div class="p-3 rounded-xl bg-slate-950 border border-emerald-500/30 flex items-center justify-between">
              <div>
                <div class="font-bold text-white text-xs">{p['name']} <span class="text-slate-400 font-normal">({p['pos']} • {p['team']})</span></div>
                <div class="text-[11px] text-slate-400">Started by <span class="text-emerald-400 font-semibold">{p['manager']}</span></div>
              </div>
              <span class="font-mono font-black text-emerald-400 text-sm">{p['pts']:.2f}</span>
            </div>""" for p in booms])

bust_cards = "\n".join([f"""            <div class="p-3 rounded-xl bg-slate-950 border border-red-500/30 flex items-center justify-between">
              <div>
                <div class="font-bold text-white text-xs">{p['name']} <span class="text-slate-400 font-normal">({p['pos']} • {p['team']})</span></div>
                <div class="text-[11px] text-slate-400">Started by <span class="text-red-400 font-semibold">{p['manager']}</span></div>
              </div>
              <span class="font-mono font-black text-red-400 text-sm">{p['pts']:.2f}</span>
            </div>""" for p in busts])

slide_8 = f"""      <!-- SLIDE 8: BOOMS & BUSTS -->
      <section id="wk14-slide-8" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/70 via-slate-900 to-red-950/70 border border-slate-700 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WEEK 14 FINALE SUPERLATIVES • STARTERS ONLY
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💥 Week 14 Booms &amp; Busts</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">JSN (38.60), Chuba Hubbard (38.50), and Josh Allen (36.14) erupt while Buffalo DEF (-4.00) &amp; DeVonta Smith (0.00) tank!</p>
          </div>
          <div class="flex items-center gap-1.5">
            <button id="btn-filter-all" onclick="filterBoomBust('all')" class="px-2.5 py-1 text-xs font-bold rounded-lg bg-amber-500 text-slate-950 transition">All</button>
            <button id="btn-filter-booms" onclick="filterBoomBust('booms')" class="px-2.5 py-1 text-xs font-bold rounded-lg bg-slate-900 text-slate-400 hover:text-white transition">🚀 Booms</button>
            <button id="btn-filter-busts" onclick="filterBoomBust('busts')" class="px-2.5 py-1 text-xs font-bold rounded-lg bg-slate-900 text-slate-400 hover:text-white transition">💀 Busts</button>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div id="col-booms" class="bg-slate-900 border border-emerald-500/30 rounded-2xl p-4 space-y-2.5 shadow-xl">
            <h3 class="text-sm font-extrabold text-emerald-400 uppercase tracking-wider">🚀 Top 8 Finale Explosions</h3>
{boom_cards}
          </div>
          <div id="col-busts" class="bg-slate-900 border border-red-500/30 rounded-2xl p-4 space-y-2.5 shadow-xl">
            <h3 class="text-sm font-extrabold text-red-400 uppercase tracking-wider">💀 Top 8 Finale Duds</h3>
{bust_cards}
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 9: WEEK 14 SCOREBOARD & BOX SCORES
# -------------------------------------------------------------
matchup_cards = []
for m in matchups:
    w, l = m["winner"], m["loser"]
    w_top = sorted([(get_player_label(pid)[0], pts) for pid, pts in zip(w["starters"], w["starters_points"])], key=lambda x: x[1], reverse=True)[:3]
    l_top = sorted([(get_player_label(pid)[0], pts) for pid, pts in zip(l["starters"], l["starters_points"])], key=lambda x: x[1], reverse=True)[:3]
    tag = "🔥 SHOOTOUT" if (w["points"] + l["points"]) > 300 else ("💥 BLOWOUT" if m["margin"] > 40 else "⚔️ FINAL")
    matchup_cards.append(f"""          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 shadow-xl space-y-3">
            <div class="flex items-center justify-between text-[11px] font-mono">
              <span class="px-2 py-0.5 rounded bg-slate-950 border border-slate-700 text-amber-400 font-bold">{tag}</span>
              <span class="text-slate-400">Margin: {m['margin']:.2f} PTS</span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div class="p-3 rounded-xl bg-emerald-950/20 border border-emerald-500/40">
                <div class="flex justify-between items-center">
                  <div>
                    <span class="text-[10px] font-mono text-emerald-400 font-bold">WINNER</span>
                    <div class="font-black text-white text-sm">{w['team_name']} <span class="text-slate-400 font-normal">({w['manager_name']})</span></div>
                  </div>
                  <span class="text-2xl font-athletic font-bold text-emerald-400">{w['points']:.2f}</span>
                </div>
                <div class="mt-2 pt-2 border-t border-slate-800/70 text-[11px] text-slate-300">
                  Top: {", ".join([f"{n} ({p:.1f})" for n, p in w_top])}
                </div>
              </div>
              <div class="p-3 rounded-xl bg-slate-950/80 border border-slate-800">
                <div class="flex justify-between items-center">
                  <div>
                    <span class="text-[10px] font-mono text-rose-400 font-bold">LOSS</span>
                    <div class="font-bold text-slate-300 text-sm">{l['team_name']} <span class="text-slate-500 font-normal">({l['manager_name']})</span></div>
                  </div>
                  <span class="text-2xl font-athletic font-bold text-slate-400">{l['points']:.2f}</span>
                </div>
                <div class="mt-2 pt-2 border-t border-slate-800/70 text-[11px] text-slate-400">
                  Top: {", ".join([f"{n} ({p:.1f})" for n, p in l_top])}
                </div>
              </div>
            </div>
          </div>""")

slide_9 = f"""      <!-- SLIDE 9: WEEK 14 SCOREBOARD -->
      <section id="wk14-slide-9" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-slate-900 via-indigo-950/60 to-slate-900 border border-indigo-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-indigo-500 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              OFFICIAL BOX SCORES • WEEK 14 REGULAR SEASON FINALE
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">⚔️ Week 14 Final Scoreboard</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Robert &amp; Eric combine for 312.68 points, Arnulfo locks #1, iRob locks #2, and Herrador climbs to #4!</p>
          </div>
        </div>

        <div class="space-y-3">
{chr(10).join(matchup_cards)}
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 10: OFFICIAL 2026 FFUC PLAYOFF BRACKET (WEEK 15 ROUND 1!)
# -------------------------------------------------------------
slide_10 = """      <!-- SLIDE 10: OFFICIAL 2026 PLAYOFF BRACKET (WEEK 15 ROUND 1) -->
      <section id="wk14-slide-10" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/25 via-slate-900 to-emerald-500/20 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              🏆 OFFICIAL 2026 FFUC POSTSEASON • WEEK 15 ROUND 1
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🏆 Official 6-Team Playoff Bracket</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Win or go home! #1 Arnulfo &amp; #2 iRob enjoy Round 1 Byes while four contenders clash for Semifinal spots!</p>
          </div>
          <span class="text-xs bg-emerald-500 text-slate-950 font-mono font-black px-3 py-1 rounded-lg">ROUND 1 LIVE NOW</span>
        </div>

        <!-- FIRST-ROUND BYES -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="bg-gradient-to-br from-amber-950/50 via-slate-900 to-slate-900 border-2 border-amber-500/60 rounded-2xl p-4 shadow-xl">
            <div class="flex items-center justify-between mb-1.5">
              <span class="px-2 py-0.5 rounded bg-amber-500 text-slate-950 font-mono text-[10px] font-black">👑 #1 SEED • 1ST-ROUND BYE</span>
              <span class="text-xs font-mono font-bold text-amber-400">11-3 • 1,825.36 PF</span>
            </div>
            <h3 class="text-lg font-black text-white">MyDakMakesHerWaddle <span class="text-amber-400 text-sm font-semibold">(Arnulfo)</span></h3>
            <p class="text-xs text-slate-300 mt-1">Awaits the winner of <strong class="text-white">#4 Herrador vs #5 Joey</strong> in Week 16 Semifinals!</p>
          </div>
          <div class="bg-gradient-to-br from-emerald-950/50 via-slate-900 to-slate-900 border-2 border-emerald-500/50 rounded-2xl p-4 shadow-xl">
            <div class="flex items-center justify-between mb-1.5">
              <span class="px-2 py-0.5 rounded bg-emerald-500 text-slate-950 font-mono text-[10px] font-black">⚡ #2 SEED • 1ST-ROUND BYE</span>
              <span class="text-xs font-mono font-bold text-emerald-400">10-4 • 1,805.00 PF</span>
            </div>
            <h3 class="text-lg font-black text-white">Njigbas in Paris <span class="text-emerald-400 text-sm font-semibold">(iRob)</span></h3>
            <p class="text-xs text-slate-300 mt-1">Awaits the winner of <strong class="text-white">#3 Mark vs #6 Franky</strong> in Week 16 Semifinals!</p>
          </div>
        </div>

        <!-- ROUND 1 QUARTERFINALS (WEEK 15) -->
        <div class="space-y-3">
          <h3 class="text-sm font-extrabold text-amber-400 uppercase tracking-wider px-1">⚔️ Week 15 Quarterfinals (Win or Go Home)</h3>

          <div class="bg-slate-900 border-2 border-cyan-500/50 rounded-2xl p-5 shadow-2xl space-y-3">
            <div class="flex items-center justify-between text-xs font-mono">
              <span class="px-2.5 py-0.5 rounded bg-cyan-500 text-slate-950 font-black">QUARTERFINAL #1 • #4 vs #5</span>
              <span class="text-slate-400">Winner faces #1 Arnulfo</span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div class="p-3.5 rounded-xl bg-slate-950 border border-cyan-500/30">
                <span class="text-[10px] font-mono text-cyan-400 font-bold">#4 SEED • #1 PF IN LEAGUE</span>
                <div class="text-base font-black text-white mt-0.5">Brock To The Future <span class="text-slate-400 font-normal">(Herrador)</span></div>
                <div class="text-xs font-mono text-slate-400 mt-1">7-7 • 1,836.92 PF • 80-46 All-Play • $29 FAAB</div>
              </div>
              <div class="p-3.5 rounded-xl bg-slate-950 border border-slate-800">
                <span class="text-[10px] font-mono text-amber-400 font-bold">#5 SEED • UNDERDOG</span>
                <div class="text-base font-black text-white mt-0.5">TheGreatSwagsby <span class="text-slate-400 font-normal">(Joey)</span></div>
                <div class="text-xs font-mono text-slate-400 mt-1">7-7 • 1,587.48 PF • 59-67 All-Play • $2 FAAB</div>
              </div>
            </div>
          </div>

          <div class="bg-slate-900 border-2 border-purple-500/50 rounded-2xl p-5 shadow-2xl space-y-3">
            <div class="flex items-center justify-between text-xs font-mono">
              <span class="px-2.5 py-0.5 rounded bg-purple-500 text-white font-black">QUARTERFINAL #2 • #3 vs #6</span>
              <span class="text-slate-400">Winner faces #2 iRob</span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div class="p-3.5 rounded-xl bg-slate-950 border border-purple-500/30">
                <span class="text-[10px] font-mono text-purple-300 font-bold">#3 SEED</span>
                <div class="text-base font-black text-white mt-0.5">CountryRoads,Take Mahomes <span class="text-slate-400 font-normal">(Mark)</span></div>
                <div class="text-xs font-mono text-slate-400 mt-1">8-6 • 1,646.90 PF • 62-64 All-Play • $10 FAAB</div>
              </div>
              <div class="p-3.5 rounded-xl bg-slate-950 border border-amber-500/30">
                <span class="text-[10px] font-mono text-amber-400 font-bold">#6 SEED • DANGEROUS SLEEPER</span>
                <div class="text-base font-black text-white mt-0.5">CULT OF THE LAMB <span class="text-slate-400 font-normal">(Franky)</span></div>
                <div class="text-xs font-mono text-slate-400 mt-1">6-8 • 1,802.26 PF • 77-49 All-Play • $0 FAAB</div>
              </div>
            </div>
          </div>
        </div>

        <!-- CONSOLATION BRACKET -->
        <div class="bg-slate-900/70 border border-slate-800 rounded-2xl p-4 space-y-2.5">
          <h3 class="text-xs font-extrabold text-slate-400 uppercase tracking-wider">🚽 Week 15 Consolation / Pride Matchups</h3>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
            <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between">
              <span class="font-bold text-white">#7 Robert (6-8) vs #10 Pedro (4-10)</span>
              <span class="text-slate-500 font-mono">Consolation</span>
            </div>
            <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between">
              <span class="font-bold text-white">#8 Alex (6-8) vs #9 Eric (5-9)</span>
              <span class="text-slate-500 font-mono">Consolation</span>
            </div>
          </div>
        </div>
      </section>"""

# Assemble Deck 14 HTML
deck_wk14_html = f"""    <!-- ========================================== -->
    <!-- DECK 14: WEEK 14 FINALE & PLAYOFFS (ACTIVE) -->
    <!-- ========================================== -->
    <div id="deck-wk14">
{slide_0}

{slide_1}

{slide_2}

{slide_3}

{slide_4}

{slide_5}

{slide_6}

{slide_7}

{slide_8}

{slide_9}

{slide_10}
    </div>"""

print("Reading index.html...")
with open(INDEX_PATH, "r", encoding="utf-8") as f:
    html = f.read()

# A. Update Nav Pills
pills_pattern = r'<nav class="flex items-center gap-1\.5 sm:gap-2 overflow-x-auto no-scrollbar py-1">.*?</nav>'
html, n_pills = re.subn(pills_pattern, new_nav_pills, html, count=1, flags=re.DOTALL)
print(f"Updated nav pills: {n_pills}")

# B. Update Header Last Updated & Synced Timestamp
html = re.sub(
    r'<strong id="portalLastUpdated">.*?</strong>',
    '<strong id="portalLastUpdated">Dec 16, 2026 • 7:20 PM CST</strong>',
    html
)
html = re.sub(
    r'<strong class="text-slate-200" id="portalSyncedTime">.*?</strong>',
    '<strong class="text-slate-200" id="portalSyncedTime">Dec 16, 2026 • 7:20 PM CST (Playoffs Week 15 Kickoff Edition)</strong>',
    html
)

# C. Update Archive Selector Dropdown
archive_select_pattern = r'<select id="(?:seasonArchive|archiveSelect)" onchange="handleArchiveSelect\(this\.value\)".*?</select>'
new_archive_select = """<select id="seasonArchive" onchange="handleArchiveSelect(this.value)" class="bg-slate-950 border border-slate-700 text-amber-400 text-xs font-bold py-1.5 px-3 rounded-lg focus:outline-none focus:border-amber-500 cursor-pointer shadow-sm">
            <option value="wk14" selected>🏆 Week 14 Finale &amp; Playoff Bracket (Active)</option>
            <option value="wk13">📅 Week 13: Playoff Eve Report (Archive)</option>
            <option value="wk12">📅 Week 12: Official Report (Archive)</option>
            <option value="wk11">📅 Week 11: Official Report (Archive)</option>
            <option value="wk10">📅 Week 10: Official Report (Archive)</option>
            <option value="wk9">📅 Week 9: Official Report (Archive)</option>
            <option value="wk8">📅 Week 8: Official Report (Archive)</option>
            <option value="wk7">📅 Week 7: Official Report (Archive)</option>
            <option value="wk6">📅 Week 6: Official Report (Archive)</option>
            <option value="wk5">📅 Week 5: Mid-Season Pivot (Archive)</option>
            <option value="wk4">📅 Week 4: Official Report (Archive)</option>
            <option value="wk3">📅 Week 3: Official Report (Archive)</option>
            <option value="wk2">📅 Week 2: Official Report (Archive)</option>
            <option value="wk1">📅 Week 1: Season Opener (Archive)</option>
            <option value="locked" disabled>🔒 Week 15: Playoff Round 1 (Live)</option>
          </select>"""
html, n_sel = re.subn(archive_select_pattern, new_archive_select, html, count=1, flags=re.DOTALL)
print(f"Updated archive selector: {n_sel}")

# D. Update Ticker Text
ticker_segment = """<span>🏆 <strong>IT'S PLAYOFFS WEEK!</strong> <span class="text-amber-400 font-bold">#1 Arnulfo (11-3) &amp; #2 iRob (10-4)</span> lock Byes! Round 1: <span class="text-emerald-400 font-bold">#3 Mark vs #6 Franky</span> &amp; <span class="text-cyan-400 font-bold">#4 Herrador vs #5 Joey</span>!</span><span class="text-slate-500">•</span><span>🎯 <strong>$45 PICK-EM CHAMPION:</strong> <span class="text-amber-400 font-bold">iRob</span> wins the $45 pot with <span class="text-emerald-400 font-bold">141.0 PTS</span>!</span><span class="text-slate-500">•</span><span>🍻 <strong>OFFICIAL 5K RUNNER:</strong> <span class="text-red-400 font-bold">Pedro (4-10, 1,344.36 PF)</span> officially owes the 5K &amp; Open Bar Tab!</span><span class="text-slate-500">•</span><span>👑 <strong>Wk 14 High Roller:</strong> <span class="text-amber-400 font-bold">Robert</span> drops <span class="text-emerald-400 font-bold">163.04 PTS</span>!</span><span class="text-slate-500">•</span><span>⚡ <strong>$10 Final Bounty (Most Pts in Loss):</strong> <span class="text-amber-400 font-bold">Eric</span> cashes with <span class="text-emerald-400 font-bold">149.64 PTS</span>!</span>"""

new_ticker = f"""<div class="ticker-wrap flex-1 min-w-0">
        <div class="ticker-content text-slate-200 text-xs">
          <!-- Segment A -->
          <div class="inline-flex items-center gap-6 pr-6">{ticker_segment}</div>

          <!-- Segment B (Identical for seamless infinite loop) -->
          <div class="inline-flex items-center gap-6 pr-6" aria-hidden="true">{ticker_segment}</div>
        </div>
      </div>"""
html, n_tick = re.subn(r'<div class="ticker-wrap flex-1 min-w-0">.*?(?=<!-- Quick Action Tab Button -->)', new_ticker + "\n\n      ", html, count=1, flags=re.DOTALL)
print(f"Updated ticker: {n_tick}")

# E. Insert or Replace Deck 14 (and archive Deck 13)
if '<div id="deck-wk14">' in html:
    print("Replacing existing deck-wk14...")
    deck_wk14_pattern = r'<!-- ========================================== -->\s*<!-- DECK 14:.*?<div id="deck-wk14">.*?</div>\s*(?=<!-- ========================================== -->\s*<!-- DECK 13)'
    html, n_d14 = re.subn(deck_wk14_pattern, deck_wk14_html + "\n\n    ", html, count=1, flags=re.DOTALL)
    print(f"Replaced deck-wk14: {n_d14}")
elif '<div id="deck-wk13">' in html:
    print("Archiving deck-wk13 and inserting deck-wk14...")
    m_deck13 = re.search(r'(<div id="deck-wk13">.*?</div>\s*<!-- ========================================== -->\s*<!-- DECK 12)', html, re.DOTALL)
    if m_deck13:
        deck13_str = m_deck13.group(1)
        deck13_str_fixed = deck13_str.replace('id="broadcastAudio"', 'id="broadcastAudioWk13"')
        deck13_str_fixed = deck13_str_fixed.replace('id="broadcastPlayBtn"', 'id="broadcastPlayBtnWk13"')
        deck13_str_fixed = deck13_str_fixed.replace('id="playIcon"', 'id="playIconWk13"')
        deck13_str_fixed = deck13_str_fixed.replace('id="pauseIcon"', 'id="pauseIconWk13"')
        deck13_str_fixed = deck13_str_fixed.replace('id="audioPulseRing"', 'id="audioPulseRingWk13"')
        deck13_str_fixed = deck13_str_fixed.replace('id="audioWaveform"', 'id="audioWaveformWk13"')
        deck13_str_fixed = deck13_str_fixed.replace('id="audioCurrentTime"', 'id="audioCurrentTimeWk13"')
        deck13_str_fixed = deck13_str_fixed.replace('id="audioDuration"', 'id="audioDurationWk13"')
        deck13_str_fixed = deck13_str_fixed.replace('id="audioProgressBar"', 'id="audioProgressBarWk13"')
        html = html.replace(deck13_str, deck13_str_fixed)

    html = html.replace('<div id="deck-wk13">', '<div id="deck-wk13" style="display:none;">', 1)
    html = html.replace(
        '<div id="deck-wk13" style="display:none;">',
        deck_wk14_html + '\n\n    <!-- ========================================== -->\n    <!-- DECK 13: WEEK 13 OFFICIAL REPORT (ARCHIVED) -->\n    <!-- ========================================== -->\n    <div id="deck-wk13" style="display:none;">',
        1
    )

# F. Update default currentEdition to wk14
html, n_ed = re.subn(r"let currentEdition = 'wk\d+';", "let currentEdition = 'wk14';", html, count=1)
print(f"Updated currentEdition: {n_ed}")

# G. Update copySleeperBlast for Playoff Kickoff!
old_blast_pattern = r'function copySleeperBlast\(\) \{.*?(?=function switchVoice)'
new_blast_func = """function copySleeperBlast() {
      const blast = `🏆 F.F.U.C. PLAYOFFS WEEK IS HERE! OFFICIAL BRACKET & FINALE REPORT LIVE! 🏆

🔥 OFFICIAL 2026 PLAYOFF BRACKET (WEEK 15 ROUND 1):
• BYES: #1 Arnulfo (11-3) & #2 iRob (10-4)
• QUARTERFINAL #1: #4 Herrador (7-7, #1 PF at 1,836.9) vs #5 Joey (7-7) — Winner plays #1 Arnulfo!
• QUARTERFINAL #2: #3 Mark (8-6) vs #6 Franky (6-8, 1,802.3 PF) — Winner plays #2 iRob!

🎯 OFFICIAL $45 NFL PICK-EM CHAMPION:
• iRob (irobgarza16) wins the full $45 pot with 141.0 PTS (4 pts clear of Robert)!

🍻 OFFICIAL 2026 5K RUNNER & OPEN BAR TAB LOSER:
• Pedro (4-10, 1,344.36 PF, $0 FAAB) officially claims #10—lace up the running shoes and bring the credit card!

👑 WEEK 14 FINALE HONORS:
• High Roller: Robert (163.04 PTS) goes out swinging!
• $10 Final Bounty (Most Pts in Loss) & Heartbreak: Eric (149.64 PTS L) cashes $10 behind Josh Allen (36.14)!
• Wk 14 Low Score: Joey (73.04 PTS) limps into Round 1!

🎙️ Playoff Kickoff audio broadcast, full bracket, final luck index & more live now:
👉 https://ffucleague.com`;

      const onCopied = () => {
        const txt = document.getElementById('sleeperBtnText');
        if (txt) {
          const orig = txt.innerText;
          txt.innerText = 'Copied!';
          setTimeout(() => { txt.innerText = orig; }, 2500);
        }
        showPortalToast('✅ Playoffs Kickoff Blast copied to clipboard!');
      };

      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(blast).then(onCopied).catch(() => {
          showPortalToast('Copy failed — check browser clipboard permissions.');
        });
      } else {
        const ta = document.createElement('textarea');
        ta.value = blast;
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        document.body.removeChild(ta);
        onCopied();
      }
    }

    """
html, n_blast = re.subn(old_blast_pattern, new_blast_func, html, count=1, flags=re.DOTALL)
print(f"Updated copySleeperBlast: {n_blast}")

assert n_pills == 1, "Failed to update nav pills"
assert n_sel == 1, "Failed to update seasonArchive select"
assert n_tick == 1, "Failed to update ticker"
assert n_ed == 1, "Failed to update currentEdition"
assert n_blast == 1, "Failed to update copySleeperBlast"

with open(INDEX_PATH, "wb") as f:
    f.write(html.encode("utf-8"))

print("🎉 Successfully built and injected Week 14 Finale & Playoff Bracket Deck into index.html!")
