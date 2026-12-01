import re
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_PATH = os.path.join(BASE_DIR, "index.html")

with open(os.path.join(BASE_DIR, "scripts", "week12_data.json"), "r", encoding="utf-8") as f:
    w12 = json.load(f)
with open(os.path.join(BASE_DIR, "scripts", "luck_index_w12.json"), "r", encoding="utf-8") as f:
    luck_data = json.load(f)
with open(os.path.join(BASE_DIR, "scripts", "pickem_standings_w12.json"), "r", encoding="utf-8") as f:
    pickem_data = json.load(f)
with open(os.path.join(BASE_DIR, "scripts", "week13_matchups.json"), "r", encoding="utf-8") as f:
    w13_matchups = json.load(f)
with open(os.path.join(BASE_DIR, "players_cache.json"), "r", encoding="utf-8") as f:
    pcache = json.load(f)

standings = w12["standings"]
matchups = sorted(w12["matchup_results"], key=lambda x: x["margin"])
top_tes = w12["top_tes"]

def get_player_label(pid):
    p = pcache.get(pid, {})
    name = p.get("full_name") or f"{p.get('first_name', '')} {p.get('last_name', '')}".strip() or pid
    pos = p.get("position", "DEF" if len(pid) <= 3 else "FLEX")
    team = p.get("team") or (pid if len(pid) <= 3 else "FA")
    return name, pos, team

# -------------------------------------------------------------
# 1. NEW NAV PILLS (11 SLIDES FOR WEEK 12)
# -------------------------------------------------------------
new_nav_pills = """<nav class="flex items-center gap-1.5 sm:gap-2 overflow-x-auto no-scrollbar py-1">
        <button onclick="goToSlide(0)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-amber-500 text-slate-950 font-bold">1. 🏆 Awards</button>
        <button onclick="goToSlide(1)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">2. 🏛️ State of Union</button>
        <button onclick="goToSlide(2)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">3. 💵 $10 Bounty</button>
        <button onclick="goToSlide(3)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">4. 🍻 Bar Tab</button>
        <button onclick="goToSlide(4)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">5. 🍀 Luck Index</button>
        <button onclick="goToSlide(5)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">6. 📈 Power Rankings</button>
        <button onclick="goToSlide(6)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">7. 💰 FAAB Receipts</button>
        <button onclick="goToSlide(7)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">8. 🎯 Pick-em ($45)</button>
        <button onclick="goToSlide(8)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">9. 💥 Booms & Busts</button>
        <button onclick="goToSlide(9)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">10. ⚔️ Scoreboard</button>
        <button onclick="goToSlide(10)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">11. ⚡ Wk 13 Gameday Hub</button>
      </nav>"""

