import re
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_PATH = os.path.join(BASE_DIR, "index.html")

with open(os.path.join(BASE_DIR, "scripts", "week13_data.json"), "r", encoding="utf-8") as f:
    w13 = json.load(f)
with open(os.path.join(BASE_DIR, "scripts", "luck_index_w13.json"), "r", encoding="utf-8") as f:
    luck_data = json.load(f)
with open(os.path.join(BASE_DIR, "scripts", "pickem_standings_w13.json"), "r", encoding="utf-8") as f:
    pickem_data = json.load(f)
with open(os.path.join(BASE_DIR, "scripts", "week14_matchups.json"), "r", encoding="utf-8") as f:
    w14_matchups = json.load(f)
with open(os.path.join(BASE_DIR, "players_cache.json"), "r", encoding="utf-8") as f:
    pcache = json.load(f)

standings = w13["standings"]
matchups = sorted(w13["matchup_results"], key=lambda x: x["margin"])
top_defs = w13["top_defs"]

def get_player_label(pid):
    p = pcache.get(pid, {})
    is_def = (len(pid) <= 3 and pid.isalpha()) or p.get("position") == "DEF"
    name = p.get("full_name") or f"{p.get('first_name', '')} {p.get('last_name', '')}".strip() or (f"{pid} DEF" if is_def else pid)
    pos = "DEF" if is_def else p.get("position", "FLEX")
    team = pid if is_def else (p.get("team") or "FA")
    return name, pos, team

# -------------------------------------------------------------
# 1. NEW NAV PILLS (11 SLIDES FOR WEEK 13)
# -------------------------------------------------------------
new_nav_pills = """<nav class="flex items-center gap-1.5 sm:gap-2 overflow-x-auto no-scrollbar py-1">
        <button onclick="goToSlide(0)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-amber-500 text-slate-950 font-bold">1. 🏆 Awards</button>
        <button onclick="goToSlide(1)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">2. 🏛️ Playoff Picture</button>
        <button onclick="goToSlide(2)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">3. 💵 $10 Bounty</button>
        <button onclick="goToSlide(3)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">4. 🍻 Bar Tab</button>
        <button onclick="goToSlide(4)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">5. 🍀 Luck Index</button>
        <button onclick="goToSlide(5)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">6. 📈 Power Rankings</button>
        <button onclick="goToSlide(6)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">7. 💰 FAAB Receipts</button>
        <button onclick="goToSlide(7)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">8. 🎯 Pick-em ($45)</button>
        <button onclick="goToSlide(8)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">9. 💥 Booms & Busts</button>
        <button onclick="goToSlide(9)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">10. ⚔️ Scoreboard</button>
        <button onclick="goToSlide(10)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">11. ⚡ Wk 14 Playoff Finale</button>
      </nav>"""

