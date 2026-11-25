import re, json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_PATH = os.path.join(BASE_DIR, "index.html")

print("Reading index.html...")
with open(INDEX_PATH, "r", encoding="utf-8") as f:
    html = f.read()

# -------------------------------------------------------------
# 1. NEW NAV PILLS (11 SLIDES FOR WEEK 11)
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
        <button onclick="goToSlide(10)" class="nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white">11. ⚡ Wk 12 Gameday Hub</button>
      </nav>"""

print("Preparing slide content for Deck 11...")

# SLIDE 0: HARDWARE & ROASTS
slide_0 = """      <!-- SLIDE 0: HARDWARE & ROASTS -->
      <section id="wk11-slide-0" class="slide active space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/20 via-slate-900 to-yellow-500/10 border border-amber-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              OFFICIAL WEEK 11 AWARDS • F.F.U.C. HONORS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🏆 Hardware & Weekly Roasts</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Week 11 142-pt High Roller crown, $10 WR shootout bounty, heartbreaking 118-pt bad beat, and cellar shock.</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-900 border border-amber-500/30 text-amber-400 font-mono font-bold px-3 py-1 rounded-lg">Home Stretch (11 of 14 Weeks)</span>
          </div>
        </div>

        <!-- FFUC AI BROADCAST PLAYER (NATURAL MALE ANNOUNCER VOICE) -->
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
                    <span id="audioPulseRing" class="w-1.5 h-1.5 rounded-full bg-indigo-400"></span>
                    FFUC Radio Network • Week 11
                  </span>
                  <span class="text-[10px] font-mono text-slate-400 hidden sm:inline">AllTalk XTTSv2 Neural Voice</span>
                </div>
                <h3 id="broadcastTitleText" class="text-base sm:text-lg font-black text-white mt-0.5 tracking-tight">Week 11 Official Broadcast: Arnulfo Detonates for 1st Place & CeeDee Lamb's Bounty</h3>
                <p id="broadcastDescText" class="text-xs text-slate-300">Fast-paced 60-second audio recap of Week 11 showdowns, wide receiver shootout, and the furious playoff hunt.</p>
              </div>
            </div>

            <!-- Progress & Controls -->
            <div class="flex items-center gap-3 w-full md:w-64 flex-shrink-0">
              <div class="flex-1 bg-slate-950/80 rounded-full h-2 overflow-hidden border border-slate-800">
                <div id="audioProgressBar" class="bg-gradient-to-r from-amber-500 to-indigo-500 h-full w-0 transition-all duration-200"></div>
              </div>
              <span id="audioCurrentTime" class="text-xs font-mono text-slate-400 font-bold min-w-[32px]">0:00</span>
              <span class="text-xs text-slate-600 font-mono">/</span>
              <span id="audioDuration" class="text-xs font-mono text-slate-400 font-bold min-w-[32px]">1:00</span>
            </div>
          </div>

          <!-- Bottom Audio Details -->
          <div class="mt-3 pt-2.5 border-t border-slate-800/60 flex items-center justify-between text-xs text-slate-400">
            <div class="flex items-center gap-2">
              <span class="text-amber-400 font-bold">🎙️ Lead Anchor:</span>
              <span>Sports Radio Host (Voice: male_01.wav)</span>
            </div>
            <div class="flex items-center gap-3">
              <div class="flex items-center gap-1" id="audioWaveform">
                <span class="w-1 h-2 bg-indigo-500/40 rounded-full"></span>
                <span class="w-1 h-3 bg-indigo-500/40 rounded-full"></span>
                <span class="w-1 h-4 bg-indigo-500/40 rounded-full"></span>
                <span class="w-1 h-2 bg-indigo-500/40 rounded-full"></span>
              </div>
              <span class="text-[10px] text-slate-500 font-mono">Natural Voice Broadcast • Click to stream</span>
            </div>
          </div>
          <!-- Audio Element -->
          <audio id="broadcastAudio" src="assets/audio/wk11_recap.mp3" preload="metadata" ontimeupdate="updateBroadcastProgress()" onended="onBroadcastAudioEnded()"></audio>
        </div>

        <!-- AWARDS GRID -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Award 1: High Roller Champion (Arnulfo) -->
          <div class="bg-gradient-to-br from-amber-950/40 via-slate-900 to-slate-900 border-2 border-amber-500/60 rounded-2xl p-5 shadow-2xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-amber-500 text-slate-950 px-2.5 py-0.5 rounded">👑 Week 11 High Roller Champion</span>
              <span class="text-xl font-athletic font-bold text-amber-400">142.50 PTS</span>
            </div>
            <h3 class="text-xl font-black text-white">MyDakMakesHerWaddle <span class="text-amber-400 text-sm font-semibold">(Arnulfo)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              WALL STREET CHEST THUMP! Arnulfo mounts an absolute scoring clinic in Week 11, detonating for 142.50 points to seize the High Roller crown and blowout Pedro 142.50 to 118.04! Powered by Dak Prescott (30.50), Saquon Barkley (28.30), Chase McLaughlin (15.00), Amon-Ra St. Brown (14.80), and George Kittle (12.40), Arnulfo captures his second High Roller crown and ties iRob atop the standings at 8-3!
            </p>
            <!-- FaceFusion AI High Roller Video / GIF -->
            <div class="mt-3 relative rounded-xl overflow-hidden border border-amber-500/40 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/arnulfo_high_roller.gif">
                <source src="assets/video/arnulfo_high_roller.mp4" type="video/mp4">
                <img src="assets/video/arnulfo_high_roller.gif" alt="Arnulfo High Roller Chest Thump" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">Week 11 High Score: 142.50 PTS</span>
              <span class="text-amber-400 font-bold font-mono">Scoring Crown • 8-3 Record (Co-#1)</span>
            </div>
          </div>

          <!-- Award 2: $10 Bounty Winner (Highest Scoring WR) -->
          <div class="bg-gradient-to-br from-emerald-950/40 via-slate-900 to-slate-900 border-2 border-emerald-500/50 rounded-2xl p-5 shadow-xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-emerald-500 text-slate-950 px-2.5 py-0.5 rounded">⚡ $10 Weekly Bounty: Highest Scoring WR</span>
              <span class="text-xl font-athletic font-bold text-emerald-400">24.70 PTS (CeeDee Lamb)</span>
            </div>
            <h3 class="text-xl font-black text-white">CULT OF THE LAMB <span class="text-emerald-400 text-sm font-semibold">(Franky)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              LAMB SLAUGHTER! Franky collects the Week 11 $10 cash bounty behind CeeDee Lamb's electrifying 24.70-point clinic! Lamb carried Franky's high-octane offense, narrowly edging out George Pickens (20.30), Mike Evans (19.90), DJ Moore (19.10), and Jameson Williams (17.30) to pocket the bounty and maintain the #1 scoring offense across the entire league!
            </p>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">CeeDee Lamb: 24.70 PTS (Top League WR)</span>
              <span class="text-emerald-400 font-bold font-mono">Franky: $10 Direct Bounty</span>
            </div>
          </div>

          <!-- Award 3: Heartbreak Bad Beat (Franky) -->
          <div class="bg-gradient-to-br from-rose-950/40 via-slate-900 to-slate-900 border border-rose-500/40 rounded-2xl p-5 shadow-xl">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-bold uppercase tracking-wider bg-rose-950 text-rose-300 border border-rose-800 px-2.5 py-0.5 rounded">💔 Heartbreak of the Week</span>
              <span class="text-lg font-athletic font-bold text-rose-400">118.44 PTS (L)</span>
            </div>
            <h3 class="text-xl font-black text-white">CULT OF THE LAMB <span class="text-rose-400 text-sm font-semibold">(Franky)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              UNPARALLELED SCHEDULE ROBBERY! In the official Game of the Week against #1 seed iRob, Franky put up 118.44 points—the highest losing score of Week 11—behind CeeDee Lamb (24.70), Justin Jefferson (17.80), and Breece Hall (16.20). But Franky ran headfirst into iRob's 135.70 scoring freight train, suffering a cruel 17.26-point defeat to fall to 5-6 despite having the #1 scoring offense in FFUC (1,450.84 PF)!
            </p>
            <!-- FaceFusion AI Heartbreak Video -->
            <div class="mt-3 relative rounded-xl overflow-hidden border border-rose-500/40 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/franky_heartbreak.gif">
                <source src="assets/video/franky_heartbreak.mp4" type="video/mp4">
                <img src="assets/video/franky_heartbreak.gif" alt="Franky Homelander Stress Heartbreak" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-slate-400 font-mono">Defeated by: iRob (135.70 PTS)</span>
              <span class="text-rose-400 font-bold font-mono">Highest Losing Score • #1 PF in League (5-6)</span>
            </div>
          </div>

          <!-- Award 4: 5K Toilet Runner: Cellar Shock (Alex) -->
          <div class="bg-gradient-to-br from-red-950/40 via-slate-900 to-slate-900 border-2 border-red-600/70 rounded-2xl p-5 shadow-2xl relative overflow-hidden">
            <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
              <span class="text-xs font-mono font-black uppercase tracking-wider bg-red-600 text-white px-2.5 py-0.5 rounded shadow">🚽 5K Toilet Runner: Low Score of Week</span>
              <span class="text-lg font-athletic font-bold text-red-400">81.90 PTS (-1.46)</span>
            </div>
            <h3 class="text-xl font-black text-white">League Median Advocate 🗳 <span class="text-red-400 text-sm font-semibold">(Alex)</span></h3>
            <p class="text-xs text-slate-300 mt-2 leading-relaxed">
              CRUEL 1.46-POINT HEARTBREAKER: Alex went ice-cold in Week 11, posting a league-low 81.90 points in an agonizing 83.36 to 81.90 loss to defending champion Robert. Despite Bijan Robinson (16.80) and Nico Collins (13.70), duds across his roster drop Alex to 4-7 and earn this week's 5K Toilet Sprint! Meanwhile, Pedro's loss keeps Pedro anchored in the season cellar at 1,044.18 PF.
            </p>
            <!-- 5K Runner Video -->
            <div class="mt-3 relative rounded-xl overflow-hidden border border-red-500/50 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
              <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/alex_toilet_runner.gif">
                <source src="assets/video/alex_toilet_runner.mp4" type="video/mp4">
                <img src="assets/video/alex_toilet_runner.gif" alt="Alex 5K Toilet Runner Meme" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
              </video>
            </div>
            <div class="mt-3.5 pt-3 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-red-400 font-mono font-bold">Week 11 Low Score: 81.90 PTS</span>
              <span class="text-red-400 font-bold font-mono">Record: 4-7 • Lost by 1.46 PTS</span>
            </div>
          </div>
        </div>
      </section>"""

# SLIDE 1: STATE OF THE UNION & STANDINGS
slide_1 = """      <!-- SLIDE 1: STATE OF THE UNION -->
      <section id="wk11-slide-1" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-blue-950/80 via-slate-900 to-indigo-950/80 border border-blue-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-blue-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WEEK 11 LEAGUE AUDIT • COMMISSIONER'S DESK
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🏛️ State of the Union: Week 11</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">iRob and Arnulfo locked in an 8-3 deadlock atop the league, Mark takes 3rd alone at 7-4, and the 5-6 wildcard logjam intensifies.</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-950 border border-slate-700 text-blue-400 font-mono font-bold px-3 py-1 rounded-lg">11 of 14 Complete (79%)</span>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <div class="bg-slate-900 border border-emerald-500/30 rounded-xl p-4 shadow-lg">
            <span class="text-[10px] font-mono font-bold uppercase tracking-wider text-emerald-400">👑 iRob & Arnulfo Deadlocked (8-3)</span>
            <div class="text-base font-bold text-white mt-1">Dual Titans at the Summit</div>
            <p class="text-xs text-slate-300 mt-1 leading-relaxed">
              iRob passed a critical test knocking off Franky 135.70 to 118.44 (1,437.56 PF, #1 seed). Arnulfo matched him with a 142.50 High Roller clinic over Pedro (1,356.66 PF). They are tied for the #1 seed with 3 weeks remaining!
            </p>
          </div>

          <div class="bg-slate-900 border border-blue-500/30 rounded-xl p-4 shadow-lg">
            <span class="text-[10px] font-mono font-bold uppercase tracking-wider text-blue-400">🎯 Mark Bounces Back to 3rd (7-4)</span>
            <div class="text-base font-bold text-white mt-1">Playoff Seeds Within Reach</div>
            <p class="text-xs text-slate-300 mt-1 leading-relaxed">
              Mark bounced back with authority, pulverizing Joey 124.46 to 88.10 behind Patrick Mahomes (24.96) to seize sole possession of 3rd place (1,344.72 PF). Joey stays in 4th at 6-5 (1,329.52 PF).
            </p>
          </div>

          <div class="bg-slate-900 border border-rose-500/30 rounded-xl p-4 shadow-lg">
            <span class="text-[10px] font-mono font-bold uppercase tracking-wider text-rose-400">🔥 5-6 Three-Way Dogfight</span>
            <div class="text-base font-bold text-white mt-1">Wildcard & Relegation Chaos</div>
            <p class="text-xs text-slate-300 mt-1 leading-relaxed">
              Franky leads the league in scoring (1,450.84 PF) but is tied at 5-6 with Herrador (1,396.08 PF) and Eric (1,239.68 PF). Alex (1,339.70 PF) and Robert (1,295.44 PF) cling to survival at 4-7!
            </p>
          </div>
        </div>

        <!-- Standings Table -->
        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="p-3 border-b border-slate-800 flex justify-between items-center bg-slate-950/60 text-xs">
            <span class="font-bold uppercase tracking-wider text-slate-300">Official Sleeper Standings Through Week 11</span>
            <span class="font-mono text-blue-400 font-bold">14-Week Regular Season</span>
          </div>
          <div class="divide-y divide-slate-800/80 text-xs font-mono">
            <div class="p-2.5 flex items-center justify-between bg-emerald-950/30">
              <span class="w-8 font-bold text-emerald-400">1</span>
              <span class="flex-1 font-bold text-white">Njigbas in Paris (iRob) <span class="text-emerald-400 font-bold text-[10px]">👑 #1 Seed</span></span>
              <span class="w-16 text-center text-emerald-400 font-bold">8-3</span>
              <span class="w-20 text-right text-emerald-400 font-bold">1437.56 PF</span>
              <span class="w-20 text-right text-slate-500">1321.90 PA</span>
              <span class="w-16 text-right text-amber-400 font-bold">$34</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-emerald-950/20">
              <span class="w-8 font-bold text-emerald-400">2</span>
              <span class="flex-1 font-bold text-white">MyDakMakesHerWaddle (Arnulfo) <span class="text-amber-400 font-bold text-[10px]">👑 142.50 High Roller</span></span>
              <span class="w-16 text-center text-emerald-400 font-bold">8-3</span>
              <span class="w-20 text-right text-slate-200 font-bold">1356.66 PF</span>
              <span class="w-20 text-right text-slate-500">1319.22 PA</span>
              <span class="w-16 text-right text-amber-400 font-bold">$3</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-blue-950/20">
              <span class="w-8 font-bold text-blue-400">3</span>
              <span class="flex-1 font-bold text-white">CountryRoads,Take Mahomes (Mark)</span>
              <span class="w-16 text-center text-blue-400 font-bold">7-4</span>
              <span class="w-20 text-right text-slate-300">1344.72 PF</span>
              <span class="w-20 text-right text-slate-500">1227.40 PA</span>
              <span class="w-16 text-right text-amber-400 font-bold">$31</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-blue-950/15">
              <span class="w-8 font-bold text-blue-400">4</span>
              <span class="flex-1 font-semibold text-slate-200">TheGreatSwagsby (Joey)</span>
              <span class="w-16 text-center text-blue-400 font-bold">6-5</span>
              <span class="w-20 text-right text-slate-300">1329.52 PF</span>
              <span class="w-20 text-right text-slate-500">1265.74 PA</span>
              <span class="w-16 text-right text-amber-400 font-bold">$7</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-300">5</span>
              <span class="flex-1 text-slate-300">CULT OF THE LAMB (Franky) <span class="text-amber-400 font-bold text-[10px]">#1 PF in FFUC</span></span>
              <span class="w-16 text-center text-slate-300 font-bold">5-6</span>
              <span class="w-20 text-right text-amber-400 font-extrabold">1450.84 PF</span>
              <span class="w-20 text-right text-slate-500">1419.12 PA</span>
              <span class="w-16 text-right text-amber-400 font-bold">$1</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-300">6</span>
              <span class="flex-1 text-slate-300">Brock To The Future (Herrador)</span>
              <span class="w-16 text-center text-slate-300 font-bold">5-6</span>
              <span class="w-20 text-right text-slate-300">1396.08 PF</span>
              <span class="w-20 text-right text-slate-500">1349.76 PA</span>
              <span class="w-16 text-right text-amber-400 font-bold">$49</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-300">7</span>
              <span class="flex-1 text-slate-300">Show me dem TDs (Eric)</span>
              <span class="w-16 text-center text-slate-300 font-bold">5-6</span>
              <span class="w-20 text-right text-slate-300">1239.68 PF</span>
              <span class="w-20 text-right text-slate-500">1270.12 PA</span>
              <span class="w-16 text-right text-amber-400 font-bold">$39</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-300">8</span>
              <span class="flex-1 text-slate-300">League Median Advocate 🗳 (Alex)</span>
              <span class="w-16 text-center text-slate-300 font-bold">4-7</span>
              <span class="w-20 text-right text-slate-300">1339.70 PF</span>
              <span class="w-20 text-right text-slate-500">1393.90 PA</span>
              <span class="w-16 text-right text-amber-400 font-bold">$16</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-rose-950/20">
              <span class="w-8 font-bold text-rose-400">9</span>
              <span class="flex-1 text-slate-300">WE NOT GOIN’ BACK 2 BACK (Robert)</span>
              <span class="w-16 text-center text-rose-400 font-bold">4-7</span>
              <span class="w-20 text-right text-slate-300">1295.44 PF</span>
              <span class="w-20 text-right text-slate-500">1297.86 PA</span>
              <span class="w-16 text-right text-amber-400 font-bold">$77</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-red-950/30">
              <span class="w-8 font-bold text-red-500">10</span>
              <span class="flex-1 font-medium text-red-400">I Didn’t Hear No Bell (Pedro) <span class="text-red-500 text-[10px] font-bold">(-251.26 PF Deficit)</span></span>
              <span class="w-16 text-center text-red-500 font-bold">3-8</span>
              <span class="w-20 text-right text-red-400 font-extrabold">1044.18 PF</span>
              <span class="w-20 text-right text-slate-500">1369.36 PA</span>
              <span class="w-16 text-right text-red-500 font-black">$0</span>
            </div>
          </div>
        </div>
      </section>"""

# SLIDE 2: $10 BOUNTY BOARD
slide_2 = """      <!-- SLIDE 2: $10 BOUNTY BOARD -->
      <section id="wk11-slide-2" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/80 via-slate-900 to-green-950/80 border border-emerald-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-emerald-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WEEKLY PRIZE POOL • DIRECT CASH PAYOUTS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💵 $10 Weekly Bounty Board</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Week 11 Highest Scoring WR crowned; Week 12 Highest Scoring TE on deck.</p>
          </div>
          <div class="text-right">
            <span class="text-2xl font-black font-athletic text-emerald-400">$140.00</span>
            <div class="text-[10px] uppercase font-bold text-slate-400">Season Bounty Pot ($110 Paid)</div>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Week 11 Winner Card (Franky) -->
          <div class="bg-slate-900 border-2 border-emerald-500/50 rounded-2xl p-5 shadow-xl relative overflow-hidden">
            <div class="absolute top-0 right-0 bg-emerald-500 text-slate-950 text-xs font-extrabold px-3 py-1 rounded-bl-xl shadow">
              Bounty Collected ($10)
            </div>
            <div>
              <span class="text-xs font-mono font-bold uppercase tracking-wider text-emerald-400">Week 11 Target: Highest Scoring WR ($10)</span>
              <h3 class="text-2xl font-black text-white mt-1">Franky • 24.70 PTS (CeeDee Lamb)</h3>
              <div class="text-xs text-slate-400 mt-0.5">Franchise: <strong class="text-slate-200">CULT OF THE LAMB</strong></div>

              <div class="my-4 p-3 bg-emerald-950/40 border border-emerald-500/30 rounded-xl space-y-2">
                <div class="text-xs text-emerald-300 font-semibold">⚡ CeeDee Lamb's 24.70-Point Eruption:</div>
                <div class="text-xs text-slate-300 leading-relaxed">
                  CeeDee Lamb proved why he is the league's most dangerous wideout, exploding for 24.70 points against the Commanders! Lamb hauled in clutch receptions and a touchdown to narrowly edge out George Pickens' 20.30 and Mike Evans' 19.90, delivering Franky his second $10 bounty of the 2026 season!
                </div>
              </div>

              <!-- Top 5 Starting WRs in Week 11 -->
              <div class="space-y-1.5 text-xs font-mono">
                <div class="flex justify-between items-center bg-slate-950 p-2 rounded-lg border border-emerald-500/40">
                  <span class="font-bold text-emerald-400">1. CeeDee Lamb (Franky)</span>
                  <span class="font-black text-white">24.70 PTS (WON $10)</span>
                </div>
                <div class="flex justify-between items-center bg-slate-950/60 p-2 rounded-lg border border-slate-800">
                  <span>2. George Pickens (iRob)</span>
                  <span class="font-bold text-amber-400">20.30 PTS</span>
                </div>
                <div class="flex justify-between items-center bg-slate-950/60 p-2 rounded-lg border border-slate-800">
                  <span>3. Mike Evans (Joey)</span>
                  <span>19.90 PTS</span>
                </div>
                <div class="flex justify-between items-center bg-slate-950/60 p-2 rounded-lg border border-slate-800">
                  <span>4. DJ Moore (iRob)</span>
                  <span>19.10 PTS</span>
                </div>
                <div class="flex justify-between items-center bg-slate-950/60 p-2 rounded-lg border border-slate-800">
                  <span>5. Jameson Williams (Eric)</span>
                  <span>17.30 PTS</span>
                </div>
              </div>
            </div>
            <div class="mt-4 pt-3 border-t border-slate-800 flex justify-between text-xs text-slate-400">
              <span>Payout Method: League Safe / Direct</span>
              <span class="text-emerald-400 font-bold">$10.00 Sent to Franky</span>
            </div>
          </div>

          <!-- Season Bounty Schedule & Leaderboard -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 shadow-xl flex flex-col justify-between">
            <div>
              <span class="text-xs font-mono font-bold uppercase tracking-wider text-amber-400">2026 Bounty Master Schedule</span>
              <h3 class="text-xl font-black text-white mt-1">11 of 14 Bounties Claimed ($110.00 Paid)</h3>

              <div class="mt-3 divide-y divide-slate-800/80 text-xs font-mono">
                <div class="py-1.5 flex justify-between items-center text-slate-400">
                  <span>Wk 1: Most Points</span>
                  <span class="text-emerald-400 font-bold">Herrador (157.06) • $10</span>
                </div>
                <div class="py-1.5 flex justify-between items-center text-slate-400">
                  <span>Wk 2: Highest QB</span>
                  <span class="text-emerald-400 font-bold">Franky (Josh Allen 32.70) • $10</span>
                </div>
                <div class="py-1.5 flex justify-between items-center text-slate-400">
                  <span>Wk 3: Highest RB</span>
                  <span class="text-emerald-400 font-bold">Joey (Saquon 33.60) • $10</span>
                </div>
                <div class="py-1.5 flex justify-between items-center text-slate-400">
                  <span>Wk 4: Highest WR</span>
                  <span class="text-emerald-400 font-bold">Franky (CeeDee Lamb 29.30) • $10</span>
                </div>
                <div class="py-1.5 flex justify-between items-center text-slate-400">
                  <span>Wk 5: Highest TE</span>
                  <span class="text-emerald-400 font-bold">Mark (George Kittle 22.40) • $10</span>
                </div>
                <div class="py-1.5 flex justify-between items-center text-slate-400">
                  <span>Wk 6: Highest DEF</span>
                  <span class="text-emerald-400 font-bold">Eric (Chicago Bears 24.00) • $10</span>
                </div>
                <div class="py-1.5 flex justify-between items-center text-slate-400">
                  <span>Wk 7: Narrowest Victory</span>
                  <span class="text-emerald-400 font-bold">Arnulfo (2.98 Margin) • $10</span>
                </div>
                <div class="py-1.5 flex justify-between items-center text-slate-400">
                  <span>Wk 8: Largest Blowout</span>
                  <span class="text-emerald-400 font-bold">Mark (45.38 Margin) • $10</span>
                </div>
                <div class="py-1.5 flex justify-between items-center text-slate-400">
                  <span>Wk 9: Highest Scoring QB</span>
                  <span class="text-emerald-400 font-bold">iRob (Burrow 29.54) • $10</span>
                </div>
                <div class="py-1.5 flex justify-between items-center text-slate-400">
                  <span>Wk 10: Highest Scoring RB</span>
                  <span class="text-emerald-400 font-bold">Joey (McCaffrey 44.30) • $10</span>
                </div>
                <div class="py-1.5 flex justify-between items-center bg-emerald-950/30 px-2 rounded border border-emerald-500/30 text-white">
                  <span class="font-bold">Wk 11: Highest Scoring WR</span>
                  <span class="text-emerald-400 font-bold">Franky (Lamb 24.70) • $10</span>
                </div>
                <div class="py-1.5 flex justify-between items-center bg-amber-950/30 px-2 rounded border border-amber-500/30 text-amber-300">
                  <span class="font-bold">Wk 12: Highest Scoring TE</span>
                  <span class="text-amber-400 font-bold">🔒 Up for Grabs ($10)</span>
                </div>
                <div class="py-1.5 flex justify-between items-center text-slate-500">
                  <span>Wk 13: Highest Scoring DEF</span>
                  <span>🔒 Scheduled ($10)</span>
                </div>
                <div class="py-1.5 flex justify-between items-center text-slate-500">
                  <span>Wk 14: Most Points in a Loss</span>
                  <span>🔒 Scheduled ($10)</span>
                </div>
              </div>
            </div>

            <div class="mt-4 pt-3 border-t border-slate-800 flex justify-between text-xs text-slate-400">
              <span>Next Target: Week 12 Highest Scoring TE</span>
              <span class="text-amber-400 font-bold">$10.00 Target</span>
            </div>
          </div>
        </div>
      </section>"""

# SLIDE 3: THE BAR TAB & 5K TOILET METER
slide_3 = """      <!-- SLIDE 3: THE BAR TAB & 5K TOILET METER -->
      <section id="wk11-slide-3" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-red-950/80 via-slate-900 to-rose-950/80 border border-red-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-red-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              THE LAST PLACE PUNISHMENT WATCH • THE TOILET RUN
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🍻 The Bar Tab & 5K Toilet Meter</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Live tracking of the FFUC Last Place in-person 5K Run and open bar tab liability.</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-950 border border-slate-700 text-red-400 font-mono font-bold px-3 py-1 rounded-lg">Critical Risk: Pedro (3-8, 1044.18 PF, $0 FAAB)</span>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- The Cellar Dweller Card (Pedro) -->
          <div class="bg-slate-900 border-2 border-red-600/70 rounded-2xl p-5 shadow-xl flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between mb-2">
                <span class="text-xs font-mono font-bold uppercase tracking-wider text-red-400 bg-red-950 border border-red-800 px-2 py-0.5 rounded">
                  🚽 10th Place Anchor
                </span>
                <span class="text-lg font-athletic font-bold text-red-400">3-8 • 1044.18 PF</span>
              </div>
              <h3 class="text-2xl font-black text-white">I Didn’t Hear No Bell <span class="text-red-400 text-sm font-semibold">(Pedro)</span></h3>
              <p class="text-xs text-slate-300 mt-2 leading-relaxed">
                <strong class="text-red-400">THE RELEGATION CLOCK TICKS:</strong> Pedro posted a respectable 118.04 points behind Russell Wilson (20.44) and Alvin Kamara (17.50), but ran into Arnulfo's 142.50 juggernaut. At 3-8 and 1,044.18 PF, Pedro trails 9th-place Robert by <strong>251.26 points</strong>! With $0 in FAAB remaining and only 3 regular season weeks left, Pedro is 97.5% mathematically locked into the 5K run and funding the league open bar tab!
              </p>

              <!-- LivePortrait AI 5K Punishment Video -->
              <div class="mt-3 relative rounded-xl overflow-hidden border border-red-500/50 shadow-lg bg-slate-950 flex items-center justify-center min-h-[256px] sm:min-h-[288px]">
                <video class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto" autoplay loop muted playsinline poster="assets/video/pedro_5k_runner.gif">
                  <source src="assets/video/pedro_5k_runner.mp4" type="video/mp4">
                  <img src="assets/video/pedro_5k_runner.gif" alt="Pedro 5K Toilet Runner Sprint" class="w-full h-64 sm:h-72 object-contain bg-slate-950 mx-auto">
                </video>
              </div>

              <div class="mt-4 p-3 bg-red-950/30 border border-red-800/40 rounded-xl space-y-2 text-xs">
                <div class="flex justify-between items-center text-slate-300">
                  <span>Projected 5K Finishing Time:</span>
                  <span class="font-mono font-bold text-red-400">1 Hour 18 Mins (25:10/mi)</span>
                </div>
                <div class="flex justify-between items-center text-slate-300">
                  <span>Open Bar Tab Meter Liability:</span>
                  <span class="font-mono font-bold text-amber-400">$295.00 Est.</span>
                </div>
                <div class="flex justify-between items-center text-slate-300">
                  <span>Distance to 9th Place Safety:</span>
                  <span class="font-mono font-bold text-red-400">251.26 Total Points Deficit</span>
                </div>
              </div>
            </div>
            <div class="mt-4 pt-3 border-t border-slate-800 flex justify-between text-xs text-slate-400">
              <span>Punishment Likelihood:</span>
              <span class="text-red-400 font-bold uppercase">97.5% Implied Probability</span>
            </div>
          </div>

          <!-- Danger Index & Rules -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 shadow-xl flex flex-col justify-between">
            <div>
              <span class="text-xs font-mono font-bold uppercase tracking-wider text-amber-400 bg-amber-950 border border-amber-800 px-2 py-0.5 rounded">
                The 5K Punishment Rules
              </span>
              <h3 class="text-xl font-black text-white mt-2">How the 5K Tab Formula Works</h3>
              <p class="text-xs text-slate-300 mt-1 leading-relaxed">
                The last place franchise in FFUC must complete an in-person, timed 5K run. For every minute over a 30:00 baseline pace, money is added to the league bar tab at the subsequent annual draft!
              </p>

              <div class="mt-4 space-y-2 text-xs">
                <div class="p-2.5 bg-slate-950 rounded-xl border border-red-500/40 flex justify-between items-center">
                  <div>
                    <span class="font-bold text-white">Pedro (I Didn’t Hear No Bell)</span>
                    <span class="block text-red-400 text-[11px]">3-8 • 1044.18 PF • $0 FAAB</span>
                  </div>
                  <div class="text-right font-mono">
                    <span class="text-red-400 font-extrabold">97.5% Risk</span>
                    <span class="block text-slate-500 text-[10px]">Anchor</span>
                  </div>
                </div>

                <div class="p-2.5 bg-slate-950 rounded-xl border border-slate-800 flex justify-between items-center">
                  <div>
                    <span class="font-bold text-slate-300">Robert (WE NOT GOIN’ BACK 2 BACK)</span>
                    <span class="block text-slate-400 text-[11px]">4-7 • 1295.44 PF • $77 FAAB</span>
                  </div>
                  <div class="text-right font-mono">
                    <span class="text-amber-400 font-bold">2.0% Risk</span>
                    <span class="block text-slate-500 text-[10px]">+251.26 PF Buffer</span>
                  </div>
                </div>

                <div class="p-2.5 bg-slate-950 rounded-xl border border-slate-800 flex justify-between items-center">
                  <div>
                    <span class="font-bold text-slate-300">Alex (League Median Advocate)</span>
                    <span class="block text-slate-400 text-[11px]">4-7 • 1339.70 PF • $16 FAAB</span>
                  </div>
                  <div class="text-right font-mono">
                    <span class="text-slate-400 font-bold">0.5% Risk</span>
                    <span class="block text-slate-500 text-[10px]">+295.52 PF Buffer</span>
                  </div>
                </div>

                <div class="p-2.5 bg-slate-950 rounded-xl border border-slate-800 flex justify-between items-center">
                  <div>
                    <span class="font-bold text-slate-300">Eric (Show me dem TDs)</span>
                    <span class="block text-slate-400 text-[11px]">5-6 • 1239.68 PF • $39 FAAB</span>
                  </div>
                  <div class="text-right font-mono">
                    <span class="text-emerald-400 font-bold">&lt; 0.1% Risk</span>
                    <span class="block text-slate-500 text-[10px]">Safe Zone</span>
                  </div>
                </div>
              </div>
            </div>

            <div class="mt-4 pt-3 border-t border-slate-800 flex justify-between text-xs text-slate-400">
              <span>Punishment Date:</span>
              <span class="text-amber-400 font-bold">Offseason 2027 In-Person Run</span>
            </div>
          </div>
        </div>
      </section>"""

# SLIDE 4: THE LUCK INDEX
slide_4 = """      <!-- SLIDE 4: THE LUCK INDEX -->
      <section id="wk11-slide-4" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-purple-950/80 via-slate-900 to-indigo-950/80 border border-purple-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-purple-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              ADVANCED ANALYTICS • ALL-PLAY CORRELATION
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🍀 The Luck Index: Schedule Variance</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Expected Wins vs Actual Wins across 99 total all-play matchups per franchise through Week 11.</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-950 border border-slate-700 text-purple-400 font-mono font-bold px-3 py-1 rounded-lg">99 Total Games Audited</span>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
          <div class="bg-slate-900 border border-emerald-500/40 rounded-xl p-4 shadow-lg">
            <span class="text-[10px] font-mono font-bold uppercase tracking-wider text-emerald-400">🍀 The Luckiest Franchises</span>
            <div class="text-lg font-black text-white mt-1">Arnulfo (+1.78) & iRob (+1.33) & Eric (+1.00)</div>
            <p class="text-xs text-slate-300 mt-1 leading-relaxed">
              Arnulfo leads the league in fortune at 8-3 with an expected 6.22 wins (+1.78 luck). iRob holds the #1 seed with expected 6.67 wins (+1.33). Eric is 5-6 despite a 36-63 all-play record (4.00 exp, +1.00 luck)!
            </p>
          </div>

          <div class="bg-slate-900 border border-rose-500/40 rounded-xl p-4 shadow-lg">
            <span class="text-[10px] font-mono font-bold uppercase tracking-wider text-rose-400">💀 The Unluckiest Franchises</span>
            <div class="text-lg font-black text-white mt-1">Franky (-2.33) & Herrador (-1.56) & Alex (-1.11)</div>
            <p class="text-xs text-slate-300 mt-1 leading-relaxed">
              Historical robbery! Franky leads all of FFUC in points (1,450.84 PF) and all-play wins (66-33, 7.33 exp) but sits at 5-6 (-2.33 luck)! Herrador is #3 in all-play (59-40, 6.56 exp) and sits at 5-6 (-1.56 luck).
            </p>
          </div>
        </div>

        <!-- Luck Table -->
        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="p-3 border-b border-slate-800 flex justify-between items-center bg-slate-950/60 text-xs">
            <span class="font-bold uppercase tracking-wider text-slate-300">All-Play Luck Matrix (Week 11 Audited)</span>
            <span class="font-mono text-purple-400 font-bold">Luck Delta = Actual Wins - Expected Wins</span>
          </div>
          <div class="divide-y divide-slate-800/80 text-xs font-mono">
            <div class="p-2.5 flex items-center justify-between bg-emerald-950/25">
              <span class="w-48 font-bold text-white">MyDakMakesHerWaddle (Arnulfo)</span>
              <span class="w-20 text-center text-emerald-400 font-bold">8-3 (Act)</span>
              <span class="w-20 text-center text-slate-400">6.22 (Exp)</span>
              <span class="w-28 text-center text-slate-300">56-43 All-Play</span>
              <span class="w-24 text-right text-emerald-400 font-bold">+1.78 🍀</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-emerald-950/20">
              <span class="w-48 font-bold text-white">Njigbas in Paris (iRob)</span>
              <span class="w-20 text-center text-emerald-400 font-bold">8-3 (Act)</span>
              <span class="w-20 text-center text-slate-400">6.67 (Exp)</span>
              <span class="w-28 text-center text-slate-300">60-39 All-Play</span>
              <span class="w-24 text-right text-emerald-400 font-bold">+1.33 🍀</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-emerald-950/15">
              <span class="w-48 font-bold text-white">Show me dem TDs (Eric)</span>
              <span class="w-20 text-center text-emerald-400 font-bold">5-6 (Act)</span>
              <span class="w-20 text-center text-slate-400">4.00 (Exp)</span>
              <span class="w-28 text-center text-slate-300">36-63 All-Play</span>
              <span class="w-24 text-right text-emerald-400 font-bold">+1.00 🍀</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-emerald-950/10">
              <span class="w-48 font-bold text-white">CountryRoads,Take Mahomes (Mark)</span>
              <span class="w-20 text-center text-blue-400 font-bold">7-4 (Act)</span>
              <span class="w-20 text-center text-slate-400">6.33 (Exp)</span>
              <span class="w-28 text-center text-slate-300">57-42 All-Play</span>
              <span class="w-24 text-right text-emerald-400 font-bold">+0.67 🍀</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-emerald-950/10">
              <span class="w-48 font-bold text-white">I Didn’t Hear No Bell (Pedro)</span>
              <span class="w-20 text-center text-slate-400 font-bold">3-8 (Act)</span>
              <span class="w-20 text-center text-slate-400">2.33 (Exp)</span>
              <span class="w-28 text-center text-red-400">21-78 All-Play</span>
              <span class="w-24 text-right text-emerald-400 font-bold">+0.67 🍀</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-48 text-slate-300">TheGreatSwagsby (Joey)</span>
              <span class="w-20 text-center text-slate-300 font-bold">6-5 (Act)</span>
              <span class="w-20 text-center text-slate-400">6.11 (Exp)</span>
              <span class="w-28 text-center text-slate-300">55-44 All-Play</span>
              <span class="w-24 text-right text-slate-400 font-bold">-0.11 ⚖️</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-rose-950/10">
              <span class="w-48 text-slate-300">WE NOT GOIN’ BACK 2 BACK (Robert)</span>
              <span class="w-20 text-center text-rose-400 font-bold">4-7 (Act)</span>
              <span class="w-20 text-center text-slate-400">4.33 (Exp)</span>
              <span class="w-28 text-center text-slate-300">39-60 All-Play</span>
              <span class="w-24 text-right text-rose-400 font-bold">-0.33 💀</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-rose-950/15">
              <span class="w-48 text-slate-300">League Median Advocate 🗳 (Alex)</span>
              <span class="w-20 text-center text-rose-400 font-bold">4-7 (Act)</span>
              <span class="w-20 text-center text-slate-400">5.11 (Exp)</span>
              <span class="w-28 text-center text-slate-300">46-53 All-Play</span>
              <span class="w-24 text-right text-rose-400 font-bold">-1.11 💀</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-rose-950/20">
              <span class="w-48 text-slate-300">Brock To The Future (Herrador)</span>
              <span class="w-20 text-center text-rose-400 font-bold">5-6 (Act)</span>
              <span class="w-20 text-center text-slate-400">6.56 (Exp)</span>
              <span class="w-28 text-center text-slate-300">59-40 All-Play</span>
              <span class="w-24 text-right text-rose-400 font-bold">-1.56 💀</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-rose-950/30">
              <span class="w-48 font-bold text-white">CULT OF THE LAMB (Franky)</span>
              <span class="w-20 text-center text-rose-400 font-bold">5-6 (Act)</span>
              <span class="w-20 text-center text-slate-400">7.33 (Exp)</span>
              <span class="w-28 text-center text-amber-400 font-extrabold">66-33 All-Play (1st)</span>
              <span class="w-24 text-right text-rose-400 font-bold">-2.33 💀</span>
            </div>
          </div>
        </div>
      </section>"""

# SLIDE 5: POWER RANKINGS
slide_5 = """      <!-- SLIDE 5: POWER RANKINGS -->
      <section id="wk11-slide-5" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-950/80 via-slate-900 to-orange-950/80 border border-amber-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              ANALYTIC POWER INDEX • STRENGTH OF SQUAD
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">📈 Power Rankings: Week 11</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">True hierarchy based on roster firepower, all-play strength, and momentum entering Week 12.</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-950 border border-slate-700 text-amber-400 font-mono font-bold px-3 py-1 rounded-lg">Week 11 Audited</span>
          </div>
        </div>

        <div class="space-y-2 text-xs">
          <!-- Rank 1: iRob -->
          <div class="bg-slate-900 border-2 border-amber-500/60 rounded-xl p-3.5 shadow-lg flex items-start gap-3">
            <span class="text-2xl font-athletic font-black text-amber-400">1</span>
            <div class="flex-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white text-sm">Njigbas in Paris (iRob) <span class="text-emerald-400 font-mono text-xs">(8-3 • 1437.56 PF)</span></span>
                <span class="text-[10px] font-mono font-bold text-emerald-400 bg-emerald-950/60 px-2 py-0.5 rounded border border-emerald-500/30">HOLD • #1 Overall Seed</span>
              </div>
              <p class="text-slate-300 mt-1 leading-relaxed">
                Statement victory! iRob conquered the Game of the Week 135.70 to 118.44 over Franky, paced by Brock Purdy (22.80), George Pickens (20.30), and DJ Moore (19.10). Holds the #1 seed and sole 1st place in Pick-em (110 pts)!
              </p>
            </div>
          </div>

          <!-- Rank 2: Arnulfo -->
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-3.5 shadow-md flex items-start gap-3">
            <span class="text-2xl font-athletic font-black text-slate-400">2</span>
            <div class="flex-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white text-sm">MyDakMakesHerWaddle (Arnulfo) <span class="text-slate-400 font-mono text-xs">(8-3 • 1356.66 PF)</span></span>
                <span class="text-[10px] font-mono font-bold text-emerald-400 bg-emerald-950/60 px-2 py-0.5 rounded border border-emerald-500/30">▲ 1 • 142.50 High Roller</span>
              </div>
              <p class="text-slate-300 mt-1 leading-relaxed">
                Arnulfo was unstoppable in Week 11, detonating for 142.50 points behind Dak Prescott (30.50) and Saquon Barkley (28.30). Now tied with iRob atop the standings at 8-3 with serious championship momentum.
              </p>
            </div>
          </div>

          <!-- Rank 3: Franky -->
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-3.5 shadow-md flex items-start gap-3">
            <span class="text-2xl font-athletic font-black text-slate-400">3</span>
            <div class="flex-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white text-sm">CULT OF THE LAMB (Franky) <span class="text-slate-400 font-mono text-xs">(5-6 • 1450.84 PF)</span></span>
                <span class="text-[10px] font-mono font-bold text-blue-400 bg-blue-950/60 px-2 py-0.5 rounded border border-blue-500/30">HOLD • #1 PF & All-Play</span>
              </div>
              <p class="text-slate-300 mt-1 leading-relaxed">
                The most dangerous 5-6 squad in fantasy football history. Franky leads the league in total scoring (1,450.84 PF) and all-play record (66-33). Banked the $10 WR bounty behind CeeDee Lamb (24.70).
              </p>
            </div>
          </div>

          <!-- Rank 4: Mark -->
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-3.5 shadow-md flex items-start gap-3">
            <span class="text-2xl font-athletic font-black text-slate-400">4</span>
            <div class="flex-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white text-sm">CountryRoads,Take Mahomes (Mark) <span class="text-slate-400 font-mono text-xs">(7-4 • 1344.72 PF)</span></span>
                <span class="text-[10px] font-mono font-bold text-emerald-400 bg-emerald-950/60 px-2 py-0.5 rounded border border-emerald-500/30">▲ 2 • Crushed Joey 124-88</span>
              </div>
              <p class="text-slate-300 mt-1 leading-relaxed">
                Mark secured a crucial bounce-back victory, crushing Joey 124.46 to 88.10 behind Patrick Mahomes (24.96) and Puka Nacua (22.60). Takes sole 3rd place with a firm grip on a playoff bye.
              </p>
            </div>
          </div>

          <!-- Rank 5: Joey -->
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-3.5 shadow-md flex items-start gap-3">
            <span class="text-2xl font-athletic font-black text-slate-400">5</span>
            <div class="flex-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white text-sm">TheGreatSwagsby (Joey) <span class="text-slate-400 font-mono text-xs">(6-5 • 1329.52 PF)</span></span>
                <span class="text-[10px] font-mono font-bold text-rose-400 bg-rose-950/60 px-2 py-0.5 rounded border border-rose-500/30">▼ 1 • Slumped to 88.10</span>
              </div>
              <p class="text-slate-300 mt-1 leading-relaxed">
                Joey hit a mid-season bump with just 88.10 points against Mark. Still holds 4th place at 6-5 with a winning 55-44 all-play record, but faces #2 Arnulfo in a massive Week 12 test.
              </p>
            </div>
          </div>

          <!-- Rank 6: Herrador -->
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-3.5 shadow-md flex items-start gap-3">
            <span class="text-2xl font-athletic font-black text-slate-400">6</span>
            <div class="flex-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white text-sm">Brock To The Future (Herrador) <span class="text-slate-400 font-mono text-xs">(5-6 • 1396.08 PF)</span></span>
                <span class="text-[10px] font-mono font-bold text-rose-400 bg-rose-950/60 px-2 py-0.5 rounded border border-rose-500/30">▼ 1 • 5.80 Loss to Eric</span>
              </div>
              <p class="text-slate-300 mt-1 leading-relaxed">
                Fell 115.56 to 109.76 to Eric in a tight battle. Herrador ranks #3 in PF (1,396.08) and #3 in all-play (59-40). Clashes with #1 seed iRob in the Week 12 Game of the Week!
              </p>
            </div>
          </div>

          <!-- Rank 7: Eric -->
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-3.5 shadow-md flex items-start gap-3">
            <span class="text-2xl font-athletic font-black text-slate-400">7</span>
            <div class="flex-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white text-sm">Show me dem TDs (Eric) <span class="text-slate-400 font-mono text-xs">(5-6 • 1239.68 PF)</span></span>
                <span class="text-[10px] font-mono font-bold text-emerald-400 bg-emerald-950/60 px-2 py-0.5 rounded border border-emerald-500/30">▲ 1 • Clutched 115-109 Win</span>
              </div>
              <p class="text-slate-300 mt-1 leading-relaxed">
                Huge clutch win! Eric escaped back-to-back toilet sprints by putting up 115.56 points to edge Herrador. At 5-6, Eric is right in the thick of the wildcard chase.
              </p>
            </div>
          </div>

          <!-- Rank 8: Alex -->
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-3.5 shadow-md flex items-start gap-3">
            <span class="text-2xl font-athletic font-black text-slate-400">8</span>
            <div class="flex-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white text-sm">League Median Advocate 🗳 (Alex) <span class="text-slate-400 font-mono text-xs">(4-7 • 1339.70 PF)</span></span>
                <span class="text-[10px] font-mono font-bold text-rose-400 bg-rose-950/60 px-2 py-0.5 rounded border border-rose-500/30">▼ 1 • 1.46-Pt Agony</span>
              </div>
              <p class="text-slate-300 mt-1 leading-relaxed">
                Pure agony for Alex, losing 83.36 to 81.90 to Robert to drop to 4-7. Despite 1,339.70 PF (#5 in scoring), Alex is on the brink of elimination and faces Mark in Week 12.
              </p>
            </div>
          </div>

          <!-- Rank 9: Robert -->
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-3.5 shadow-md flex items-start gap-3">
            <span class="text-2xl font-athletic font-black text-slate-400">9</span>
            <div class="flex-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white text-sm">WE NOT GOIN’ BACK 2 BACK (Robert) <span class="text-slate-400 font-mono text-xs">(4-7 • 1295.44 PF)</span></span>
                <span class="text-[10px] font-mono font-bold text-slate-400 bg-slate-800 px-2 py-0.5 rounded">HOLD • Won 83-81 Nailbiter</span>
              </div>
              <p class="text-slate-300 mt-1 leading-relaxed">
                The defending champ survived 83.36 to 81.90 over Alex. Robert sits at 4-7 with a massive $77 FAAB bankroll and battles Franky in Week 12.
              </p>
            </div>
          </div>

          <!-- Rank 10: Pedro -->
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-3.5 shadow-md flex items-start gap-3">
            <span class="text-2xl font-athletic font-black text-red-500">10</span>
            <div class="flex-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white text-sm">I Didn’t Hear No Bell (Pedro) <span class="text-red-400 font-mono text-xs">(3-8 • 1044.18 PF)</span></span>
                <span class="text-[10px] font-mono font-bold text-red-400 bg-red-950/60 px-2 py-0.5 rounded border border-red-500/30">ANCHOR • 251.26 PF Deficit</span>
              </div>
              <p class="text-slate-300 mt-1 leading-relaxed">
                Pedro fought with 118.04 points behind Russell Wilson (20.44) and Alvin Kamara (17.50), but fell to Arnulfo. Still anchored in 10th at 1,044.18 PF with zero remaining FAAB.
              </p>
            </div>
          </div>
        </div>
      </section>"""

# SLIDE 6: FAAB WAR ROOM
slide_6 = """      <!-- SLIDE 6: FAAB WAR ROOM -->
      <section id="wk11-slide-6" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-emerald-950/80 via-slate-900 to-teal-950/80 border border-emerald-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-emerald-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              FINANCIAL AUDIT • WAIVER WIRE RECEIPTS
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💰 FAAB War Room: Week 11</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Robert maintains a commanding $77 balance; iRob ($34) and Mark ($31) prepare for the postseason; Pedro remains broke at $0.</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-950 border border-slate-700 text-emerald-400 font-mono font-bold px-3 py-1 rounded-lg">Week 11 Audit</span>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Remaining Budgets Table -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 shadow-xl">
            <h3 class="text-base font-black text-white mb-2 flex items-center justify-between">
              <span>Remaining FAAB Balances</span>
              <span class="text-xs font-mono text-emerald-400 font-normal">Starting: $100.00</span>
            </h3>
            <div class="divide-y divide-slate-800/80 text-xs font-mono">
              <div class="py-2 flex justify-between items-center text-slate-300">
                <span class="font-bold text-white">1. Robert (WE NOT GOIN’ BACK 2 BACK)</span>
                <span class="text-emerald-400 font-extrabold text-sm">$77 (77%)</span>
              </div>
              <div class="py-2 flex justify-between items-center text-slate-300">
                <span class="font-bold text-white">2. Herrador (Brock To The Future)</span>
                <span class="text-emerald-400 font-bold">$49 (49%)</span>
              </div>
              <div class="py-2 flex justify-between items-center text-slate-300">
                <span class="font-bold text-white">3. Eric (Show me dem TDs)</span>
                <span class="text-emerald-400 font-bold">$39 (39%)</span>
              </div>
              <div class="py-2 flex justify-between items-center text-slate-300">
                <span class="font-bold text-white">4. iRob (Njigbas in Paris)</span>
                <span class="text-emerald-400 font-bold">$34 (34%)</span>
              </div>
              <div class="py-2 flex justify-between items-center text-slate-300">
                <span class="font-bold text-white">5. Mark (CountryRoads,Take Mahomes)</span>
                <span class="text-amber-400 font-bold">$31 (31%)</span>
              </div>
              <div class="py-2 flex justify-between items-center text-slate-300">
                <span class="font-bold text-white">6. Alex (League Median Advocate)</span>
                <span class="text-amber-400 font-bold">$16 (16%)</span>
              </div>
              <div class="py-2 flex justify-between items-center text-slate-300">
                <span class="font-bold text-white">7. Joey (TheGreatSwagsby)</span>
                <span class="text-rose-400 font-bold">$7 (7%)</span>
              </div>
              <div class="py-2 flex justify-between items-center text-slate-300">
                <span class="font-bold text-white">8. Arnulfo (MyDakMakesHerWaddle)</span>
                <span class="text-rose-400 font-bold">$3 (3%)</span>
              </div>
              <div class="py-2 flex justify-between items-center text-slate-300">
                <span class="font-bold text-white">9. Franky (CULT OF THE LAMB)</span>
                <span class="text-red-400 font-extrabold text-sm">$1 (1%)</span>
              </div>
              <div class="py-2 flex justify-between items-center bg-red-950/30 px-2 rounded border border-red-500/30 text-white">
                <span class="font-black text-red-400">10. Pedro (I Didn’t Hear No Bell)</span>
                <span class="text-red-500 font-black text-sm">$0 (0% - BROKE)</span>
              </div>
            </div>
          </div>

          <!-- Key Transactions of Week 11 -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 shadow-xl flex flex-col justify-between">
            <div>
              <h3 class="text-base font-black text-white mb-2 flex items-center justify-between">
                <span>Notable Week 11 Moves</span>
                <span class="text-xs font-mono text-slate-400 font-normal">30 Completed Transactions</span>
              </h3>
              <div class="space-y-2 text-xs">
                <div class="p-2.5 bg-slate-950 rounded-xl border border-slate-800">
                  <div class="flex justify-between items-center">
                    <span class="font-bold text-white">iRob • Aggressive Wire Addition</span>
                    <span class="font-mono text-amber-400 font-bold">$16 FAAB Spent</span>
                  </div>
                  <p class="text-slate-400 mt-1">iRob spent $16 FAAB to bolster his roster for the playoff stretch, bringing his remaining war chest down to $34 while maintaining the #1 overall seed.</p>
                </div>

                <div class="p-2.5 bg-slate-950 rounded-xl border border-slate-800">
                  <div class="flex justify-between items-center">
                    <span class="font-bold text-white">Eric • Defensive & Skill Wire Activity</span>
                    <span class="font-mono text-emerald-400 font-bold">$10 FAAB Spent</span>
                  </div>
                  <p class="text-slate-400 mt-1">Eric spent $10 to secure crucial depth, helping fuel his 115.56-point rebound win over Herrador to climb out of the toilet runner cellar.</p>
                </div>

                <div class="p-2.5 bg-slate-950 rounded-xl border border-slate-800">
                  <div class="flex justify-between items-center">
                    <span class="font-bold text-white">Robert • Fortified Bankroll</span>
                    <span class="font-mono text-emerald-400 font-bold">$77 Remaining</span>
                  </div>
                  <p class="text-slate-400 mt-1">Robert continues to hold the largest cash reserve in the league by a wide margin, holding 77% of his initial budget as the trade deadline passes.</p>
                </div>
              </div>
            </div>

            <div class="mt-4 pt-3 border-t border-slate-800 flex justify-between text-xs text-slate-400">
              <span>Waiver Clearance Schedule:</span>
              <span class="text-emerald-400 font-bold">Wednesdays & Sundays 2:00 AM CST</span>
            </div>
          </div>
        </div>
      </section>"""

# SLIDE 7: SLEEPER PICK-EM CHALLENGE
slide_7 = """      <!-- SLIDE 7: SLEEPER PICK-EM CHALLENGE -->
      <section id="wk11-slide-7" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/20 via-slate-900 to-yellow-500/10 border border-amber-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              SEASON-LONG PICK-EM POOL • $45 CASH BOUNTY
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">🎯 Sleeper Pick-em Leaderboard</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">iRob extends his solo lead to 110.0 points; Robert stalks in 2nd at 108.0; 3-way tie for 3rd at 105.0!</p>
          </div>
          <div class="text-right">
            <span class="text-2xl font-black font-athletic text-amber-400">$45.00</span>
            <div class="text-[10px] uppercase font-bold text-slate-400">Winner-Take-All Pot</div>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <div class="bg-slate-900 border border-amber-500/50 rounded-xl p-4 shadow-lg">
            <span class="text-[10px] font-mono font-bold uppercase tracking-wider text-amber-400">👑 Solo Leader (110.0 PTS)</span>
            <div class="text-lg font-black text-white mt-1">iRob (irobgarza16)</div>
            <p class="text-xs text-slate-300 mt-1 leading-relaxed">
              iRob posted another steady 10.0 points in Week 11 to push his season total to 110.0 points, holding a 2.0-point cushion for the $45 cash pot!
            </p>
          </div>

          <div class="bg-slate-900 border border-slate-800 rounded-xl p-4 shadow-lg">
            <span class="text-[10px] font-mono font-bold uppercase tracking-wider text-blue-400">🥈 Stalking in 2nd (108.0 PTS)</span>
            <div class="text-lg font-black text-white mt-1">Robert (YaBoyRoZ)</div>
            <p class="text-xs text-slate-300 mt-1 leading-relaxed">
              Robert put up 9.0 points in Week 11 to reach 108.0 points. Just 2 correct picks away from tying iRob for the championship money!
            </p>
          </div>

          <div class="bg-slate-900 border border-slate-800 rounded-xl p-4 shadow-lg">
            <span class="text-[10px] font-mono font-bold uppercase tracking-wider text-emerald-400">🥉 3-Way Deadlock (105.0 PTS)</span>
            <div class="text-lg font-black text-white mt-1">Herrador, Franky, Arnulfo</div>
            <p class="text-xs text-slate-300 mt-1 leading-relaxed">
              Herrador, Franky, and Arnulfo are knotted in an intense 3-way battle at 105.0 points, sitting only 5 points off the lead with 3 weeks to go!
            </p>
          </div>
        </div>

        <!-- Pick-em Table -->
        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div class="p-3 border-b border-slate-800 flex justify-between items-center bg-slate-950/60 text-xs">
            <span class="font-bold uppercase tracking-wider text-slate-300">Official Sleeper Pick-em Standings Through Week 11</span>
            <span class="font-mono text-amber-400 font-bold">$45 Cash Winner-Take-All</span>
          </div>
          <div class="divide-y divide-slate-800/80 text-xs font-mono">
            <div class="p-2.5 flex items-center justify-between bg-amber-950/20">
              <span class="w-8 font-bold text-amber-400">1</span>
              <span class="flex-1 font-bold text-white">iRob <span class="text-slate-400 font-normal">(@irobgarza16)</span></span>
              <span class="w-20 text-center text-amber-400 font-bold">10.0 (W11)</span>
              <span class="w-24 text-right text-amber-400 font-black text-sm">110.0 PTS</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-300">2</span>
              <span class="flex-1 font-semibold text-slate-200">Robert <span class="text-slate-400 font-normal">(@YaBoyRoZ)</span></span>
              <span class="w-20 text-center text-slate-300 font-bold">9.0 (W11)</span>
              <span class="w-24 text-right text-slate-200 font-bold">108.0 PTS</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-300">3</span>
              <span class="flex-1 text-slate-300">Herrador <span class="text-slate-400 font-normal">(@DirtyDirties)</span></span>
              <span class="w-20 text-center text-slate-300 font-bold">8.0 (W11)</span>
              <span class="w-24 text-right text-slate-300 font-bold">105.0 PTS</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-300">4</span>
              <span class="flex-1 text-slate-300">Franky <span class="text-slate-400 font-normal">(@ChanciscoFravez)</span></span>
              <span class="w-20 text-center text-emerald-400 font-bold">10.0 (W11)</span>
              <span class="w-24 text-right text-slate-300 font-bold">105.0 PTS</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-300">5</span>
              <span class="flex-1 text-slate-300">Arnulfo <span class="text-slate-400 font-normal">(@AEscamilla94)</span></span>
              <span class="w-20 text-center text-slate-300 font-bold">7.0 (W11)</span>
              <span class="w-24 text-right text-slate-300 font-bold">105.0 PTS</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-400">6</span>
              <span class="flex-1 text-slate-400">Pedro <span class="text-slate-500 font-normal">(@GuyNamedPedro)</span></span>
              <span class="w-20 text-center text-slate-400">9.0 (W11)</span>
              <span class="w-24 text-right text-slate-400">103.0 PTS</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-400">7</span>
              <span class="flex-1 text-slate-400">Mark <span class="text-slate-500 font-normal">(@fattymcfatty)</span></span>
              <span class="w-20 text-center text-slate-400">9.0 (W11)</span>
              <span class="w-24 text-right text-slate-400">102.0 PTS</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-400">8</span>
              <span class="flex-1 text-slate-400">Alex <span class="text-slate-500 font-normal">(@abarrera731)</span></span>
              <span class="w-20 text-center text-slate-400">9.0 (W11)</span>
              <span class="w-24 text-right text-slate-400">101.0 PTS</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-400">9</span>
              <span class="flex-1 text-slate-400">Eric <span class="text-slate-500 font-normal">(@emedina13)</span></span>
              <span class="w-20 text-center text-slate-400">8.0 (W11)</span>
              <span class="w-24 text-right text-slate-400">100.0 PTS</span>
            </div>
            <div class="p-2.5 flex items-center justify-between bg-slate-900">
              <span class="w-8 font-bold text-slate-500">10</span>
              <span class="flex-1 text-slate-500">Joey <span class="text-slate-600 font-normal">(@TheGreatSwagsby)</span></span>
              <span class="w-20 text-center text-slate-500">9.0 (W11)</span>
              <span class="w-24 text-right text-slate-500">99.0 PTS</span>
            </div>
          </div>
        </div>
      </section>"""

# SLIDE 8: BOOMS & BUSTS
slide_8 = """      <!-- SLIDE 8: BOOMS & BUSTS -->
      <section id="wk11-slide-8" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-red-500/20 via-slate-900 to-amber-500/10 border border-red-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-red-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              VOLATILITY AUDIT • HEROES & ZEROES
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">💥 Booms & Busts: Week 11</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Dak Prescott & Saquon carry Arnulfo; CeeDee explodes for Franky; Joey & Alex suffer catastrophic duds.</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-950 border border-slate-700 text-amber-400 font-mono font-bold px-3 py-1 rounded-lg">Week 11 Explosions</span>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- BOOMS COLUMN -->
          <div class="bg-slate-900 border border-emerald-500/40 rounded-2xl p-4 shadow-xl space-y-3">
            <h3 class="text-base font-black text-emerald-400 flex items-center gap-2">
              <span>🚀 Week 11 Super Booms</span>
              <span class="text-xs font-mono text-slate-400 font-normal">(Matchup Winners)</span>
            </h3>

            <div class="space-y-2 text-xs">
              <div class="p-2.5 bg-emerald-950/30 rounded-xl border border-emerald-500/30">
                <div class="flex justify-between items-center">
                  <span class="font-bold text-white">Dak Prescott (Arnulfo)</span>
                  <span class="font-mono font-black text-emerald-400 text-sm">30.50 PTS</span>
                </div>
                <p class="text-slate-300 mt-1">Carved up the secondary with 4 total touchdowns to pace Arnulfo's league-leading 142.50 High Roller explosion!</p>
              </div>

              <div class="p-2.5 bg-emerald-950/30 rounded-xl border border-emerald-500/30">
                <div class="flex justify-between items-center">
                  <span class="font-bold text-white">Saquon Barkley (Arnulfo)</span>
                  <span class="font-mono font-black text-emerald-400 text-sm">28.30 PTS</span>
                </div>
                <p class="text-slate-300 mt-1">Unstoppable on the ground with 146 total scrimmage yards and 2 scores, crushing Pedro by 24 points.</p>
              </div>

              <div class="p-2.5 bg-emerald-950/30 rounded-xl border border-emerald-500/30">
                <div class="flex justify-between items-center">
                  <span class="font-bold text-white">Patrick Mahomes (Mark)</span>
                  <span class="font-mono font-black text-emerald-400 text-sm">24.96 PTS</span>
                </div>
                <p class="text-slate-300 mt-1">Surgical 3-touchdown performance to power Mark's 124.46 to 88.10 blowout win over Joey for sole possession of 3rd place.</p>
              </div>

              <div class="p-2.5 bg-emerald-950/30 rounded-xl border border-emerald-500/30">
                <div class="flex justify-between items-center">
                  <span class="font-bold text-white">CeeDee Lamb (Franky)</span>
                  <span class="font-mono font-black text-emerald-400 text-sm">24.70 PTS</span>
                </div>
                <p class="text-slate-300 mt-1">Captured the $10 weekly WR bounty with an unstoppable 24.70-point clinic in Franky's heartbreaking Game of the Week defeat.</p>
              </div>
            </div>
          </div>

          <!-- BUSTS COLUMN -->
          <div class="bg-slate-900 border border-rose-500/40 rounded-2xl p-4 shadow-xl space-y-3">
            <h3 class="text-base font-black text-rose-400 flex items-center gap-2">
              <span>❄️ Week 11 Freezing Duds</span>
              <span class="text-xs font-mono text-slate-400 font-normal">(Matchup Costers)</span>
            </h3>

            <div class="space-y-2 text-xs">
              <div class="p-2.5 bg-rose-950/30 rounded-xl border border-rose-500/30">
                <div class="flex justify-between items-center">
                  <span class="font-bold text-white">TheGreatSwagsby Offense (Joey)</span>
                  <span class="font-mono font-black text-rose-400 text-sm">88.10 PTS Total</span>
                </div>
                <p class="text-slate-300 mt-1">A week after dropping 137 points, Joey's squad froze completely with zero players topping 20 points, getting blown out by 36 points.</p>
              </div>

              <div class="p-2.5 bg-rose-950/30 rounded-xl border border-rose-500/30">
                <div class="flex justify-between items-center">
                  <span class="font-bold text-white">Alex's Passing Game (Alex)</span>
                  <span class="font-mono font-black text-rose-400 text-sm">81.90 PTS (Low Score)</span>
                </div>
                <p class="text-slate-300 mt-1">Lamar Jackson (11.90) and Brian Thomas (12.40) stalled, causing Alex to lose by 1.46 points in the lowest scoring match of the season.</p>
              </div>

              <div class="p-2.5 bg-rose-950/30 rounded-xl border border-rose-500/30">
                <div class="flex justify-between items-center">
                  <span class="font-bold text-white">Terry McLaurin (Joey)</span>
                  <span class="font-mono font-black text-rose-400 text-sm">11.20 PTS</span>
                </div>
                <p class="text-slate-300 mt-1">Held in check throughout the afternoon, failing to provide the WR punch Joey needed to challenge Mark.</p>
              </div>

              <div class="p-2.5 bg-rose-950/30 rounded-xl border border-rose-500/30">
                <div class="flex justify-between items-center">
                  <span class="font-bold text-white">Robert's Low-Scoring Scare (Robert)</span>
                  <span class="font-mono font-black text-amber-400 text-sm">83.36 PTS (Scraped Win)</span>
                </div>
                <p class="text-slate-300 mt-1">The defending champ barely survived with 83.36 points, narrowly dodging the 5K toilet sprint by just 1.46 points!</p>
              </div>
            </div>
          </div>
        </div>
      </section>"""

# SLIDE 9: SCOREBOARD & BOX SCORES
slide_9 = """      <!-- SLIDE 9: SCOREBOARD & BOX SCORES -->
      <section id="wk11-slide-9" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-slate-900 via-indigo-950/80 to-slate-900 border border-indigo-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-indigo-600 text-white text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              WEEK 11 BOX SCORES • SLEEPER OFFICIAL
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">⚔️ Week 11 Scoreboard</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Complete results, margins, and key matchups audited across the entire league.</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-950 border border-slate-700 text-indigo-400 font-mono font-bold px-3 py-1 rounded-lg">5 of 5 Games Final</span>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Game 1: Arnulfo def. Pedro -->
          <div class="bg-slate-900 border-2 border-amber-500/50 rounded-2xl p-4 shadow-xl">
            <div class="flex justify-between items-center text-xs text-slate-400 mb-2">
              <span class="font-mono font-bold text-amber-400">👑 High Roller Crown</span>
              <span class="font-mono text-emerald-400 font-bold">Margin: +24.46</span>
            </div>
            <div class="space-y-2">
              <div class="flex justify-between items-center bg-slate-950 p-2.5 rounded-xl border border-emerald-500/30">
                <div>
                  <span class="font-black text-white text-sm">MyDakMakesHerWaddle</span>
                  <span class="block text-slate-400 text-xs">Arnulfo (8-3)</span>
                </div>
                <span class="font-athletic font-black text-xl text-emerald-400">142.50</span>
              </div>
              <div class="flex justify-between items-center bg-slate-950/60 p-2.5 rounded-xl border border-slate-800">
                <div>
                  <span class="font-bold text-slate-300 text-sm">I Didn’t Hear No Bell</span>
                  <span class="block text-slate-500 text-xs">Pedro (3-8)</span>
                </div>
                <span class="font-athletic font-bold text-lg text-slate-400">118.04</span>
              </div>
            </div>
            <p class="text-xs text-slate-400 mt-2.5 pt-2 border-t border-slate-800">
              Arnulfo explodes for 142.50 behind Dak Prescott (30.50) and Saquon Barkley (28.30) to move into a tie for 1st place!
            </p>
          </div>

          <!-- Game 2: iRob def. Franky (Game of the Week) -->
          <div class="bg-slate-900 border-2 border-indigo-500/50 rounded-2xl p-4 shadow-xl">
            <div class="flex justify-between items-center text-xs text-slate-400 mb-2">
              <span class="font-mono font-bold text-indigo-400">🔥 Game of the Week</span>
              <span class="font-mono text-emerald-400 font-bold">Margin: +17.26</span>
            </div>
            <div class="space-y-2">
              <div class="flex justify-between items-center bg-slate-950 p-2.5 rounded-xl border border-emerald-500/30">
                <div>
                  <span class="font-black text-white text-sm">Njigbas in Paris</span>
                  <span class="block text-slate-400 text-xs">iRob (8-3)</span>
                </div>
                <span class="font-athletic font-black text-xl text-emerald-400">135.70</span>
              </div>
              <div class="flex justify-between items-center bg-slate-950/60 p-2.5 rounded-xl border border-slate-800">
                <div>
                  <span class="font-bold text-slate-300 text-sm">CULT OF THE LAMB</span>
                  <span class="block text-slate-500 text-xs">Franky (5-6)</span>
                </div>
                <span class="font-athletic font-bold text-lg text-rose-400">118.44</span>
              </div>
            </div>
            <p class="text-xs text-slate-400 mt-2.5 pt-2 border-t border-slate-800">
              iRob delivers a statement win behind Brock Purdy (22.80) and George Pickens (20.30) to preserve his #1 overall seed.
            </p>
          </div>

          <!-- Game 3: Mark def. Joey -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 shadow-xl">
            <div class="flex justify-between items-center text-xs text-slate-400 mb-2">
              <span class="font-mono font-bold text-blue-400">⚔️ Battle for 3rd Place</span>
              <span class="font-mono text-emerald-400 font-bold">Margin: +36.36</span>
            </div>
            <div class="space-y-2">
              <div class="flex justify-between items-center bg-slate-950 p-2.5 rounded-xl border border-emerald-500/30">
                <div>
                  <span class="font-black text-white text-sm">CountryRoads,Take Mahomes</span>
                  <span class="block text-slate-400 text-xs">Mark (7-4)</span>
                </div>
                <span class="font-athletic font-black text-xl text-emerald-400">124.46</span>
              </div>
              <div class="flex justify-between items-center bg-slate-950/60 p-2.5 rounded-xl border border-slate-800">
                <div>
                  <span class="font-bold text-slate-300 text-sm">TheGreatSwagsby</span>
                  <span class="block text-slate-500 text-xs">Joey (6-5)</span>
                </div>
                <span class="font-athletic font-bold text-lg text-slate-400">88.10</span>
              </div>
            </div>
            <p class="text-xs text-slate-400 mt-2.5 pt-2 border-t border-slate-800">
              Mark takes control of 3rd place behind Patrick Mahomes (24.96) and Puka Nacua (22.60), blowing out Joey by 36.36 points.
            </p>
          </div>

          <!-- Game 4: Eric def. Herrador -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 shadow-xl">
            <div class="flex justify-between items-center text-xs text-slate-400 mb-2">
              <span class="font-mono font-bold text-emerald-400">⚡ Wildcard Clash</span>
              <span class="font-mono text-emerald-400 font-bold">Margin: +5.80</span>
            </div>
            <div class="space-y-2">
              <div class="flex justify-between items-center bg-slate-950 p-2.5 rounded-xl border border-emerald-500/30">
                <div>
                  <span class="font-black text-white text-sm">Show me dem TDs</span>
                  <span class="block text-slate-400 text-xs">Eric (5-6)</span>
                </div>
                <span class="font-athletic font-black text-xl text-emerald-400">115.56</span>
              </div>
              <div class="flex justify-between items-center bg-slate-950/60 p-2.5 rounded-xl border border-slate-800">
                <div>
                  <span class="font-bold text-slate-300 text-sm">Brock To The Future</span>
                  <span class="block text-slate-500 text-xs">Herrador (5-6)</span>
                </div>
                <span class="font-athletic font-bold text-lg text-slate-400">109.76</span>
              </div>
            </div>
            <p class="text-xs text-slate-400 mt-2.5 pt-2 border-t border-slate-800">
              Eric snaps his two-week slump with 115.56 points to edge Herrador by 5.80 and join the 5-6 wildcard logjam!
            </p>
          </div>

          <!-- Game 5: Robert def. Alex -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 shadow-xl md:col-span-2">
            <div class="flex justify-between items-center text-xs text-slate-400 mb-2">
              <span class="font-mono font-bold text-rose-400">💀 Narrowest Nailbiter</span>
              <span class="font-mono text-emerald-400 font-bold">Margin: +1.46</span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
              <div class="flex justify-between items-center bg-slate-950 p-2.5 rounded-xl border border-emerald-500/30">
                <div>
                  <span class="font-black text-white text-sm">WE NOT GOIN’ BACK 2 BACK</span>
                  <span class="block text-slate-400 text-xs">Robert (4-7)</span>
                </div>
                <span class="font-athletic font-black text-xl text-emerald-400">83.36</span>
              </div>
              <div class="flex justify-between items-center bg-slate-950/60 p-2.5 rounded-xl border border-slate-800">
                <div>
                  <span class="font-bold text-slate-300 text-sm">League Median Advocate 🗳</span>
                  <span class="block text-slate-500 text-xs">Alex (4-7)</span>
                </div>
                <span class="font-athletic font-bold text-lg text-slate-400">81.90</span>
              </div>
            </div>
            <p class="text-xs text-slate-400 mt-2.5 pt-2 border-t border-slate-800">
              Robert scrapes by with an 83.36 to 81.90 victory in an agonizing 1.46-point nailbiter, handing Alex the 5K toilet runner dishonor.
            </p>
          </div>
        </div>
      </section>"""

# SLIDE 10: WEEK 12 GAMEDAY HUB & LOOKAHEAD
slide_10 = """      <!-- SLIDE 10: WEEK 12 GAMEDAY HUB -->
      <section id="wk11-slide-10" class="slide space-y-4 animate-fade">
        <div class="bg-gradient-to-r from-amber-500/20 via-slate-900 to-indigo-950/80 border border-amber-500/40 rounded-2xl p-5 shadow-2xl flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div class="inline-flex items-center gap-1.5 bg-amber-500 text-slate-950 text-[10px] font-black px-2.5 py-0.5 rounded uppercase tracking-wider mb-1">
              LOOKAHEAD • WEEK 12 GAMEDAY HUB
            </div>
            <h2 class="text-2xl sm:text-3xl font-black uppercase tracking-tight text-white">⚡ Week 12 Matchup Preview</h2>
            <p class="text-xs sm:text-sm text-slate-300 mt-0.5">Penultimate regular season stretch: Herrador battles #1 seed iRob, and Joey clashes with #2 Arnulfo!</p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs bg-slate-900 border border-amber-500/30 text-amber-400 font-mono font-bold px-3 py-1 rounded-lg">Next Bounty: Highest Scoring TE ($10)</span>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Game of the Week: Herrador vs iRob -->
          <div class="bg-gradient-to-br from-indigo-950/40 via-slate-900 to-slate-900 border-2 border-indigo-500/60 rounded-2xl p-4 shadow-xl md:col-span-2">
            <div class="flex justify-between items-center text-xs text-indigo-300 mb-2 font-mono">
              <span class="font-black bg-indigo-500/20 border border-indigo-500/40 px-2 py-0.5 rounded uppercase">🔥 GAME OF THE WEEK</span>
              <span>Sunday 12:00 PM CST</span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 my-2">
              <div class="p-3 bg-slate-950 rounded-xl border border-slate-800">
                <span class="text-xs text-slate-400 font-mono">#6 Seed • 5-6 Record</span>
                <div class="text-base font-black text-white mt-0.5">Brock To The Future</div>
                <div class="text-xs text-indigo-400 font-semibold">Herrador • 1396.08 PF (#3 scoring)</div>
              </div>
              <div class="p-3 bg-slate-950 rounded-xl border border-indigo-500/40">
                <span class="text-xs text-indigo-400 font-mono font-bold">#1 Seed • 8-3 Record</span>
                <div class="text-base font-black text-white mt-0.5">Njigbas in Paris</div>
                <div class="text-xs text-emerald-400 font-semibold">iRob • 1437.56 PF (#2 scoring)</div>
              </div>
            </div>
            <p class="text-xs text-slate-300 leading-relaxed pt-2 border-t border-slate-800">
              A monumental clash with playoff seeds on the line! Herrador desperately needs a victory to crack the top 4, while iRob fights to preserve sole possession of the #1 seed.
            </p>
          </div>

          <!-- Matchup 2: Joey vs Arnulfo -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 shadow-md">
            <div class="flex justify-between items-center text-xs text-slate-400 mb-2 font-mono">
              <span>HEAVYWEIGHT CLASH</span>
              <span class="text-emerald-400 font-bold">Top 4 Matchup</span>
            </div>
            <div class="space-y-1.5 text-xs">
              <div class="flex justify-between items-center p-2 bg-slate-950 rounded-lg">
                <span class="font-bold text-white">Joey (6-5)</span>
                <span class="text-slate-400 font-mono">1329.52 PF</span>
              </div>
              <div class="flex justify-between items-center p-2 bg-slate-950 rounded-lg">
                <span class="font-bold text-amber-400">Arnulfo (8-3)</span>
                <span class="text-amber-400 font-mono font-bold">1356.66 PF</span>
              </div>
            </div>
            <p class="text-xs text-slate-400 mt-2 pt-2 border-t border-slate-800">
              Joey aims to defend his 4th playoff seed against red-hot High Roller champion Arnulfo.
            </p>
          </div>

          <!-- Matchup 3: Mark vs Alex -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 shadow-md">
            <div class="flex justify-between items-center text-xs text-slate-400 mb-2 font-mono">
              <span>MUST-WIN BATTLE</span>
              <span class="text-blue-400 font-bold">Survival vs Bye</span>
            </div>
            <div class="space-y-1.5 text-xs">
              <div class="flex justify-between items-center p-2 bg-slate-950 rounded-lg">
                <span class="font-bold text-blue-400">Mark (7-4)</span>
                <span class="text-blue-400 font-mono font-bold">1344.72 PF</span>
              </div>
              <div class="flex justify-between items-center p-2 bg-slate-950 rounded-lg">
                <span class="font-bold text-slate-300">Alex (4-7)</span>
                <span class="text-slate-400 font-mono">1339.70 PF</span>
              </div>
            </div>
            <p class="text-xs text-slate-400 mt-2 pt-2 border-t border-slate-800">
              Alex faces elimination in a must-win game, while Mark looks to secure his top 3 standing.
            </p>
          </div>

          <!-- Matchup 4: Franky vs Robert -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 shadow-md">
            <div class="flex justify-between items-center text-xs text-slate-400 mb-2 font-mono">
              <span>WILDCARD CROSSROADS</span>
              <span class="text-amber-400 font-bold">#1 Offense vs Defending Champ</span>
            </div>
            <div class="space-y-1.5 text-xs">
              <div class="flex justify-between items-center p-2 bg-slate-950 rounded-lg">
                <span class="font-bold text-white">Franky (5-6)</span>
                <span class="text-amber-400 font-mono font-bold">1450.84 PF (1st)</span>
              </div>
              <div class="flex justify-between items-center p-2 bg-slate-950 rounded-lg">
                <span class="font-bold text-slate-300">Robert (4-7)</span>
                <span class="text-slate-400 font-mono">1295.44 PF</span>
              </div>
            </div>
            <p class="text-xs text-slate-400 mt-2 pt-2 border-t border-slate-800">
              Franky's #1 offense looks to break above .500 against defending champ Robert ($77 FAAB).
            </p>
          </div>

          <!-- Matchup 5: Pedro vs Eric -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-4 shadow-md">
            <div class="flex justify-between items-center text-xs text-slate-400 mb-2 font-mono">
              <span>CELLAR CLASH</span>
              <span class="text-red-400 font-bold">Relegation Watch</span>
            </div>
            <div class="space-y-1.5 text-xs">
              <div class="flex justify-between items-center p-2 bg-slate-950 rounded-lg">
                <span class="font-bold text-red-400">Pedro (3-8)</span>
                <span class="text-red-400 font-mono">1044.18 PF</span>
              </div>
              <div class="flex justify-between items-center p-2 bg-slate-950 rounded-lg">
                <span class="font-bold text-slate-300">Eric (5-6)</span>
                <span class="text-slate-400 font-mono">1239.68 PF</span>
              </div>
            </div>
            <p class="text-xs text-slate-400 mt-2 pt-2 border-t border-slate-800">
              Pedro's last chance to close the 251-point cellar gap as Eric pushes for a .500 record.
            </p>
          </div>
        </div>
      </section>"""

# Assemble Deck 11 HTML
deck_wk11_html = f"""    <!-- ========================================== -->
    <!-- DECK 11: WEEK 11 OFFICIAL REPORT (ACTIVE)  -->
    <!-- ========================================== -->
    <div id="deck-wk11">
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

print("Deck 11 HTML assembled. Updating index.html...")

# A. Update Nav Pills
pills_pattern = r'<nav class="flex items-center gap-1\.5 sm:gap-2 overflow-x-auto no-scrollbar py-1">.*?</nav>'
html = re.sub(pills_pattern, new_nav_pills, html, count=1, flags=re.DOTALL)

# B. Update Top Header Edition Badge & Date
html = html.replace(
    'Week 10 Official Report</span>',
    'Week 11 Official Report</span>'
)
html = html.replace(
    'WEEK 10 OFFICIAL REPORT • F.F.U.C. HONORS',
    'WEEK 11 OFFICIAL REPORT • F.F.U.C. HONORS'
)
html = re.sub(
    r'<strong id="portalLastUpdated">.*?</strong>',
    '<strong id="portalLastUpdated">Nov 24, 2026 • 6:30 PM CST</strong>',
    html
)

# C. Update Archive Selector Dropdown
archive_select_pattern = r'<select id="archiveSelect" onchange="handleArchiveSelect\(this\.value\)".*?</select>'
new_archive_select = """<select id="archiveSelect" onchange="handleArchiveSelect(this.value)" class="bg-slate-900 border border-slate-700 text-xs font-mono font-bold text-amber-400 rounded-lg px-2.5 py-1 focus:outline-none focus:border-amber-400">
            <option value="wk11" selected>⚡ Week 11: Official Report (Active)</option>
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
            <option value="locked" disabled>🔒 Week 12 (Upcoming)</option>
          </select>"""
html = re.sub(archive_select_pattern, new_archive_select, html, count=1, flags=re.DOTALL)

# D. Update Ticker Text
ticker_segment = """<span>👑 <strong>High Roller Champion:</strong> <span class="text-amber-400 font-bold">Arnulfo (MyDakMakesHerWaddle)</span> detonates for <span class="text-emerald-400 font-bold">142.50 PTS</span> to tie for 1st!</span><span class="text-slate-500">•</span><span>⚡ <strong>$10 Bounty Winner (WR Crown):</strong> <span class="text-amber-400 font-bold">Franky (CULT OF THE LAMB)</span> pockets $10 behind CeeDee Lamb's <span class="text-emerald-400 font-bold">24.70 PTS</span>!</span><span class="text-slate-500">•</span><span>🚀 <strong>Deadlock at the Summit:</strong> <span class="text-amber-400 font-bold">iRob & Arnulfo</span> tied atop the league at <span class="text-emerald-400 font-bold">8-3</span>!</span><span class="text-slate-500">•</span><span>💔 <strong>Heartbreak of the Week:</strong> <span class="text-amber-400 font-bold">Franky (118.44 PTS)</span> drops top losing score in Game of the Week!</span><span class="text-slate-500">•</span><span>🎯 <strong>Pick-Em Solo Leader:</strong> <span class="text-amber-400 font-bold">iRob</span> extends lead with <span class="text-emerald-400 font-bold">110.0 PTS</span>!</span><span class="text-slate-500">•</span><span>🚽 <strong>5K Toilet Danger Zone:</strong> <span class="text-red-400 font-bold">Pedro</span> anchored at 3-8 (1044.18 PF), trailing safety by 251.26 pts with $0 FAAB!</span><span class="text-slate-500">•</span><span>🏃 <strong>Weekly Toilet Runner:</strong> <span class="text-red-400 font-bold">Alex</span> slumps to low score with <span class="text-red-400 font-bold">81.90 PTS</span> in 1.46 nailbiter!</span>"""

new_ticker = f"""<div class="ticker-wrap flex-1 min-w-0">
        <div class="ticker-content text-slate-200 text-xs">
          <!-- Segment A -->
          <div class="inline-flex items-center gap-6 pr-6">{ticker_segment}</div>

          <!-- Segment B (Identical for seamless infinite loop) -->
          <div class="inline-flex items-center gap-6 pr-6" aria-hidden="true">{ticker_segment}</div>
        </div>
      </div>"""

html = re.sub(r'<div class="ticker-wrap flex-1 min-w-0">.*?(?=<!-- Quick Action Tab Button -->)', new_ticker + "\n\n      ", html, count=1, flags=re.DOTALL)

# E. Insert or Replace Deck 11
if '<div id="deck-wk11">' in html:
    print("Replacing existing deck-wk11...")
    deck_wk11_pattern = r'<div id="deck-wk11">.*?</div>\s*(?=<!-- ========================================== -->\s*<!-- DECK 10)'
    html = re.sub(deck_wk11_pattern, deck_wk11_html + "\n\n    ", html, count=1, flags=re.DOTALL)
elif '<div id="deck-wk10">' in html:
    print("Archiving deck-wk10 and inserting deck-wk11...")
    m_deck10 = re.search(r'(<div id="deck-wk10">.*?</div>\s*<!-- ========================================== -->\s*<!-- DECK 9)', html, re.DOTALL)
    if m_deck10:
        deck10_str = m_deck10.group(1)
        deck10_str_fixed = deck10_str.replace('id="broadcastAudio"', 'id="broadcastAudioWk10"')
        deck10_str_fixed = deck10_str_fixed.replace('id="broadcastPlayBtn"', 'id="broadcastPlayBtnWk10"')
        deck10_str_fixed = deck10_str_fixed.replace('id="playIcon"', 'id="playIconWk10"')
        deck10_str_fixed = deck10_str_fixed.replace('id="pauseIcon"', 'id="pauseIconWk10"')
        deck10_str_fixed = deck10_str_fixed.replace('id="audioPulseRing"', 'id="audioPulseRingWk10"')
        deck10_str_fixed = deck10_str_fixed.replace('id="audioWaveform"', 'id="audioWaveformWk10"')
        deck10_str_fixed = deck10_str_fixed.replace('id="broadcastTitleText"', 'id="broadcastTitleTextWk10"')
        deck10_str_fixed = deck10_str_fixed.replace('id="broadcastDescText"', 'id="broadcastDescTextWk10"')
        deck10_str_fixed = deck10_str_fixed.replace('id="audioCurrentTime"', 'id="audioCurrentTimeWk10"')
        deck10_str_fixed = deck10_str_fixed.replace('id="audioDuration"', 'id="audioDurationWk10"')
        deck10_str_fixed = deck10_str_fixed.replace('id="audioProgressBar"', 'id="audioProgressBarWk10"')
        html = html.replace(deck10_str, deck10_str_fixed)

    html = html.replace('<div id="deck-wk10">', '<div id="deck-wk10" style="display:none;">')
    html = html.replace('<div id="deck-wk10" style="display:none;">', deck_wk11_html + '\n\n    <!-- ========================================== -->\n    <!-- DECK 10: WEEK 10 OFFICIAL REPORT (ARCHIVED)  -->\n    <!-- ========================================== -->\n    <div id="deck-wk10" style="display:none;">')

# F. Update JavaScript handleArchiveSelect to support wk11
old_archive_func = r'function handleArchiveSelect\(val\) \{.*?(?=function switchVoice|function copySleeperBlast|function prevSlide)'
new_archive_func = """function handleArchiveSelect(val) {
      if (val === 'wk1' || val === 'wk2' || val === 'wk3' || val === 'wk4' || val === 'wk5' || val === 'wk6' || val === 'wk7' || val === 'wk8' || val === 'wk9' || val === 'wk10' || val === 'wk11') {
        currentEdition = val;
        currentSlide = 0;
        const d1 = document.getElementById('deck-wk1');
        const d2 = document.getElementById('deck-wk2');
        const d3 = document.getElementById('deck-wk3');
        const d4 = document.getElementById('deck-wk4');
        const d5 = document.getElementById('deck-wk5');
        const d6 = document.getElementById('deck-wk6');
        const d7 = document.getElementById('deck-wk7');
        const d8 = document.getElementById('deck-wk8');
        const d9 = document.getElementById('deck-wk9');
        const d10 = document.getElementById('deck-wk10');
        const d11 = document.getElementById('deck-wk11');

        if (d1) d1.style.display = (val === 'wk1') ? 'block' : 'none';
        if (d2) d2.style.display = (val === 'wk2') ? 'block' : 'none';
        if (d3) d3.style.display = (val === 'wk3') ? 'block' : 'none';
        if (d4) d4.style.display = (val === 'wk4') ? 'block' : 'none';
        if (d5) d5.style.display = (val === 'wk5') ? 'block' : 'none';
        if (d6) d6.style.display = (val === 'wk6') ? 'block' : 'none';
        if (d7) d7.style.display = (val === 'wk7') ? 'block' : 'none';
        if (d8) d8.style.display = (val === 'wk8') ? 'block' : 'none';
        if (d9) d9.style.display = (val === 'wk9') ? 'block' : 'none';
        if (d10) d10.style.display = (val === 'wk10') ? 'block' : 'none';
        if (d11) d11.style.display = (val === 'wk11') ? 'block' : 'none';

        // Update pills
        const pills = document.querySelectorAll('.nav-pill');
        pills.forEach((p, idx) => {
          if (idx === 0) {
            p.className = 'nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-amber-500 text-slate-950 font-bold';
          } else {
            p.className = 'nav-pill px-3 py-1.5 rounded-full text-xs font-semibold whitespace-nowrap transition bg-slate-900 text-slate-400 hover:text-white';
          }
        });

        // Hide all slides across all decks
        document.querySelectorAll('.slide').forEach(s => s.classList.remove('active'));
        // Activate first slide of selected deck
        const first = document.getElementById(`${val}-slide-0`);
        if (first) first.classList.add('active');

        const ind = document.getElementById('slideIndicator');
        if (ind) ind.innerText = `Slide 1 / 11`;
      }
    }

    """
html = re.sub(old_archive_func, new_archive_func, html, count=1, flags=re.DOTALL)

# G. Update default currentEdition to wk11
html = html.replace("let currentEdition = 'wk10';", "let currentEdition = 'wk11';")

# H. Update copySleeperBlast
old_blast_pattern = r'function copySleeperBlast\(\) \{.*?(?=function|\Z)'
new_blast_func = """function copySleeperBlast() {
      const blast = `🏈 F.F.U.C. WEEK 11 OFFICIAL REPORT IS LIVE! 🏈
The regular season enters the home stretch with championship deadlocks and playoff chaos!

👑 HIGH ROLLER CHAMPION:
• Arnulfo (MyDakMakesHerWaddle) detonates for 142.50 PTS, routing Pedro by 24 to tie iRob atop the league at 8-3!

⚡ $10 BOUNTY WINNER (Highest Scoring WR):
• Franky (CULT OF THE LAMB) claims the $10 cash bounty behind CeeDee Lamb's 24.70-point masterclass!

🔥 GAME OF THE WEEK:
• iRob turns away Franky 135.70 to 118.44 (17.26 margin) to preserve the #1 overall seed!

💔 HEARTBREAK OF THE WEEK:
• Franky drops 118.44 PTS in the loss, sitting at 5-6 despite having the #1 scoring offense in FFUC (1,450.84 PF)!

🎯 PICK-EM LEADERBOARD ($45 Pot):
• iRob extends his solo lead to 110.0 pts! Robert in 2nd (108.0) & a 3-way tie for 3rd at 105.0!

🚽 5K TOILET RUNNER & BAR TAB METER:
• Alex posts the low score of the week (81.90 PTS) in a cruel 1.46-pt loss. Pedro remains anchored in the cellar at 1,044.18 PF (-251.26 deficit) with $0 FAAB!

⚔️ WEEK 12 PREVIEW:
• Game of the Week: Herrador vs #1 seed iRob! Week 12 Bounty: Highest Scoring TE ($10)!

🎙️ Neural audio broadcast, power rankings, and full interactive deck live now:
👉 https://ffucleague.com`;

      navigator.clipboard.writeText(blast).then(() => {
        const btn = document.getElementById('copyBlastBtn');
        const orig = btn.innerHTML;
        btn.innerHTML = '✅ Copied Week 11 Blast!';
        setTimeout(() => { btn.innerHTML = orig; }, 2500);
      });
    }
"""
html = re.sub(old_blast_pattern, new_blast_func, html, count=1, flags=re.DOTALL)

# Write updated index.html
with open(INDEX_PATH, "wb") as f:
    f.write(html.encode("utf-8"))

print("🎉 Successfully built and updated index.html with Week 11 deck!")