# -------------------------------------------------------------
# SLIDE 0: HARDWARE & ROASTS
# -------------------------------------------------------------
slide_0 = """      <!-- SLIDE 0: HARDWARE & ROASTS -->
      <section id="wk12-slide-0" class="slide active space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/20 via-slate-900 to-yellow-500/10 border border-amber-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              OFFICIAL WEEK 12 AWARDS • F.F.U.C. HONORS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🏆 Hardware & Weekly Roasts</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Arnulfo's historic 195.74-pt nuclear detonation, Pedro's 0.10-pt TE bounty miracle, Robert's 139-pt heartbreak, and Joey's cellar crash.</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-900 border border-amber-500/30 text-amber-400 font-mono font-bold px-3 py-1 rounded-lg">Playoff Push (12 of 14 Weeks)</span>
          </div>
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
                    FFUC Radio Network • Week 12
                  </span>
                  <span class="text-[10px] font-mono text-slate-400 hidden sm:inline">AllTalk XTTSv2 Neural Voice</span>
                </div>
                <h3 id="broadcastTitleText" class="text-base sm:text-lg font-black text-white mt-0.5 tracking-tight">Week 12 Official Broadcast: Arnulfo's 195-PT Nuclear Eruption & Pedro's Double Miracle</h3>
                <p id="broadcastDescText" class="text-xs text-slate-300">Fast-paced audio recap of Arnulfo's 117-pt demolition, Herrador's 188-pt statement, and the razor-thin TE bounty.</p>
              </div>
            </div>

            <!-- Progress & Controls -->
            <div class="flex items-center gap-3 w-full md:w-64 flex-shrink-0">
              <div onclick="seekBroadcastAudio(event)" class="flex-1 bg-slate-950/80 rounded-full h-2.5 overflow-hidden border border-slate-800 cursor-pointer">
                <div id="audioProgressBar" class="bg-gradient-to-r from-amber-500 to-indigo-500 h-full w-0 transition-all duration-200"></div>
              </div>
              <span id="audioCurrentTime" class="text-xs font-mono text-slate-400 font-bold min-w-[32px]">0:00</span>
              <span class="text-xs text-slate-600 font-mono">/</span>
              <span id="audioDuration" class="text-xs font-mono text-slate-400 font-bold min-w-[32px]">1:30</span>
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
          <audio id="broadcastAudio" src="assets/audio/wk12_recap.mp3" preload="metadata" ontimeupdate="updateBroadcastProgress()" onended="onBroadcastAudioEnded()"></audio>
        </div>

        <!-- AWARDS GRID -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Award 1: High Roller Champion (Arnulfo) -->
          <div class="bg-gradient-to-br from-amber-950/40 via-slate-900 to-slate-900 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-amber-500 text-slate-950 px-2.5 py-0.5 rounded">👑 Week 12 High Roller Champion</span>
              <span class="text-xl font-athletic font-bold text-amber-400">195.74 PTS</span>
            </div>
            <h3 class="text-xl font-black text-white">MyDakMakesHerWaddle <span class="text-amber-400 text-sm font-semibold">(Arnulfo)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              WOOOO! BACK-TO-BACK HIGH ROLLER CROWN IN NUCLEAR FASHION! Arnulfo shattered the 2026 season scoring record with a jaw-dropping 195.74 points, obliterating Joey 195.74 to 78.54 by a staggering 117.20-point margin! Fueled by Jahmyr Gibbs (45.70), Rhamondre Stevenson (40.00), Dak Prescott (26.54), and Carnell Tate (18.10), Arnulfo seizes SOLE POSSESSION of 1st place at 9-3!
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-amber-500/40 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/arnulfo_high_roller_wk12.gif">
                <source src="assets/video/arnulfo_high_roller_wk12.mp4" type="video/mp4">
                <img src="assets/video/arnulfo_high_roller_wk12.gif" alt="Arnulfo Ric Flair WOOO Strut" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">Season High: 195.74 PTS (+117.20 Margin)</span>
              <span class="text-amber-400 font-bold font-mono">Solo #1 Seed • 9-3 Record</span>
            </div>
          </div>

          <!-- Award 2: $10 Bounty Winner (Highest Scoring TE) -->
          <div class="bg-gradient-to-br from-emerald-950/40 via-slate-900 to-slate-900 border-2 border-emerald-500/50 rounded-2xl p-5 shadow-xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-emerald-500 text-slate-950 px-2.5 py-0.5 rounded">⚡ $10 Weekly Bounty: Highest Scoring TE</span>
              <span class="text-xl font-athletic font-bold text-emerald-400">15.80 PTS (T.J. Hockenson)</span>
            </div>
            <h3 class="text-xl font-black text-white">I Didn't Hear No Bell <span class="text-emerald-400 text-sm font-semibold">(Pedro)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              THE ULTIMATE PHOTO-FINISH MIRACLE! Pedro cashes the Week 12 $10 Tight End bounty behind T.J. Hockenson's 15.80 points, edging out Alex's Trey McBride (15.70) by a razor-thin 0.10 points (one single receiving yard)! Even wilder, Hockenson's heroics powered Pedro to a 114.62 to 113.64 (0.98-point) victory over Eric!
            </p>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">T.J. Hockenson: 15.80 PTS (Beat McBride by 0.10!)</span>
              <span class="text-emerald-400 font-bold font-mono">Pedro: $10 Direct Bounty</span>
            </div>
          </div>

          <!-- Award 3: Heartbreak Bad Beat (Robert) -->
          <div class="bg-gradient-to-br from-rose-950/40 via-slate-900 to-slate-900 border border-rose-500/40 rounded-2xl p-5 shadow-xl">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-bold uppercase tracking-wider bg-rose-950 text-rose-300 border border-rose-800 px-2.5 py-0.5 rounded">💔 Heartbreak of the Week</span>
              <span class="text-lg font-athletic font-bold text-rose-400">139.12 PTS (L)</span>
            </div>
            <h3 class="text-xl font-black text-white">WE NOT GOIN' BACK 2 BACK <span class="text-rose-400 text-sm font-semibold">(Robert)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              CRUEL PLAYOFF KNOCKOUT! Defending champion Robert erupted for 139.12 points—the 4th highest score across the entire league—backed by Bijan Robinson (25.30), Rome Odunze (23.70), and Jared Goff (16.82). Robert would have beaten 6 other teams this week, but ran directly into Franky's 152.10 juggernaut to fall to 4-8! (Dishonorable mention: Eric lost to Pedro by 0.98 pts!)
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-rose-500/40 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/robert_heartbreak.gif">
                <source src="assets/video/robert_heartbreak.mp4" type="video/mp4">
                <img src="assets/video/robert_heartbreak.gif" alt="Robert Heartbreak Meme" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">Defeated by: Franky (152.10 PTS)</span>
              <span class="text-rose-400 font-bold font-mono">4th Highest Score • Drops to 4-8</span>
            </div>
          </div>

          <!-- Award 4: 5K Toilet Runner: Low Score (Joey) -->
          <div class="bg-gradient-to-br from-red-950/40 via-slate-900 to-slate-900 border-2 border-red-600/70 rounded-2xl p-5 shadow-2xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-red-600 text-white px-2.5 py-0.5 rounded shadow">🚽 5K Toilet Runner: Low Score of Week</span>
              <span class="text-lg font-athletic font-bold text-red-400">78.54 PTS (-117.20)</span>
            </div>
            <h3 class="text-xl font-black text-white">TheGreatSwagsby <span class="text-red-400 text-sm font-semibold">(Joey)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              HISTORIC 117-POINT CRIME SCENE: Joey went completely ice-cold in Week 12, posting a league-low 78.54 points while getting steamrolled by Arnulfo's 195.74 explosion! With Ryan Flournoy dropping a goose egg (0.00) and Tucker Kraft managing 1.90, Joey drops to 6-6 and earns this week's 5K Toilet Sprint! Meanwhile, Pedro stays in the season cellar at 1,158.80 PF.
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-red-500/50 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/joey_toilet_runner.gif">
                <source src="assets/video/joey_toilet_runner.mp4" type="video/mp4">
                <img src="assets/video/joey_toilet_runner.gif" alt="Joey 5K Toilet Runner Meme" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-red-400 font-mono font-bold">Week 12 Low Score: 78.54 PTS</span>
              <span class="text-red-400 font-bold font-mono">Record: 6-6 • Lost by 117.20 PTS</span>
            </div>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 1: STATE OF THE UNION & STANDINGS
# -------------------------------------------------------------
standings_rows = []
for rank, s in enumerate(standings, 1):
    if rank <= 2:
        badge = '<span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-400 border border-amber-500/40 font-mono text-[10px] font-bold">BYE SEED</span>'
        row_bg = "bg-amber-950/20"
    elif rank <= 6:
        badge = '<span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-400 border border-emerald-500/40 font-mono text-[10px] font-bold">PLAYOFFS</span>'
        row_bg = "bg-emerald-950/10"
    elif rank == 10:
        badge = '<span class="px-2 py-0.5 rounded bg-red-600 text-white font-mono text-[10px] font-black">5K CELLAR</span>'
        row_bg = "bg-red-950/30"
    else:
        badge = '<span class="px-2 py-0.5 rounded bg-slate-800 text-slate-400 font-mono text-[10px] font-bold">IN HUNT</span>'
        row_bg = ""
    standings_rows.append(f"""                <tr class="border-b border-slate-800/60 {row_bg} hover:bg-slate-800/40 transition">
                  <td class="py-2.5 px-3 font-mono font-black text-amber-400">#{rank}</td>
                  <td class="py-2.5 px-3"><span class="font-bold text-white block">{s['team_name']}</span><span class="text-[11px] text-slate-400">{s['manager_name']}</span></td>
                  <td class="py-2.5 px-3 font-mono font-bold text-white text-center">{s['wins']}-{s['losses']}</td>
                  <td class="py-2.5 px-3 font-mono text-emerald-400 font-bold text-right">{s['fpts']:.2f}</td>
                  <td class="py-2.5 px-3 font-mono text-slate-400 text-right hidden sm:table-cell">{s['fpts_against']:.2f}</td>
                  <td class="py-2.5 px-3 font-mono text-amber-300 text-right hidden md:table-cell">${s['faab_remaining']}</td>
                  <td class="py-2.5 px-3 text-right">{badge}</td>
                </tr>""")

slide_1 = f"""      <!-- SLIDE 1: STATE OF THE UNION -->
      <section id="wk12-slide-1" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-blue-950/80 via-slate-900 to-indigo-950/80 border border-blue-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-blue-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WEEK 12 LEAGUE AUDIT • COMMISSIONER'S DESK
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🏛️ State of the Union: Week 12</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Arnulfo takes solo 1st at 9-3, iRob holds 2nd at 8-4, Mark sits 3rd at 7-5, and a 3-way 6-6 battle rages for playoff spots!</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-950 border border-slate-700 text-blue-400 font-mono font-bold px-3 py-1 rounded-lg">12 of 14 Complete (86%)</span>
          </div>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="px-4 py-3 border-b border-slate-800 flex items-center justify-between">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Official FFUC Standings (Through Week 12)</h3>
            <span class="text-[11px] text-slate-400 font-mono">Top 6 Make Playoffs • #10 Runs the 5K</span>
          </div>
          <div class="overflow-x-auto">
            <table class="w-full text-xs">
              <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
                <tr>
                  <th class="py-2.5 px-3 text-left">Rank</th>
                  <th class="py-2.5 px-3 text-left">Franchise</th>
                  <th class="py-2.5 px-3 text-center">Record</th>
                  <th class="py-2.5 px-3 text-right">PF</th>
                  <th class="py-2.5 px-3 text-right hidden sm:table-cell">PA</th>
                  <th class="py-2.5 px-3 text-right hidden md:table-cell">FAAB</th>
                  <th class="py-2.5 px-3 text-right">Status</th>
                </tr>
              </thead>
              <tbody>
{chr(10).join(standings_rows)}
              </tbody>
            </table>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <div class="bg-slate-900 border border-amber-500/30 rounded-xl p-4">
            <div class="text-amber-400 text-xs font-mono font-bold uppercase mb-1">👑 #1 Seed Watch</div>
            <p class="text-xs text-slate-300 leading-relaxed">Arnulfo (9-3, 1,552.40 PF) holds a 1-game lead over iRob (8-4, 1,532.50 PF) with just 2 regular-season weeks remaining.</p>
          </div>
          <div class="bg-slate-900 border border-emerald-500/30 rounded-xl p-4">
            <div class="text-emerald-400 text-xs font-mono font-bold uppercase mb-1">🔥 Playoff Bubble Chaos</div>
            <p class="text-xs text-slate-300 leading-relaxed">Franky (#1 PF at 1,602.94), Herrador (#2 PF at 1,584.88), and Joey are deadlocked at 6-6, with Alex & Eric lurking at 5-7!</p>
          </div>
          <div class="bg-slate-900 border border-red-500/30 rounded-xl p-4">
            <div class="text-red-400 text-xs font-mono font-bold uppercase mb-1">🚽 5K Relegation Math</div>
            <p class="text-xs text-slate-300 leading-relaxed">Pedro won by 0.98 pts to reach 4-8, tying Robert in record—but trails Robert's PF by 275.76 points. Pedro must win out AND get help!</p>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 2: $10 BOUNTY (HIGHEST SCORING TE)
# -------------------------------------------------------------
te_rows = []
for idx, te in enumerate(top_tes, 1):
    highlight = "bg-emerald-950/40 border-l-2 border-emerald-400" if idx == 1 else ""
    badge = '<span class="px-2 py-0.5 rounded bg-emerald-500 text-slate-950 font-black text-[10px]">$10 WINNER</span>' if idx == 1 else f'<span class="text-slate-500 font-mono">#{idx}</span>'
    te_rows.append(f"""                <tr class="border-b border-slate-800/60 {highlight}">
                  <td class="py-2.5 px-3 font-mono font-bold">{badge}</td>
                  <td class="py-2.5 px-3 font-bold text-white">{te['name']} <span class="text-slate-400 font-normal">({te['team']})</span></td>
                  <td class="py-2.5 px-3 text-slate-300">{te['manager']}</td>
                  <td class="py-2.5 px-3 font-mono font-black text-emerald-400 text-right">{te['pts']:.2f} PTS</td>
                </tr>""")

slide_2 = f"""      <!-- SLIDE 2: $10 WEEKLY BOUNTY -->
      <section id="wk12-slide-2" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/80 via-slate-900 to-teal-950/60 border border-emerald-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-emerald-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WEEK 12 CASH BOUNTY • HIGHEST SCORING TE
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💵 $10 Bounty: Photo-Finish TE Crown</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Pedro's T.J. Hockenson (15.80 PTS) edges Alex's Trey McBride (15.70 PTS) by ONE SINGLE YARD (0.10 PTS)!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-emerald-500/30 text-emerald-400 font-mono font-bold px-3 py-1 rounded-lg">Next Up (Wk 13): Highest Scoring DEF</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="px-4 py-3 border-b border-slate-800 flex items-center justify-between">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Top 5 Starting Tight Ends — Week 12</h3>
            <span class="text-xs text-emerald-400 font-mono font-bold">0.10-PT Margin!</span>
          </div>
          <table class="w-full text-xs">
            <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
              <tr>
                <th class="py-2.5 px-3 text-left">Rank</th>
                <th class="py-2.5 px-3 text-left">Tight End</th>
                <th class="py-2.5 px-3 text-left">Manager</th>
                <th class="py-2.5 px-3 text-right">Points</th>
              </tr>
            </thead>
            <tbody>
{chr(10).join(te_rows)}
            </tbody>
          </table>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 3: 5K BAR TAB METER (RETAINS PEDRO'S VIDEO)
# -------------------------------------------------------------
slide_3 = """      <!-- SLIDE 3: 5K BAR TAB METER -->
      <section id="wk12-slide-3" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-red-950/80 via-slate-900 to-orange-950/60 border border-red-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-red-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              RELEGATION WATCH • 5K OPEN BAR PUNISHMENT
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🍻 5K Bar Tab Meter: Pedro Still on the Hook</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Pedro pulled off a 0.98-pt upset to reach 4-8, but his 275.76-pt PF deficit behind 9th-place Robert keeps him firmly in the 5K hot seat!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-red-500/40 text-red-400 font-mono font-bold px-3 py-1 rounded-lg">2 Weeks Remaining</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="bg-slate-900 border-2 border-red-600/60 rounded-2xl p-5 shadow-xl space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-black uppercase bg-red-600 text-white px-2.5 py-0.5 rounded">🚨 Current #10 Seed</span>
              <span class="text-xl font-athletic font-bold text-red-400">4-8 • 1,158.80 PF</span>
            </div>
            <h3 class="text-xl font-black text-white">I Didn't Hear No Bell <span class="text-red-400 text-sm font-semibold">(Pedro)</span></h3>
            <p class="text-xs text-slate-300 leading-relaxed">
              Pedro refused to go down quietly in Week 12, taking down Eric 114.62 to 113.64 AND winning the $10 TE bounty! He is now tied with Robert at 4-8, meaning if Pedro can finish with a better record than Robert over the final two weeks, he escapes! However, on the points tiebreaker, Pedro trails Robert (1,434.56 PF) by 275.76 points with $0 FAAB remaining.
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-red-500/50 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/pedro_5k_runner.gif">
                <source src="assets/video/pedro_5k_runner.mp4" type="video/mp4">
                <img src="assets/video/pedro_5k_runner.gif" alt="Pedro 5K Toilet Runner Sprint" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
          </div>

          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 shadow-xl space-y-4">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Bottom-4 Cellar Race (Final 2 Weeks)</h3>
            <div class="space-y-2.5 text-xs">
              <div class="p-3 rounded-xl bg-red-950/30 border border-red-500/40 flex items-center justify-between">
                <div><span class="font-bold text-white">#10 Pedro</span> <span class="text-slate-400">(4-8, $0 FAAB)</span></div>
                <span class="font-mono font-bold text-red-400">1,158.80 PF (-275.76)</span>
              </div>
              <div class="p-3 rounded-xl bg-amber-950/20 border border-amber-500/30 flex items-center justify-between">
                <div><span class="font-bold text-white">#9 Robert</span> <span class="text-slate-400">(4-8, $77 FAAB)</span></div>
                <span class="font-mono font-bold text-amber-400">1,434.56 PF (Safety Line)</span>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between">
                <div><span class="font-bold text-white">#8 Eric</span> <span class="text-slate-400">(5-7, $39 FAAB)</span></div>
                <span class="font-mono font-bold text-slate-300">1,353.32 PF (+1 Game)</span>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between">
                <div><span class="font-bold text-white">#7 Alex</span> <span class="text-slate-400">(5-7, $14 FAAB)</span></div>
                <span class="font-mono font-bold text-emerald-400">1,455.90 PF (+1 Game)</span>
              </div>
            </div>
            <button onclick="switchPortalTab('bartab')" class="w-full py-2.5 rounded-xl bg-amber-500 hover:bg-amber-400 text-slate-950 font-extrabold text-xs transition shadow">
              🍻 Open Interactive 5K Bar Tab Calculator ➔
            </button>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 4: LUCK INDEX & ALL-PLAY MATRIX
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

slide_4 = f"""      <!-- SLIDE 4: LUCK INDEX -->
      <section id="wk12-slide-4" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-purple-950/80 via-slate-900 to-fuchsia-950/60 border border-purple-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-purple-500 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              ALL-PLAY SCHEDULE AUDIT • WEEKS 1–12
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🍀 Luck Index & All-Play Matrix</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Franky owns a 67.6% All-Play win rate (73-35) yet sits 6-6 (-2.11 luck), while Arnulfo rides +1.78 luck to 9-3!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-purple-500/30 text-purple-300 font-mono font-bold px-3 py-1 rounded-lg">108 All-Play Matchups</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="overflow-x-auto">
            <table class="w-full text-xs">
              <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
                <tr>
                  <th class="py-2.5 px-3 text-left">Manager</th>
                  <th class="py-2.5 px-3 text-center">Actual</th>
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
# SLIDE 5: POWER RANKINGS (WEIGHTED BY PF + ALL-PLAY + RECORD)
# -------------------------------------------------------------
luck_by_mgr = {l["manager_name"]: l for l in luck_data}
pr_list = []
for s in standings:
    l = luck_by_mgr[s["manager_name"]]
    # Power score: blend of All-Play %, PF, and wins
    score = (l["all_play_pct"] * 50.0) + (s["wins"] / 12.0 * 30.0) + ((s["fpts"] - 1100) / 600.0 * 20.0)
    pr_list.append((score, s, l))
pr_list.sort(key=lambda x: x[0], reverse=True)

pr_blurbs = {
    "Arnulfo": "Back-to-back High Roller crowns culminating in a 195.74-pt nuclear explosion. Solo #1 seed at 9-3 and peaking at the exact right time.",
    "Franky": "#1 scoring offense in FFUC (1,602.94 PF) and #1 All-Play record (73-35). Put up 152.10 in Week 12—nobody wants to see Franky in Round 1.",
    "Herrador": "Dropped a terrifying 188.80-pt statement on iRob behind Chuba Hubbard (42.0) and DeVonta Smith (37.5). #2 in All-Play (67-41).",
    "iRob": "Stumbled to 94.94 in a 93-pt loss to Herrador, but still sits 8-4 (#2 seed) with 1,532.50 PF and the #1 Pick-Em crown.",
    "Mark": "Dropped a tight 6.54-pt battle to Alex despite Javonte Williams (31.8), yet remains firmly in 3rd place at 7-5 with $31 FAAB in reserve.",
    "Alex": "Pulled off a gutsy 116.20 upset over Mark powered by Washington DEF (20.0). At 5-7 with 1,455.90 PF, still very much alive.",
    "Joey": "Absorbed a 117.20-pt haymaker from Arnulfo with a league-low 78.54. Clinging to the #6 seed at 6-6 with zero margin for error.",
    "Robert": "Scored 139.12 (4th best in league) and still lost! Has $77 FAAB left and plenty of firepower, but needs wins now to escape 4-8.",
    "Eric": "Brutal 0.98-pt loss to Pedro despite Jonathan Taylor's 31.40 pts. Drops to 5-7 and faces #2 seed iRob in Week 13.",
    "Pedro": "Showed real fight with a 0.98-pt win and the $10 TE bounty (Hockenson 15.80), but still sits 275.76 PF behind 9th place."
}

pr_cards = []
for idx, (score, s, l) in enumerate(pr_list, 1):
    tier = "S-TIER CONTENDER" if idx <= 3 else ("PLAYOFF THREAT" if idx <= 6 else ("BUBBLE / SPOILER" if idx <= 9 else "CELLAR WATCH"))
    t_color = "text-amber-400" if idx <= 3 else ("text-emerald-400" if idx <= 6 else ("text-slate-400" if idx <= 9 else "text-red-400"))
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

slide_5 = f"""      <!-- SLIDE 5: POWER RANKINGS -->
      <section id="wk12-slide-5" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-950/70 via-slate-900 to-orange-950/50 border border-amber-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              ANALYTICS COMPOSITE • WEEK 12 POWER INDEX
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">📈 FFUC Power Rankings</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Weighted by true All-Play dominance, total Points For, and championship trajectory.</p>
          </div>
          <span class="text-xs bg-slate-950 border border-amber-500/30 text-amber-400 font-mono font-bold px-3 py-1 rounded-lg">Updated Dec 1, 2026</span>
        </div>

        <div class="space-y-2.5">
{chr(10).join(pr_cards)}
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 6: FAAB RECEIPTS & BUDGET BALANCES
# -------------------------------------------------------------
faab_sorted = sorted(standings, key=lambda x: x["faab_remaining"], reverse=True)
faab_bars = []
for s in faab_sorted:
    rem = s["faab_remaining"]
    bar_color = "bg-emerald-500" if rem >= 30 else ("bg-amber-500" if rem >= 10 else "bg-red-500")
    faab_bars.append(f"""              <div class="space-y-1">
                <div class="flex justify-between text-xs font-mono">
                  <span class="font-bold text-white">{s['manager_name']} <span class="text-slate-500 font-normal">({s['team_name']})</span></span>
                  <span class="font-bold {'text-red-400' if rem == 0 else 'text-emerald-400'}">${rem} / $100</span>
                </div>
                <div class="w-full bg-slate-950 rounded-full h-2 border border-slate-800 overflow-hidden">
                  <div class="{bar_color} h-full rounded-full" style="width: {rem}%"></div>
                </div>
              </div>""")

slide_6 = f"""      <!-- SLIDE 6: FAAB RECEIPTS -->
      <section id="wk12-slide-6" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/70 via-slate-900 to-cyan-950/60 border border-emerald-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-emerald-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WAIVER WIRE LEDGER • PLAYOFF WAR CHESTS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💰 FAAB Receipts & Remaining Budgets</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Franky spends his final $1 to join Pedro at $0, while Robert ($77) and Herrador ($44) hold the biggest playoff war chests!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-emerald-500/30 text-emerald-400 font-mono font-bold px-3 py-1 rounded-lg">21 Week 12 Moves</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-3 shadow-xl">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Remaining FAAB War Chests</h3>
{chr(10).join(faab_bars)}
          </div>

          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-3 shadow-xl">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Notable Recent Waiver Receipts</h3>
            <div class="space-y-2.5 text-xs">
              <div class="p-3 rounded-xl bg-slate-950 border border-emerald-500/30">
                <div class="flex justify-between font-bold text-white"><span>Alex • Washington DEF</span><span class="text-emerald-400 font-mono">$0 STEAL</span></div>
                <p class="text-slate-400 mt-0.5">Picked up for free and exploded for 20.00 PTS to seal Alex's 6.54-pt upset over Mark!</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="flex justify-between font-bold text-white"><span>iRob • Justice Hill</span><span class="text-amber-400 font-mono">$8 FAAB</span></div>
                <p class="text-slate-400 mt-0.5">Biggest recent spend, trimming iRob's remaining budget from $34 to $26.</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="flex justify-between font-bold text-white"><span>Herrador • NYJ DEF ($3) & Dalton Schultz ($2)</span><span class="text-amber-400 font-mono">$5 FAAB</span></div>
                <p class="text-slate-400 mt-0.5">Streaming upgrades while preserving $44 for the stretch run.</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="flex justify-between font-bold text-white"><span>Franky • Cleveland DEF</span><span class="text-red-400 font-mono">$1 (EMPTY)</span></div>
                <p class="text-slate-400 mt-0.5">Franky spends his final dollar, joining Pedro in the $0 FAAB club.</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="flex justify-between font-bold text-white"><span>Mark • Will Shipley</span><span class="text-slate-400 font-mono">$0 FAAB</span></div>
                <p class="text-slate-400 mt-0.5">Handcuff insurance for Saquon Barkley while keeping $31 FAAB intact.</p>
              </div>
            </div>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 7: PICK-EM LEADERBOARD ($45 POT)
# -------------------------------------------------------------
pickem_rows = []
for idx, p in enumerate(pickem_data, 1):
    hi = "bg-amber-950/30" if idx == 1 else ""
    w12_badge = f'<span class="text-emerald-400 font-black">+{p["w12"]:.0f} 🔥</span>' if p["w12"] >= 13 else f'+{p["w12"]:.0f}'
    gap = "LEADER" if idx == 1 else f"-{pickem_data[0]['total'] - p['total']:.0f}"
    pickem_rows.append(f"""                <tr class="border-b border-slate-800/60 {hi}">
                  <td class="py-2.5 px-3 font-mono font-black text-amber-400">#{idx}</td>
                  <td class="py-2.5 px-3 font-bold text-white">{p['manager']} <span class="text-slate-500 font-normal text-[11px]">({p['username']})</span></td>
                  <td class="py-2.5 px-3 font-mono text-center text-slate-300">{w12_badge}</td>
                  <td class="py-2.5 px-3 font-mono font-black text-amber-400 text-right">{p['total']:.1f}</td>
                  <td class="py-2.5 px-3 font-mono text-right text-slate-400">{gap}</td>
                </tr>""")

slide_7 = f"""      <!-- SLIDE 7: PICK-EM LEADERBOARD -->
      <section id="wk12-slide-7" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-950/70 via-slate-900 to-yellow-950/50 border border-amber-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              $45 NFL PICK-EM SIDE POT • THROUGH WEEK 12
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🎯 NFL Pick-Em Leaderboard ($45 Pot)</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">iRob clings to a 2-point lead (121.0) over Robert (119.0), while Mark posts a Week 12 high 13 correct picks to surge into contention!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-amber-500/30 text-amber-400 font-mono font-bold px-3 py-1 rounded-lg">2 Weeks Left for $45</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <table class="w-full text-xs">
            <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
              <tr>
                <th class="py-2.5 px-3 text-left">Rank</th>
                <th class="py-2.5 px-3 text-left">Manager</th>
                <th class="py-2.5 px-3 text-center">Wk 12</th>
                <th class="py-2.5 px-3 text-right">Total</th>
                <th class="py-2.5 px-3 text-right">Gap</th>
              </tr>
            </thead>
            <tbody>
{chr(10).join(pickem_rows)}
            </tbody>
          </table>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 8: BOOMS & BUSTS
# -------------------------------------------------------------
starters_only = [p for p in w12["all_player_scores"] if p["starter"]]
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
      <section id="wk12-slide-8" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/70 via-slate-900 to-red-950/70 border border-slate-700 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WEEK 12 PLAYER SUPERLATIVES • STARTERS ONLY
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💥 Week 12 Booms & Busts</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Three 40-point nuclear explosions (Gibbs 45.7, Hubbard 42.0, Stevenson 40.0) vs Colston Loveland's -1.00 dud.</p>
          </div>
          <div class="flex items-center gap-1.5">
            <button id="btn-filter-all" onclick="filterBoomBust('all')" class="px-2.5 py-1 text-xs font-bold rounded-lg bg-amber-500 text-slate-950 transition">All</button>
            <button id="btn-filter-booms" onclick="filterBoomBust('booms')" class="px-2.5 py-1 text-xs font-bold rounded-lg bg-slate-900 text-slate-400 hover:text-white transition">🚀 Booms</button>
            <button id="btn-filter-busts" onclick="filterBoomBust('busts')" class="px-2.5 py-1 text-xs font-bold rounded-lg bg-slate-900 text-slate-400 hover:text-white transition">💀 Busts</button>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div id="col-booms" class="bg-slate-900 border border-emerald-500/30 rounded-2xl p-4 space-y-2.5 shadow-xl">
            <h3 class="text-sm font-extrabold text-emerald-400 uppercase tracking-wider">🚀 Top 8 Weekly Explosions</h3>
{boom_cards}
          </div>
          <div id="col-busts" class="bg-slate-900 border border-red-500/30 rounded-2xl p-4 space-y-2.5 shadow-xl">
            <h3 class="text-sm font-extrabold text-red-400 uppercase tracking-wider">💀 Top 8 Starting Duds</h3>
{bust_cards}
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 9: FULL SCOREBOARD & BOX SCORES
# -------------------------------------------------------------
matchup_cards = []
for m in matchups:
    w, l = m["winner"], m["loser"]
    w_top = sorted([(get_player_label(pid)[0], pts) for pid, pts in zip(w["starters"], w["starters_points"])], key=lambda x: x[1], reverse=True)[:3]
    l_top = sorted([(get_player_label(pid)[0], pts) for pid, pts in zip(l["starters"], l["starters_points"])], key=lambda x: x[1], reverse=True)[:3]
    tag = "🔥 NAILBITER" if m["margin"] < 2 else ("💥 BLOWOUT" if m["margin"] > 50 else "⚔️ FINAL")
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

slide_9 = f"""      <!-- SLIDE 9: SCOREBOARD -->
      <section id="wk12-slide-9" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-slate-900 via-indigo-950/60 to-slate-900 border border-indigo-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-indigo-500 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              OFFICIAL BOX SCORES • WEEK 12 FINALS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">⚔️ Week 12 Scoreboard</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">From a 0.98-pt thriller to a 117.20-pt nuclear blowout—every official Week 12 final.</p>
          </div>
        </div>

        <div class="space-y-3">
{chr(10).join(matchup_cards)}
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 10: WEEK 13 GAMEDAY HUB & LOOKAHEAD
# -------------------------------------------------------------
w13_cards = []
for m in w13_matchups:
    t1, t2 = m["team1"], m["team2"]
    is_gotw = ({t1["manager_name"], t2["manager_name"]} == {"Mark", "Franky"})
    badge = '<span class="px-2 py-0.5 rounded bg-amber-500 text-slate-950 font-black text-[10px]">🔥 GAME OF THE WEEK</span>' if is_gotw else '<span class="px-2 py-0.5 rounded bg-slate-800 text-slate-300 font-mono text-[10px]">WEEK 13 MATCHUP</span>'
    border = "border-2 border-amber-500/60 bg-amber-950/20" if is_gotw else "border border-slate-800 bg-slate-900"
    w13_cards.append(f"""          <div class="{border} rounded-2xl p-4 shadow-xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div class="space-y-1">
              <div>{badge}</div>
              <div class="text-sm sm:text-base font-black text-white">
                {t1['manager_name']} <span class="text-amber-400 font-mono text-xs">({t1['wins']}-{t1['losses']})</span>
                <span class="text-slate-500 mx-2">vs</span>
                {t2['manager_name']} <span class="text-amber-400 font-mono text-xs">({t2['wins']}-{t2['losses']})</span>
              </div>
              <div class="text-[11px] text-slate-400">{t1['team_name']} vs {t2['team_name']}</div>
            </div>
            <div class="text-xs font-mono text-slate-400 sm:text-right">
              <div>{t1['manager_name']}: {t1['fpts']:.1f} PF</div>
              <div>{t2['manager_name']}: {t2['fpts']:.1f} PF</div>
            </div>
          </div>""")

slide_10 = f"""      <!-- SLIDE 10: WEEK 13 GAMEDAY HUB -->
      <section id="wk12-slide-10" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-cyan-950/80 via-slate-900 to-blue-950/70 border border-cyan-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-cyan-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              PENULTIMATE REGULAR SEASON SLATE • WEEK 13
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">⚡ Week 13 Gameday Hub</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Playoff clinching scenarios, #1 seed battles, and the $10 Highest Scoring DEF Bounty!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-cyan-500/40 text-cyan-300 font-mono font-bold px-3 py-1 rounded-lg">Wk 13 Bounty: Highest DEF ($10)</span>
        </div>

        <div class="space-y-3">
{chr(10).join(w13_cards)}
        </div>
      </section>"""

# Assemble Deck 12 HTML
deck_wk12_html = f"""    <!-- ========================================== -->
    <!-- DECK 12: WEEK 12 OFFICIAL REPORT (ACTIVE)  -->
    <!-- ========================================== -->
    <div id="deck-wk12">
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
    '<strong id="portalLastUpdated">Dec 01, 2026 • 11:30 AM CST</strong>',
    html
)
html = re.sub(
    r'<strong class="text-slate-200" id="portalSyncedTime">.*?</strong>',
    '<strong class="text-slate-200" id="portalSyncedTime">Dec 01, 2026 • 11:30 AM CST (Week 12 Final Official Update)</strong>',
    html
)

