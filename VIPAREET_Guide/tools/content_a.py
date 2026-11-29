# -*- coding: utf-8 -*-
"""Guide part A: cover, how to use, the idea, the science, the derivation, real-world effects."""

BLOCKS = [
    ("title", "VIPAREET: the complete guide, from zero to the exhibition stall",
     "VIPAREET: poora guide, zero se exhibition stall tak (English aur Hinglish dono mein)"),
    ("p", "**Project:** VIPAREET: When Adding a Road Can Slow Everyone Down - Modelling the Braess Paradox with "
          "Springs and Strings. **Sub-theme:** Mathematical Modelling and Computational Thinking. **Competition:** "
          "CBSE Science Exhibition 2026-27 (regional round).",
     "**Project:** VIPAREET: jab ek naya road banane se sab log slow ho jaate hain - Braess Paradox ko springs aur "
     "strings se model karna. **Sub-theme:** Mathematical Modelling and Computational Thinking. **Competition:** "
     "CBSE Science Exhibition 2026-27 (regional round)."),
    ("p", "**Team:** [Student A], [Student B] (Class 11). **Mentor:** [name]. **School:** [name]. Write your real names "
          "here. This guide calls you Student A and Student B.",
     "**Team:** [Student A], [Student B] (Class 11). **Mentor:** [naam]. **School:** [naam]. Yahan apne asli naam "
     "likho. Is guide mein tum dono ko Student A aur Student B kaha gaya hai."),
    ("note", "IMPORTANT",
     "Everything in this guide matches the report you submitted: two springs, a link of about 3 cm, weights of 150 g "
     "and 200 g, springs calibrated up to 250 g, a route game with 1 minute per car and 25-minute fixed roads "
     "(theory: 35 and 40 minutes), and a Python program that moves one driver at a time. Do not change the title or "
     "the sub-theme: CBSE does not allow it.",
     "Is guide ki har cheez tumhari submit ki hui report se match karti hai: do springs, lagbhag 3 cm ka link, 150 g "
     "aur 200 g ke weights, 250 g tak calibrate kiye springs, route game jismein har car ke liye 1 minute aur fixed "
     "roads 25 minute (theory: 35 aur 40 minute), aur ek Python program jo ek baar mein ek driver ko move karta hai. "
     "Title ya sub-theme mat badalna: CBSE iski permission nahi deta."),
    ("h2", "How to use this guide", "Is guide ko kaise use karein"),
    ("bul", [
        ("Each row has English on the left and Hinglish on the right. Both say the same thing. Read whichever is "
         "easier; use the Hinglish column to explain to friends, teachers and judges in Hindi.",
         "Har row mein left side English hai aur right side Hinglish. Dono ek hi baat kehte hain. Jo aasaan lage woh "
         "padho; Hinglish wala column dosto, teachers aur judges ko Hindi mein samjhane ke kaam aayega."),
        ("Do the chapters in order. Chapters 1-4 are understanding. Chapters 5-12 are building and measuring. "
         "Chapters 13-16 are the game, the program, the simulator and the spreadsheet. Chapters 17-22 are results, "
         "the stall and the judges.",
         "Chapters order mein karo. Chapter 1-4 samajhne ke liye hain. Chapter 5-12 banane aur measure karne ke liye. "
         "Chapter 13-16 game, program, simulator aur spreadsheet ke liye. Chapter 17-22 results, stall aur judges ke "
         "liye."),
        ("Coloured boxes: **TIP** = makes it easier; **WARNING** / **SAFETY** = do not skip; **CHECK** = test before "
         "you continue; **WHY** = the reason behind a step; **IMPORTANT** = affects your marks or honesty.",
         "Rangeen boxes: **TIP** = kaam aasaan karta hai; **WARNING** / **SAFETY** = skip mat karna; **CHECK** = aage "
         "badhne se pehle test karo; **WHY** = step ke peeche ki wajah; **IMPORTANT** = marks ya honesty par asar."),
        ("Units: lengths in cm (centimetres) unless written mm; masses in g (grams); forces in N (newtons); spring "
         "constant k in N/m. We use g = 9.81 m/s^2.",
         "Units: lambai cm mein (jab tak mm na likha ho); mass g (gram) mein; force N (newton) mein; spring constant k "
         "N/m mein. Hum g = 9.81 m/s^2 lete hain."),
        ("Never write a number you did not measure. If something fails, write that it failed. A failed test told "
         "honestly is worth more marks than a perfect-looking test you cannot explain.",
         "Koi bhi number mat likhna jo tumne khud measure nahi kiya. Agar kuch fail ho, toh likho ki fail hua. Imaandari "
         "se bataya gaya failed test ek aise perfect test se zyada marks laata hai jise tum samjha nahi sakte."),
    ]),
    ("h2", "What is in this pack", "Is pack mein kya-kya hai"),
    ("table", ["File or folder", "What it is", "Kya hai (Hinglish)"], [
        ["VIPAREET_Complete_Guide (.pdf, .docx, .md)", "This guide", "Yeh guide"],
        ["3D_print_files/ (6 .stl files)", "Parts to print: top bar, ruler clips, link tabs, catch tray, car tokens, "
         "string tags", "Print karne wale parts: top bar, ruler clips, link tabs, catch tray, car tokens, string tags"],
        ["Programs/route_equilibrium.py", "Investigation 3: the route program you will type", "Investigation 3: route "
         "program jo tum khud type karoge"],
        ["Programs/viparet_simulator.py", "Slider simulator for the stall", "Stall ke liye slider wala simulator"],
        ["Spreadsheet/VIPAREET_Data_and_Prediction.xlsx", "Calibration, prediction, measurements, line fits, game record",
         "Calibration, prediction, measurements, line fits, game record"],
        ["Route_Game/Route_Game_Kit.pdf (26 pages)", "Host rules, big map, player rules, slips, record sheets",
         "Host ke rules, bada map, player rules, slips, record sheets"],
        ["Poster/Poster_Layout.pdf", "Tri-fold poster panels at real size, with boxes for your own graphs",
         "Tri-fold poster ke panels asli size mein, apne graphs ke liye khaali boxes ke saath"],
    ], [3.2, 4, 4]),
    ("toc",),

    # ================================================================== 1. THE IDEA
    ("h1", "1. The idea in very simple words", "1. Idea bilkul aasaan shabdon mein"),
    ("h2", "1.1 The story of the shortcut", "1.1 Shortcut ki kahani"),
    ("p", "Imagine 4,000 people drive every morning from S (home) to E (office). There are two routes. The top route "
          "goes S to P and then P to E. The bottom route goes S to Q and then Q to E.",
     "Socho har subah 4,000 log S (ghar) se E (office) tak gaadi chalate hain. Do raste hain. Upar wala rasta S se P "
     "aur phir P se E jaata hai. Neeche wala rasta S se Q aur phir Q se E jaata hai."),
    ("p", "Two of the roads are narrow city roads: the more cars on them, the slower they get. S to P takes T/100 "
          "minutes when T cars use it. Q to E is the same. The other two roads are wide highways: they always take 45 "
          "minutes, however many cars use them.",
     "Do roads patli city roads hain: jitni zyada cars, utni dheemi. S se P ko T/100 minute lagte hain jab T cars us "
     "par hon. Q se E bhi waisa hi hai. Baaki do roads chaude highways hain: chahe kitni bhi cars hon, hamesha 45 "
     "minute lagte hain."),
    ("p", "People are smart, so they split equally: 2,000 cars on each route. Each driver takes 2000/100 = 20 minutes "
          "on the city road plus 45 minutes on the highway = **65 minutes**. Nobody can do better by switching, "
          "because the other route also takes 65 minutes.",
     "Log samajhdaar hain, isliye barabar baat jaate hain: har raste par 2,000 cars. Har driver ko city road par "
     "2000/100 = 20 minute aur highway par 45 minute lagte hain = **65 minute**. Koi bhi rasta badal kar fayda nahi "
     "utha sakta, kyunki doosre raste par bhi 65 minute hi lagte hain."),
    ("p", "Now the city builds a free, super-fast shortcut from P to Q (0 minutes). A driver thinks: 'S to P is at most "
          "40 minutes, and the highway S to Q is 45. So S to P is always better. Same at the end: Q to E is at most 40, "
          "better than the 45-minute P to E highway. So I will go S, P, shortcut, Q, E.' Every driver thinks the same.",
     "Ab shehar P se Q tak ek free, bahut tez shortcut bana deta hai (0 minute). Ek driver sochta hai: 'S se P zyada "
     "se zyada 40 minute ka hai, aur highway S se Q 45 ka. Toh S se P hamesha behtar. Aakhir mein bhi: Q se E zyada se "
     "zyada 40, jo 45 minute wale P se E highway se behtar. Toh main S, P, shortcut, Q, E jaaunga.' Har driver yahi "
     "sochta hai."),
    ("p", "So all 4,000 cars go through both city roads. Each city road now takes 4000/100 = 40 minutes. Everyone "
          "takes 40 + 0 + 40 = **80 minutes**. The new road made everybody 15 minutes slower!",
     "Toh saari 4,000 cars dono city roads se guzarti hain. Ab har city road 4000/100 = 40 minute leti hai. Sabko "
     "40 + 0 + 40 = **80 minute** lagte hain. Naye road ne sabko 15 minute slow kar diya!"),
    ("p", "Can one driver escape? If she alone goes back to the old top route, she takes 40 (S to P is still full) + 45 "
          "= **85 minutes**: even worse. So nobody switches, and everybody is stuck at 80. This surprising result is "
          "called the **Braess paradox**, after the German mathematician Dietrich Braess, who showed it in 1968.",
     "Kya ek driver bach sakti hai? Agar woh akeli purane upar wale raste par jaaye, toh 40 (S se P abhi bhi bhara hai) "
     "+ 45 = **85 minute**: aur bhi bura. Isliye koi nahi badalta, aur sab 80 par atke rehte hain. Is hairaan karne "
     "wale result ko **Braess paradox** kehte hain, German mathematician Dietrich Braess ke naam par, jinhone ise 1968 "
     "mein dikhaya."),
    ("note", "WHY",
     "Each driver makes the choice that is best for himself. Nobody makes the choice that is best for everyone. When "
     "everyone chooses selfishly, the group can end up worse off. The shortcut is not bad; the way everyone uses it "
     "is the problem.",
     "Har driver woh choice karta hai jo uske liye best hai. Koi woh choice nahi karta jo sabke liye best ho. Jab sab "
     "selfish choice karte hain, toh poora group nuksaan mein aa sakta hai. Shortcut bura nahi hai; problem yeh hai ki "
     "sab use kaise use karte hain."),
    ("h2", "1.2 The key word: equilibrium (balance)", "1.2 Sabse zaroori shabd: equilibrium (santulan)"),
    ("p", "A **Nash equilibrium** is a situation where nobody can do better by changing only his own choice. At 65 "
          "minutes (no shortcut) and at 80 minutes (with the shortcut), nobody wants to switch alone. That is why "
          "traffic settles there. Our program finds this point; our classroom game tests whether real people reach it.",
     "**Nash equilibrium** woh situation hai jahan koi bhi sirf apni choice badal kar behtar nahi kar sakta. 65 minute "
     "(bina shortcut) aur 80 minute (shortcut ke saath), dono par koi akela badalna nahi chahta. Isi liye traffic wahan "
     "ruk jaata hai. Hamara program yeh point dhoondta hai; hamara classroom game test karta hai ki kya asli log wahan "
     "pahunchte hain."),
    ("h2", "1.3 The magic trick with springs", "1.3 Springs wala jaadu"),
    ("p", "Hang two springs one below the other (in a line), joined by a short string called the **link**. The weight "
          "hangs at the bottom. Each spring carries the whole weight, so each stretches a lot. This is like all cars "
          "using both city roads.",
     "Do springs ek ke neeche ek latkao (ek line mein), ek chhoti string se jude hue jise **link** kehte hain. Weight "
     "sabse neeche latakta hai. Har spring poora weight uthata hai, isliye har spring bahut khinchta hai. Yeh waisa hai "
     "jaise saari cars dono city roads use karein."),
    ("p", "Two extra **safety strings** hang beside the springs: one from the top support to the joint between the "
          "link and the lower spring, and one from the joint above the link down to the weight. At the start they "
          "are loose.",
     "Springs ke bagal mein do extra **safety strings** latakti hain: ek upar wale support se link aur neeche wale "
     "spring ke jod tak, aur ek link ke upar wale jod se neeche weight tak. Shuru mein yeh dheeli hoti hain."),
    ("p", "Now remove the link (we pull out a pin). Common sense says the weight must fall: we removed a support! But "
          "the weight **rises**. Why? Now the weight hangs from two paths side by side (each path = one spring + one "
          "safety string). Each spring carries only half the weight, so each stretches only half as much. The springs "
          "get shorter, and the weight goes up.",
     "Ab link hata do (hum ek pin kheench lete hain). Common sense kehta hai weight girna chahiye: humne ek support hata "
     "diya! Lekin weight **upar uthta hai**. Kyun? Ab weight do raston se latakta hai, side by side (har rasta = ek "
     "spring + ek safety string). Har spring sirf aadha weight uthata hai, isliye sirf aadha khinchta hai. Springs "
     "chhote ho jaate hain, aur weight upar chala jaata hai."),
    ("p", "This is exactly the traffic story. Pulling the pin = closing the shortcut. The weight rising = everyone "
          "reaching home faster. Scientists Joel Cohen and Paul Horowitz described this spring network in the journal "
          "Nature in 1991, for ideal springs. We do it with **real** springs and predict exactly when it happens.",
     "Yeh bilkul traffic wali kahani hai. Pin kheenchna = shortcut band karna. Weight ka upar uthna = sabka jaldi ghar "
     "pahunchna. Scientists Joel Cohen aur Paul Horowitz ne yeh spring network 1991 mein Nature journal mein ideal "
     "springs ke liye bataya tha. Hum ise **asli** springs se karte hain aur pehle se predict karte hain ki yeh kab hoga."),
    ("img", "fig1_networks.png", 1.0,
     "Figure 1. (a) The road network; the shortcut P-Q is dashed. (b) The spring network before the pin is pulled: "
     "springs in a line, safety strings loose. (c) After: two paths side by side, the weight is higher. Depths are "
     "to scale for 200 g, k = 20 N/m, L0 = 6 cm, a = 3 cm, b = 21 cm; sideways positions are only a sketch.",
     "Figure 1. (a) Road network; shortcut P-Q dashed line hai. (b) Pin kheenchne se pehle spring network: springs ek "
     "line mein, safety strings dheeli. (c) Baad mein: do raste side by side, weight upar. Gehraai (depth) 200 g, "
     "k = 20 N/m, L0 = 6 cm, a = 3 cm, b = 21 cm ke liye scale par hai; side ki positions sirf sketch hain."),
    ("h2", "1.4 The same story in two worlds", "1.4 Ek hi kahani, do duniya mein"),
    ("table", ["Roads", "Springs and strings", "Hinglish mein"], [
        ["number of cars on a road (traffic)", "force (tension) in a part", "road par cars ki ginti = part mein force"],
        ["city road: slower with more cars (T/100 min)", "spring: longer with more force (L0 + T/k)",
         "city road = spring: zyada force, zyada lamba"],
        ["highway: always 45 minutes", "string: always the same length b", "highway = string: lambai fixed"],
        ["free shortcut P to Q", "link string P-Q with a pin", "free shortcut = pin wala link"],
        ["all 4,000 cars", "the whole weight W", "saari cars = poora weight"],
        ["travel time from S to E", "depth of the weight below the support", "travel time = weight ki gehraai"],
        ["a road nobody uses (it is slower)", "a slack (loose) string", "khaali road = dheeli string"],
        ["closing the shortcut", "pulling the pin", "shortcut band = pin kheencho"],
        ["everyone reaches faster", "the weight rises", "sab jaldi pahunche = weight upar utha"],
    ], [3.2, 3.2, 3.2]),
    ("h2", "1.5 What our project does (three investigations)", "1.5 Hamara project kya karta hai (teen investigations)"),
    ("steps", [
        ("**The spring model (main experiment).** We build the spring network, measure our real springs, predict "
         "BEFORE measuring how much the weight will rise for each safety-string length b, and then test the "
         "prediction. Our prediction is a graph shaped like a tent.",
         "**Spring model (main experiment).** Hum spring network banate hain, apne asli springs ko measure karte hain, "
         "measure karne se PEHLE predict karte hain ki har safety-string length b par weight kitna uthega, aur phir "
         "prediction test karte hain. Hamara prediction ek tent jaisa graph hai."),
        ("**The route game.** 20 classmates play drivers for 10 rounds. Theory says they should settle at 35 minutes "
         "without the shortcut and 40 minutes with it. We test whether real people behave like the mathematics.",
         "**Route game.** 20 classmates 10 rounds tak drivers bante hain. Theory kehti hai ki bina shortcut 35 minute aur "
         "shortcut ke saath 40 minute par rukna chahiye. Hum test karte hain ki kya asli log maths jaisa behave karte hain."),
        ("**The program.** A Python program moves one driver at a time to a faster route until nobody wants to move. "
         "It checks the textbook numbers (65 and 80), then tests new roads to see if they help or hurt.",
         "**Program.** Ek Python program ek baar mein ek driver ko tez raste par bhejta hai jab tak koi move na karna "
         "chahe. Yeh textbook numbers (65 aur 80) check karta hai, phir naye roads test karta hai ki woh madad karte "
         "hain ya nuksaan."),
    ]),
    ("h2", "1.6 The name", "1.6 Naam ka matlab"),
    ("p", "VIPAREET comes from the Hindi word viparit, which means opposite or contrary. The result is the opposite of "
          "what common sense expects: adding a road slows traffic, and removing a support raises the weight.",
     "VIPAREET Hindi shabd viparit se aaya hai, jiska matlab hai ulta ya opposite. Result common sense ki umeed ka ulta "
     "hai: road jodne se traffic slow hota hai, aur support hatane se weight upar uthta hai."),
    ("h2", "1.7 Explain it to a 10-year-old in 20 seconds", "1.7 Ise 10 saal ke bacche ko 20 second mein samjhao"),
    ("p", "'If everybody rushes to the same new shortcut, it gets jammed and everybody is late. Watch: I pull this pin, "
          "and instead of falling, the weight goes UP. The springs show the same thing as the roads.'",
     "'Agar sab log ek hi naye shortcut ki taraf bhaagein, toh woh jam ho jaata hai aur sab late ho jaate hain. Dekho: "
     "main yeh pin kheenchta hoon, aur girne ki jagah weight UPAR jaata hai. Springs wahi dikhate hain jo roads.'"),
    ("note", "IMPORTANT",
     "What we claim: extra capacity CAN make a network worse, and simple equations can predict when. What we do NOT "
     "claim: that new roads are bad, or that our tiny model predicts a real city. Real cases such as a one-day closure "
     "of 42nd Street in New York are anecdotes; a computer study of Boston, London and New York (Youn and others, "
     "2008) found streets whose closure would cut total travel time.",
     "Hum kya claim karte hain: extra capacity network ko bura BANA SAKTI hai, aur simple equations bata sakti hain ki "
     "kab. Hum kya claim NAHI karte: ki naye roads bure hain, ya hamara chhota model asli shehar predict karta hai. New "
     "York ki 42nd Street ka ek din band hona jaise asli cases sirf kisse hain; Boston, London aur New York ki ek "
     "computer study (Youn aur saathi, 2008) ne aisi streets paayi jinhe band karne se total travel time ghat jaata."),

    # ================================================================== 2. SCIENCE
    ("h1", "2. The science you need, from zero", "2. Zaroori science, zero se"),
    ("h2", "2.1 Force, weight and the newton", "2.1 Force, weight aur newton"),
    ("p", "A force is a push or a pull. We measure it in newtons (N). The weight of a mass m is W = m x g, with m in "
          "kilograms and g = 9.81 m/s^2. So 200 g = 0.200 kg weighs 0.200 x 9.81 = **1.962 N**, and 150 g weighs "
          "**1.472 N**. A 1 g ring weighs 0.00981 N: small, but we still count it.",
     "Force ek dhakka ya kheenchav hai. Ise newton (N) mein napte hain. Mass m ka weight W = m x g hota hai, m kilogram "
     "mein aur g = 9.81 m/s^2. Toh 200 g = 0.200 kg ka weight 0.200 x 9.81 = **1.962 N**, aur 150 g ka **1.472 N**. "
     "1 g ki ring ka weight 0.00981 N: chhota hai, phir bhi hum ise ginte hain."),
    ("h2", "2.2 Springs and Hooke's law", "2.2 Springs aur Hooke's law"),
    ("p", "A spring with no force on it has its **natural length** L0. Pull it with a force T and it gets longer by "
          "the **extension** x. For a good spring, x grows in a straight line with T: T = k x. This is **Hooke's law** "
          "(Class 11 physics). k is the **spring constant**, in N/m: a big k means a stiff spring.",
     "Jab spring par koi force nahi hoti, toh uski **natural length** L0 hoti hai. Use force T se kheencho toh woh "
     "**extension** x jitna lamba ho jaata hai. Achhe spring mein x, T ke saath seedhi line mein badhta hai: T = k x. "
     "Yeh **Hooke's law** hai (Class 11 physics). k ko **spring constant** kehte hain, N/m mein: bada k matlab sakht "
     "spring."),
    ("p", "So the length of a spring is **length = L0 + T/k**. Example: k = 20 N/m and T = 1.962 N give "
          "x = 1.962/20 = 0.0981 m = 9.81 cm. A 6 cm spring becomes 15.81 cm long.",
     "Toh spring ki lambai hai **length = L0 + T/k**. Example: k = 20 N/m aur T = 1.962 N se x = 1.962/20 = 0.0981 m "
     "= 9.81 cm. 6 cm ka spring 15.81 cm lamba ho jaata hai."),
    ("h2", "2.3 Initial tension: real springs are not perfect", "2.3 Initial tension: asli springs perfect nahi hote"),
    ("p", "Many extension springs are wound with their coils pressed together. They do not stretch at all until the "
          "force passes a starting value F0, called the **initial tension**. Above F0: length = L0 + (T - F0)/k.",
     "Kai extension springs ki coils aapas mein dabi hui banti hain. Jab tak force ek shuruaati value F0 se zyada na "
     "ho, woh bilkul nahi khinchte. Ise **initial tension** kehte hain. F0 ke upar: length = L0 + (T - F0)/k."),
    ("p", "Trick: write L0eff = L0 - F0/k. Then length = L0eff + T/k, the same simple formula. On a graph of length "
          "against force, L0eff is where the straight part, extended backwards, meets force = 0. Our spreadsheet "
          "finds L0eff and k for you. The trick works only while every spring carries more than F0, so we always use "
          "weights heavier than 2 x F0.",
     "Trick: L0eff = L0 - F0/k likho. Tab length = L0eff + T/k, wahi simple formula. Length vs force ke graph par, "
     "L0eff woh jagah hai jahan seedha hissa peeche badhane par force = 0 se milta hai. Hamari spreadsheet tumhare liye "
     "L0eff aur k nikaal deti hai. Yeh trick tabhi chalti hai jab har spring F0 se zyada force uthaye, isliye hum hamesha "
     "2 x F0 se bhaari weights use karte hain."),
    ("h2", "2.4 Strings: they can only pull", "2.4 Strings: sirf kheench sakti hain"),
    ("p", "A string never pushes. If it is pulled straight, it is **taut** (tight) and has a fixed length. If it is "
          "loose and curved, it is **slack** and carries zero force. Braided fishing line hardly stretches, so we "
          "treat its length as fixed.",
     "String kabhi dhakka nahi deti. Agar woh seedhi khinchi hai toh **taut** (tight) hai aur lambai fixed hai. Agar "
     "dheeli aur mudi hui hai toh **slack** hai aur us mein force zero hai. Braided fishing line lagbhag nahi khinchti, "
     "isliye hum uski lambai fixed maante hain."),
    ("h2", "2.5 Equilibrium: forces balance at every joint", "2.5 Equilibrium: har jod par forces barabar"),
    ("p", "When everything has stopped moving, every joint is in **equilibrium**: the total upward pull equals the total "
          "downward pull. We use this at the joints P, Q and E to find every force.",
     "Jab sab hilna band kar de, toh har jod **equilibrium** mein hota hai: upar ki taraf kul kheenchav = neeche ki "
     "taraf kul kheenchav. Hum P, Q aur E jodon par isi se har force nikaalte hain."),
    ("h2", "2.6 Springs in a line and side by side", "2.6 Springs ek line mein aur side by side"),
    ("p", "**In a line (series):** each spring carries the whole weight W, so each stretches W/k. **Side by side "
          "(parallel):** they share the weight, each carries W/2, and each stretches only W/(2k). For 200 g and "
          "k = 20 N/m: 9.81 cm each in a line, but only 4.9 cm each side by side. This change is the heart of the "
          "paradox.",
     "**Ek line mein (series):** har spring poora weight W uthata hai, isliye har spring W/k khinchta hai. **Side by side "
     "(parallel):** weight baant lete hain, har ek W/2 uthata hai, aur sirf W/(2k) khinchta hai. 200 g aur k = 20 N/m "
     "ke liye: line mein har ek 9.81 cm, lekin side by side sirf 4.9 cm. Yahi badlaav paradox ka dil hai."),
    ("h2", "2.7 Bearing points: where we measure from", "2.7 Bearing points: kahan se napna hai"),
    ("p", "A force passes from one part to the next only where they touch. We call these touching points **bearing "
          "points**. A hook resting on a peg touches the TOP of the peg. Something pulling UP on a ring touches the "
          "ring's TOP-INSIDE. Something pulling DOWN touches the ring's BOTTOM-INSIDE. Every length in this project "
          "(L0, a, b) is measured from bearing point to bearing point, otherwise the ring sizes would shift our "
          "prediction by a whole centimetre.",
     "Force ek part se doosre mein sirf wahin jaati hai jahan woh chhoote hain. In chhoone wale points ko **bearing "
     "points** kehte hain. Peg par tika hook peg ke UPAR wale hisse ko chhoota hai. Ring ko UPAR kheenchne wali cheez "
     "ring ke ANDAR-UPAR ko chhooti hai. NEECHE kheenchne wali cheez ring ke ANDAR-NEECHE ko chhooti hai. Is project ki "
     "har lambai (L0, a, b) bearing point se bearing point tak napi jaati hai, warna rings ka size hamari prediction ko "
     "poore ek centimetre khiska dega."),
    ("img", "fig_joints.png", 0.95,
     "Figure 2. What rests where on each ring, and the release link. Things pulling up rest on a ring's top-inside; "
     "things pulling down rest on its bottom-inside.",
     "Figure 2. Har ring par kya kahan tikta hai, aur release link. Upar kheenchne wali cheezein ring ke andar-upar "
     "tikti hain; neeche kheenchne wali andar-neeche."),
    ("h2", "2.8 Traffic maths and Rosenthal's potential", "2.8 Traffic maths aur Rosenthal ka potential"),
    ("p", "In our game a city road takes 1 minute for each car on it, and a highway always takes 25 minutes. With 20 "
          "players and no shortcut, the routes split 10 and 10: 10 + 25 = **35 minutes**. With a free shortcut, "
          "zigzag S-P-Q-E is best whatever the others do, so all 20 take it: 20 + 0 + 20 = **40 minutes**. A player "
          "who leaves alone needs 20 + 25 = 45 minutes.",
     "Hamare game mein city road par har car ke liye 1 minute lagta hai, aur highway hamesha 25 minute. 20 players aur "
     "bina shortcut, raste 10 aur 10 mein bant jaate hain: 10 + 25 = **35 minute**. Free shortcut ke saath zigzag "
     "S-P-Q-E best hai chahe baaki kuch bhi karein, toh saare 20 use lete hain: 20 + 0 + 20 = **40 minute**. Akela "
     "chhodne wala player 20 + 25 = 45 minute leta hai."),
    ("p", "How do we know that drivers moving one at a time must stop somewhere? Robert Rosenthal (1973) found a score "
          "called a **potential**: for each road, add the time the 1st car would take, plus the time the 2nd car "
          "would take, up to the last car; then add up all roads. Whenever ONE driver moves to a strictly faster "
          "route, this score goes DOWN by exactly the time he saves. A whole number that keeps going down cannot go "
          "down forever, so the moving must stop. Where it stops, nobody can gain by switching alone: a Nash "
          "equilibrium.",
     "Hum kaise jaante hain ki ek-ek karke move karne wale drivers kahin na kahin ruk jaayenge? Robert Rosenthal "
     "(1973) ne ek score dhoonda jise **potential** kehte hain: har road ke liye, pehli car ka time, plus doosri car ka "
     "time, aakhri car tak jodo; phir saari roads jodo. Jab bhi EK driver strictly tez raste par jaata hai, yeh score "
     "theek utna hi GHATTA hai jitna time woh bachata hai. Jo number lagataar ghat raha ho woh hamesha ke liye nahi ghat "
     "sakta, isliye moving rukni hi hai. Jahan rukti hai, wahan koi akela badal kar fayda nahi utha sakta: Nash "
     "equilibrium."),
    ("h2", "2.9 Mathematical modelling and computational thinking", "2.9 Mathematical modelling aur computational thinking"),
    ("bul", [
        ("**Model:** replace the real thing by simpler parts with rules (roads become springs and strings).",
         "**Model:** asli cheez ko rules wale simple parts se badlo (roads ban jaati hain springs aur strings)."),
        ("**Predict:** use the equations to say what will happen before you measure.",
         "**Predict:** measure karne se pehle equations se batao ki kya hoga."),
        ("**Test:** measure and compare, without adjusting anything to fit.",
         "**Test:** measure karo aur compare karo, fit karne ke liye kuch bhi adjust kiye bina."),
        ("**Decomposition, abstraction, algorithm:** break the network into roads, describe each road by a rule, and "
         "let a step-by-step method (our program) find the answer.",
         "**Decomposition, abstraction, algorithm:** network ko roads mein todo, har road ko ek rule se batao, aur ek "
         "step-by-step tareeka (hamara program) jawab dhoondhe."),
    ]),

    # ================================================================== 3. DERIVATION
    ("h1", "3. The derivation, step by step", "3. Derivation, step by step"),
    ("p", "This is the working you wrote for your evidence. Here every line is explained. Use Figure 1: support S at "
          "the top, spring A from S to P, the link (length a) from P to Q, spring B from Q to E where the weight W "
          "hangs, and two safety strings of length b: S to Q and P to E. 'Depth' means how far a point is below S.",
     "Yeh wahi working hai jo tumne evidence ke liye likhi thi. Yahan har line samjhaayi gayi hai. Figure 1 use karo: "
     "upar support S, spring A S se P tak, link (lambai a) P se Q tak, spring B Q se E tak jahan weight W latakta hai, "
     "aur lambai b ki do safety strings: S se Q aur P se E. 'Depth' matlab koi point S se kitna neeche hai."),
    ("h2", "Step 1: after the pin is pulled", "Step 1: pin kheenchne ke baad"),
    ("p", "There is no link now, so the weight hangs from two paths. Path 1 = spring A then string P-E. Path 2 = string "
          "S-Q then spring B. Both start at S and end at E, so they have the same total length. Each path has one "
          "spring and one string of length b, so the two springs must stretch equally. Equal stretch means equal "
          "force: each spring carries W/2.",
     "Ab link nahi hai, toh weight do raston se latakta hai. Rasta 1 = spring A phir string P-E. Rasta 2 = string S-Q "
     "phir spring B. Dono S se shuru hokar E par khatam hote hain, toh dono ki kul lambai barabar hai. Har raste mein "
     "ek spring aur b lambai ki ek string hai, toh dono springs barabar khinchne chahiye. Barabar khinchav matlab "
     "barabar force: har spring W/2 uthata hai."),
    ("code", "Depth after  =  L0 + W/(2k) + b                                   ... (1)"),
    ("h2", "Step 2: before the pin is pulled (three cases)", "Step 2: pin kheenchne se pehle (teen cases)"),
    ("p", "**Case (i), long strings: b is at least L0 + W/k + a.** The safety strings are loose. Spring A, the link "
          "and spring B hang in one line, and each spring carries the whole weight W.",
     "**Case (i), lambi strings: b kam se kam L0 + W/k + a.** Safety strings dheeli hain. Spring A, link aur spring B "
     "ek line mein latakte hain, aur har spring poora weight W uthata hai."),
    ("code", "Depth before = (L0 + W/k) + a + (L0 + W/k)  =  2(L0 + W/k) + a          ... (2)"),
    ("p", "**Case (ii), medium strings: b between L0 + W/(2k) + a and L0 + W/k + a.** All three strings are tight. "
          "String S-Q holds Q, so Q is at depth b. P is a above Q, so P is at b - a. String P-E holds E, so E is at "
          "(b - a) + b.",
     "**Case (ii), medium strings: b, L0 + W/(2k) + a aur L0 + W/k + a ke beech.** Teeno strings tight hain. String "
     "S-Q, Q ko pakadti hai, toh Q depth b par hai. P, Q se a upar hai, toh P depth b - a par. String P-E, E ko "
     "pakadti hai, toh E (b - a) + b par."),
    ("code", "Depth before = 2b - a                                               ... (3)\n"
             "Each spring is (b - a) long, so it pulls with  T = k(b - a - L0)\n"
             "Link carries 2T - W;  each safety string carries W - T"),
    ("p", "Where do 2T - W and W - T come from? At E: spring B pulls up T and string P-E pulls up the rest, so "
          "string P-E carries W - T. At P: spring A pulls up T; below P hang the link and string P-E; so the link "
          "carries T - (W - T) = 2T - W. A string cannot push, so both must be zero or more: 2T - W >= 0 means "
          "T >= W/2, and W - T >= 0 means T <= W. Putting T = k(b - a - L0) into these gives exactly the two ends of "
          "case (ii).",
     "2T - W aur W - T kahan se aaye? E par: spring B upar T kheenchta hai aur baaki string P-E kheenchti hai, toh "
     "string P-E par W - T hai. P par: spring A upar T kheenchta hai; P ke neeche link aur string P-E latakte hain; "
     "toh link par T - (W - T) = 2T - W. String dhakka nahi de sakti, toh dono zero ya zyada hone chahiye: 2T - W >= 0 "
     "matlab T >= W/2, aur W - T >= 0 matlab T <= W. Inmein T = k(b - a - L0) daalne se case (ii) ke theek do kinaare "
     "milte hain."),
    ("p", "**Case (iii), short strings: b at most L0 + W/(2k) + a.** The link is already loose before you touch it, so "
          "pulling the pin changes nothing.",
     "**Case (iii), chhoti strings: b zyada se zyada L0 + W/(2k) + a.** Link pehle se hi dheela hai, toh pin "
     "kheenchne se kuch nahi badalta."),
    ("h2", "Step 3: the rise = depth before - depth after", "Step 3: rise = pehle ki depth - baad ki depth"),
    ("code", "Case (i):    rise = (2) - (1) = (L0 + 1.5W/k + a) - b      falls 1 cm for each 1 cm more b\n"
             "Case (ii):   rise = (3) - (1) = b - (L0 + W/(2k) + a)      grows 1 cm for each 1 cm more b\n"
             "Case (iii):  rise = 0\n"
             "Peak: where (ii) meets (i), at b = L0 + W/k + a;   peak rise = W/(2k)"),
    ("p", "Plot rise against b and you get a **tent**: flat at zero, then a straight climb with slope +1, a peak, and a "
          "straight fall with slope -1. Past the right edge the rise becomes negative: the weight drops. That is the "
          "case where the shortcut was really helping.",
     "Rise ko b ke against plot karo toh **tent** milta hai: pehle zero par flat, phir +1 slope wali seedhi chadhai, ek "
     "peak, aur -1 slope wali seedhi utraai. Right edge ke baad rise negative ho jaata hai: weight girta hai. Yeh woh "
     "case hai jahan shortcut sach mein madad kar raha tha."),
    ("h2", "Step 4: check with the road numbers", "Step 4: road numbers se check karo"),
    ("p", "Roads: L0 = 0 (an empty city road takes 0 minutes), W/k = 40 minutes (all 4,000 cars on one city road), "
          "a = 0 (free shortcut), b = 45 minutes (highway). Is 45 at least 40? Yes, so this is case (i): "
          "rise = 0 + 1.5 x 40 + 0 - 45 = **15 minutes = 80 - 65**. The spring formula reproduces the traffic answer.",
     "Roads: L0 = 0 (khaali city road 0 minute leti hai), W/k = 40 minute (saari 4,000 cars ek city road par), a = 0 "
     "(free shortcut), b = 45 minute (highway). Kya 45, 40 se zyada ya barabar hai? Haan, toh yeh case (i) hai: "
     "rise = 0 + 1.5 x 40 + 0 - 45 = **15 minute = 80 - 65**. Spring formula traffic wala jawab de deta hai."),
    ("h2", "Step 5: numbers for the planned springs", "Step 5: planned springs ke numbers"),
    ("table", ["", "200 g (W = 1.962 N)", "150 g (W = 1.472 N)"], [
        ["W/k (stretch in a line)", "9.81 cm", "7.36 cm"],
        ["rise starts at b =", "6 + 4.9 + 3 = 13.9 cm", "12.7 cm"],
        ["peak at b =", "6 + 9.8 + 3 = 18.8 cm", "16.4 cm"],
        ["peak rise W/(2k)", "4.9 cm", "3.7 cm"],
        ["rise ends at b =", "6 + 14.7 + 3 = 23.7 cm", "20.0 cm"],
    ], [3, 3, 3]),
    ("img", "fig2_tent.png", 1.0,
     "Figure 3. The predicted tent for the planned springs (k = 20 N/m, L0 = 6 cm, a = 3 cm). A prediction, not data. "
     "Your own prediction will come from your own calibrated springs (chapter 11).",
     "Figure 3. Planned springs ke liye predicted tent (k = 20 N/m, L0 = 6 cm, a = 3 cm). Yeh prediction hai, data "
     "nahi. Tumhari apni prediction tumhare calibrate kiye springs se aayegi (chapter 11)."),
    ("h2", "Step 6: link length is the shortcut's travel time", "Step 6: link ki lambai = shortcut ka travel time"),
    ("p", "The formulas also work if we change the link length a instead of b. In roads, a is the time on the shortcut, "
          "c minutes. For our classroom game (L0 = 0, W/k = 20, b = 25): average time = 40 + c if c <= 5; 50 - c if c "
          "is between 5 and 15; and 35 if c >= 15. The worst shortcut takes 5 minutes (45 minutes for everyone), and "
          "any shortcut faster than 15 minutes makes everyone slower. Our program finds the same curve by moving "
          "drivers one at a time (chapter 14): two completely different methods agree.",
     "Formulas tab bhi chalte hain jab hum b ki jagah link ki lambai a badlein. Roads mein a shortcut par lagne wala "
     "time hai, c minute. Hamare classroom game ke liye (L0 = 0, W/k = 20, b = 25): average time = 40 + c agar c <= 5; "
     "50 - c agar c 5 aur 15 ke beech; aur 35 agar c >= 15. Sabse bura shortcut 5 minute ka hai (sabke liye 45 minute), "
     "aur 15 minute se tez koi bhi shortcut sabko slow kar deta hai. Hamara program drivers ko ek-ek karke move karke "
     "wahi curve dhoondhta hai (chapter 14): do bilkul alag tareeke ek hi jawab dete hain."),
    ("note", "CHECK",
     "Before you go on, explain these in your own words without looking: (1) why the two paths share the weight "
     "equally after release; (2) why Q is at depth b in case (ii); (3) why the graph is a tent; (4) why the road "
     "numbers give 15 minutes. If you cannot, read the step again or ask your mentor.",
     "Aage badhne se pehle bina dekhe apne shabdon mein samjhao: (1) release ke baad dono raste weight barabar kyun "
     "baant-te hain; (2) case (ii) mein Q depth b par kyun hai; (3) graph tent kyun hai; (4) road numbers 15 minute "
     "kyun dete hain. Agar nahi kar paa rahe, toh step dobara padho ya mentor se poocho."),

    # ================================================================== 4. REAL WORLD
    ("h1", "4. The real world: what changes the numbers, and by how much",
     "4. Asli duniya: numbers ko kya badalta hai, aur kitna"),
    ("p", "The formulas above assume perfect parts. Real parts are a little different. We checked each effect with an "
          "exact computer solution (in the work folder) so you know its size and what to do about it.",
     "Upar ke formulas perfect parts maante hain. Asli parts thode alag hote hain. Humne har asar ko ek exact computer "
     "solution se check kiya (work folder mein) taaki tumhe uska size pata ho aur kya karna hai."),
    ("table", ["Effect", "Size (200 g, planned springs)", "What we do", "Hinglish"], [
        ["Weight of rings, link tabs and springs", "moves the upper edge about 0.75 cm right; the peak becomes a "
         "short flat top about 0.45 cm wide", "weigh them; the spreadsheet includes them exactly",
         "inko tolo; spreadsheet inhe exact jod deti hai"],
        ["Initial tension F0", "shifts the whole tent left by F0/k, same height", "calibration gives L0eff; use "
         "W > 2 F0", "calibration L0eff deta hai; W > 2 F0 rakho"],
        ["Springs not identical (k differs 3%)", "about 1.4 mm", "pick the best-matched pair", "sabse milta-julta "
         "pair chuno"],
        ["L0eff differs 1 mm between springs", "about 0.4 mm", "pick the best-matched pair", "best pair chuno"],
        ["Pegs 2 cm apart (strings at small angles)", "at most about 0.9 mm", "nothing needed", "kuch nahi karna"],
        ["Ring inner size (about 1-1.5 cm)", "up to 1.5 cm if ignored", "measure bearing to bearing", "bearing se "
         "bearing tak napo"],
        ["Reading the pointer", "about 0.5 mm each reading", "pointer tip close to the rule; photo at eye level",
         "pointer tip rule ke paas; aankh ki seedh mein photo"],
        ["String stretch and knot slip", "about 1 mm if pre-stretched", "pre-stretch with 300 g; check b after "
         "release", "300 g se pehle khincho; release ke baad b check karo"],
        ["Friction and bouncing", "up to a few mm", "wait for it to stop; repeat 3 times", "rukne ka intezaar; 3 baar "
         "repeat"],
    ], [3, 3, 3, 3]),
    ("h2", "4.1 The real-world formula used by the spreadsheet", "4.1 Spreadsheet wala real-world formula"),
    ("p", "Call wP the weight hanging at P (ring P + half of spring A + the upper link tab), wQ the weight at Q (ring Q + "
          "half of spring B + the lower tab) and wE the weight at E (your weight + ring E + pointer + half of spring "
          "B). Half a spring's weight acts at each of its ends. With T = k(b - a - L0eff):",
     "wP ko P par latakne wala weight kaho (ring P + spring A ka aadha + upar wala link tab), wQ ko Q par weight (ring "
     "Q + spring B ka aadha + neeche wala tab) aur wE ko E par weight (tumhara weight + ring E + pointer + spring B ka "
     "aadha). Spring ke weight ka aadha uske har sire par lagta hai. T = k(b - a - L0eff) ke saath:"),
    ("code", "after release:  depth = L0eff + (wE + wP)/(2k) + b\n"
             "if T <= (wP + wE)/2        rise = 0                                  (link already slack)\n"
             "if T <= wE                 rise = (2b - a) - depth after             (all strings tight)\n"
             "if T <= wP + wQ + wE       rise = (wE - wP)/(2k)                     (short flat top)\n"
             "otherwise                  rise = 2 L0eff + a + (wP + wQ + 2wE)/k - depth after   (strings slack)"),
    ("p", "With wP = wQ = 0 these become exactly the formulas of chapter 3. We checked them against the exact solver: "
          "they agree to better than 0.001 mm. Example with typical small parts (ring 1.5 g, spring 6 g, tab 0.9 g, "
          "200 g weight): the rise runs from 14.2 to 24.45 cm with a flat top 19.1 to 19.55 cm at 4.9 cm.",
     "wP = wQ = 0 rakhne par yeh bilkul chapter 3 wale formulas ban jaate hain. Humne inhe exact solver se check kiya: "
     "0.001 mm se bhi kam ka fark. Typical chhote parts ke saath example (ring 1.5 g, spring 6 g, tab 0.9 g, 200 g "
     "weight): rise 14.2 se 24.45 cm tak, flat top 19.1 se 19.55 cm par 4.9 cm."),
    ("note", "WHY",
     "Why bother with a few grams? Because the report promises that the peak and edges will match the prediction "
     "within 1 cm WITHOUT fitting anything. The joint weights alone move the upper edge by about 0.75 cm, which would "
     "use up most of that 1 cm. Counting them is what makes the test fair.",
     "Kuch gram ki itni chinta kyun? Kyunki report promise karti hai ki peak aur edges prediction se 1 cm ke andar "
     "milenge, BINA kuch fit kiye. Sirf joints ke weights upper edge ko lagbhag 0.75 cm khiska dete hain, jo us 1 cm ka "
     "zyada hissa kha jaata. Inhe ginna hi test ko fair banata hai."),
]
