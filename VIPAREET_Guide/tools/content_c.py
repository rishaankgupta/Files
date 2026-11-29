# -*- coding: utf-8 -*-
"""Guide part C: route game, program, simulator, spreadsheet."""

P = "Programs/route_equilibrium.py"

BLOCKS = [
    # ================================================================== 13. ROUTE GAME
    ("h1", "13. Investigation 2: the route game", "13. Investigation 2: route game"),
    ("p", "The game tests one thing: do real people, choosing only for themselves, end up where the mathematics says? "
          "Theory: 35 minutes each with the shortcut closed, 40 minutes each with it open. It takes about 40 minutes.",
     "Game ek cheez test karta hai: kya asli log, sirf apne liye choose karte hue, wahin pahunchte hain jahan maths kehti "
     "hai? Theory: shortcut band ho toh har ek ko 35 minute, khula ho toh har ek ko 40 minute. Lagbhag 40 minute lagte "
     "hain."),
    ("img", "fig_game_map.png", 0.8, "Figure 8. The game map (page 2 of the kit, printed large).",
     "Figure 8. Game ka map (kit ka page 2, bada print)."),
    ("h2", "13.1 Prepare (the day before)", "13.1 Taiyaari (ek din pehle)"),
    ("steps", [
        ("Book 20 classmates for 40 minutes and a room with a wall or projector. Ask a teacher to be present.",
         "20 classmates ko 40 minute ke liye bulao aur ek kamra jahan deewar ya projector ho. Ek teacher ko saath rakho."),
        ("Print Route_Game_Kit.pdf: page 1 (host), page 2 (map, A3 if possible), page 3 (player rules, 2 copies), "
         "pages 4-23 (one slip page per player), pages 24-26 (record sheet, score sheet, time board).",
         "Route_Game_Kit.pdf print karo: page 1 (host), page 2 (map, ho sake toh A3), page 3 (player rules, 2 copies), "
         "pages 4-23 (har player ka ek slip page), pages 24-26 (record sheet, score sheet, time board)."),
        ("Cut each player's 10 slips and clip them together with the player's number on top. Write numbers 1-20 on "
         "the car tokens with a marker.", "Har player ki 10 slips kaato aur unke number ke saath clip kar do. Car "
         "tokens par marker se 1-20 number likho."),
        ("Cut a green paper strip long enough to lie on the map from P to Q: this is the shortcut. Keep it hidden.",
         "Hari kaagaz ki patti kaato jo map par P se Q tak aa jaaye: yeh shortcut hai. Ise chhupa kar rakho."),
        ("Decide roles: Student A = host (reads rules, announces times); Student B = recorder (types counts into "
         "sheet '5 Route game' on the laptop); one friend = collector (collects slips).", "Roles tay karo: Student A = "
         "host (rules padhta hai, times announce karta hai); Student B = recorder (laptop par sheet '5 Route game' mein "
         "counts type karta hai); ek dost = collector (slips ikattha karta hai)."),
        ("Decide the prize (for the lowest total time) and tell the players only that: lowest total time wins.",
         "Prize tay karo (sabse kam total time ke liye) aur players ko sirf itna batao: sabse kam total time jeetega."),
    ]),
    ("h2", "13.2 What the host says", "13.2 Host kya bolega"),
    ("p", "'You are 20 drivers going from S to E. Each round, secretly circle one route on your slip. S-P and Q-E are "
          "city roads: 1 minute for every car on them. S-Q and P-E are highways: always 25 minutes. Your time is the "
          "sum of your roads. After 10 rounds, the lowest total wins. No talking about your choice.'",
     "'Tum 20 drivers ho jo S se E jaa rahe ho. Har round mein apni slip par chupke se ek rasta gol karo. S-P aur Q-E "
     "city roads hain: har car ke liye 1 minute. S-Q aur P-E highways hain: hamesha 25 minute. Tumhara time tumhare "
     "roads ka jod hai. 10 rounds ke baad sabse kam total jeetega. Apni choice ke baare mein baat mat karna.'"),
    ("h2", "13.3 Each round (about 3 minutes)", "13.3 Har round (lagbhag 3 minute)"),
    ("steps", [
        ("Host: 'Round n. Circle your route now.' Give 30 seconds.", "Host: 'Round n. Ab apna rasta gol karo.' 30 "
         "second do."),
        ("Collector collects all 20 slips into the bowl. Recorder counts TOP, BOTTOM and ZIGZAG (the total must be "
         "20).", "Collector saari 20 slips bowl mein ikattha karta hai. Recorder TOP, BOTTOM aur ZIGZAG ginta hai (kul "
         "20 hona chahiye)."),
        ("Recorder types the three counts into sheet 5 (it computes the times). Or compute by hand: cars on S-P = TOP "
         "+ ZIGZAG; cars on Q-E = BOTTOM + ZIGZAG; TOP time = cars on S-P + 25; BOTTOM time = 25 + cars on Q-E; "
         "ZIGZAG time = cars on S-P + cars on Q-E.", "Recorder teeno counts sheet 5 mein type karta hai (woh times "
         "nikaal deti hai). Ya haath se: S-P par cars = TOP + ZIGZAG; Q-E par cars = BOTTOM + ZIGZAG; TOP time = S-P "
         "par cars + 25; BOTTOM time = 25 + Q-E par cars; ZIGZAG time = S-P par cars + Q-E par cars."),
        ("Host announces the three times, writes them on the time board, and places the car tokens on the routes.",
         "Host teeno times announce karta hai, time board par likhta hai, aur car tokens raston par rakhta hai."),
        ("Each player writes his own time on the score sheet (pass it around, or call names).", "Har player apna time "
         "score sheet par likhta hai (sheet ghumao, ya naam bulao)."),
        ("Rounds 1-4: shortcut closed. Before round 5, put the green strip on the map and say: 'A new free road P to Q "
         "has opened.' Rounds 5-10: open.", "Round 1-4: shortcut band. Round 5 se pehle hari patti map par rakho aur "
         "bolo: 'P se Q tak ek naya free road khul gaya hai.' Round 5-10: khula."),
    ]),
    ("h2", "13.4 After round 10", "13.4 Round 10 ke baad"),
    ("steps", [
        ("Add up each player's 10 times; give the prize to the lowest total.", "Har player ke 10 times jodo; sabse kam "
         "total wale ko prize do."),
        ("Show the sheet-5 graph of the average time per round against the theory lines (35 and 40).", "Sheet 5 ka "
         "graph dikhao: har round ka average time, theory lines (35 aur 40) ke saath."),
        ("Ask the players: 'Did the new road make us faster or slower? Why did you choose zigzag?' Write down 3-5 "
         "answers word for word in the logbook.", "Players se poocho: 'Naye road ne hamein tez kiya ya slow? Tumne "
         "zigzag kyun chuna?' Logbook mein 3-5 jawaab shabd-sha-shabd likho."),
        ("Optional, if time allows: play 2 more rounds with the shortcut closed again. Theory says times drop back to "
         "35. Sheet 5 has rows for rounds 11 and 12 (type 0 under 'shortcut open?').", "Optional, time ho toh: shortcut "
         "phir band karke 2 aur rounds khelo. Theory kehti hai times wapas 35 ho jaayenge. Sheet 5 mein round 11 aur 12 "
         "ki rows hain ('shortcut open?' mein 0 likho)."),
    ]),
    ("h2", "13.5 How to read the results", "13.5 Results kaise padhein"),
    ("bul", [
        ("**Rounds 1-4 near 35** and **rounds 5-10 moving towards 40**: people behaved like the theory. Count how many "
         "rounds it took to reach 40 (or how close they got).", "**Round 1-4 ke paas 35** aur **round 5-10 mein 40 ki "
         "taraf**: log theory jaisa behave kiye. Gino kitne rounds mein 40 pahunche (ya kitne paas aaye)."),
        ("**Some players stay on top or bottom:** they may be cautious, or trying to help the group, or guessing. The "
         "theory assumes everybody is selfish and thinks clearly. Report what you saw honestly.", "**Kuch players top "
         "ya bottom par ruke rahe:** shayad woh savdhaan the, ya group ki madad kar rahe the, ya guess kar rahe the. "
         "Theory maanti hai ki sab selfish hain aur saaf sochte hain. Jo dekha imaandari se batao."),
        ("A laboratory study with paid volunteers (Rapoport and others, 2009) also found that, with experience, "
         "players moved towards the worse equilibrium after the new road was added. Your class is a much smaller test "
         "of the same idea.", "Paise lekar khelne wale volunteers ki ek lab study (Rapoport aur saathi, 2009) ne bhi "
         "paaya ki anubhav ke saath players naya road judne ke baad bure equilibrium ki taraf gaye. Tumhari class usi "
         "idea ka bahut chhota test hai."),
        ("Average time with the shortcut open above 35 means the shortcut made the group slower: the Braess paradox "
         "in real people.", "Shortcut khule hone par average time 35 se zyada matlab shortcut ne group ko slow kiya: "
         "asli logon mein Braess paradox."),
    ]),
    ("note", "TIP", "Keep the slips: they are your raw data. Photograph the filled score sheet and record sheet for the "
                    "logbook and the stall.",
     "Slips sambhaal kar rakho: yeh tumhara raw data hai. Bhari hui score sheet aur record sheet ki photo logbook aur "
     "stall ke liye lo."),

    # ================================================================== 14. PROGRAM
    ("h1", "14. Investigation 3: the program, stage by stage", "14. Investigation 3: program, stage by stage"),
    ("p", "You will TYPE the program yourselves, one stage at a time, and test each stage before the next. Typing it "
          "(not copy-pasting) is how you learn it well enough to explain every line to a judge. The finished file is "
          "Programs/route_equilibrium.py: compare with it if you get stuck.",
     "Tum program KHUD TYPE karoge, ek stage ek baar mein, aur agla stage shuru karne se pehle har stage test karoge. "
     "Type karna (copy-paste nahi) hi tumhe itna sikhata hai ki judge ko har line samjha sako. Poori file "
     "Programs/route_equilibrium.py hai: atak jao toh usse milao."),
    ("h2", "14.1 Set up Python", "14.1 Python set up karo"),
    ("steps", [
        ("Install Python 3.10 or newer from python.org. On Windows, tick 'Add Python to PATH' in the installer.",
         "python.org se Python 3.10 ya naya install karo. Windows par installer mein 'Add Python to PATH' tick karo."),
        ("Open a terminal (Windows: Command Prompt) and type: `python -m pip install matplotlib numpy`",
         "Terminal kholo (Windows: Command Prompt) aur type karo: `python -m pip install matplotlib numpy`"),
        ("Make a folder VIPAREET_program. Open IDLE (comes with Python), choose File > New File, and save it there as "
         "route_equilibrium.py.", "VIPAREET_program naam ka folder banao. IDLE kholo (Python ke saath aata hai), File "
         "> New File chuno, aur use wahan route_equilibrium.py naam se save karo."),
        ("To run: in IDLE press F5. Or in the terminal, inside the folder: `python route_equilibrium.py`",
         "Chalane ke liye: IDLE mein F5 dabao. Ya terminal mein, folder ke andar: `python route_equilibrium.py`"),
    ]),
    ("note", "TIP", "No laptop free? Google Colab (colab.research.google.com) runs Python in a browser, even on a phone. "
                    "Paste each stage into a cell. The slider simulator needs a real computer, though.",
     "Laptop free nahi? Google Colab (colab.research.google.com) browser mein Python chalata hai, phone par bhi. Har "
     "stage ek cell mein daalo. Lekin slider simulator ke liye asli computer chahiye."),
    ("h2", "14.2 Stage 1: describe the roads", "14.2 Stage 1: roads ka varnan"),
    ("codefile", P, "VIPAREET - route program", "STAGE 2"),
    ("p", "A **dictionary** maps each road's name to a pair (kind, value). 'variable' roads take value x drivers "
          "minutes; 'fixed' roads take value minutes. The game uses per_driver = 1 and fixed = 25; the textbook uses "
          "0.01 (that is T/100) and 45. `extra` lets us add a new road such as the shortcut P-Q.",
     "**Dictionary** har road ke naam ko ek pair (kind, value) se jodta hai. 'variable' roads value x drivers minute "
     "leti hain; 'fixed' roads value minute. Game mein per_driver = 1 aur fixed = 25; textbook mein 0.01 (yaani T/100) "
     "aur 45. `extra` se hum naya road jod sakte hain, jaise shortcut P-Q."),
    ("p", "**Test it.** At the end of the file type `print(make_roads(1, 25))` and run. You should see the four roads. "
          "Delete the test line afterwards.",
     "**Test karo.** File ke end mein `print(make_roads(1, 25))` type karke chalao. Chaaron roads dikhne chahiye. Baad "
     "mein test line hata do."),
    ("out", "{'S-P': ('variable', 1), 'P-E': ('fixed', 25), 'S-Q': ('fixed', 25), 'Q-E': ('variable', 1)}"),
    ("h2", "14.3 Stage 2: find every route", "14.3 Stage 2: har rasta dhoondho"),
    ("codefile", P, "STAGE 2", "STAGE 3"),
    ("p", "`walk` is a **recursive** function: from a place, it tries every road that starts there and leads somewhere "
          "not yet visited, and calls itself from the new place. When it reaches E, it saves the path. This is how "
          "the program discovers that the shortcut creates a new route without being told.",
     "`walk` ek **recursive** function hai: kisi jagah se, woh har road try karta hai jo wahan se shuru hokar kisi nayi "
     "jagah jaata hai, aur nayi jagah se khud ko call karta hai. E pahunchne par path save karta hai. Isi tarah program "
     "khud pata laga leta hai ki shortcut ne naya rasta bana diya, bina bataye."),
    ("p", "**Test:** `print(all_routes(make_roads(1, 25, {\"P-Q\": (\"fixed\", 0)})))` should show three routes:",
     "**Test:** `print(all_routes(make_roads(1, 25, {\"P-Q\": (\"fixed\", 0)})))` teen raste dikhane chahiye:"),
    ("out", "{'S-P-E': ['S-P', 'P-E'], 'S-P-Q-E': ['S-P', 'P-Q', 'Q-E'], 'S-Q-E': ['S-Q', 'Q-E']}"),
    ("h2", "14.4 Stage 3: travel times", "14.4 Stage 3: travel times"),
    ("codefile", P, "STAGE 3", "STAGE 4"),
    ("p", "`counts` says how many drivers use each route. `road_loads` adds them up road by road (a driver on S-P-Q-E "
          "uses three roads). `route_times` adds the times of a route's roads. `average_time` weights each route's "
          "time by its number of drivers.",
     "`counts` batata hai har raste par kitne drivers hain. `road_loads` unhe road-wise jodta hai (S-P-Q-E wala driver "
     "teen roads use karta hai). `route_times` raste ki roads ke times jodta hai. `average_time` har raste ke time ko "
     "uske drivers ki ginti se weight karta hai."),
    ("p", "**Test:** `roads = make_roads(1, 25)`, `routes = all_routes(roads)`, then "
          "`print(route_times(roads, routes, {\"S-P-E\": 12, \"S-Q-E\": 8}))` gives 37 and 33 minutes (12 + 25 and "
          "25 + 8), and `average_time` gives 35.4.",
     "**Test:** `roads = make_roads(1, 25)`, `routes = all_routes(roads)`, phir "
     "`print(route_times(roads, routes, {\"S-P-E\": 12, \"S-Q-E\": 8}))` 37 aur 33 minute deta hai (12 + 25 aur "
     "25 + 8), aur `average_time` 35.4 deta hai."),
    ("out", "{'S-P-E': 37, 'S-Q-E': 33}\n35.4"),
    ("h2", "14.5 Stage 4: Rosenthal's potential", "14.5 Stage 4: Rosenthal ka potential"),
    ("codefile", P, "STAGE 4", "STAGE 5"),
    ("p", "For each road it adds the time the 1st, 2nd, ... last driver would take on it. **Test:** with 10 and 10 the "
          "potential is 610 (55 + 250 + 250 + 55); with 11 and 9 it is 611. Moving one driver from 11/9 to 10/10 saves "
          "him 1 minute (36 to 35), and the potential falls by exactly 1.",
     "Har road ke liye woh 1st, 2nd, ... aakhri driver ka time jodta hai. **Test:** 10 aur 10 par potential 610 hai "
     "(55 + 250 + 250 + 55); 11 aur 9 par 611. Ek driver ko 11/9 se 10/10 karne par uske 1 minute bachte hain (36 se "
     "35), aur potential theek 1 ghatta hai."),
    ("h2", "14.6 Stage 5: one driver at a time", "14.6 Stage 5: ek baar mein ek driver"),
    ("codefile", P, "STAGE 5", "STAGE 6"),
    ("p", "`one_better_move` looks for ONE driver who would be strictly faster on another route, counting the fact that "
          "he himself adds to the new route's traffic. `find_equilibrium` starts with the drivers spread evenly and "
          "keeps making such moves until none is left. The `assert` line stops the program if the potential ever fails "
          "to fall: it never does. `settle` returns just the final average; `spring_formula` is the tent formula of "
          "chapter 3 written for roads; `report` prints a neat table.",
     "`one_better_move` EK aisa driver dhoondhta hai jo doosre raste par strictly tez hoga, yeh bhi ginte hue ki woh "
     "khud naye raste ka traffic badhayega. `find_equilibrium` drivers ko barabar baant kar shuru karta hai aur aise "
     "moves karta rehta hai jab tak koi na bache. `assert` line program rok deti hai agar potential kabhi na ghate: "
     "aisa kabhi nahi hota. `settle` sirf aakhri average deta hai; `spring_formula` chapter 3 ka tent formula roads ke "
     "liye hai; `report` saaf table print karta hai."),
    ("h2", "14.7 Stage 6: the experiments", "14.7 Stage 6: experiments"),
    ("codefile", P, "STAGE 6", None),
    ("p", "Run the whole file (it takes about half a minute because of part 4). This is the output you should get:",
     "Poori file chalao (part 4 ki wajah se lagbhag aadha minute lagta hai). Tumhe yeh output milna chahiye:"),
    ("outfile", "work/route_output.txt", "1. CLASSROOM GAME", "3. TEST EACH"),
    ("outfile", "work/route_output.txt", "3. TEST EACH", None),
    ("h2", "14.8 What the output means", "14.8 Output ka matlab"),
    ("bul", [
        ("**Part 1:** without the shortcut the drivers are already settled (0 moves) at 35 minutes. With it, 18 single "
         "moves take everybody to zigzag at 40 minutes, and the potential falls at every move (521 down to 420).",
         "**Part 1:** bina shortcut drivers pehle se settled hain (0 moves) 35 minute par. Shortcut ke saath 18 single "
         "moves sabko zigzag par 40 minute pe le jaate hain, aur har move par potential ghatta hai (521 se 420 tak)."),
        ("**Part 2:** the program reproduces the textbook: 65 minutes, then 80 with the shortcut; a lone switcher "
         "would need 85.", "**Part 2:** program textbook dohraata hai: 65 minute, phir shortcut ke saath 80; akela "
         "badalne wala 85 lega."),
        ("**Part 3:** a free road P to Q HURTS (35 to 40). A free road Q to P changes nothing: its route S-Q-P-E takes "
         "50 minutes, so nobody uses it. Not every new road matters.", "**Part 3:** free road P se Q NUKSAAN karta hai "
         "(35 se 40). Free road Q se P kuch nahi badalta: uska rasta S-Q-P-E 50 minute leta hai, toh koi use nahi "
         "karta. Har naya road farak nahi daalta."),
        ("**Part 4:** with 2,000 drivers the program agrees with the spring formula within 0.02 minutes for every "
         "shortcut time c. The shortcut hurts whenever c is below 15 minutes, worst at c = 5 (45 minutes).",
         "**Part 4:** 2,000 drivers ke saath program har shortcut time c par spring formula se 0.02 minute ke andar "
         "milta hai. Shortcut tab nuksaan karta hai jab c 15 minute se kam ho, sabse bura c = 5 par (45 minute)."),
        ("**With only 20 drivers**, for c between 5 and 11 the program settles a little lower (for example 43.1 instead "
         "of 45 at c = 5). Each driver changes a road's time by a whole minute, so several different settled states "
         "exist and the program stops at one of them. With many drivers this effect disappears. This is a real "
         "insight about small groups, not an error.", "**Sirf 20 drivers ke saath**, c 5 se 11 ke beech program thoda "
         "neeche settle hota hai (jaise c = 5 par 45 ki jagah 43.1). Har driver road ka time poore ek minute se badalta "
         "hai, isliye kai alag settled states hote hain aur program unmein se ek par rukta hai. Bahut drivers ke saath "
         "yeh asar gayab ho jaata hai. Yeh chhote groups ke baare mein ek asli samajh hai, galti nahi."),
    ]),
    ("img", "shortcut_sweep.png", 0.75,
     "Figure 9. Average travel time against the shortcut's time c, computed by the program (points) and by the spring "
     "formula (line). Computed results of the model, not measured data.",
     "Figure 9. Shortcut ke time c ke against average travel time, program (points) aur spring formula (line) se "
     "nikala gaya. Model ke computed results, measured data nahi."),
    ("note", "TIP", "Experiments to try (we ran them): with 20 drivers, a free shortcut HURTS only when the fixed roads "
                    "take between 10 and 30 minutes. Fixed 12 gives 22 to 24 minutes; fixed 30 gives 40 and 40 (no "
                    "change); fixed 35 gives 45 to 40 (the shortcut HELPS); fixed 8 changes nothing. A direct road "
                    "S-E of 50 minutes is never used.",
     "Try karne wale experiments (humne chalaaye): 20 drivers ke saath free shortcut tabhi NUKSAAN karta hai jab fixed "
     "roads 10 se 30 minute ke beech hon. Fixed 12 par 22 se 24 minute; fixed 30 par 40 aur 40 (koi badlaav nahi); "
     "fixed 35 par 45 se 40 (shortcut MADAD karta hai); fixed 8 par kuch nahi badalta. 50 minute ka seedha road S-E "
     "kabhi use nahi hota."),

    # ================================================================== 15. SIMULATOR
    ("h1", "15. The slider simulator (for the stall)", "15. Slider simulator (stall ke liye)"),
    ("img", "sim_b21.png", 1.0,
     "Figure 10. The simulator: the network before and after (left), the predicted tent with the current b as a red "
     "dot (top right), and the forces in every part (bottom right).",
     "Figure 10. Simulator: network pehle aur baad (left), predicted tent jismein abhi ka b laal dot hai (upar right), "
     "aur har part ki force (neeche right)."),
    ("steps", [
        ("Copy Programs/viparet_simulator.py to the laptop. Install matplotlib and numpy (chapter 14.1).",
         "Programs/viparet_simulator.py laptop par copy karo. matplotlib aur numpy install karo (chapter 14.1)."),
        ("Run `python viparet_simulator.py`. A window opens. Drag the sliders with the mouse.", "`python "
         "viparet_simulator.py` chalao. Ek window khulegi. Mouse se sliders khiskao."),
        ("**string length b:** watch the red dot move along the tent; the drawing shows strings going slack or tight.",
         "**string length b:** laal dot ko tent par chalte dekho; drawing dikhati hai strings dheeli ya tight ho rahi "
         "hain."),
        ("**weight, k, L0, a:** the whole tent moves and changes height (peak = W/(2k)).", "**weight, k, L0, a:** poora "
         "tent khisakta hai aur oonchai badalti hai (peak = W/(2k))."),
        ("**initial tension F0:** the tent slides left; if F0 reaches W/2 a warning appears.", "**initial tension F0:** "
         "tent left khisakta hai; F0, W/2 tak pahunche toh warning aati hai."),
        ("**joint mass:** adds rings, tabs and half-springs; the peak gets a short flat top, like the spreadsheet.",
         "**joint mass:** rings, tabs aur aadhe springs jodta hai; peak par chhota flat top banta hai, spreadsheet "
         "jaisa."),
        ("Set the sliders to YOUR measured k, L0eff, a, weight and joint mass to show your own prediction. Reset "
         "returns to the planned values.", "Apne measured k, L0eff, a, weight aur joint mass par sliders set karo taaki "
         "tumhari apni prediction dikhe. Reset planned values par wapas le jaata hai."),
        ("To save a picture for the poster: `python viparet_simulator.py --save pic.png --b 19 --m 150`",
         "Poster ke liye picture save karne ke liye: `python viparet_simulator.py --save pic.png --b 19 --m 150`"),
    ]),
    ("p", "**Stall demo with the simulator (60 seconds):** 'This is our model on the computer. When b is short, the "
          "link is loose and nothing happens. As b grows, the weight rises more and more after the pin is pulled, up "
          "to this peak. Then the safety strings were already loose, everybody used the shortcut, and the rise "
          "shrinks. Past here the weight drops: the shortcut was really helping. Now compare with our real "
          "measurements on the poster.'",
     "**Simulator ke saath stall demo (60 second):** 'Yeh computer par hamara model hai. Jab b chhota hai, link dheela "
     "hai aur kuch nahi hota. b badhne par, pin kheenchne ke baad weight zyada se zyada uthta hai, is peak tak. Phir "
     "safety strings pehle se dheeli thi, sab shortcut use kar rahe the, aur rise ghatta hai. Yahan ke baad weight "
     "girta hai: shortcut sach mein madad kar raha tha. Ab poster par hamare asli measurements se milao.'"),
    ("note", "IMPORTANT", "The simulator is a teaching tool built from the same equations. It is not data. Always say "
                          "'the model predicts', never 'we measured', when you show it.",
     "Simulator unhi equations se bana ek teaching tool hai. Yeh data nahi hai. Dikhate samay hamesha 'model predict "
     "karta hai' bolo, kabhi 'humne measure kiya' nahi."),

    # ================================================================== 16. SPREADSHEET
    ("h1", "16. The spreadsheet, sheet by sheet", "16. Spreadsheet, sheet by sheet"),
    ("p", "Open Spreadsheet/VIPAREET_Data_and_Prediction.xlsx in Excel, or upload it to Google Drive and open it with "
          "Google Sheets. **Yellow cells: you type. Green cells: calculated; never type in them.** Keep a copy of the "
          "empty file.",
     "Spreadsheet/VIPAREET_Data_and_Prediction.xlsx ko Excel mein kholo, ya Google Drive par upload karke Google Sheets "
     "se kholo. **Peeli cells: tum type karo. Hari cells: calculate hoti hain; inmein kabhi type mat karo.** Khaali file "
     "ki ek copy rakh lo."),
    ("table", ["Sheet", "You type", "It gives you", "Hinglish"], [
        ["1 Calibration", "spring and ring masses, H0, pointer readings for 20-250 g, the re-reading, unloaded "
         "length", "k, L0eff, F0, largest misfit, 'returns?' check, matched-pair check, graphs",
         "k, L0eff, F0, sabse bada misfit, 'returns?' aur matched-pair check, graphs"],
        ["2 Prediction", "a, W1, W2, ring E, tab, pointer, space to tray, hanger height", "joint weights, lower edge, "
         "flat top, peak, upper edge, where lines should cross, b range to make, tray check, tent table and graph",
         "joint weights, edges, peak, b ki range, tray check, tent table aur graph"],
        ["3 Measure W1 / 4 Measure W2", "b on jig, b checked, 3 before and 3 after readings, optional override",
         "rises, mean, +/-, predicted, difference, case, line fits, measured edges and peak, PASS / CHECK, graph",
         "rise, mean, +/-, predicted, fark, case, line fits, measured edges, PASS / CHECK, graph"],
        ["5 Route game", "per-driver and fixed minutes, shortcut open (1/0), three counts per round", "times, average, "
         "theory, checks, graph", "times, average, theory, checks, graph"],
    ], [2.2, 3.6, 4.2, 3.4]),
    ("h2", "16.1 How the line fits work", "16.1 Line fits kaise kaam karte hain"),
    ("p", "The sheet finds the straight line rise = m x b + c that passes closest to your points (least squares), "
          "separately for the rising side (case ii points, rise above 0.2 cm) and the falling side (case i points). "
          "Where the rising line meets zero is your measured lower edge; where the falling line meets zero, the upper "
          "edge; where the two lines cross, the peak. The slopes should be close to +1 and -1. Type R, F or X in "
          "'override' only if a point is clearly on the wrong side (write why in the logbook).",
     "Sheet woh seedhi line rise = m x b + c dhoondhti hai jo tumhare points ke sabse paas se guzre (least squares), "
     "rising side (case ii points, rise 0.2 cm se upar) aur falling side (case i points) ke liye alag-alag. Jahan rising "
     "line zero se milti hai woh tumhara measured lower edge hai; jahan falling line zero se milti hai, upper edge; "
     "jahan dono lines katti hain, peak. Slopes +1 aur -1 ke paas hone chahiye. 'override' mein R, F ya X tabhi likho "
     "jab koi point saaf galat side par ho (logbook mein wajah likho)."),
    ("note", "CHECK", "'need 3 points' or 'need 2 points' means you have not typed enough readings yet. A #DIV/0! or "
                      "#VALUE! usually means text was typed in a number cell: retype it as a plain number.",
     "'need 3 points' ya 'need 2 points' matlab abhi kaafi readings type nahi ki. #DIV/0! ya #VALUE! ka matlab aksar hai "
     "ki number cell mein text type hua: use saade number ki tarah dobara type karo."),
]