# C. Update Archive Selector Dropdown (FIXED: matches seasonArchive!)
archive_select_pattern = r'<select id="(?:seasonArchive|archiveSelect)" onchange="handleArchiveSelect\(this\.value\)".*?</select>'
new_archive_select = """<select id="seasonArchive" onchange="handleArchiveSelect(this.value)" class="bg-slate-950 border border-slate-700 text-amber-400 text-xs font-bold py-1.5 px-3 rounded-lg focus:outline-none focus:border-amber-500 cursor-pointer shadow-sm">
            <option value="wk12" selected>⚡ Week 12: Official Report (Final)</option>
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
            <option value="locked" disabled>🔒 Week 13 (Upcoming)</option>
          </select>"""
html, n_sel = re.subn(archive_select_pattern, new_archive_select, html, count=1, flags=re.DOTALL)
print(f"Updated archive selector: {n_sel}")

# D. Update Ticker Text
ticker_segment = """<span>👑 <strong>High Roller Champion:</strong> <span class="text-amber-400 font-bold">Arnulfo (MyDakMakesHerWaddle)</span> detonates for season-high <span class="text-emerald-400 font-bold">195.74 PTS</span> (+117.20 blowout) to take solo 1st (9-3)!</span><span class="text-slate-500">•</span><span>⚡ <strong>$10 TE Bounty Miracle:</strong> <span class="text-amber-400 font-bold">Pedro</span> wins by 0.10 pts behind T.J. Hockenson (<span class="text-emerald-400 font-bold">15.80 PTS</span>) AND beats Eric by 0.98!</span><span class="text-slate-500">•</span><span>🔥 <strong>Statement Win:</strong> <span class="text-amber-400 font-bold">Herrador</span> drops <span class="text-emerald-400 font-bold">188.80 PTS</span> to crush iRob by 93.86!</span><span class="text-slate-500">•</span><span>💔 <strong>Heartbreak of the Week:</strong> <span class="text-amber-400 font-bold">Robert (139.12 PTS)</span> posts 4th-highest score in loss to Franky!</span><span class="text-slate-500">•</span><span>🎯 <strong>Pick-Em Leader ($45):</strong> <span class="text-amber-400 font-bold">iRob (121.0)</span> leads Robert (119.0); Mark drops Wk 12 high 13!</span><span class="text-slate-500">•</span><span>🚽 <strong>5K Toilet Runner:</strong> <span class="text-red-400 font-bold">Joey</span> hits cellar low with <span class="text-red-400 font-bold">78.54 PTS</span>!</span>"""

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

