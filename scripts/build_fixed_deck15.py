import re
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_PATH = os.path.join(BASE_DIR, "index.html")

with open(os.path.join(BASE_DIR, "scripts", "week15_data.json"), "r", encoding="utf-8") as f:
    w15 = json.load(f)
with open(os.path.join(BASE_DIR, "scripts", "luck_index_w14.json"), "r", encoding="utf-8") as f:
    luck_data = json.load(f)
with open(os.path.join(BASE_DIR, "players_cache.json"), "r", encoding="utf-8") as f:
    pcache = json.load(f)

standings = w15["standings"]
w15_results = sorted(w15["w15_results"], key=lambda x: x["margin"])
pickem_data = w15["pickem"]

def get_player_label(pid):
    p = pcache.get(pid, {})
    is_def = (len(pid) <= 3 and pid.isalpha()) or p.get("position") == "DEF"
    name = p.get("full_name") or f"{p.get('first_name', '')} {p.get('last_name', '')}".strip() or (f"{pid} DEF" if is_def else pid)
    pos = "DEF" if is_def else p.get("position", "FLEX")
    team = pid if is_def else (p.get("team") or "FA")
    return name, pos, team

# -------------------------------------------------------------
# 1. NEW NAV PILLS (10 SLIDES FOR WEEK 15 / SEMIFINALS EDITION)
# -------------------------------------------------------------
new_nav_pills = """<nav class="flex items-center gap-1.5 sm:gap-2 overflow-x-auto no-scrollbar py-1">
        <button onclick="goToSlide(0)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-amber-500 text-slate-950 font-bold">1. 🏆 Awards</button>
        <button onclick="goToSlide(1)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">2. 🏆 Semifinals Bracket</button>
        <button onclick="goToSlide(2)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">3. 💵 $140 Bounties</button>
        <button onclick="goToSlide(3)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">4. 🍻 5K Finals: Rob vs Alex</button>
        <button onclick="goToSlide(4)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">5. 🍀 Season Luck</button>
        <button onclick="goToSlide(5)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">6. 📈 Final 4 Power</button>
        <button onclick="goToSlide(6)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">7. 💰 Playoff FAAB</button>
        <button onclick="goToSlide(7)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">8. 🎯 Pick-em ($45)</button>
        <button onclick="goToSlide(8)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">9. ⚔️ Wk 15 Finals</button>
        <button onclick="goToSlide(9)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">10. ⚡ Wk 16 Semis Hub</button>
      </nav>"""