# -------------------------------------------------------------
# SLIDE 0: HARDWARE & ROASTS
# -------------------------------------------------------------
slide_0 = """      <!-- SLIDE 0: HARDWARE & ROASTS -->
      <section id="wk13-slide-0" class="slide active space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/20 via-slate-900 to-red-500/15 border border-amber-500/50 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              OFFICIAL WEEK 13 AWARDS • FINAL WEEK BEFORE PLAYOFFS!
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🏆 Hardware & Weekly Roasts</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Arnulfo's High Roller 3-peat & Bye clinch, a 15-pt DEF bounty dead heat, Herrador's #1-PF heartbreak, and Pedro's cellar collapse.</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-red-600/20 border border-red-500/50 text-red-300 font-mono font-black px-3 py-1 rounded-lg animate-pulse">1 WEEK LEFT BEFORE PLAYOFFS</span>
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
                    FFUC Radio Network • Week 13
                  </span>
                  <span class="text-[10px] font-mono text-slate-400 hidden sm:inline">AllTalk XTTSv2 Neural Voice</span>
                </div>
                <h3 id="broadcastTitleText" class="text-base sm:text-lg font-black text-white mt-0.5 tracking-tight">Week 13 Official Broadcast: Playoff Eve Showdown & Arnulfo's Three-Peat</h3>
                <p id="broadcastDescText" class="text-xs text-slate-300">Official audio recap of Week 13 clinchers, the 15-pt DEF bounty split, and every Week 14 win-or-go-home scenario.</p>
              </div>
            </div>

            <!-- Progress & Controls -->
            <div class="flex items-center gap-3 w-full md:w-64 flex-shrink-0">
              <div onclick="seekBroadcastAudio(event)" class="flex-1 bg-slate-950/80 rounded-full h-2.5 overflow-hidden border border-slate-800 cursor-pointer">
                <div id="audioProgressBar" class="bg-gradient-to-r from-amber-500 to-indigo-500 h-full w-0 transition-all duration-200"></div>
              </div>
              <span id="audioCurrentTime" class="text-xs font-mono text-slate-400 font-bold min-w-[32px]">0:00</span>
              <span class="text-xs text-slate-600 font-mono">/</span>
              <span id="audioDuration" class="text-xs font-mono text-slate-400 font-bold min-w-[32px]">1:15</span>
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
          <audio id="broadcastAudio" src="assets/audio/wk13_recap.mp3" preload="metadata" ontimeupdate="updateBroadcastProgress()" onended="onBroadcastAudioEnded()"></audio>
        </div>

        <!-- AWARDS GRID -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Award 1: High Roller Champion (Arnulfo 3-Peat!) -->
          <div class="bg-gradient-to-br from-amber-950/40 via-slate-900 to-slate-900 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-amber-500 text-slate-950 px-2.5 py-0.5 rounded">👑 Week 13 High Roller (3-PEAT!)</span>
              <span class="text-xl font-athletic font-bold text-amber-400">146.32 PTS</span>
            </div>
            <h3 class="text-xl font-black text-white">MyDakMakesHerWaddle <span class="text-amber-400 text-sm font-semibold">(Arnulfo)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              SALT BAE DYNASTY! Arnulfo pulls off an absurd THREE-PEAT High Roller crown (Weeks 11, 12, and 13), dropping 146.32 points to flatten Alex by 40.16 points! Powered by Carnell Tate (27.70), Jahmyr Gibbs (21.00), Christian Watson (18.30), and the Eagles DEF (15.00), Arnulfo improves to 10-3 and officially CLINCHES A FIRST-ROUND PLAYOFF BYE!
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-amber-500/40 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/arnulfo_high_roller_wk13.gif">
                <source src="assets/video/arnulfo_high_roller_wk13.mp4" type="video/mp4">
                <img src="assets/video/arnulfo_high_roller_wk13.gif" alt="Arnulfo Salt Bae 3-Peat High Roller" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">3 Straight High Rollers • 10-3</span>
              <span class="text-amber-400 font-bold font-mono">CLINCHED 1ST-ROUND BYE</span>
            </div>
          </div>

          <!-- Award 2: $10 Bounty Co-Winners (Highest Scoring DEF - 15.00 PTS TIE!) -->
          <div class="bg-gradient-to-br from-emerald-950/40 via-slate-900 to-slate-900 border-2 border-emerald-500/50 rounded-2xl p-5 shadow-xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-emerald-500 text-slate-950 px-2.5 py-0.5 rounded">⚡ $10 DEF Bounty: DEAD HEAT TIE!</span>
              <span class="text-xl font-athletic font-bold text-emerald-400">15.00 PTS (CHI & PHI)</span>
            </div>
            <h3 class="text-xl font-black text-white">Pedro & Arnulfo <span class="text-emerald-400 text-sm font-semibold">(Co-Champions • $5 Split)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              SPLIT THE POT! Week 13 produced a dead-heat tie at the top of the defensive leaderboard: Pedro's Chicago Bears DEF (15.00 PTS) and Arnulfo's Philadelphia Eagles DEF (15.00 PTS) both detonated to top the league—beating out Mark's Packers (12.00) and Alex's Bucs (10.00). Pedro cashes bounty money in back-to-back weeks to help offset his looming 5K bar tab!
            </p>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">CHI DEF (15.00) & PHI DEF (15.00)</span>
              <span class="text-emerald-400 font-bold font-mono">$5 Each (Co-Winners)</span>
            </div>
          </div>

          <!-- Award 3: Heartbreak Bad Beat (Herrador) -->
          <div class="bg-gradient-to-br from-rose-950/40 via-slate-900 to-slate-900 border border-rose-500/40 rounded-2xl p-5 shadow-xl">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-bold uppercase tracking-wider bg-rose-950 text-rose-300 border border-rose-800 px-2.5 py-0.5 rounded">💔 Heartbreak of the Week</span>
              <span class="text-lg font-athletic font-bold text-rose-400">123.40 PTS (L)</span>
            </div>
            <h3 class="text-xl font-black text-white">Brock To The Future <span class="text-rose-400 text-sm font-semibold">(Herrador)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              CRUELEST SCHEDULE IN FFUC HISTORY! Even with QB Jayden Daniels exiting at 0.40 points, Herrador STILL detonated for 123.40 points (3rd highest in the league) behind Zach Charbonnet (25.50), Ja'Marr Chase (23.20), and Bucky Irving (19.30)—only to lose to Robert (131.82)! Herrador now leads the ENTIRE LEAGUE in Points For (1,708.28 PF) yet sits 6-7 fighting for his playoff life in Week 14!
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-rose-500/40 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/herrador_heartbreak_wk13.gif">
                <source src="assets/video/herrador_heartbreak_wk13.mp4" type="video/mp4">
                <img src="assets/video/herrador_heartbreak_wk13.gif" alt="Herrador Heartbreak Meme" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">Defeated by: Robert (131.82 PTS)</span>
              <span class="text-rose-400 font-bold font-mono">#1 PF in League (1,708.28) • 6-7</span>
            </div>
          </div>

          <!-- Award 4: 5K Toilet Runner: Low Score (Pedro) -->
          <div class="bg-gradient-to-br from-red-950/40 via-slate-900 to-slate-900 border-2 border-red-600/70 rounded-2xl p-5 shadow-2xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-red-600 text-white px-2.5 py-0.5 rounded shadow">🚽 5K Toilet Runner: Low Score of Week</span>
              <span class="text-lg font-athletic font-bold text-red-400">86.76 PTS (-19.62)</span>
            </div>
            <h3 class="text-xl font-black text-white">I Didn't Hear No Bell <span class="text-red-400 text-sm font-semibold">(Pedro)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              START STRETCHING YOUR HAMSTRINGS! Despite the Bears DEF (15.00) and Matthew Golden (22.60), Pedro posted a league-low 86.76 points in a 19.62-point loss to Joey! Dropping to 4-9 (1,245.56 PF) with $0 FAAB and trailing 9th-place Eric by 221.24 PF with ONE week left, Pedro is virtually locked into running the 5K and funding the open bar!
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-red-500/50 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/pedro_toilet_runner_wk13.gif">
                <source src="assets/video/pedro_toilet_runner_wk13.mp4" type="video/mp4">
                <img src="assets/video/pedro_toilet_runner_wk13.gif" alt="Pedro Empty Wallet 5K Toilet Runner" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-red-400 font-mono font-bold">Week 13 Low Score: 86.76 PTS</span>
              <span class="text-red-400 font-bold font-mono">4-9 • 5K Bar Tab Practically Locked</span>
            </div>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 1: PLAYOFF PICTURE & STANDINGS (FINAL WEEK BEFORE PLAYOFFS!)
# -------------------------------------------------------------
standings_rows = []
for rank, s in enumerate(standings, 1):
    if rank == 1:
        badge = '<span class="px-2 py-0.5 rounded bg-amber-500 text-slate-950 font-mono text-[10px] font-black">CLINCHED BYE</span>'
        row_bg = "bg-amber-950/25"
    elif rank <= 4:
        badge = '<span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-400 border border-emerald-500/40 font-mono text-[10px] font-black">CLINCHED</span>'
        row_bg = "bg-emerald-950/15"
    elif rank <= 6:
        badge = '<span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 font-mono text-[10px] font-bold">WIN &amp; IN</span>'
        row_bg = "bg-cyan-950/10"
    elif rank <= 9:
        badge = '<span class="px-2 py-0.5 rounded bg-slate-800 text-amber-300 border border-slate-700 font-mono text-[10px] font-bold">NEEDS MIRACLE</span>'
        row_bg = ""
    else:
        badge = '<span class="px-2 py-0.5 rounded bg-red-600 text-white font-mono text-[10px] font-black">5K CELLAR</span>'
        row_bg = "bg-red-950/30"
    standings_rows.append(f"""                <tr class="border-b border-slate-800/60 {row_bg} hover:bg-slate-800/40 transition">
                  <td class="py-2.5 px-3 font-mono font-black text-amber-400">#{rank}</td>
                  <td class="py-2.5 px-3"><span class="font-bold text-white block">{s['team_name']}</span><span class="text-[11px] text-slate-400">{s['manager_name']}</span></td>
                  <td class="py-2.5 px-3 font-mono font-bold text-white text-center">{s['wins']}-{s['losses']}</td>
                  <td class="py-2.5 px-3 font-mono text-emerald-400 font-bold text-right">{s['fpts']:.2f}</td>
                  <td class="py-2.5 px-3 font-mono text-slate-400 text-right hidden sm:table-cell">{s['fpts_against']:.2f}</td>
                  <td class="py-2.5 px-3 font-mono text-amber-300 text-right hidden md:table-cell">${s['faab_remaining']}</td>
                  <td class="py-2.5 px-3 text-right">{badge}</td>
                </tr>""")

slide_1 = f"""      <!-- SLIDE 1: PLAYOFF PICTURE & STATE OF THE UNION -->
      <section id="wk13-slide-1" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-blue-950/80 via-slate-900 to-indigo-950/80 border border-blue-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-blue-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              PLAYOFF EVE AUDIT • 1 REGULAR SEASON WEEK LEFT!
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🏛️ Official Playoff Picture (Week 13)</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">4 tickets punched (Arnulfo, iRob, Mark, Joey), 2 spots left for Herrador & Franky to defend, and Pedro staring down the 5K!</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-950 border border-amber-500/40 text-amber-400 font-mono font-bold px-3 py-1 rounded-lg">13 of 14 Complete (Finale Next!)</span>
          </div>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="px-4 py-3 border-b border-slate-800 flex items-center justify-between">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Official FFUC Standings Entering Week 14 Finale</h3>
            <span class="text-[11px] text-slate-400 font-mono">Top 2 = Bye • Top 6 = Playoffs • #10 = 5K</span>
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
                  <th class="py-2.5 px-3 text-right">Playoff Status</th>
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
            <div class="text-amber-400 text-xs font-mono font-bold uppercase mb-1">✅ 4 Playoff Tickets Punched</div>
            <p class="text-xs text-slate-300 leading-relaxed">Arnulfo (10-3, Bye clinched), iRob (9-4), Mark (8-5), and Joey (7-6) have all officially locked in playoff berths! iRob locks the #2 Bye with a win over Pedro.</p>
          </div>
          <div class="bg-slate-900 border border-cyan-500/30 rounded-xl p-4">
            <div class="text-cyan-400 text-xs font-mono font-bold uppercase mb-1">🔥 Final 2 Spots (#5 &amp; #6)</div>
            <p class="text-xs text-slate-300 leading-relaxed">Herrador (6-7, #1 PF at 1,708.28) and Franky (6-7, #3 PF at 1,692.30) both control their own destiny—AND hold massive 126+ PF tiebreaker cushions over 5-8 Robert, Alex &amp; Eric!</p>
          </div>
          <div class="bg-slate-900 border border-red-500/30 rounded-xl p-4">
            <div class="text-red-400 text-xs font-mono font-bold uppercase mb-1">🚽 5K Relegation Verdict</div>
            <p class="text-xs text-slate-300 leading-relaxed">Pedro (4-9, 1,245.56 PF) faces iRob (9-4) while 5-8 Eric plays 5-8 Robert. Even with an upset, Pedro trails Eric by 221.24 PF—effectively sealing Pedro's 5K fate!</p>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 2: $10 BOUNTY (HIGHEST SCORING DEF — 15.00 PTS TIE!)
# -------------------------------------------------------------
def_rows = []
for idx, d in enumerate(top_defs, 1):
    is_winner = (d["pts"] == top_defs[0]["pts"])
    highlight = "bg-emerald-950/40 border-l-2 border-emerald-400" if is_winner else ""
    badge = '<span class="px-2 py-0.5 rounded bg-emerald-500 text-slate-950 font-black text-[10px]">CO-WINNER ($5)</span>' if is_winner else f'<span class="text-slate-500 font-mono">#{idx}</span>'
    def_rows.append(f"""                <tr class="border-b border-slate-800/60 {highlight}">
                  <td class="py-2.5 px-3 font-mono font-bold">{badge}</td>
                  <td class="py-2.5 px-3 font-bold text-white">{d['name']} <span class="text-slate-400 font-normal">({d['team']})</span></td>
                  <td class="py-2.5 px-3 text-slate-300">{d['manager']}</td>
                  <td class="py-2.5 px-3 font-mono font-black text-emerald-400 text-right">{d['pts']:.2f} PTS</td>
                </tr>""")

slide_2 = f"""      <!-- SLIDE 2: $10 WEEKLY BOUNTY -->
      <section id="wk13-slide-2" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/80 via-slate-900 to-teal-950/60 border border-emerald-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-emerald-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WEEK 13 CASH BOUNTY • HIGHEST SCORING DEF
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💵 $10 Bounty: 15-PT Defensive Dead Heat!</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Pedro (Chicago Bears DEF, 15.00) and Arnulfo (Philadelphia Eagles DEF, 15.00) tie atop Week 13 to split the $10 bounty!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-emerald-500/30 text-emerald-400 font-mono font-bold px-3 py-1 rounded-lg">Wk 14 Finale Bounty: Most Pts in Loss ($10)</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="px-4 py-3 border-b border-slate-800 flex items-center justify-between">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Top 5 Starting Defenses — Week 13</h3>
            <span class="text-xs text-emerald-400 font-mono font-bold">15.00-PT TIE ($5 EACH)</span>
          </div>
          <table class="w-full text-xs">
            <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
              <tr>
                <th class="py-2.5 px-3 text-left">Result</th>
                <th class="py-2.5 px-3 text-left">Defense</th>
                <th class="py-2.5 px-3 text-left">Manager</th>
                <th class="py-2.5 px-3 text-right">Points</th>
              </tr>
            </thead>
            <tbody>
{chr(10).join(def_rows)}
            </tbody>
          </table>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 3: 5K BAR TAB METER (RETAINS PEDRO'S VIDEO)
# -------------------------------------------------------------
slide_3 = """      <!-- SLIDE 3: 5K BAR TAB METER -->
      <section id="wk13-slide-3" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-red-950/80 via-slate-900 to-orange-950/60 border border-red-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-red-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              RELEGATION LOCK ALERT • 5K OPEN BAR PUNISHMENT
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🍻 5K Bar Tab Meter: Pedro All But Locked In!</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">At 4-9 with 1,245.56 PF and 1 week left, Pedro needs an upset over 9-4 iRob PLUS a 221+ point miracle swing to escape!</p>
          </div>
          <span class="text-xs bg-red-600 text-white font-mono font-black px-3 py-1 rounded-lg">99.9% LOCKED</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="bg-slate-900 border-2 border-red-600/60 rounded-2xl p-5 shadow-xl space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-black uppercase bg-red-600 text-white px-2.5 py-0.5 rounded">🚨 #10 Seed • 5K Runner</span>
              <span class="text-xl font-athletic font-bold text-red-400">4-9 • 1,245.56 PF</span>
            </div>
            <h3 class="text-xl font-black text-white">I Didn't Hear No Bell <span class="text-red-400 text-sm font-semibold">(Pedro)</span></h3>
            <p class="text-xs text-slate-300 leading-relaxed">
              The fat lady is warming up her vocal cords. Pedro's 86.76-point dud in Week 13 dropped him to 4-9—one full game behind 5-8 Eric, Alex, and Robert. Because Eric plays Robert in Week 14, even if Pedro stuns #2 seed iRob to tie at 5-9, Pedro would have to outscore the Eric/Robert loser by 221.24+ points in a single week. Better start breaking in those running shoes and dusting off the credit card!
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-red-500/50 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/pedro_5k_runner.gif">
                <source src="assets/video/pedro_5k_runner.mp4" type="video/mp4">
                <img src="assets/video/pedro_5k_runner.gif" alt="Pedro 5K Toilet Runner Sprint" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
          </div>

          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 shadow-xl space-y-4">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Bottom-4 Cellar Standings (1 Week Left)</h3>
            <div class="space-y-2.5 text-xs">
              <div class="p-3 rounded-xl bg-red-950/30 border border-red-500/40 flex items-center justify-between">
                <div><span class="font-bold text-white">#10 Pedro</span> <span class="text-slate-400">(4-9, $0 FAAB)</span></div>
                <span class="font-mono font-bold text-red-400">1,245.56 PF (-221.24)</span>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between">
                <div><span class="font-bold text-white">#9 Eric</span> <span class="text-slate-400">(5-8, $34 FAAB)</span></div>
                <span class="font-mono font-bold text-emerald-400">1,466.80 PF (Safe)</span>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between">
                <div><span class="font-bold text-white">#8 Alex</span> <span class="text-slate-400">(5-8, $8 FAAB)</span></div>
                <span class="font-mono font-bold text-emerald-400">1,562.06 PF (Safe)</span>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between">
                <div><span class="font-bold text-white">#7 Robert</span> <span class="text-slate-400">(5-8, $55 FAAB)</span></div>
                <span class="font-mono font-bold text-emerald-400">1,566.38 PF (Safe)</span>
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
      <section id="wk13-slide-4" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-purple-950/80 via-slate-900 to-fuchsia-950/60 border border-purple-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-purple-500 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              ALL-PLAY SCHEDULE AUDIT • WEEKS 1–13
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🍀 Luck Index & All-Play Matrix</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">WILD STAT: Arnulfo (10-3), Franky (6-7), and Herrador (6-7) ALL share the EXACT SAME 74-43 All-Play record (63.2%)!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-purple-500/30 text-purple-300 font-mono font-bold px-3 py-1 rounded-lg">117 All-Play Matchups</span>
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
# SLIDE 5: POWER RANKINGS
# -------------------------------------------------------------
luck_by_mgr = {l["manager_name"]: l for l in luck_data}
pr_list = []
for s in standings:
    l = luck_by_mgr[s["manager_name"]]
    score = (l["all_play_pct"] * 50.0) + (s["wins"] / 13.0 * 30.0) + ((s["fpts"] - 1200) / 600.0 * 20.0)
    pr_list.append((score, s, l))
pr_list.sort(key=lambda x: x[0], reverse=True)

pr_blurbs = {
    "Arnulfo": "3 straight High Roller crowns, 10-3 record, 74-43 All-Play, and a clinched First-Round Bye. Unquestioned championship favorite.",
    "iRob": "Survived Eric's 34.4-pt Justin Jefferson barrage by 2.54 pts behind Brock Purdy (29.32). Locks the #2 Bye with a Week 14 win over Pedro.",
    "Herrador": "#1 scoring team in FFUC (1,708.28 PF) and tied #1 in All-Play (74-43), yet somehow 6-7! If Herrador gets in, nobody wants to face him.",
    "Franky": "Tied #1 in All-Play (74-43) with 1,692.30 PF despite a sluggish 89.36-pt Week 13 loss to Mark. Faces #1 Arnulfo in a massive Week 14 test.",
    "Mark": "Gritted out a 94.40 to 89.36 defensive slugfest over Franky behind Saquon Barkley (23.30) to clinch playoffs at 8-5!",
    "Joey": "Bounced back cleanly from Week 12 by beating Pedro 106.38 to 86.76—officially clinching a playoff berth at 7-6!",
    "Robert": "Refusing to give up the belt without a fight! Dropped 131.82 to stun Herrador and still holds a massive $55 FAAB war chest.",
    "Alex": "Ran into Arnulfo's 146.32 buzzsaw despite Jordan Love's 24.76 pts. Needs a Week 14 win + monster PF swing to sneak into #6.",
    "Eric": "Lost another heartbreaker (by 2.54 pts to iRob) despite Justin Jefferson's 34.40-pt explosion! Faces Robert in Week 14 pride battle.",
    "Pedro": "Split the $10 DEF bounty (CHI 15.00), but 86.76 total points drops him to 4-9 and virtually locks in the 5K open bar punishment."
}

pr_cards = []
for idx, (score, s, l) in enumerate(pr_list, 1):
    tier = "TITLE FAVORITE" if idx <= 2 else ("PLAYOFF JUGGERNAUT" if idx <= 6 else ("SPOILER / ELIMINATION" if idx <= 9 else "5K RUNNER"))
    t_color = "text-amber-400" if idx <= 2 else ("text-emerald-400" if idx <= 6 else ("text-slate-400" if idx <= 9 else "text-red-400"))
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
      <section id="wk13-slide-5" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-950/70 via-slate-900 to-orange-950/50 border border-amber-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              PLAYOFF EVE POWER INDEX • WEEK 13
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">📈 FFUC Power Rankings</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Weighted by true All-Play dominance, total Points For, and championship form entering the regular season finale.</p>
          </div>
          <span class="text-xs bg-slate-950 border border-amber-500/30 text-amber-400 font-mono font-bold px-3 py-1 rounded-lg">Updated Dec 8, 2026</span>
        </div>

        <div class="space-y-2.5">
{chr(10).join(pr_cards)}
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 6: FAAB RECEIPTS & REMAINING BUDGETS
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
      <section id="wk13-slide-6" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/70 via-slate-900 to-cyan-950/60 border border-emerald-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-emerald-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WAIVER WIRE LEDGER • PLAYOFF WAR CHESTS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💰 FAAB Receipts & Remaining Budgets</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Herrador ($38), iRob ($26), and Mark ($25) carry the deepest playoff war chests; Franky & Pedro sit at $0!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-emerald-500/30 text-emerald-400 font-mono font-bold px-3 py-1 rounded-lg">35 Week 13 Moves</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-3 shadow-xl">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Remaining FAAB Entering Week 14</h3>
{chr(10).join(faab_bars)}
          </div>

          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-3 shadow-xl">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Week 13 Waiver Wire Highlights</h3>
            <div class="space-y-2.5 text-xs">
              <div class="p-3 rounded-xl bg-slate-950 border border-amber-500/30">
                <div class="flex justify-between font-bold text-white"><span>Robert • Aggressive Playoff Push</span><span class="text-amber-400 font-mono">-$22 FAAB</span></div>
                <p class="text-slate-400 mt-0.5">Robert finally opened the wallet (from $77 down to $55) to fuel his 131.82-pt upset over Herrador!</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="flex justify-between font-bold text-white"><span>Alex • Jaylen Waddle</span><span class="text-emerald-400 font-mono">$2 FAAB</span></div>
                <p class="text-slate-400 mt-0.5">Added WR upside (dropped Makai Lemon) leaving $8 in reserve.</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="flex justify-between font-bold text-white"><span>Joey • Jadarian Price</span><span class="text-emerald-400 font-mono">$2 FAAB</span></div>
                <p class="text-slate-400 mt-0.5">Bolstered RB depth (dropped Tank Dell) with $5 left for the playoffs.</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="flex justify-between font-bold text-white"><span>Playoff War Chest Leaders</span><span class="text-cyan-400 font-mono">Herrador $38</span></div>
                <p class="text-slate-400 mt-0.5">Among likely playoff teams, Herrador ($38), iRob ($26), and Mark ($25) can outbid Arnulfo ($3), Joey ($5), and Franky ($0) at will!</p>
              </div>
            </div>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 7: PICK-EM LEADERBOARD ($45 POT — FINAL WEEK!)
# -------------------------------------------------------------
pickem_rows = []
for idx, p in enumerate(pickem_data, 1):
    hi = "bg-amber-950/30" if idx == 1 else ""
    w13_badge = f'<span class="text-emerald-400 font-black">+{p["w13"]:.0f} 🔥</span>' if p["w13"] >= 10 else f'+{p["w13"]:.0f}'
    gap = "LEADER" if idx == 1 else f"-{pickem_data[0]['total'] - p['total']:.0f}"
    pickem_rows.append(f"""                <tr class="border-b border-slate-800/60 {hi}">
                  <td class="py-2.5 px-3 font-mono font-black text-amber-400">#{idx}</td>
                  <td class="py-2.5 px-3 font-bold text-white">{p['manager']} <span class="text-slate-500 font-normal text-[11px]">({p['username']})</span></td>
                  <td class="py-2.5 px-3 font-mono text-center text-slate-300">{w13_badge}</td>
                  <td class="py-2.5 px-3 font-mono font-black text-amber-400 text-right">{p['total']:.1f}</td>
                  <td class="py-2.5 px-3 font-mono text-right text-slate-400">{gap}</td>
                </tr>""")

slide_7 = f"""      <!-- SLIDE 7: PICK-EM LEADERBOARD -->
      <section id="wk13-slide-7" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-950/70 via-slate-900 to-yellow-950/50 border border-amber-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              $45 NFL PICK-EM SIDE POT • 1 WEEK LEFT!
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🎯 NFL Pick-Em Leaderboard ($45 Finale!)</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">iRob extends his lead to 3 points (130.0) over Robert (127.0) & Arnulfo (126.0) with ONE week left to crown the $45 winner!</p>
          </div>
          <span class="text-xs bg-red-600/20 border border-red-500/50 text-red-300 font-mono font-black px-3 py-1 rounded-lg">FINAL WEEK FOR $45!</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <table class="w-full text-xs">
            <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
              <tr>
                <th class="py-2.5 px-3 text-left">Rank</th>
                <th class="py-2.5 px-3 text-left">Manager</th>
                <th class="py-2.5 px-3 text-center">Wk 13</th>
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
starters_only = [p for p in w13["all_player_scores"] if p["starter"]]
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
      <section id="wk13-slide-8" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/70 via-slate-900 to-red-950/70 border border-slate-700 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WEEK 13 PLAYER SUPERLATIVES • STARTERS ONLY
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💥 Week 13 Booms & Busts</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Justin Jefferson (34.40) and Brock Purdy (29.32) light up the scoreboard while Jayden Daniels (0.40) sinks Herrador.</p>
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
    tag = "🔥 NAILBITER" if m["margin"] < 6 else ("💥 BLOWOUT" if m["margin"] > 30 else "⚔️ FINAL")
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
      <section id="wk13-slide-9" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-slate-900 via-indigo-950/60 to-slate-900 border border-indigo-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-indigo-500 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              OFFICIAL BOX SCORES • WEEK 13 FINALS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">⚔️ Week 13 Scoreboard</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">iRob edges Eric by 2.54, Mark grinds past Franky by 5.04, Robert stuns Herrador, and Arnulfo rolls by 40!</p>
          </div>
        </div>

        <div class="space-y-3">
{chr(10).join(matchup_cards)}
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 10: WEEK 14 REGULAR SEASON FINALE — PLAYOFF SCENARIOS!
# -------------------------------------------------------------
stakes_map = {
    frozenset(["Mark", "Herrador"]): ("🔥 GAME OF THE WEEK • PLAYOFF CLINCHER", "Herrador (6-7, #1 PF) clinches playoffs with a WIN! Mark (8-5) can steal the #2 Bye with a win + iRob loss + PF surge.", "border-2 border-amber-500/60 bg-amber-950/20"),
    frozenset(["Franky", "Arnulfo"]): ("⚔️ HEAVYWEIGHT CLASH • #1 SEED & PLAYOFFS", "Arnulfo (10-3) locks the #1 overall seed with a win! Franky (6-7, #3 PF) clinches a playoff ticket with an upset!", "border-2 border-cyan-500/50 bg-cyan-950/15"),
    frozenset(["Pedro", "iRob"]): ("👑 #2 BYE LOCK vs 5K CELLAR FINALE", "iRob (9-4) clinches a First-Round Bye with a win! Pedro (4-9) plays for pride before lacing up for the 5K!", "border border-slate-800 bg-slate-900"),
    frozenset(["Joey", "Alex"]): ("🎯 SEEDING vs MIRACLE PLAYOFF BID", "Joey (7-6, clinched) plays for #4 seed! Alex (5-8) needs a win AND a 130+ PF miracle swing on a 6-7 loss!", "border border-slate-800 bg-slate-900"),
    frozenset(["Eric", "Robert"]): ("🥊 5-8 PRIDE & MIRACLE SURVIVAL", "Both sit at 5-8: Robert (1,566.4 PF) needs a massive win + Franky/Herrador collapse to sneak into #6; loser avoids 5K via PF!", "border border-slate-800 bg-slate-900"),
}

w14_cards = []
for m in w14_matchups:
    t1, t2 = m["team1"], m["team2"]
    key = frozenset([t1["manager_name"], t2["manager_name"]])
    badge_txt, stakes_txt, border_cls = stakes_map.get(key, ("WEEK 14 FINALE", "Regular season finale before playoffs!", "border border-slate-800 bg-slate-900"))
    badge_cls = "bg-amber-500 text-slate-950 font-black" if "GAME OF THE WEEK" in badge_txt else ("bg-cyan-500 text-slate-950 font-black" if "HEAVYWEIGHT" in badge_txt else "bg-slate-800 text-slate-300 font-bold")
    w14_cards.append(f"""          <div class="{border_cls} rounded-2xl p-4 shadow-xl space-y-2">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div class="space-y-1">
                <div><span class="px-2 py-0.5 rounded {badge_cls} font-mono text-[10px]">{badge_txt}</span></div>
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
            </div>
            <p class="text-xs text-slate-300 pt-2 border-t border-slate-800/70 leading-relaxed">{stakes_txt}</p>
          </div>""")

slide_10 = f"""      <!-- SLIDE 10: WEEK 14 REGULAR SEASON FINALE -->
      <section id="wk13-slide-10" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-red-950/80 via-slate-900 to-amber-950/70 border-2 border-amber-500/50 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-red-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              FINAL WEEK BEFORE PLAYOFFS • WEEK 14 FINALE
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">⚡ Week 14: Regular Season Finale Hub</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Everything gets decided this week: #1 &amp; #2 Byes, the final 2 playoff tickets, the $45 Pick-Em crown, and the $10 Most Points in a Loss bounty!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-amber-500/40 text-amber-300 font-mono font-bold px-3 py-1 rounded-lg">Wk 14 Bounty: Most Pts in Loss ($10)</span>
        </div>

        <div class="space-y-3">
{chr(10).join(w14_cards)}
        </div>
      </section>"""

# Assemble Deck 13 HTML
deck_wk13_html = f"""    <!-- ========================================== -->
    <!-- DECK 13: WEEK 13 OFFICIAL REPORT (ACTIVE)  -->
    <!-- ========================================== -->
    <div id="deck-wk13">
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
    '<strong id="portalLastUpdated">Dec 08, 2026 • 12:30 PM CST</strong>',
    html
)
html = re.sub(
    r'<strong class="text-slate-200" id="portalSyncedTime">.*?</strong>',
    '<strong class="text-slate-200" id="portalSyncedTime">Dec 08, 2026 • 12:30 PM CST (Week 13 Playoff Eve Official Update)</strong>',
    html
)

# C. Update Archive Selector Dropdown
archive_select_pattern = r'<select id="(?:seasonArchive|archiveSelect)" onchange="handleArchiveSelect\(this\.value\)".*?</select>'
new_archive_select = """<select id="seasonArchive" onchange="handleArchiveSelect(this.value)" class="bg-slate-950 border border-slate-700 text-amber-400 text-xs font-bold py-1.5 px-3 rounded-lg focus:outline-none focus:border-amber-500 cursor-pointer shadow-sm">
            <option value="wk13" selected>⚡ Week 13: Playoff Eve Report (Final)</option>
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
            <option value="locked" disabled>🔒 Week 14: Regular Season Finale (Upcoming)</option>
          </select>"""
html, n_sel = re.subn(archive_select_pattern, new_archive_select, html, count=1, flags=re.DOTALL)
print(f"Updated archive selector: {n_sel}")

# D. Update Ticker Text
ticker_segment = """<span>🚨 <strong>LAST WEEK BEFORE PLAYOFFS:</strong> <span class="text-amber-400 font-bold">Arnulfo, iRob, Mark &amp; Joey</span> officially CLINCHED! 2 spots left for Week 14 Finale!</span><span class="text-slate-500">•</span><span>👑 <strong>High Roller 3-Peat:</strong> <span class="text-amber-400 font-bold">Arnulfo</span> drops <span class="text-emerald-400 font-bold">146.32 PTS</span> to hit 10-3 &amp; clinch 1st-Round Bye!</span><span class="text-slate-500">•</span><span>⚡ <strong>$10 DEF Bounty TIE:</strong> <span class="text-amber-400 font-bold">Pedro (CHI) &amp; Arnulfo (PHI)</span> tie at <span class="text-emerald-400 font-bold">15.00 PTS</span> ($5 split)!</span><span class="text-slate-500">•</span><span>💔 <strong>Heartbreak:</strong> <span class="text-amber-400 font-bold">Herrador (123.40 PTS)</span> leads FFUC in PF (1,708.28) yet sits 6-7!</span><span class="text-slate-500">•</span><span>🎯 <strong>$45 Pick-Em Finale:</strong> <span class="text-amber-400 font-bold">iRob (130.0)</span> leads Robert (127.0) by 3 with 1 week left!</span><span class="text-slate-500">•</span><span>🚽 <strong>5K Bar Tab Alert:</strong> <span class="text-red-400 font-bold">Pedro (4-9, 86.76 PTS)</span> virtually locked into the 5K!</span>"""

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

# E. Insert or Replace Deck 13 (and archive Deck 12)
if '<div id="deck-wk13">' in html:
    print("Replacing existing deck-wk13...")
    deck_wk13_pattern = r'<!-- ========================================== -->\s*<!-- DECK 13:.*?<div id="deck-wk13">.*?</div>\s*(?=<!-- ========================================== -->\s*<!-- DECK 12)'
    html, n_d13 = re.subn(deck_wk13_pattern, deck_wk13_html + "\n\n    ", html, count=1, flags=re.DOTALL)
    print(f"Replaced deck-wk13: {n_d13}")
elif '<div id="deck-wk12">' in html:
    print("Archiving deck-wk12 and inserting deck-wk13...")
    m_deck12 = re.search(r'(<div id="deck-wk12">.*?</div>\s*<!-- ========================================== -->\s*<!-- DECK 11)', html, re.DOTALL)
    if m_deck12:
        deck12_str = m_deck12.group(1)
        deck12_str_fixed = deck12_str.replace('id="broadcastAudio"', 'id="broadcastAudioWk12"')
        deck12_str_fixed = deck12_str_fixed.replace('id="broadcastPlayBtn"', 'id="broadcastPlayBtnWk12"')
        deck12_str_fixed = deck12_str_fixed.replace('id="playIcon"', 'id="playIconWk12"')
        deck12_str_fixed = deck12_str_fixed.replace('id="pauseIcon"', 'id="pauseIconWk12"')
        deck12_str_fixed = deck12_str_fixed.replace('id="audioPulseRing"', 'id="audioPulseRingWk12"')
        deck12_str_fixed = deck12_str_fixed.replace('id="audioWaveform"', 'id="audioWaveformWk12"')
        deck12_str_fixed = deck12_str_fixed.replace('id="audioCurrentTime"', 'id="audioCurrentTimeWk12"')
        deck12_str_fixed = deck12_str_fixed.replace('id="audioDuration"', 'id="audioDurationWk12"')
        deck12_str_fixed = deck12_str_fixed.replace('id="audioProgressBar"', 'id="audioProgressBarWk12"')
        html = html.replace(deck12_str, deck12_str_fixed)

    html = html.replace('<div id="deck-wk12">', '<div id="deck-wk12" style="display:none;">', 1)
    html = html.replace(
        '<div id="deck-wk12" style="display:none;">',
        deck_wk13_html + '\n\n    <!-- ========================================== -->\n    <!-- DECK 12: WEEK 12 OFFICIAL REPORT (ARCHIVED) -->\n    <!-- ========================================== -->\n    <div id="deck-wk12" style="display:none;">',
        1
    )

# F. Update default currentEdition to wk13
html, n_ed = re.subn(r"let currentEdition = 'wk\d+';", "let currentEdition = 'wk13';", html, count=1)
print(f"Updated currentEdition: {n_ed}")

# G. Update copySleeperBlast for Week 13 (Playoff Eve!)
old_blast_pattern = r'function copySleeperBlast\(\) \{.*?(?=function switchVoice)'
new_blast_func = """function copySleeperBlast() {
      const blast = `🏈 F.F.U.C. WEEK 13 OFFICIAL REPORT IS LIVE! 🏈
🚨 LAST WEEK BEFORE PLAYOFFS — EVERYTHING IS ON THE LINE IN WEEK 14! 🚨

✅ PLAYOFFS CLINCHED (4 of 6):
• Arnulfo (10-3, 1st-Round Bye Clinched!), iRob (9-4), Mark (8-5), and Joey (7-6) have punched their tickets!
• 2 SPOTS LEFT: Herrador (6-7, #1 PF) & Franky (6-7, #3 PF) are WIN-AND-IN!

👑 HIGH ROLLER CHAMPION (3-PEAT!):
• Arnulfo (MyDakMakesHerWaddle) drops 146.32 PTS to crush Alex by 40 and win his 3rd straight High Roller crown!

⚡ $10 DEF BOUNTY (DEAD HEAT TIE!):
• Pedro (Chicago Bears DEF, 15.00) & Arnulfo (Philadelphia Eagles DEF, 15.00) split the $10 bounty ($5 each)!

💔 HEARTBREAK OF THE WEEK:
• Herrador drops 123.40 PTS (even with Jayden Daniels scoring 0.40!) in a loss to Robert—#1 PF in FFUC (1,708.28) at 6-7!

🎯 $45 PICK-EM FINALE (1 WEEK LEFT!):
• iRob (130.0) leads Robert (127.0) by 3 and Arnulfo (126.0) by 4 heading into the final regular-season slate!

🚽 5K TOILET RUNNER & BAR TAB LOCK:
• Pedro hits weekly low (86.76 PTS) to fall to 4-9 (-221.24 PF behind safety)—virtually locking in the 5K open bar punishment!

⚔️ WEEK 14 REGULAR SEASON FINALE:
• Mark (8-5) vs Herrador (6-7) • Franky (6-7) vs Arnulfo (10-3) • iRob (9-4) vs Pedro (4-9)!
• Final Weekly Bounty: Most Points in a Loss ($10)!

🎙️ Neural audio broadcast, playoff scenarios, and full interactive deck live now:
👉 https://ffucleague.com`;

      const onCopied = () => {
        const txt = document.getElementById('sleeperBtnText');
        if (txt) {
          const orig = txt.innerText;
          txt.innerText = 'Copied!';
          setTimeout(() => { txt.innerText = orig; }, 2500);
        }
        showPortalToast('✅ Week 13 Playoff Eve Blast copied to clipboard!');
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

print("🎉 Successfully built and injected Week 13 Playoff Eve Deck into index.html!")