# E. Normalize older decks (wk1..wk5) so they use style="display:none;" instead of class="hidden"
for wk in range(1, 6):
    html = html.replace(f'<div id="deck-wk{wk}" class="hidden">', f'<div id="deck-wk{wk}" style="display:none;">')

# F. Insert or Replace Deck 12 (and archive Deck 11)
if '<div id="deck-wk12">' in html:
    print("Replacing existing deck-wk12...")
    deck_wk12_pattern = r'<!-- ========================================== -->\s*<!-- DECK 12:.*?<div id="deck-wk12">.*?</div>\s*(?=<!-- ========================================== -->\s*<!-- DECK 11)'
    html, n_d12 = re.subn(deck_wk12_pattern, deck_wk12_html + "\n\n    ", html, count=1, flags=re.DOTALL)
    print(f"Replaced deck-wk12: {n_d12}")
elif '<div id="deck-wk11">' in html:
    print("Archiving deck-wk11 and inserting deck-wk12...")
    m_deck11 = re.search(r'(<div id="deck-wk11">.*?</div>\s*<!-- ========================================== -->\s*<!-- DECK 10)', html, re.DOTALL)
    if m_deck11:
        deck11_str = m_deck11.group(1)
        deck11_str_fixed = deck11_str.replace('id="broadcastAudio"', 'id="broadcastAudioWk11"')
        deck11_str_fixed = deck11_str_fixed.replace('id="broadcastPlayBtn"', 'id="broadcastPlayBtnWk11"')
        deck11_str_fixed = deck11_str_fixed.replace('id="playIcon"', 'id="playIconWk11"')
        deck11_str_fixed = deck11_str_fixed.replace('id="pauseIcon"', 'id="pauseIconWk11"')
        deck11_str_fixed = deck11_str_fixed.replace('id="audioPulseRing"', 'id="audioPulseRingWk11"')
        deck11_str_fixed = deck11_str_fixed.replace('id="audioWaveform"', 'id="audioWaveformWk11"')
        deck11_str_fixed = deck11_str_fixed.replace('id="audioCurrentTime"', 'id="audioCurrentTimeWk11"')
        deck11_str_fixed = deck11_str_fixed.replace('id="audioDuration"', 'id="audioDurationWk11"')
        deck11_str_fixed = deck11_str_fixed.replace('id="audioProgressBar"', 'id="audioProgressBarWk11"')
        html = html.replace(deck11_str, deck11_str_fixed)

    html = html.replace('<div id="deck-wk11">', '<div id="deck-wk11" style="display:none;">', 1)
    html = html.replace(
        '<div id="deck-wk11" style="display:none;">',
        deck_wk12_html + '\n\n    <!-- ========================================== -->\n    <!-- DECK 11: WEEK 11 OFFICIAL REPORT (ARCHIVED) -->\n    <!-- ========================================== -->\n    <div id="deck-wk11" style="display:none;">',
        1
    )