# -------------------------------------------------------------
# SLIDE 0: PLAYOFF ROUND 1 HONORS & AUDIO BROADCAST
# -------------------------------------------------------------
slide_0 = """      <!-- SLIDE 0: PLAYOFF ROUND 1 HONORS -->
      <section id="wk15-slide-0" class="slide active space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/25 via-slate-900 to-emerald-500/20 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              🏆 SEMIFINALS WEEK • PLAYOFF ROUND 1 RECAP &amp; 5K FINALS SET!
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🏆 Playoff Round 1 Honors &amp; Shocks</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">PEDRO ESCAPED THE 5K! Herrador (160.26) &amp; Franky (132.24) advance to the Semifinals, while Robert &amp; Alex clash in the 5K Finals!</p>
          </div>
          <button onclick="goToSlide(1)" class="text-xs bg-amber-500 hover:bg-amber-400 text-slate-950 font-mono font-black px-3.5 py-2 rounded-lg shadow transition whitespace-nowrap">
            🏆 Semifinals Bracket ➔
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
                    FFUC Radio Network • Semifinals Week
                  </span>
                  <span class="text-[10px] font-mono text-slate-400 hidden sm:inline">AllTalk XTTSv2 Neural Voice</span>
                </div>
                <h3 id="broadcastTitleText" class="text-base sm:text-lg font-black text-white mt-0.5 tracking-tight">Week 15 Playoff Recap: Pedro Escapes the 5K &amp; Final Four Semifinals Set!</h3>
                <p id="broadcastDescText" class="text-xs text-slate-300">Official audio recap of Pedro's miracle upset, Alex's 0.44-pt heartbreaker, Franky's #6 upset, and the Final Four.</p>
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
          <audio id="broadcastAudio" src="assets/audio/wk15_recap.mp3" preload="metadata" ontimeupdate="updateBroadcastProgress()" onended="onBroadcastAudioEnded()"></audio>
        </div>

        <!-- AWARDS GRID -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Award 1: Playoff Round 1 High Roller (Herrador) -->
          <div class="bg-gradient-to-br from-amber-950/40 via-slate-900 to-slate-900 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-amber-500 text-slate-950 px-2.5 py-0.5 rounded">👑 Playoff Round 1 High Roller</span>
              <span class="text-xl font-athletic font-bold text-amber-400">160.26 PTS</span>
            </div>
            <h3 class="text-xl font-black text-white">Brock To The Future <span class="text-amber-400 text-sm font-semibold">(Herrador)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              THE #1 SCORING JUGGERNAUT IS LOOSE! Herrador dropped a monster 160.26 points in Quarterfinal #1 to eliminate #5 Joey (132.48) by 27.78 points! Powered by Chuba Hubbard (24.5), Ja'Marr Chase (22.6), Sean Tucker (21.3), and Cam Ward (18.8), Herrador marches into the Semifinals against #2 seed iRob!
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-amber-500/40 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/herrador_high_roller_wk15.gif">
                <source src="assets/video/herrador_high_roller_wk15.mp4" type="video/mp4">
                <img src="assets/video/herrador_high_roller_wk15.gif" alt="Herrador High Roller Semifinalist" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">Wk 15 High Score: 160.26 PTS</span>
              <span class="text-amber-400 font-bold font-mono">Advances to Semis vs #2 iRob</span>
            </div>
          </div>

          <!-- Award 2: Miracle Escape of the Year (Pedro!) -->
          <div class="bg-gradient-to-br from-emerald-950/40 via-slate-900 to-slate-900 border-2 border-emerald-500/50 rounded-2xl p-5 shadow-xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-emerald-500 text-slate-950 px-2.5 py-0.5 rounded">⚡ Miracle of the Year: PEDRO IS SAFE!</span>
              <span class="text-xl font-athletic font-bold text-emerald-400">105.90 PTS (W)</span>
            </div>
            <h3 class="text-xl font-black text-white">I Didn't Hear No Bell <span class="text-emerald-400 text-sm font-semibold">(Pedro)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              HE REALLY DIDN'T HEAR NO BELL!! After spending almost the entire 2026 season buried in 10th place, #10 seed Pedro stunned defending champion #7 Robert 105.90 to 100.38 behind Bryce Young (30.5) and Ashton Jeanty (20.5)! Pedro is 100% SAFE from the 5K run and open bar tab—while #6 Franky ALSO pulled off a 38-pt upset over #3 Mark (132.24–94.28)!
            </p>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">Upset #7 Robert by +5.52 PTS</span>
              <span class="text-emerald-400 font-bold font-mono">100% SAFE FROM THE 5K!</span>
            </div>
          </div>

          <!-- Award 3: Heartbreak of the Week (Alex - 0.44 PT Loss into 5K Finals!) -->
          <div class="bg-gradient-to-br from-rose-950/40 via-slate-900 to-slate-900 border border-rose-500/40 rounded-2xl p-5 shadow-xl">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-bold uppercase tracking-wider bg-rose-950 text-rose-300 border border-rose-800 px-2.5 py-0.5 rounded">💔 Heartbreak of the Week</span>
              <span class="text-lg font-athletic font-bold text-rose-400">99.50 PTS (-0.44 L)</span>
            </div>
            <h3 class="text-xl font-black text-white">League Median Advocate 🗳 <span class="text-rose-400 text-sm font-semibold">(Alex)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              FOUR YARDS FROM SAFETY!! Alex dropped a gut-wrenching 99.94 to 99.50 Toilet Bowl Round 1 nailbiter to Eric—falling short by a microscopic 0.44 points despite Jordan Love (27.3) and Cam Skattebo (18.7)! Instead of relaxing on the couch, Alex is sent straight into the Week 16 5K Open Bar Finals against defending champ Robert! (Shoutout to Joey, who also dropped 132.48 in a playoff loss!)
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-rose-500/40 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/alex_heartbreak_wk15.gif">
                <source src="assets/video/alex_heartbreak_wk15.mp4" type="video/mp4">
                <img src="assets/video/alex_heartbreak_wk15.gif" alt="Alex 0.44-PT Heartbreak" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">Lost to Eric by 0.44 PTS!</span>
              <span class="text-rose-400 font-bold font-mono">Sent to 5K Finals vs Robert</span>
            </div>
          </div>

          <!-- Award 4: Week 15 Low Score / Playoff Exit (Mark) -->
          <div class="bg-gradient-to-br from-red-950/40 via-slate-900 to-slate-900 border-2 border-red-600/70 rounded-2xl p-5 shadow-2xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-red-600 text-white px-2.5 py-0.5 rounded shadow">🚽 Wk 15 Low Score: Playoff Upset Exit</span>
              <span class="text-lg font-athletic font-bold text-red-400">94.28 PTS (-37.96)</span>
            </div>
            <h3 class="text-xl font-black text-white">CountryRoads,Take Mahomes <span class="text-red-400 text-sm font-semibold">(Mark)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              BOULDERED OUT OF ROUND 1! #3 seed Mark ran straight into the #6 Franky buzzsaw (132.24), posting the lowest active score of Week 15 at 94.28 points! Despite Luther Burden (18.2) and Konata Mumpfield (13.9), Mark's title run ends in the Quarterfinals and drops him into the Week 16 5th Place Game against #5 Joey!
            </p>
            <div class="mt-3 relative rounded-xl overflow-hidden border border-red-500/50 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/mark_toilet_runner_wk15.gif">
                <source src="assets/video/mark_toilet_runner_wk15.mp4" type="video/mp4">
                <img src="assets/video/mark_toilet_runner_wk15.gif" alt="Mark Indiana Jones Boulder Playoff Exit" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-red-400 font-mono font-bold">Wk 15 Active Low: 94.28 PTS</span>
              <span class="text-red-400 font-bold font-mono">Eliminated by #6 Franky</span>
            </div>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 1: OFFICIAL SEMIFINALS & TOILET BOWL FINALS BRACKET
# -------------------------------------------------------------
slide_1 = """      <!-- SLIDE 1: SEMIFINALS & TOILET BOWL FINALS BRACKET -->
      <section id="wk15-slide-1" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/25 via-slate-900 to-emerald-500/20 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              🏆 OFFICIAL 2026 FFUC POSTSEASON • WEEK 16 SEMIFINALS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🏆 Final Four Semifinals &amp; 5K Finals Bracket</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Reseeded Semifinals are set (#1 Arnulfo vs #6 Franky • #2 iRob vs #4 Herrador) &amp; Robert vs Alex battle to avoid the 5K!</p>
          </div>
          <span class="text-xs bg-emerald-500 text-slate-950 font-mono font-black px-3 py-1 rounded-lg">WEEK 16 LIVE</span>
        </div>

        <!-- CHAMPIONSHIP SEMIFINALS (WEEK 16) -->
        <div class="space-y-3">
          <h3 class="text-sm font-extrabold text-amber-400 uppercase tracking-wider px-1">⚔️ Championship Semifinals (Winners Advance to Week 17 Title Game!)</h3>

          <div class="bg-slate-900 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl space-y-3">
            <div class="flex items-center justify-between text-xs font-mono">
              <span class="px-2.5 py-0.5 rounded bg-amber-500 text-slate-950 font-black">SEMIFINAL #1 • #1 vs #6 (LOWEST SEED)</span>
              <span class="text-slate-400">Winner → FFUC Championship</span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div class="p-3.5 rounded-xl bg-slate-950 border border-amber-500/40">
                <span class="text-[10px] font-mono text-amber-400 font-bold">#1 SEED • RESTED OFF BYE</span>
                <div class="text-base font-black text-white mt-0.5">MyDakMakesHerWaddle <span class="text-slate-400 font-normal">(Arnulfo)</span></div>
                <div class="text-xs font-mono text-slate-400 mt-1">11-3 • 1,825.36 PF • $3 FAAB</div>
              </div>
              <div class="p-3.5 rounded-xl bg-slate-950 border border-purple-500/40">
                <span class="text-[10px] font-mono text-purple-300 font-bold">#6 SEED • UPSET #3 MARK (132.24)</span>
                <div class="text-base font-black text-white mt-0.5">CULT OF THE LAMB <span class="text-slate-400 font-normal">(Franky)</span></div>
                <div class="text-xs font-mono text-slate-400 mt-1">6-8 • 1,802.26 PF • $0 FAAB</div>
              </div>
            </div>
          </div>

          <div class="bg-slate-900 border-2 border-cyan-500/50 rounded-2xl p-5 shadow-2xl space-y-3">
            <div class="flex items-center justify-between text-xs font-mono">
              <span class="px-2.5 py-0.5 rounded bg-cyan-500 text-slate-950 font-black">SEMIFINAL #2 • #2 vs #4 (HIGHEST SEED)</span>
              <span class="text-slate-400">Winner → FFUC Championship</span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div class="p-3.5 rounded-xl bg-slate-950 border border-emerald-500/40">
                <span class="text-[10px] font-mono text-emerald-400 font-bold">#2 SEED • RESTED OFF BYE (136.58)</span>
                <div class="text-base font-black text-white mt-0.5">Njigbas in Paris <span class="text-slate-400 font-normal">(iRob)</span></div>
                <div class="text-xs font-mono text-slate-400 mt-1">10-4 • 1,805.00 PF • $0 FAAB</div>
              </div>
              <div class="p-3.5 rounded-xl bg-slate-950 border border-cyan-500/40">
                <span class="text-[10px] font-mono text-cyan-400 font-bold">#4 SEED • #1 PF • DROPPED 160.26 IN RD 1!</span>
                <div class="text-base font-black text-white mt-0.5">Brock To The Future <span class="text-slate-400 font-normal">(Herrador)</span></div>
                <div class="text-xs font-mono text-slate-400 mt-1">7-7 • 1,836.92 PF • $19 FAAB</div>
              </div>
            </div>
          </div>
        </div>

        <!-- TOILET BOWL FINALS & CONSOLATION -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
          <div class="bg-red-950/30 border-2 border-red-500/60 rounded-2xl p-4 space-y-2">
            <span class="px-2 py-0.5 rounded bg-red-600 text-white font-mono text-[10px] font-black">🚽 TOILET BOWL FINALS (5K ELIMINATION!)</span>
            <div class="text-base font-black text-white">#7 Robert vs #8 Alex</div>
            <p class="text-xs text-red-200">LOSER finishes official last place and must run the 5K while all 9 league mates drink on his tab!</p>
          </div>
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 space-y-2 text-xs">
            <span class="px-2 py-0.5 rounded bg-slate-800 text-slate-300 font-mono text-[10px] font-bold">PLACEMENT GAMES (WEEK 16)</span>
            <div class="font-bold text-white">• 5th Place: #3 Mark vs #5 Joey</div>
            <div class="font-bold text-emerald-400">• 7th Place (Safe Bowl): #9 Eric vs #10 Pedro (BOTH SAFE!)</div>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 2: COMPLETE 2026 WEEKLY BOUNTY LEDGER ($140 TOTAL)
# -------------------------------------------------------------
bounty_totals = [
    ("iRob", 30, "Wk 4, Wk 5, Wk 9"),
    ("Arnulfo", 25, "Wk 3, Wk 7, Wk 13 (Tie)"),
    ("Pedro", 25, "Wk 6, Wk 12, Wk 13 (Tie)"),
    ("Mark", 20, "Wk 1, Wk 8"),
    ("Eric", 20, "Wk 2, Wk 14"),
    ("Joey", 10, "Wk 10"),
    ("Franky", 10, "Wk 11"),
]
bounty_ledger = [
    (1, "Most Points", "Mark", "167.56 PTS", "$10"),
    (2, "Highest QB", "Eric", "Josh Allen (40.82 PTS)", "$10"),
    (3, "Highest RB", "Arnulfo", "Jahmyr Gibbs (37.90 PTS)", "$10"),
    (4, "Highest WR", "iRob", "Tetairoa McMillan (38.20 PTS)", "$10"),
    (5, "Highest TE", "iRob", "Isaiah Likely (26.90 PTS)", "$10"),
    (6, "Highest DEF", "Pedro", "Kansas City Chiefs DEF (16.00 PTS)", "$10"),
    (7, "Narrowest Win", "Arnulfo", "2.98-PT Margin (def. Eric)", "$10"),
    (8, "Biggest Blowout", "Mark", "45.38-PT Margin (def. Robert)", "$10"),
    (9, "Highest QB", "iRob", "Joe Burrow (29.54 PTS)", "$10"),
    (10, "Highest RB", "Joey", "Christian McCaffrey (44.30 PTS)", "$10"),
    (11, "Highest WR", "Franky", "CeeDee Lamb (24.70 PTS)", "$10"),
    (12, "Highest TE", "Pedro", "T.J. Hockenson (15.80 PTS)", "$10"),
    (13, "Highest DEF", "Pedro & Arnulfo", "CHI DEF & PHI DEF (15.00 PTS Tie)", "$5 / $5"),
    (14, "Most Pts in Loss", "Eric", "149.64 PTS (L vs Robert)", "$10"),
]
summary_cards = []
for idx, (mgr, amt, wks) in enumerate(bounty_totals, 1):
    border = "border-2 border-amber-500/60 bg-amber-950/30" if idx == 1 else "border border-emerald-500/30 bg-slate-950"
    amt_cls = "text-amber-400" if idx == 1 else "text-emerald-400"
    crown = "👑 " if idx == 1 else ""
    summary_cards.append(f"""          <div class="{border} rounded-xl p-3 flex items-center justify-between gap-2 shadow">
            <div><div class="font-black text-white text-sm">{crown}{mgr}</div><div class="text-[10px] font-mono text-slate-400">{wks}</div></div>
            <span class="text-xl font-athletic font-bold {amt_cls}">${amt}</span>
          </div>""")

ledger_rows = []
for wk, cat, winner, stat, payout in bounty_ledger:
    ledger_rows.append(f"""                <tr class="border-b border-slate-800/60 hover:bg-slate-800/30">
                  <td class="py-2 px-3 font-mono font-bold text-amber-400">Wk {wk}</td>
                  <td class="py-2 px-3 text-slate-300">{cat}</td>
                  <td class="py-2 px-3 font-bold text-white">{winner}</td>
                  <td class="py-2 px-3 text-slate-400 hidden sm:table-cell">{stat}</td>
                  <td class="py-2 px-3 font-mono font-black text-emerald-400 text-right">{payout}</td>
                </tr>""")

slide_2 = f"""      <!-- SLIDE 2: COMPLETE 2026 WEEKLY BOUNTY LEDGER -->
      <section id="wk15-slide-2" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/80 via-slate-900 to-amber-950/50 border border-emerald-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-emerald-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              FINAL 2026 SEASON PAYOUTS • ALL 14 WEEKLY BOUNTIES COMPLETE
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💵 2026 Weekly Bounty Winners ($140 Total)</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">All 14 regular-season $10 weekly bounties are complete! iRob leads all managers with $30 won.</p>
          </div>
          <span class="text-xs bg-slate-950 border border-emerald-500/40 text-emerald-400 font-mono font-black px-3 py-1 rounded-lg">$140 Paid Out</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 shadow-xl space-y-3">
          <div class="flex items-center justify-between">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">💰 Total Bounty Cash Won (Season Leaderboard)</h3>
            <span class="text-[11px] font-mono text-slate-400">7 Managers Cashed • $140 Total</span>
          </div>
          <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-2.5">
{chr(10).join(summary_cards)}
          </div>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="px-4 py-3 border-b border-slate-800 flex items-center justify-between">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Complete Week 1 – Week 14 Bounty Ledger</h3>
            <span class="text-xs text-emerald-400 font-mono font-bold">14 of 14 Final</span>
          </div>
          <div class="overflow-x-auto">
            <table class="w-full text-xs">
              <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
                <tr>
                  <th class="py-2.5 px-3 text-left">Week</th>
                  <th class="py-2.5 px-3 text-left">Bounty Category</th>
                  <th class="py-2.5 px-3 text-left">Winner</th>
                  <th class="py-2.5 px-3 text-left hidden sm:table-cell">Winning Performance</th>
                  <th class="py-2.5 px-3 text-right">Payout</th>
                </tr>
              </thead>
              <tbody>
{chr(10).join(ledger_rows)}
              </tbody>
            </table>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 3: 5K TOILET BOWL FINALS — ROBERT vs ALEX (PEDRO & ERIC SAFE!)
# -------------------------------------------------------------
slide_3 = """      <!-- SLIDE 3: 5K TOILET BOWL FINALS -->
      <section id="wk15-slide-3" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-red-950/90 via-slate-900 to-orange-950/70 border-2 border-red-500/70 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-red-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              🚨 WEEK 16 TOILET BOWL FINALS • PEDRO &amp; ERIC ARE SAFE!
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🍻 5K Finals: #7 Robert vs #8 Alex!</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">SHOCK OF THE SEASON! Pedro upset Robert (105.90–100.38) and Eric edged Alex by 0.44 pts—so ROBERT or ALEX runs the 5K!</p>
          </div>
          <span class="text-xs bg-red-600 text-white font-mono font-black px-3 py-1 rounded-lg">LOSER RUNS 5K!</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="bg-slate-900 border-2 border-red-600/70 rounded-2xl p-5 shadow-xl space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-black uppercase bg-red-600 text-white px-2.5 py-0.5 rounded">🏃 5K ELIMINATION MATCHUP</span>
              <span class="text-sm font-mono font-bold text-red-400">WEEK 16 FINALS</span>
            </div>
            <h3 class="text-xl font-black text-white">Robert vs Alex <span class="text-red-400 text-sm font-semibold">(Loser Pays Open Bar!)</span></h3>
            <p class="text-xs text-slate-300 leading-relaxed">
              From defending FFUC Champion to one loss away from running a 5K while all 9 league mates drink on his tab! Robert fell to #10 Pedro by 5.52 points, while Alex suffered a brutal 0.44-point loss to Eric. Everything comes down to Week 16: the winner escapes cleanly, and the loser is crowned OFFICIAL 2026 LAST PLACE!
            </p>
            <div class="p-3.5 rounded-xl bg-emerald-950/30 border border-emerald-500/40 text-xs space-y-1">
              <div class="font-black text-emerald-400">✅ OFFICIALLY SAFE FROM THE 5K:</div>
              <div class="text-slate-200">• <strong>#10 Pedro</strong> (def. Robert 105.90–100.38 behind Bryce Young 30.5!)</div>
              <div class="text-slate-200">• <strong>#9 Eric</strong> (def. Alex 99.94–99.50 by 0.44 PTS behind Josh Allen 33.5!)</div>
            </div>
          </div>

          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 shadow-xl space-y-4">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">🚽 Tale of the Tape (5K Finals)</h3>
            <div class="space-y-2.5 text-xs">
              <div class="p-3 rounded-xl bg-red-950/30 border border-red-500/40 flex items-center justify-between">
                <div><span class="font-black text-white">#7 Robert</span> <span class="text-slate-400">(Defending Champ • $10 FAAB)</span></div>
                <span class="font-mono font-bold text-red-400">Wk 15: 100.38</span>
              </div>
              <div class="p-3 rounded-xl bg-orange-950/30 border border-orange-500/40 flex items-center justify-between">
                <div><span class="font-black text-white">#8 Alex</span> <span class="text-slate-400">(Lost by 0.44 • $1 FAAB)</span></div>
                <span class="font-mono font-bold text-orange-400">Wk 15: 99.50</span>
              </div>
            </div>
            <button onclick="switchPortalTab('bartab')" class="w-full py-2.5 rounded-xl bg-amber-500 hover:bg-amber-400 text-slate-950 font-extrabold text-xs transition shadow">
              🍻 Simulate Robert's or Alex's 5K Bar Tab ➔
            </button>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 4: FINAL REGULAR SEASON LUCK INDEX (REFERENCE)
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

slide_4 = f"""      <!-- SLIDE 4: SEASON LUCK INDEX -->
      <section id="wk15-slide-4" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-purple-950/80 via-slate-900 to-fuchsia-950/60 border border-purple-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-purple-500 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              2026 REGULAR SEASON ALL-PLAY AUDIT • WEEKS 1–14
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🍀 2026 Season Luck Index</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">THE CURSED TEAMS ARE STRIKING BACK! Both #1 All-Play Herrador (-1.89 luck) and #3 All-Play Franky (-2.56 luck) stormed into the Semifinals!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-purple-500/30 text-purple-300 font-mono font-bold px-3 py-1 rounded-lg">Top 4 All-Play = Final 4!</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="overflow-x-auto">
            <table class="w-full text-xs">
              <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
                <tr>
                  <th class="py-2.5 px-3 text-left">Manager</th>
                  <th class="py-2.5 px-3 text-center">Reg Season</th>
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
# SLIDE 5: FINAL FOUR POWER RANKINGS
# -------------------------------------------------------------
final_four = [
    ("#1", "Herrador", "Brock To The Future", "#4 Seed • 160.26 in Rd 1", "Hottest juggernaut left in FFUC! Dropped 160.26 in Quarterfinal #1, owns the #1 PF (1,836.92), #1 All-Play (80-46), and $19 FAAB—more than the other 3 semifinalists combined!", "text-amber-400", "🔥 TITLE FAVORITE"),
    ("#2", "iRob", "Njigbas in Paris", "#2 Seed • 136.58 on Bye", "Looked razor-sharp even on a Bye (136.58) and leads the $45 Pick-Em race (149.0). Huge heavyweight Semifinal clash against Herrador!", "text-emerald-400", "🏆 CONTENDER"),
    ("#3", "Arnulfo", "MyDakMakesHerWaddle", "#1 Seed • 95.86 on Bye", "Got the quiet 95.86 week out of his system during the Bye! Now healthy and rested as the 11-3 #1 seed facing #6 Franky.", "text-emerald-400", "🏆 CONTENDER"),
    ("#4", "Franky", "CULT OF THE LAMB", "#6 Seed • 132.24 in Rd 1", "Dangerous sleeper who crushed #3 Mark by 38 behind Caleb Williams (32.0)! Don't sleep on a 1,802-PF #6 seed facing Arnulfo.", "text-cyan-400", "⚡ GIANT SLAYER"),
]
ff_cards = "\n".join([f"""          <div class="bg-slate-900 border border-slate-800 rounded-xl p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div class="flex items-start gap-3">
              <span class="w-9 h-9 rounded-lg bg-slate-950 border border-amber-500/40 flex items-center justify-center font-mono font-black text-amber-400 flex-shrink-0">{rk}</span>
              <div>
                <div class="flex flex-wrap items-center gap-2">
                  <h3 class="font-black text-white text-sm">{team} <span class="text-slate-400 font-semibold">({mgr})</span></h3>
                  <span class="text-[10px] font-mono font-bold {col}">{tag}</span>
                </div>
                <p class="text-xs text-slate-300 mt-1 leading-relaxed">{blurb}</p>
              </div>
            </div>
            <div class="text-xs font-mono text-amber-300 font-bold sm:text-right flex-shrink-0">{sub}</div>
          </div>""" for rk, mgr, team, sub, blurb, col, tag in final_four])

slide_5 = f"""      <!-- SLIDE 5: FINAL FOUR POWER RANKINGS -->
      <section id="wk15-slide-5" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-950/70 via-slate-900 to-orange-950/50 border border-amber-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              FINAL FOUR POWER INDEX • SEMIFINALS WEEK
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">📈 Final Four Power Rankings</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Remarkably, the Top 4 teams in Regular Season All-Play (Herrador, Arnulfo, Franky, iRob) ARE our Final Four!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-amber-500/30 text-amber-400 font-mono font-bold px-3 py-1 rounded-lg">4 Teams Left</span>
        </div>

        <div class="space-y-3">
{ff_cards}
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 6: PLAYOFF FAAB WAR CHESTS & WAIVER RECEIPTS
# -------------------------------------------------------------
faab_sorted = sorted(standings, key=lambda x: x["faab_remaining"], reverse=True)
faab_bars = []
for s in faab_sorted:
    rem = s["faab_remaining"]
    bar_color = "bg-emerald-500" if rem >= 15 else ("bg-amber-500" if rem >= 3 else "bg-red-500")
    tag = "🏆" if s["manager_name"] in ("Arnulfo", "iRob", "Herrador", "Franky") else ("🚽" if s["manager_name"] in ("Robert", "Alex") else "")
    faab_bars.append(f"""              <div class="space-y-1">
                <div class="flex justify-between text-xs font-mono">
                  <span class="font-bold text-white">{tag} {s['manager_name']} <span class="text-slate-500 font-normal">({s['team_name']})</span></span>
                  <span class="font-bold {'text-red-400' if rem == 0 else 'text-emerald-400'}">${rem} / $100</span>
                </div>
                <div class="w-full bg-slate-950 rounded-full h-2 border border-slate-800 overflow-hidden">
                  <div class="{bar_color} h-full rounded-full" style="width: {rem}%"></div>
                </div>
              </div>""")

slide_6 = f"""      <!-- SLIDE 6: PLAYOFF FAAB WAR CHESTS -->
      <section id="wk15-slide-6" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/70 via-slate-900 to-cyan-950/60 border border-emerald-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-emerald-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              SEMIFINALS WAIVER WIRE • REMAINING WAR CHESTS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💰 Playoff FAAB War Chests &amp; Receipts</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Among Final Four teams (🏆), Herrador ($19) completely owns the waiver wire over Arnulfo ($3), iRob ($0), and Franky ($0)!</p>
          </div>
          <span class="text-xs bg-slate-950 border border-emerald-500/30 text-emerald-400 font-mono font-bold px-3 py-1 rounded-lg">27 Playoff Moves</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-3 shadow-xl">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Remaining FAAB (🏆 Final 4 • 🚽 5K Finals)</h3>
{chr(10).join(faab_bars)}
          </div>

          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-3 shadow-xl">
            <h3 class="text-sm font-extrabold text-white uppercase tracking-wider">Week 15–16 Playoff Waiver Receipts</h3>
            <div class="space-y-2.5 text-xs">
              <div class="p-3 rounded-xl bg-slate-950 border border-red-500/30">
                <div class="flex justify-between font-bold text-white"><span>Robert • Harrison Wallace ($23) &amp; Quentin Johnston ($22)</span><span class="text-red-400 font-mono">$45 SPENT</span></div>
                <p class="text-slate-400 mt-0.5">Robert burned $45 FAAB in Round 1 and STILL got upset by Pedro—now has $10 left for the 5K Finals vs Alex ($1)!</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-cyan-500/30">
                <div class="flex justify-between font-bold text-white"><span>Herrador • New Orleans DEF</span><span class="text-cyan-400 font-mono">$10 FAAB</span></div>
                <p class="text-slate-400 mt-0.5">Dropped Jayden Daniels and still holds $19—complete waiver control for the Semifinals &amp; Finals!</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-amber-500/30">
                <div class="flex justify-between font-bold text-white"><span>iRob • Denver DEF</span><span class="text-amber-400 font-mono">$6 (EMPTY)</span></div>
                <p class="text-slate-400 mt-0.5">Spent his final $6 on the Broncos defense for his Week 16 Semifinal vs Herrador.</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="flex justify-between font-bold text-white"><span>Alex • Brian Robinson</span><span class="text-slate-300 font-mono">$7 FAAB</span></div>
                <p class="text-slate-400 mt-0.5">Leaves Alex with $1 entering the 5K Finals against Robert ($10).</p>
              </div>
            </div>
          </div>
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 7: $45 NFL PICK-EM LEADERBOARD (THROUGH WEEK 15 — 3 WKS LEFT!)
# -------------------------------------------------------------
pickem_rows = []
for idx, p in enumerate(pickem_data, 1):
    hi = "bg-amber-950/40 border-l-2 border-amber-400" if idx == 1 else ""
    w15_badge = f'<span class="text-emerald-400 font-black">+{p["w15"]:.0f} 🔥</span>' if p["w15"] >= 11 else f'+{p["w15"]:.0f}'
    gap = '<span class="px-2 py-0.5 rounded bg-amber-500 text-slate-950 font-black text-[10px]">LEADER</span>' if idx == 1 else f"-{pickem_data[0]['total15'] - p['total15']:.0f}"
    pickem_rows.append(f"""                <tr class="border-b border-slate-800/60 {hi}">
                  <td class="py-2.5 px-3 font-mono font-black text-amber-400">#{idx}</td>
                  <td class="py-2.5 px-3 font-bold text-white">{p['manager']} <span class="text-slate-500 font-normal text-[11px]">({p['username']})</span></td>
                  <td class="py-2.5 px-3 font-mono text-center text-slate-300">{w15_badge}</td>
                  <td class="py-2.5 px-3 font-mono font-black text-amber-400 text-right">{p['total15']:.1f}</td>
                  <td class="py-2.5 px-3 font-mono text-right text-slate-400">{gap}</td>
                </tr>""")

slide_7 = f"""      <!-- SLIDE 7: $45 PICK-EM LEADERBOARD (THROUGH WEEK 15) -->
      <section id="wk15-slide-7" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/25 via-slate-900 to-yellow-500/15 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              $45 NFL PICK-EM RACE • THROUGH WEEK 15 (3 NFL WEEKS LEFT!)
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🎯 $45 Pick-Em Leaderboard: iRob Leads (149.0)</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">iRob holds a 4-point lead over Herrador &amp; Robert (145.0), while Joey drops a Week 15 high 11 picks! Runs through NFL Week 18.</p>
          </div>
          <span class="text-xs bg-slate-950 border border-amber-500/40 text-amber-400 font-mono font-black px-3 py-1 rounded-lg">3 NFL Weeks Left</span>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <table class="w-full text-xs">
            <thead class="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px]">
              <tr>
                <th class="py-2.5 px-3 text-left">Rank</th>
                <th class="py-2.5 px-3 text-left">Manager</th>
                <th class="py-2.5 px-3 text-center">Wk 15</th>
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
# SLIDE 8: WEEK 15 PLAYOFF ROUND 1 & TOILET BOWL SCOREBOARD
# -------------------------------------------------------------
matchup_labels = {
    1: "🏆 QUARTERFINAL #1 • #4 vs #5",
    2: "🏆 QUARTERFINAL #2 • #3 vs #6 UPSET!",
    4: "🚽 TOILET BOWL RD 1 • PEDRO ESCAPES 5K!",
    5: "🚽 TOILET BOWL RD 1 • 0.44-PT THRILLER!",
}
matchup_cards = []
for m in w15_results:
    w, l = m["winner"], m["loser"]
    w_top = sorted([(get_player_label(pid)[0], pts) for pid, pts in zip(w["starters"], w["starters_points"])], key=lambda x: x[1], reverse=True)[:3]
    l_top = sorted([(get_player_label(pid)[0], pts) for pid, pts in zip(l["starters"], l["starters_points"])], key=lambda x: x[1], reverse=True)[:3]
    tag = matchup_labels.get(m["matchup_id"], "⚔️ PLAYOFF FINAL")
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

slide_8 = f"""      <!-- SLIDE 8: WEEK 15 PLAYOFF ROUND 1 SCOREBOARD -->
      <section id="wk15-slide-8" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-slate-900 via-indigo-950/60 to-slate-900 border border-indigo-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-indigo-500 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              OFFICIAL BOX SCORES • PLAYOFF &amp; TOILET BOWL ROUND 1
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">⚔️ Week 15 Playoff Scoreboard</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Herrador (160.26) &amp; Franky (132.24) advance • Pedro &amp; Eric escape the 5K! (Bye scores: iRob 136.58, Arnulfo 95.86)</p>
          </div>
        </div>

        <div class="space-y-3">
{chr(10).join(matchup_cards)}
        </div>
      </section>"""

# -------------------------------------------------------------
# SLIDE 9: WEEK 16 SEMIFINALS & 5K FINALS GAMEDAY HUB
# -------------------------------------------------------------
slide_9 = """      <!-- SLIDE 9: WEEK 16 SEMIFINALS GAMEDAY HUB -->
      <section id="wk15-slide-9" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/25 via-slate-900 to-red-500/20 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WIN OR GO HOME • WEEK 16 SEMIFINALS &amp; 5K FINALS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">⚡ Week 16 Semifinals Gameday Hub</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Two tickets to the 2026 FFUC Championship on the line—and one ticket to the 5K Open Bar Punishment!</p>
          </div>
          <span class="text-xs bg-emerald-500 text-slate-950 font-mono font-black px-3 py-1 rounded-lg">PLAYOFFS ROUND 2</span>
        </div>

        <div class="space-y-3">
          <div class="bg-slate-900 border-2 border-amber-500/60 rounded-2xl p-5 shadow-xl space-y-2">
            <span class="px-2.5 py-0.5 rounded bg-amber-500 text-slate-950 font-mono text-[10px] font-black">🔥 SEMIFINAL #1 • #1 ARNULFO vs #6 FRANKY</span>
            <p class="text-xs text-slate-300 leading-relaxed">
              The 11-3 #1 seed returns off the Bye against the hottest giant-slayer in the bracket! Franky already knocked out #3 Mark behind Caleb Williams (32.0) and has 1,802.26 regular-season PF—can Arnulfo's Jahmyr Gibbs &amp; Dak Prescott firepower punch his ticket to the Championship?
            </p>
          </div>

          <div class="bg-slate-900 border-2 border-cyan-500/50 rounded-2xl p-5 shadow-xl space-y-2">
            <span class="px-2.5 py-0.5 rounded bg-cyan-500 text-slate-950 font-mono text-[10px] font-black">⚔️ SEMIFINAL #2 • #2 iROB vs #4 HERRADOR</span>
            <p class="text-xs text-slate-300 leading-relaxed">
              Clash of the Titans! #2 iRob (10-4, 1,805.00 PF, Jaxon Smith-Njigba + Joe Burrow) collides with #1-scoring Herrador (1,836.92 PF, 160.26 in Round 1)! Both rosters are built to drop 150+—expect fireworks!
            </p>
          </div>

          <div class="bg-red-950/30 border-2 border-red-500/70 rounded-2xl p-5 shadow-xl space-y-2">
            <span class="px-2.5 py-0.5 rounded bg-red-600 text-white font-mono text-[10px] font-black">🚽 TOILET BOWL FINALS • #7 ROBERT vs #8 ALEX (5K STAKES!)</span>
            <p class="text-xs text-red-100 leading-relaxed">
              THE HIGHEST-STAKES CONSOLATION GAME OF THE YEAR! Defending champion Robert vs Alex—after Pedro &amp; Eric both escaped in Round 1, the loser of this Week 16 showdown officially finishes 10th place and must run the 5K while all 9 league mates drink on his tab!
            </p>
          </div>
        </div>
      </section>"""

# Assemble Deck 15 HTML (10 slides)
deck_wk15_html = f"""    <!-- ========================================== -->
    <!-- DECK 15: WEEK 15 PLAYOFFS & SEMIS (ACTIVE) -->
    <!-- ========================================== -->
    <div id="deck-wk15">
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
    '<strong id="portalLastUpdated">Dec 26, 2026 • 12:00 PM CST</strong>',
    html
)
html = re.sub(
    r'<strong class="text-slate-200" id="portalSyncedTime">.*?</strong>',
    '<strong class="text-slate-200" id="portalSyncedTime">Dec 26, 2026 • 12:00 PM CST (Semifinals &amp; 5K Finals Edition)</strong>',
    html
)

# C. Update Archive Selector Dropdown
archive_select_pattern = r'<select id="(?:seasonArchive|archiveSelect)" onchange="handleArchiveSelect\(this\.value\)".*?</select>'
new_archive_select = """<select id="seasonArchive" onchange="handleArchiveSelect(this.value)" class="bg-slate-950 border border-slate-700 text-amber-400 text-xs font-bold py-1.5 px-3 rounded-lg focus:outline-none focus:border-amber-500 cursor-pointer shadow-sm">
            <option value="wk15" selected>🏆 Week 15 Playoff Recap &amp; Semifinals (Active)</option>
            <option value="wk14">📅 Week 14 Finale &amp; Playoff Kickoff (Archive)</option>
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
            <option value="locked" disabled>🔒 Week 16: Semifinals &amp; 5K Finals (Live)</option>
          </select>"""
html, n_sel = re.subn(archive_select_pattern, new_archive_select, html, count=1, flags=re.DOTALL)
print(f"Updated archive selector: {n_sel}")

# D. Update Ticker Text
ticker_segment = """<span>🚨 <strong>PEDRO ESCAPED THE 5K!</strong> <span class="text-emerald-400 font-bold">#10 Pedro (105.90)</span> upsets defending champ <span class="text-red-400 font-bold">#7 Robert (100.38)</span>!</span><span class="text-slate-500">•</span><span>🚽 <strong>5K TOILET BOWL FINALS:</strong> <span class="text-red-400 font-bold">#7 Robert vs #8 Alex</span> (Alex lost to Eric by 0.44 PTS!) — Loser runs the 5K &amp; pays open bar!</span><span class="text-slate-500">•</span><span>🏆 <strong>WEEK 16 SEMIFINALS:</strong> <span class="text-amber-400 font-bold">#1 Arnulfo vs #6 Franky</span> &amp; <span class="text-cyan-400 font-bold">#2 iRob vs #4 Herrador</span>!</span><span class="text-slate-500">•</span><span>👑 <strong>Wk 15 High Roller:</strong> <span class="text-amber-400 font-bold">Herrador</span> drops <span class="text-emerald-400 font-bold">160.26 PTS</span> to eliminate Joey!</span><span class="text-slate-500">•</span><span>🎯 <strong>$45 Pick-Em (3 NFL Wks Left):</strong> <span class="text-amber-400 font-bold">iRob (149.0)</span> leads Herrador &amp; Robert (145.0) by 4!</span>"""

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

# E. Insert or Replace Deck 15 (and archive Deck 14)
if '<div id="deck-wk15">' in html:
    print("Replacing existing deck-wk15...")
    deck_wk15_pattern = r'<!-- ========================================== -->\s*<!-- DECK 15:.*?<div id="deck-wk15">.*?</div>\s*(?=<!-- ========================================== -->\s*<!-- DECK 14)'
    html, n_d15 = re.subn(deck_wk15_pattern, deck_wk15_html + "\n\n    ", html, count=1, flags=re.DOTALL)
    print(f"Replaced deck-wk15: {n_d15}")
elif '<div id="deck-wk14">' in html:
    print("Archiving deck-wk14 and inserting deck-wk15...")
    m_deck14 = re.search(r'(<div id="deck-wk14">.*?</div>\s*<!-- ========================================== -->\s*<!-- DECK 13)', html, re.DOTALL)
    if m_deck14:
        deck14_str = m_deck14.group(1)
        deck14_str_fixed = deck14_str.replace('id="broadcastAudio"', 'id="broadcastAudioWk14"')
        deck14_str_fixed = deck14_str_fixed.replace('id="broadcastPlayBtn"', 'id="broadcastPlayBtnWk14"')
        deck14_str_fixed = deck14_str_fixed.replace('id="playIcon"', 'id="playIconWk14"')
        deck14_str_fixed = deck14_str_fixed.replace('id="pauseIcon"', 'id="pauseIconWk14"')
        deck14_str_fixed = deck14_str_fixed.replace('id="audioPulseRing"', 'id="audioPulseRingWk14"')
        deck14_str_fixed = deck14_str_fixed.replace('id="audioWaveform"', 'id="audioWaveformWk14"')
        deck14_str_fixed = deck14_str_fixed.replace('id="audioCurrentTime"', 'id="audioCurrentTimeWk14"')
        deck14_str_fixed = deck14_str_fixed.replace('id="audioDuration"', 'id="audioDurationWk14"')
        deck14_str_fixed = deck14_str_fixed.replace('id="audioProgressBar"', 'id="audioProgressBarWk14"')
        html = html.replace(deck14_str, deck14_str_fixed)

    html = html.replace('<div id="deck-wk14">', '<div id="deck-wk14" style="display:none;">', 1)
    html = html.replace(
        '<div id="deck-wk14" style="display:none;">',
        deck_wk15_html + '\n\n    <!-- ========================================== -->\n    <!-- DECK 14: WEEK 14 FINALE & PLAYOFFS (ARCHIVED) -->\n    <!-- ========================================== -->\n    <div id="deck-wk14" style="display:none;">',
        1
    )

# F. Update default currentEdition to wk15
html, n_ed = re.subn(r"let currentEdition = 'wk\d+';", "let currentEdition = 'wk15';", html, count=1)
print(f"Updated currentEdition: {n_ed}")

# G. Update copySleeperBlast for Semifinals Week!
old_blast_pattern = r'function copySleeperBlast\(\) \{.*?(?=function switchVoice)'
new_blast_func = """function copySleeperBlast() {
      const blast = `🏆 F.F.U.C. SEMIFINALS WEEK & 5K FINALS REPORT IS LIVE! 🏆

🚨 SHOCK OF THE SEASON — PEDRO ESCAPED THE 5K!
• #10 Pedro (105.90) upset defending champ #7 Robert (100.38) behind Bryce Young (30.5)!
• #9 Eric (99.94) edged #8 Alex (99.50) by 0.44 PTS! Both Pedro & Eric are 100% SAFE!
• 🚽 WEEK 16 5K TOILET BOWL FINALS: #7 Robert vs #8 Alex — LOSER RUNS THE 5K & PAYS THE OPEN BAR!

⚔️ WEEK 16 CHAMPIONSHIP SEMIFINALS (RESEEDED):
• SEMIFINAL #1: #1 Arnulfo (11-3) vs #6 Franky (upset #3 Mark 132.24–94.28!)
• SEMIFINAL #2: #2 iRob (10-4) vs #4 Herrador (Wk 15 High Roller: 160.26 PTS over Joey!)

🎯 $45 NFL PICK-EM RACE (3 NFL WEEKS LEFT!):
• iRob (149.0) leads Herrador & Robert (145.0) by 4, with Arnulfo at 144.0!

🎙️ Semifinals audio broadcast, full bracket, & 5K Finals breakdown live now:
👉 https://ffucleague.com`;

      const onCopied = () => {
        const txt = document.getElementById('sleeperBtnText');
        if (txt) {
          const orig = txt.innerText;
          txt.innerText = 'Copied!';
          setTimeout(() => { txt.innerText = orig; }, 2500);
        }
        showPortalToast('✅ Semifinals Week Blast copied to clipboard!');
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

print("🎉 Successfully built and injected Week 15 Playoff Recap & Semifinals Deck into index.html!")
