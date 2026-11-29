# -*- coding: utf-8 -*-
"""Guide part D: results, showcase, judges, school, rules, troubleshooting, appendices."""

BLOCKS = [
    # ================================================================== 17. RESULTS
    ("h1", "17. Reading and judging your results", "17. Apne results padhna aur parakhna"),
    ("h2", "17.1 The spring results", "17.1 Spring results"),
    ("steps", [
        ("Open sheet 3. Look at the graph: your measured points (with their +/- spread) on top of the predicted tent.",
         "Sheet 3 kholo. Graph dekho: tumhare measured points (unke +/- spread ke saath) predicted tent ke upar."),
        ("Read the RESULT box: measured and predicted lower edge, upper edge, where the lines cross, and the rise "
         "there, each with PASS (within 1 cm) or CHECK.", "RESULT box padho: measured aur predicted lower edge, upper "
         "edge, lines kahan katti hain, aur wahan ka rise, har ek ke saath PASS (1 cm ke andar) ya CHECK."),
        ("Look at the two slopes: close to +1 and -1 means the shape matches the model.", "Dono slopes dekho: +1 aur -1 "
         "ke paas matlab shape model se milta hai."),
        ("Do the same for sheet 4 (150 g). The 150 g tent should be smaller and further left. Does it move as "
         "predicted?", "Sheet 4 (150 g) ke liye bhi yahi karo. 150 g ka tent chhota aur zyada left hona chahiye. Kya "
         "woh prediction jaisa khisakta hai?"),
        ("Write a results card in the logbook: the numbers, PASS/CHECK, and one sentence on what they mean.",
         "Logbook mein results card likho: numbers, PASS/CHECK, aur ek line ki inka matlab kya hai."),
    ]),
    ("table", ["You see", "It means", "What to say or do"], [
        ["All PASS, slopes near +1 and -1", "the model predicted the real springs", "'Our equations predicted the "
         "edges and the peak within 1 cm before we measured.'"],
        ["Shape right, whole tent shifted 1-2 cm", "a length is off (L0eff, a or b) or initial tension changed",
         "re-measure a and b checked; recalibrate one spring; report both results"],
        ["Peak lower than predicted", "springs not matched, or friction", "check the matched-pair numbers; mention "
         "the size from chapter 4"],
        ["Points scattered (big +/-)", "not waiting long enough, or touching parts", "repeat those b values more "
         "carefully"],
        ["A CHECK you cannot explain", "something you do not yet understand", "say so honestly and show what you "
         "tested; this is still science"],
    ], [3, 3, 4]),
    ("note", "IMPORTANT", "If your result does not match, do NOT change the prediction or leave points out to make it "
                          "match. Report it, show your checks, and explain the most likely cause. Judges reward honest "
                          "analysis.",
     "Agar result match na kare, toh prediction mat badlo aur points mat hatao taaki match ho jaaye. Report karo, apne "
     "checks dikhao, aur sabse sambhav wajah samjhao. Judges imaandar analysis ko reward karte hain."),
    ("h2", "17.2 The game and the program", "17.2 Game aur program"),
    ("bul", [
        ("Game: the average with the shortcut open (rounds 5-10) compared with 35 and 40. Say how many players ended "
         "on zigzag, and quote 2-3 things players said.", "Game: shortcut khule rounds (5-10) ka average, 35 aur 40 se "
         "compare. Batao kitne players zigzag par khatam hue, aur players ki 2-3 baatein quote karo."),
        ("Program: it reproduces 65/80 and 35/40, and its shortcut-time curve matches the spring formula. Two methods, "
         "one answer: that is the modelling result.", "Program: yeh 65/80 aur 35/40 dohraata hai, aur iska "
         "shortcut-time curve spring formula se milta hai. Do tareeke, ek jawaab: yahi modelling ka result hai."),
        ("Final conclusion (careful wording): 'Extra capacity can make a network worse when users choose selfishly, "
         "and simple models can predict when. New links should be modelled before they are built.'",
         "Aakhri nishkarsh (dhyaan se shabd): 'Jab users selfish choose karte hain toh extra capacity network ko bura "
         "bana sakti hai, aur simple models bata sakte hain ki kab. Naye links banane se pehle unka model banana "
         "chahiye.'"),
    ]),

    # ================================================================== 18. SHOWCASE
    ("h1", "18. The exhibition stall", "18. Exhibition stall"),
    ("img", "fig_stall.png", 0.85, "Figure 11. A stall layout (top view) that fits a 48 x 36 inch table.",
     "Figure 11. Stall layout (upar se), 48 x 36 inch table mein fit."),
    ("h2", "18.1 Poster", "18.1 Poster"),
    ("steps", [
        ("Open Poster/Poster_Layout.pdf. It has three panels at real size for a 48 x 36 inch tri-fold board: left "
         "12 x 36, centre 24 x 36, right 12 x 36 inches.", "Poster/Poster_Layout.pdf kholo. Ismein 48 x 36 inch "
         "tri-fold board ke liye asli size ke teen panels hain: left 12 x 36, centre 24 x 36, right 12 x 36 inch."),
        ("Fill the yellow boxes with YOUR graphs from the spreadsheet (right-click a chart > copy, paste into the PDF "
         "editor or print and glue) and your own results table.", "Peele boxes mein spreadsheet se APNE graphs daalo "
         "(chart par right-click > copy, PDF editor mein paste ya print karke chipkao) aur apni results table."),
        ("Fill the team line (Team ID, school, names). Rewrite any sentence you would not say yourself.",
         "Team line bharo (Team ID, school, naam). Jo line tum khud na bolo, use apne shabdon mein likho."),
        ("Print at a print shop (flex or paper) or on three chart papers. Check: title and sub-theme EXACTLY as "
         "registered.", "Print shop se print karao (flex ya paper) ya teen chart papers par. Check: title aur "
         "sub-theme BILKUL registered jaise."),
    ]),
    ("h2", "18.2 Setting up on the day", "18.2 Us din setup"),
    ("steps", [
        ("Arrive early. Put the poster board at the back of the table and the rig in the centre, the board facing "
         "the visitors.", "Jaldi pahuncho. Poster board table ke peeche aur rig beech mein rakho, board visitors ki "
         "taraf."),
        ("Assemble the network with your DEMO string pair (choose a b near your measured peak for the biggest rise). "
         "Do 3 practice releases.", "Apni DEMO string pair ke saath network jodo (sabse bade rise ke liye measured peak "
         "ke paas ka b chuno). 3 practice releases karo."),
        ("Laptop: open the simulator, the spreadsheet and the program output. Charge everything.", "Laptop: simulator, "
         "spreadsheet aur program output khol ke rakho. Sab charge karo."),
        ("Lay out the game map with the car tokens, the logbook, the signed prediction and the spare parts box.",
         "Game map car tokens ke saath, logbook, signed prediction aur spare parts box rakho."),
        ("Keep the backup video (a clean release filmed at the school) ready on the phone.", "Backup video (school mein "
         "film kiya ek saaf release) phone par taiyaar rakho."),
    ]),
    ("h2", "18.3 The live demo (90 seconds)", "18.3 Live demo (90 second)"),
    ("steps", [
        ("Point to the springs: 'Two springs in a line carry this weight. These two strings are loose. Guess: when I "
         "pull this pin, will the weight go up or down?' Let the visitor guess.", "Springs dikhao: 'Do springs ek line "
         "mein yeh weight utha rahe hain. Yeh do strings dheeli hain. Andaaza lagao: main yeh pin kheenchun toh weight "
         "upar jaayega ya neeche?' Visitor ko guess karne do."),
        ("Read the pointer aloud, pull the pin, wait, read again: 'It ROSE by ... cm.'", "Pointer zor se padho, pin "
         "kheencho, ruko, phir padho: 'Yeh ... cm UPAR utha.'"),
        ("Explain: 'Before, each spring held the whole weight. Now the weight hangs on two paths side by side, each "
         "spring holds half and stretches half as much.'", "Samjhao: 'Pehle har spring poora weight utha raha tha. Ab "
         "weight do raston par side by side latakta hai, har spring aadha uthata hai aur aadha khinchta hai.'"),
        ("Connect: 'The pin is a shortcut road. Closing it made everyone faster. We predicted exactly when this happens "
         "before measuring, and here is the proof.' Show the signed prediction and the graph.", "Jodo: 'Pin ek "
         "shortcut road hai. Use band karne se sab tez ho gaye. Humne measure karne se pehle predict kiya tha ki yeh "
         "kab hota hai, aur yeh saboot hai.' Signed prediction aur graph dikhao."),
        ("Reset while you talk (lift, pin in, lower).", "Baat karte hue reset karo (uthao, pin lagao, neeche karo)."),
    ]),
    ("h2", "18.4 Ready-made explanations", "18.4 Taiyaar explanations"),
    ("h3", "30 seconds (for any visitor)", "30 second (kisi bhi visitor ke liye)"),
    ("p", "'Can a new road make everyone slower? Yes: if every driver chooses only for himself, they can all crowd onto "
          "the new shortcut and everyone takes longer. This is the Braess paradox. Our springs show it: when I pull "
          "this pin, a support is removed, but the weight goes UP. We predicted when this happens with our own "
          "equations, and our measurements test it.'",
     "'Kya naya road sabko slow kar sakta hai? Haan: agar har driver sirf apne liye choose kare, toh sab naye shortcut "
     "par bhid laga sakte hain aur sabko zyada time lagta hai. Ise Braess paradox kehte hain. Hamare springs yahi "
     "dikhate hain: jab main yeh pin kheenchta hoon, ek support hat jaata hai, lekin weight UPAR jaata hai. Humne apni "
     "equations se predict kiya ki yeh kab hota hai, aur hamare measurements use test karte hain.'"),
    ("h3", "2 minutes (for a judge)", "2 minute (judge ke liye)"),
    ("p", "'Our question: when can adding a road make every driver slower, and can we predict it exactly? Braess "
          "showed it in 1968 with this network: 65 minutes without the shortcut, 80 with it. We model roads with "
          "springs and strings: a spring is a road that slows with traffic, a string a fixed-time road, the depth of "
          "the weight is the travel time. We derived, for real springs, a tent-shaped prediction of the rise against "
          "the safety-string length, including initial tension and the weights of the rings. We calibrated our springs, "
          "signed the prediction, then measured. [Show the graph and PASS/CHECK.] Second, 20 classmates played the "
          "route game: theory 35 then 40 minutes; we saw [...]. Third, our Python program moves one driver at a time; "
          "it always stops because Rosenthal's potential falls, and its results match the spring formula. Conclusion: "
          "new links should be modelled before they are built.'",
     "'Hamara sawaal: kab ek road jodna har driver ko slow kar sakta hai, aur kya hum ise theek predict kar sakte "
     "hain? Braess ne 1968 mein is network se dikhaya: bina shortcut 65 minute, shortcut ke saath 80. Hum roads ko "
     "springs aur strings se model karte hain: spring woh road hai jo traffic se slow hoti hai, string fixed-time road, "
     "weight ki depth travel time hai. Humne asli springs ke liye tent jaisi prediction derive ki, rise vs safety-string "
     "length, initial tension aur rings ke weight ke saath. Springs calibrate kiye, prediction sign karwaayi, phir "
     "measure kiya. [Graph aur PASS/CHECK dikhao.] Doosra, 20 classmates ne route game khela: theory 35 phir 40 "
     "minute; humne dekha [...]. Teesra, hamara Python program ek baar mein ek driver move karta hai; Rosenthal ka "
     "potential ghatne ki wajah se hamesha rukta hai, aur iske results spring formula se milte hain. Nishkarsh: naye "
     "links banane se pehle unka model banana chahiye.'"),
    ("h3", "5 minutes (a judge with time)", "5 minute (jab judge ke paas samay ho)"),
    ("bul", [
        ("Add the derivation on the poster: after release W/2 per path; the three cases; the 15 = 80 - 65 check.",
         "Poster par derivation jodo: release ke baad har raste par W/2; teen cases; 15 = 80 - 65 check."),
        ("Show calibration: the straight-line graph, k and L0eff, why bearing points and H0 matter.",
         "Calibration dikhao: seedhi line graph, k aur L0eff, bearing points aur H0 kyun zaroori hain."),
        ("Show the error table (chapter 4) and how big each effect is.", "Error table (chapter 4) dikhao aur har asar "
         "kitna bada hai."),
        ("Run the simulator: move b across the tent; then the program's shortcut-time sweep with 20 and 2,000 drivers.",
         "Simulator chalao: b ko tent par khiskao; phir program ka shortcut-time sweep 20 aur 2,000 drivers ke saath."),
        ("End with limits and real-world meaning (chapter 1.7 note).", "Limits aur asli duniya ke matlab ke saath khatam "
         "karo (chapter 1.7 ka note)."),
    ]),
    ("h2", "18.5 What the judges score, and how you show it", "18.5 Judges kya score karte hain, aur tum kaise dikhaoge"),
    ("table", ["Criterion (weight)", "What to show", "Hinglish"], [
        ["Creativity and imagination (20%)", "the surprising live demo; three linked investigations; the road-spring "
         "analogy", "hairaan karne wala demo; teen jude investigations; road-spring analogy"],
        ["Originality and innovativeness (15%)", "your own real-spring derivation with initial tension and joint "
         "weights; prediction signed before measuring; your game", "apni real-spring derivation; measure se pehle "
         "signed prediction; apna game"],
        ["Scientific thought (15%)", "model, predict, test; error table; PASS/CHECK; honest limits", "model, predict, "
         "test; error table; PASS/CHECK; imaandar limits"],
        ["Technical skill (15%)", "neat rig, printed parts, calibration graphs, the program and simulator",
         "saaf rig, printed parts, calibration graphs, program aur simulator"],
        ["Educational value and use (15%)", "teaching tool for schools; planning lesson: model before building",
         "schools ke liye teaching tool; planning ka sabak: banane se pehle model"],
        ["Economics, portability (10%)", "about Rs 2,000, reusable parts, fits one table, no mains power for the rig",
         "lagbhag Rs 2,000, dobara use hone wale parts, ek table par fit, rig ko bijli nahi chahiye"],
        ["Presentation (10%)", "clear poster, 30 s / 2 min / 5 min scripts, both students explain", "saaf poster, 30 s / "
         "2 min / 5 min scripts, dono students samjhaate hain"],
    ], [3, 5, 4]),

    # ================================================================== 19. JUDGES
    ("h1", "19. Judges' questions and strong answers", "19. Judges ke sawaal aur mazboot jawaab"),
    ("p", "Practise these aloud with a teacher playing a strict judge. Answer in your own words; these are guides, not "
          "scripts to memorise.",
     "Inhe ek teacher ke saath zor se practise karo jo sakht judge bane. Apne shabdon mein jawaab do; yeh guide hain, "
     "rattne wali script nahi."),
    ("table", ["Question", "Strong answer (English)", "Mazboot jawaab (Hinglish)"], [
        ["Isn't this a famous demo? What is yours?", "The paradox (1968) and the ideal-spring version (1991) are "
         "known; we say so. Ours: the derivation for real springs with initial tension and joint weights, a prediction "
         "signed before measuring, the measured tent, the classroom game and the program.",
         "Paradox (1968) aur ideal-spring version (1991) pehle se pata hain; hum yeh maante hain. Hamara: real springs "
         "ke liye derivation, measure se pehle signed prediction, measured tent, classroom game aur program."],
        ["Why does the weight rise?", "Before: springs in a line, each carries W. After: two paths side by side, each "
         "spring carries W/2 and stretches half as much, so they shorten more than the strings add.",
         "Pehle: springs line mein, har ek W uthata hai. Baad mein: do raste side by side, har spring W/2 aur aadha "
         "khinchta hai, isliye woh utna chhota hota hai jitna strings nahi jodti."],
        ["Why is the analogy exact?", "At every joint force in = force out, like cars in = cars out; and every used "
         "path between two points has the same length, like equal travel times on used routes (Cohen and Horowitz).",
         "Har jod par aane wali force = jaane wali, jaise aane wali cars = jaane wali; aur do points ke beech har use "
         "hone wale raste ki lambai barabar, jaise use hone wale raston par barabar time (Cohen aur Horowitz)."],
        ["Why a tent?", "Three cases: link slack (no change), all strings tight (rise grows 1 cm per cm), safety "
         "strings slack (rise falls 1 cm per cm).", "Teen cases: link dheela (koi badlaav nahi), sab strings tight (rise "
         "1 cm per cm badhta hai), safety strings dheeli (rise 1 cm per cm ghatta hai)."],
        ["How accurate are your readings?", "About 0.5 mm per reading; the pointer almost touches the rule, so no "
         "parallax; three repeats; we show the spread.", "Har reading lagbhag 0.5 mm; pointer rule ko lagbhag chhoota "
         "hai, toh parallax nahi; teen repeats; spread dikhate hain."],
        ["Why count a few grams of rings?", "They move the upper edge about 0.75 cm, most of our 1 cm tolerance.",
         "Woh upper edge ko lagbhag 0.75 cm khiskaate hain, hamare 1 cm tolerance ka zyada hissa."],
        ["What is initial tension?", "Coils pressed together need a starting force F0 before stretching. We use "
         "L0eff = L0 - F0/k, valid while every spring carries more than F0.", "Dabi coils ko khinchne se pehle "
         "shuruaati force F0 chahiye. Hum L0eff = L0 - F0/k use karte hain, jab tak har spring F0 se zyada uthaye."],
        ["What is a Nash equilibrium?", "A state where no one can do better by changing only his own choice.",
         "Aisi sthiti jahan koi sirf apni choice badal kar behtar nahi kar sakta."],
        ["Why must your program stop?", "Each improving move lowers Rosenthal's potential by the time saved; it "
         "cannot fall forever.", "Har sudhaar wala move Rosenthal ka potential bachaye time jitna ghatata hai; yeh "
         "hamesha nahi ghat sakta."],
        ["Why do 20 and 2,000 drivers differ?", "With 20, one driver changes a road by a whole minute, so several "
         "settled states exist. With many, the steps are tiny and the formula is reached.", "20 mein ek driver road ko "
         "poore minute se badalta hai, isliye kai settled states hote hain. Bahut drivers mein kadam chhote hain aur "
         "formula mil jaata hai."],
        ["Does this happen in real cities?", "Some reported cases are anecdotes (New York, 1990). A computer study of "
         "Boston, London and New York (2008) found streets whose closure would cut total time. It also appears in "
         "power-grid studies.", "Kuch bataye gaye cases sirf kisse hain (New York, 1990). Boston, London aur New York "
         "ki computer study (2008) ne aisi streets paayi jinhe band karne se total time ghatta. Power-grid studies mein "
         "bhi dikhta hai."],
        ["So should we stop building roads?", "No. Real delays are not exactly proportional to traffic and demand "
         "changes. Our point: model new links before building them.", "Nahi. Asli delays traffic ke bilkul proportional "
         "nahi hote aur demand badalti hai. Hamari baat: naye links banane se pehle model karo."],
        ["How is this useful?", "A low-cost teaching kit that makes a deep idea visible, and a habit of predicting "
         "before building.", "Kam kharch wala teaching kit jo gehri baat dikhata hai, aur banane se pehle predict karne "
         "ki aadat."],
        ["What did each of you do?", "Say exactly: who built, calibrated, measured, coded, ran the game, analysed.",
         "Theek batao: kisne banaya, calibrate kiya, measure kiya, code kiya, game chalaya, analyse kiya."],
        ["Did you use AI?", "Answer truthfully: for example, 'we used an AI assistant for planning and explanations; "
         "we built, measured, typed the program and analysed the data ourselves.'", "Sach bolo: jaise, 'humne planning "
         "aur explanations ke liye AI assistant use kiya; banaya, measure kiya, program type kiya aur data analyse "
         "khud kiya.'"],
        ["What next?", "Bigger networks; the electrical version with resistors and Zener diodes (low voltage); traffic "
         "counts on a real junction with permission.", "Bade networks; resistors aur Zener diodes wala electrical "
         "version (low voltage); permission ke saath asli chauraahe par traffic counts."],
    ], [3, 5, 5]),
    ("note", "IMPORTANT", "If you do not know an answer, say 'We have not tested that yet; we think ... because ...'. "
                          "Never invent a number at the stall.",
     "Agar jawaab na pata ho, toh bolo 'Humne yeh abhi test nahi kiya; hamara andaaza hai ... kyunki ...'. Stall par "
     "kabhi koi number mat banao."),

    # ================================================================== 20. SCHOOL, RULES, PACKING
    ("h1", "20. School showcase, rules and packing", "20. School showcase, rules aur packing"),
    ("h2", "20.1 Show it at school first", "20.1 Pehle school mein dikhao"),
    ("steps", [
        ("Set up the full stall in a classroom one week before the regional round.", "Regional round se ek hafta pehle "
         "ek classroom mein poora stall lagao."),
        ("Invite 3 teachers (one physics, one maths, one other) and some juniors. Each asks questions for 10 minutes.",
         "3 teachers (ek physics, ek maths, ek koi aur) aur kuch juniors ko bulao. Har ek 10 minute sawaal pooche."),
        ("Write every question you could not answer well. Fix each one before the regional round.", "Har woh sawaal "
         "likho jiska achha jawaab nahi de paaye. Regional round se pehle har ek theek karo."),
        ("Time your 2-minute talk with a stopwatch. Both students must give it.", "Stopwatch se 2-minute talk ka time "
         "lo. Dono students ko dena aana chahiye."),
    ]),
    ("h2", "20.2 Rules to remember", "20.2 Yaad rakhne wale rules"),
    ("bul", [
        ("Title, sub-theme and team names stay exactly as registered.", "Title, sub-theme aur team ke naam bilkul "
         "registered jaise rahenge."),
        ("Use eco-friendly materials (wood, PLA, cotton, paper: yes).", "Eco-friendly materials use karo (lakdi, PLA, "
         "cotton, kaagaz: haan)."),
        ("Each team is accompanied by a parent or guardian or the mentor teacher; if a student is a girl, the "
         "accompanying mentor must be a woman or a guardian must come (Circular Acad-69/2026).", "Har team ke saath "
         "parent ya guardian ya mentor teacher jaayega; agar student ladki hai, toh saath jaane wali mentor mahila ho ya "
         "guardian aaye (Circular Acad-69/2026)."),
        ("The school must take parents' consent (NOC) before the event.", "Event se pehle school ko parents ki consent "
         "(NOC) leni hai."),
        ("Display size: earlier CBSE guidance gave about 36 inches deep, 48 inches wide and 5 feet high. Check the "
         "current instructions from your venue.", "Display size: pehle ki CBSE guidance mein lagbhag 36 inch gehraai, "
         "48 inch chaudaai aur 5 feet oonchai thi. Apne venue ke current instructions check karo."),
    ]),
    ("h2", "20.3 Packing list", "20.3 Packing list"),
    ("table", ["Pack", "Check"], [
        ["Rig (stand with top bar, ruler, tray), wrapped in cloth", "[ ]"],
        ["Chosen springs A and B in labelled bags + 2 spare matched springs", "[ ]"],
        ["Rings, link tabs, 3 nails, thread, split-ring pliers", "[ ]"],
        ["Demo string pair + 3 other pairs + spare braid and glue", "[ ]"],
        ["Hanger with pointer, slotted masses (150 g and 200 g sets)", "[ ]"],
        ["Laptop + charger, files copied to a pen drive too", "[ ]"],
        ["Poster panels, tape, pins, scissors", "[ ]"],
        ["Game map, 20 car tokens, record sheets", "[ ]"],
        ["Logbook with the signed prediction, evidence notebook, printed results", "[ ]"],
        ["Phone with backup video, power bank, extension board", "[ ]"],
    ], [8, 1]),

    # ================================================================== 21. TROUBLESHOOTING
    ("h1", "21. Troubleshooting", "21. Troubleshooting (dikkat aur hal)"),
    ("table", ["Problem", "Likely cause", "Fix", "Hinglish"], [
        ["The weight does not rise at all", "b is too short (case iii) or too long", "use a b inside the predicted "
         "range (sheet 2)", "predicted range ka b lo"],
        ["The rise is much smaller than predicted", "springs touching each other or the strings; friction at rings",
         "separate the parts; check nothing rubs", "parts alag karo; kuch ragad na raha ho"],
        ["The pin will not come out", "holes too tight, tabs twisted", "ream with 3.5 mm bit by hand; pull sideways, "
         "slowly", "3.5 mm bit se haath se saaf karo; side mein dheere kheencho"],
        ["Readings jump between repeats", "not waiting; weight swinging; draughts", "wait 30 s after still; close "
         "fans and windows", "shaant hone ke 30 s baad padho; pankhe aur khidkiyan band"],
        ["A spring does not return to its length", "overloaded or damaged", "replace it with a spare and recalibrate",
         "spare se badlo aur recalibrate karo"],
        ["Knots slip", "PE braid is slippery", "double overhand loop + super glue; pre-stretch", "double overhand loop "
         "+ super glue; pre-stretch"],
        ["Sheet shows #DIV/0! or 'need 3 points'", "not enough readings, or text in a number cell", "type more "
         "readings; retype numbers", "aur readings type karo; numbers dobara type"],
        ["Program window or graph does not appear", "matplotlib missing", "`python -m pip install matplotlib numpy`",
         "matplotlib install karo"],
        ["Game players talk or copy", "rules not clear", "repeat the rules; seat them apart; collect slips quickly",
         "rules dohrao; door bithao; slips jaldi lo"],
        ["The rig fails at the stall", "transport damage", "use spares; show the backup video and the simulator; "
         "explain honestly", "spares lagao; backup video aur simulator dikhao; imaandari se batao"],
    ], [3, 3, 3.4, 3]),

    # ================================================================== 22. APPENDICES
    ("h1", "22. Appendices", "22. Appendices"),
    ("h2", "A. Formula sheet", "A. Formula sheet"),
    ("code", "Weight:                W = m x g            (m in kg, g = 9.81 m/s^2)\n"
             "Spring:                length = L0eff + T/k,   L0eff = L0 - F0/k   (valid if T > F0)\n"
             "After release:         depth = L0 + W/(2k) + b\n"
             "Case (i)  b >= L0 + W/k + a:            before = 2(L0 + W/k) + a;   rise = (L0 + 1.5W/k + a) - b\n"
             "Case (ii) L0 + W/(2k) + a <= b <= L0 + W/k + a:  before = 2b - a;  T = k(b - a - L0)\n"
             "                                         link = 2T - W;  safety strings = W - T;  rise = b - (L0 + W/(2k) + a)\n"
             "Case (iii) b <= L0 + W/(2k) + a:         rise = 0\n"
             "Peak: rise W/(2k) at b = L0 + W/k + a\n"
             "Road check: L0 = 0, W/k = 40, a = 0, b = 45  ->  rise = 15 = 80 - 65\n"
             "Game: 10 + 25 = 35 (closed);  20 + 0 + 20 = 40 (open);  lone switcher 20 + 25 = 45\n"
             "Shortcut time c (game): 40 + c (c <= 5);  50 - c (5 <= c <= 15);  35 (c >= 15)\n"
             "Joint weights: see chapter 4.1"),
    ("h2", "B. Glossary", "B. Shabdkosh"),
    ("table", ["Word", "Meaning", "Hinglish"], [
        ["Braess paradox", "adding a road can make every driver slower", "road jodne se har driver slow ho sakta hai"],
        ["Nash equilibrium", "no one gains by changing only his own choice", "koi akela badal kar fayda nahi utha "
         "sakta"],
        ["Hooke's law", "extension is proportional to force: T = k x", "khinchav force ke proportional: T = k x"],
        ["Spring constant k", "force per metre of stretch (N/m)", "har metre khinchav ki force (N/m)"],
        ["Natural length L0", "length with no force", "bina force ki lambai"],
        ["Initial tension F0", "force needed before a closed-coil spring starts to stretch", "khinchna shuru hone se "
         "pehle ki force"],
        ["Taut / slack", "tight and straight / loose with zero force", "tight aur seedhi / dheeli aur zero force"],
        ["Series / parallel", "in a line / side by side", "ek line mein / side by side"],
        ["Bearing point", "where two parts touch and pass force", "jahan do parts chhoote aur force dete hain"],
        ["Calibration", "measuring an instrument's behaviour before using it", "use karne se pehle instrument ka "
         "behaviour napna"],
        ["Least squares fit", "the straight line closest to the points", "points ke sabse paas wali seedhi line"],
        ["Rosenthal potential", "a score that falls with every improving move", "har sudhaar wale move par ghatne "
         "wala score"],
        ["Parallax", "reading error from looking at an angle", "tirchhi nazar se padhne ki galti"],
    ], [3, 5, 5]),
    ("h2", "C. References", "C. References"),
    ("bul", [
        ("Braess D. (1968). Ueber ein Paradoxon aus der Verkehrsplanung. Unternehmensforschung 12, 258-268.",
         "Braess (1968): paradox ka asli paper (German)."),
        ("Cohen J.E., Horowitz P. (1991). Paradoxical behaviour of mechanical and electrical networks. Nature 352, "
         "699-701.", "Cohen aur Horowitz (1991): springs aur strings wala version."),
        ("Penchina C.M., Penchina L.J. (2003). The Braess paradox in mechanical, traffic, and other networks. American "
         "Journal of Physics 71(5), 479-482.", "Penchina (2003): mechanical networks ka vistaar."),
        ("Youn H., Gastner M.T., Jeong H. (2008). Price of anarchy in transportation networks. Physical Review Letters "
         "101, 128701.", "Youn aur saathi (2008): Boston, London, New York ki computer study."),
        ("Witthaut D., Timme M. (2012). New Journal of Physics 14, 083036; Schaefer B. et al. (2022). Nature "
         "Communications 13, 5396.", "Power grids mein paradox."),
        ("Rapoport A. et al. (2009). Choice of routes in congested traffic networks. Games and Economic Behavior 65, "
         "538-571.", "Rapoport (2009): volunteers ke saath lab game."),
        ("Easley D., Kleinberg J. (2010). Networks, Crowds, and Markets, chapter 8. Cambridge University Press.",
         "Easley aur Kleinberg (2010): 4,000 cars wala textbook example."),
        ("Rosenthal R.W. (1973). International Journal of Game Theory 2, 65-67.", "Rosenthal (1973): potential."),
        ("Kolata G. (25 December 1990). What if they closed 42d Street and nobody noticed? The New York Times.",
         "Kolata (1990): 42nd Street wala kissa."),
    ]),
    ("h2", "D. Logbook page and blank record tables", "D. Logbook page aur khaali record tables"),
    ("p", "Every logbook page: date and time; who worked; what you planned; what you did; every reading as you took it; "
          "anything that went wrong and what you changed; next step. Number the pages and never tear one out.",
     "Har logbook page: tareekh aur samay; kisne kaam kiya; kya plan tha; kya kiya; har reading jaise li; kya galat hua "
     "aur kya badla; agla step. Pages par number daalo aur kabhi koi page mat phaado."),
    ("table", ["Part", "Mass (g)", "Part", "Mass (g)"], [
        ["spring A", "", "ring P", ""], ["spring B", "", "ring Q", ""], ["one link tab", "", "ring E", ""],
        ["pointer + tape", "", "empty hanger", ""], ["weight W1 total", "", "weight W2 total", ""],
    ], [3, 2, 3, 2]),
    ("table", ["Total hanging mass (g)", "Pointer reading, spring unit A (cm)", "Pointer reading, spring unit B (cm)",
               "Notes"], [[m, "", "", ""] for m in ("20", "40", "60", "80", "100", "120", "140", "160", "180", "200",
                                                     "220", "240", "250", "lightest again")], [2, 3, 3, 3]),
    ("p", "Also record: H0 (3 readings and the average), the link length a (3 readings), and the space from the pegs to "
          "the tray.", "Yeh bhi likho: H0 (3 readings aur average), link ki lambai a (3 readings), aur pegs se tray tak "
          "ki jagah."),
    ("h2", "E. The simulator code", "E. Simulator ka code"),
    ("p", "You do not have to type the simulator. Read it to understand how the drawing and the numbers come from the "
          "formulas of chapter 4.1.", "Simulator type karna zaroori nahi. Ise padho taaki samjho drawing aur numbers "
          "chapter 4.1 ke formulas se kaise aate hain."),
    ("codefile", "Programs/viparet_simulator.py", "VIPAREET - spring-network simulator", None),
]