# G. REPLACE CORE NAVIGATION, ARCHIVE, AUDIO, AND BOOMS/BUSTS JS WITH 100% FIXED IMPLEMENTATION
# Replace from "// Slide Deck Controller" up to "// Trophy Room Carousel Sub-Controller"
nav_js_pattern = r'// Slide Deck Controller \(for View 1: Weekly Report\).*?(?=// Trophy Room Carousel Sub-Controller)'
fixed_nav_js = """// Slide Deck Controller (for View 1: Weekly Report)
    let currentEdition = 'wk12';
    let currentSlide = 0;
    const totalSlides = 11;

    function pauseAllBroadcastAudio() {
      document.querySelectorAll('audio').forEach(a => {
        if (!a.paused) {
          a.pause();
        }
      });
      onBroadcastAudioEnded();
    }

    function handleArchiveSelect(val) {
      const targetDeck = document.getElementById('deck-' + val);
      if (!targetDeck) return;

      pauseAllBroadcastAudio();
      currentEdition = val;
      currentSlide = 0;

      // Hide all decks and remove any Tailwind 'hidden' class
      document.querySelectorAll('[id^="deck-wk"]').forEach(d => {
        d.classList.remove('hidden');
        d.style.display = (d.id === 'deck-' + val) ? 'block' : 'none';
      });

      // Hide all slides across all decks, then activate slide 0 of selected deck
      document.querySelectorAll('.slide').forEach(s => s.classList.remove('active'));
      const slides = targetDeck.querySelectorAll('.slide');
      if (slides.length > 0) {
        slides[0].classList.add('active');
      }

      // Sync dropdown value in case called programmatically
      const sel = document.getElementById('seasonArchive');
      if (sel && sel.value !== val) sel.value = val;

      updateSlides(false);
    }

    function nextSlide() {
      const currentDeck = document.getElementById('deck-' + currentEdition);
      const deckTotal = currentDeck ? currentDeck.querySelectorAll('.slide').length : totalSlides;
      if (deckTotal <= 0) return;
      currentSlide = (currentSlide + 1) % deckTotal;
      updateSlides(true);
    }

    function prevSlide() {
      const currentDeck = document.getElementById('deck-' + currentEdition);
      const deckTotal = currentDeck ? currentDeck.querySelectorAll('.slide').length : totalSlides;
      if (deckTotal <= 0) return;
      currentSlide = (currentSlide - 1 + deckTotal) % deckTotal;
      updateSlides(true);
    }

    function goToSlide(index) {
      const currentDeck = document.getElementById('deck-' + currentEdition);
      const deckTotal = currentDeck ? currentDeck.querySelectorAll('.slide').length : totalSlides;
      if (index < 0 || index >= deckTotal) return;
      currentSlide = index;
      updateSlides(true);
    }

    function updateSlides(shouldScroll = false) {
      const currentDeck = document.getElementById('deck-' + currentEdition);
      if (!currentDeck) return;
      const slides = currentDeck.querySelectorAll('.slide');
      const deckTotal = slides.length || totalSlides;
      if (currentSlide >= deckTotal) currentSlide = 0;

      slides.forEach((s, idx) => {
        if (idx === currentSlide) {
          s.classList.add('active');
        } else {
          s.classList.remove('active');
        }
      });

      // Update pills
      const pills = document.querySelectorAll('.nav-pill');
      pills.forEach((p, idx) => {
        if (idx === currentSlide) {
          p.className = 'nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-amber-500 text-slate-950 font-bold';
          try { p.scrollIntoView({ behavior: 'smooth', block: 'nearest', inline: 'center' }); } catch (e) {}
        } else {
          p.className = 'nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white';
        }
      });

      // Update BOTH top and bottom slide indicators
      const label = `Slide ${currentSlide + 1} / ${deckTotal}`;
      const ind = document.getElementById('slideIndicator');
      if (ind) ind.innerText = label;
      const bottomInd = document.getElementById('bottomSlideIndicator');
      if (bottomInd) bottomInd.innerText = label;

      if (shouldScroll) {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }
    }

    """

html, n_nav = re.subn(nav_js_pattern, fixed_nav_js, html, count=1, flags=re.DOTALL)
print(f"Replaced navigation JS controller: {n_nav}")

# H. Update copySleeperBlast (FIXED: uses #sleeperBtnText and showPortalToast!)
old_blast_pattern = r'function copySleeperBlast\(\) \{.*?(?=function switchVoice)'
new_blast_func = """function copySleeperBlast() {
      const blast = `🏈 F.F.U.C. WEEK 12 OFFICIAL REPORT IS LIVE! 🏈
Nuclear scoring records, photo-finish miracles, and playoff chaos with 2 weeks left!

👑 HIGH ROLLER CHAMPION (SEASON HIGH):
• Arnulfo (MyDakMakesHerWaddle) detonates for 195.74 PTS (+117.20 blowout over Joey) to seize SOLO 1ST PLACE at 9-3!

⚡ $10 BOUNTY WINNER (Highest Scoring TE):
• Pedro (I Didn't Hear No Bell) cashes the $10 TE bounty by 0.10 PTS behind T.J. Hockenson (15.80) AND upsets Eric by 0.98 PTS!

🔥 STATEMENT BLOWOUT:
• Herrador drops 188.80 PTS to crush iRob by 93.86 and tighten the playoff race!

💔 HEARTBREAK OF THE WEEK:
• Defending champ Robert erupts for 139.12 PTS (4th highest in league) only to fall to Franky's 152.10!

🎯 PICK-EM LEADERBOARD ($45 Pot):
• iRob leads at 121.0 pts over Robert (119.0) & Arnulfo (117.0); Mark hits Wk 12 high 13 picks!

🚽 5K TOILET RUNNER & BAR TAB METER:
• Joey hits rock bottom with 78.54 PTS. Pedro reaches 4-8 (tied with Robert) but still trails by 275.76 PF with $0 FAAB!

⚔️ WEEK 13 PREVIEW:
• Game of the Week: Mark (7-5) vs Franky (6-6, #1 PF)! Week 13 Bounty: Highest Scoring DEF ($10)!

🎙️ Neural audio broadcast, power rankings, and full interactive deck live now:
👉 https://ffucleague.com`;

      const onCopied = () => {
        const txt = document.getElementById('sleeperBtnText');
        if (txt) {
          const orig = txt.innerText;
          txt.innerText = 'Copied!';
          setTimeout(() => { txt.innerText = orig; }, 2500);
        }
        showPortalToast('✅ Week 12 Sleeper Blast copied to clipboard!');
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

# I. Upgrade audio helpers to work cleanly on the ACTIVE deck (including archived decks!)
audio_pattern = r'function toggleBroadcastAudio\(\) \{.*?(?=function copyShareLink)'
new_audio_js = """function getActiveAudioParts() {
      const deck = document.getElementById('deck-' + currentEdition) || document;
      const audio = deck.querySelector('audio') || document.getElementById('broadcastAudio');
      const playIcon = deck.querySelector('[id^="playIcon"]') || document.getElementById('playIcon');
      const pauseIcon = deck.querySelector('[id^="pauseIcon"]') || document.getElementById('pauseIcon');
      const ring = deck.querySelector('[id^="audioPulseRing"]') || document.getElementById('audioPulseRing');
      const eq = deck.querySelector('[id^="audioWaveform"]') || document.getElementById('audioWaveform');
      const bar = deck.querySelector('[id^="audioProgressBar"], [id^="broadcastProgressBar"]') || document.getElementById('audioProgressBar');
      const cur = deck.querySelector('[id^="audioCurrentTime"], [id^="broadcastCurrentTime"]') || document.getElementById('audioCurrentTime');
      const dur = deck.querySelector('[id^="audioDuration"], [id^="broadcastDuration"]') || document.getElementById('audioDuration');
      return { audio, playIcon, pauseIcon, ring, eq, bar, cur, dur };
    }

    function toggleBroadcastAudio() {
      const { audio, playIcon, pauseIcon, ring, eq } = getActiveAudioParts();
      if (!audio) return;

      if (audio.paused) {
        audio.play().then(() => {
          if (playIcon) playIcon.classList.add('hidden');
          if (pauseIcon) pauseIcon.classList.remove('hidden');
          if (ring) ring.classList.remove('hidden');
          if (eq) eq.classList.remove('opacity-40');
        }).catch(err => {
          console.warn('Audio playback error:', err);
        });
      } else {
        audio.pause();
        if (playIcon) playIcon.classList.remove('hidden');
        if (pauseIcon) pauseIcon.classList.add('hidden');
        if (ring) ring.classList.add('hidden');
        if (eq) eq.classList.add('opacity-40');
      }
    }

    function updateBroadcastProgress() {
      const { audio, bar, cur, dur } = getActiveAudioParts();
      if (!audio || !bar) return;

      if (audio.duration && !isNaN(audio.duration)) {
        const pct = (audio.currentTime / audio.duration) * 100;
        bar.style.width = pct + '%';

        const cMin = Math.floor(audio.currentTime / 60);
        const cSec = Math.floor(audio.currentTime % 60).toString().padStart(2, '0');
        if (cur) cur.innerText = `${cMin}:${cSec}`;

        const dMin = Math.floor(audio.duration / 60);
        const dSec = Math.floor(audio.duration % 60).toString().padStart(2, '0');
        if (dur) dur.innerText = `${dMin}:${dSec}`;
      }
    }

    function seekBroadcastAudio(e) {
      const { audio } = getActiveAudioParts();
      const container = e.currentTarget;
      if (!audio || !container || !audio.duration) return;

      const rect = container.getBoundingClientRect();
      const clickX = e.clientX - rect.left;
      const width = rect.width;
      const ratio = Math.max(0, Math.min(1, clickX / width));
      audio.currentTime = ratio * audio.duration;
      updateBroadcastProgress();
    }

    function onBroadcastAudioEnded() {
      const { playIcon, pauseIcon, ring, eq, bar } = getActiveAudioParts();
      if (playIcon) playIcon.classList.remove('hidden');
      if (pauseIcon) pauseIcon.classList.add('hidden');
      if (ring) ring.classList.add('hidden');
      if (eq) eq.classList.add('opacity-40');
      if (bar) bar.style.width = '0%';
    }

    """
html, n_aud = re.subn(audio_pattern, new_audio_js, html, count=1, flags=re.DOTALL)
print(f"Updated audio controller: {n_aud}")

# J. Scope filterBoomBust to active deck so it works across ALL weeks
bb_pattern = r'function filterBoomBust\(type\) \{.*?(?=// ================= VEGAS)'
new_bb_js = """function filterBoomBust(type) {
      const deck = document.getElementById('deck-' + currentEdition) || document;
      const colBooms = deck.querySelector('#col-booms') || document.getElementById('col-booms');
      const colBusts = deck.querySelector('#col-busts') || document.getElementById('col-busts');
      const btnAll = deck.querySelector('#btn-filter-all') || document.getElementById('btn-filter-all');
      const btnBooms = deck.querySelector('#btn-filter-booms') || document.getElementById('btn-filter-booms');
      const btnBusts = deck.querySelector('#btn-filter-busts') || document.getElementById('btn-filter-busts');

      [btnAll, btnBooms, btnBusts].forEach(b => {
        if (b) {
          b.className = 'px-2.5 py-1 text-xs font-bold rounded-lg bg-slate-900 text-slate-400 hover:text-white transition';
        }
      });

      if (type === 'all') {
        if (colBooms) colBooms.classList.remove('hidden');
        if (colBusts) colBusts.classList.remove('hidden');
        if (btnAll) btnAll.className = 'px-2.5 py-1 text-xs font-bold rounded-lg bg-amber-500 text-slate-950 transition';
      } else if (type === 'booms') {
        if (colBooms) colBooms.classList.remove('hidden');
        if (colBusts) colBusts.classList.add('hidden');
        if (btnBooms) btnBooms.className = 'px-2.5 py-1 text-xs font-bold rounded-lg bg-emerald-500 text-slate-950 transition';
      } else if (type === 'busts') {
        if (colBooms) colBooms.classList.add('hidden');
        if (colBusts) colBusts.classList.remove('hidden');
        if (btnBusts) btnBusts.className = 'px-2.5 py-1 text-xs font-bold rounded-lg bg-red-500 text-white transition';
      }
    }

    """
html, n_bb = re.subn(bb_pattern, new_bb_js, html, count=1, flags=re.DOTALL)
print(f"Updated filterBoomBust: {n_bb}")

assert n_pills == 1, "Failed to update nav pills"
assert n_sel == 1, "Failed to update seasonArchive select"
assert n_tick == 1, "Failed to update ticker"
assert n_nav == 1, "Failed to update nav JS"
assert n_blast == 1, "Failed to update copySleeperBlast"
assert n_aud == 1, "Failed to update audio controller"
assert n_bb == 1, "Failed to update filterBoomBust"

with open(INDEX_PATH, "wb") as f:
    f.write(html.encode("utf-8"))

print("🎉 Successfully built Deck 12 and applied all navigation & tab fixes to index.html!")
