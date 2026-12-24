# -*- coding: utf-8 -*-
"""Guide part B: materials, master plan, printing, stand, springs, link and strings, prediction, experiment."""

BLOCKS = [
    # ================================================================== 5. MATERIALS
    ("h1", "5. Every material, part and tool you need", "5. Har material, part aur tool jo chahiye"),
    ("p", "Give these tables to Director Ma'am. 'Qty' includes spares. Costs are rough estimates, not checked in shops; "
          "the report's budget was about Rs 2,000 for the main kit, not counting the printer, laptop and lab items.",
     "Yeh tables Director Ma'am ko de do. 'Qty' mein spare bhi shaamil hain. Keemat sirf andaaza hai, dukaan mein check "
     "nahi ki gayi; report ka budget main kit ke liye lagbhag Rs 2,000 tha, printer, laptop aur lab items ko chhod kar."),
    ("h2", "5.1 The stand (wood and fixings)", "5.1 Stand (lakdi aur fittings)"),
    ("table", ["#", "Item and exact size", "Qty", "Used for", "Kis kaam ka"], [
        ["A1", "Plywood or MDF base, 450 x 300 x 18 mm", "1", "base that carries everything", "neeche ka base"],
        ["A2", "Plywood backboard, 450 x 750 x 12 mm", "1", "upright board; holds shelf and ruler", "khada board; "
         "shelf aur ruler isi par"],
        ["A3", "Plywood shelf, 450 x 60 x 18 mm", "1", "top arm; the top bar is screwed to its front edge",
         "upar ki patti; top bar iske aage wale kinaare par"],
        ["A4", "Plywood braces, right triangles 200 x 90 mm, 18 mm thick", "2", "keep the backboard upright (behind "
         "it)", "backboard ko seedha rakhne ke liye (peeche)"],
        ["A5", "Steel L-brackets about 50 mm, with screws", "4", "2 under the shelf, 2 at the board's foot",
         "2 shelf ke neeche, 2 board ke pair par"],
        ["A6", "Wood screws: 16 pan-head 3.5 x 12 mm (L-brackets); 4 of 3.5 x 30 mm (through the board into the braces); 4 of 4 x 40 mm (up through the base into the braces)", "24", "joining wood (longer screws would come out of the 12 mm board)", "lakdi jodna (lambe screws 12 mm board ke peeche se nikal jaayenge)"],
        ["A7", "White wood glue (small bottle)", "1", "wood joints; also pastes the chart paper", "lakdi ke jod; chart paper bhi chipkaata hai"],
        ["A8", "White chart paper (full sheet) or white paint", "1", "clean white background for photos",
         "photo ke liye saaf safed background"],
        ["A9", "Sandpaper, 120 grit", "2", "smooth edges", "kinaare chikne karne"],
    ], [0.6, 4.2, 0.6, 3.2, 3.2]),
    ("h2", "5.2 3D-printed parts (files in 3D_print_files)", "5.2 3D-printed parts (files 3D_print_files mein)"),
    ("table", ["#", "File", "Print", "Used for", "Kis kaam ka"], [
        ["B1", "VP01_top_bar.stl (140 x 45 x 20 mm)", "1", "support S with pegs L and R, 20 mm apart", "support S, "
         "pegs L aur R 20 mm door"],
        ["B2", "VP02_ruler_clip.stl", "2", "hold the 60 cm steel rule on the board", "60 cm steel rule ko board par "
         "pakadna"],
        ["B3", "VP03_link_tabs_x4.stl", "1 plate (4 tabs)", "the release link (2 tabs) + 2 spares", "release link "
         "(2 tabs) + 2 spare"],
        ["B4", "VP04_catch_tray.stl (150 x 110 x 25 mm)", "1", "catches the weight if anything breaks", "kuch toote "
         "toh weight pakadti hai"],
        ["B5", "VP05_car_tokens_x20.stl", "1 plate (20 cars)", "cars on the game map", "game map par cars"],
        ["B6", "VP06_string_tags_x24.stl", "1 plate (24 tags)", "labels for stored string pairs", "rakhi hui string "
         "pairs ke labels"],
        ["B7", "PLA filament (about 250 g in total) + screws: 4 countersunk 3.5 x 20 mm (top bar), 6 pan-head "
         "3.5 x 12 mm (4 for the ruler clips, 2 for the tray)", "-", "printing and fixing", "print aur fitting"],
    ], [0.6, 4.2, 1.2, 3.0, 3.0]),
    ("img", "parts_preview.png", 0.85, "Figure 4. The six print files (rendered previews).",
     "Figure 4. Chhah print files (preview)."),
    ("h2", "5.3 The hanging network", "5.3 Latakne wala network"),
    ("table", ["#", "Item and specification", "Qty", "Used for", "Kis kaam ka"], [
        ["C1", "Extension (tension) springs with a hook at each end, all from ONE pack: unloaded length about "
         "5-8 cm, wire about 0.5 mm, outer diameter 8-12 mm, stretching about 8-10 cm under 200 g (k near 20 N/m), "
         "safe to at least 250 g", "8-10", "springs A and B (you choose the best pair)", "springs A aur B (best pair "
         "chunoge)"],
        ["C2", "Steel split rings (key rings), all the same size, inner diameter at least 13 mm (they must slide over "
         "the 12 mm peg caps)", "8", "joints P, Q, E; rings S and B1 if needed (chapter 9.4); spares", "jod P, Q, E; "
         "zaroorat ho toh rings S aur B1 (chapter 9.4); spare"],
        ["C3", "Split-ring opener pliers (fishing or jewellery shop) or a thin flat screwdriver", "1", "opening the "
         "rings", "rings kholne ke liye"],
        ["C4", "Braided fishing line (PE braid), 20-30 lb, at least 30 m", "1 spool", "the safety strings", "safety "
         "strings"],
        ["C5", "Smooth steel wire nails, 3 mm x 40 mm, with a head", "3", "the pull-out pin (+2 spares)", "nikaalne "
         "wala pin (+2 spare)"],
        ["C6", "Strong sewing thread", "1 m", "tied to the pin's head for pulling", "pin ke sir par baandh kar "
         "kheenchne ke liye"],
        ["C7", "Super glue (cyanoacrylate)", "1 tube", "locks the string knots", "string ki gaanth pakki karna"],
        ["C8", "Bamboo skewer + clear tape", "1", "the pointer on the weight hanger", "weight hanger par pointer"],
        ["C9", "Small zip bags (one per spring) and cards (one per string pair, with a printed tag)", "10 bags + 20 cards", "storing springs and string pairs", "springs aur string pairs rakhna"],
        ["C10", "Small soft cloth", "1", "lines the catch tray", "catch tray ke andar bichhana"],
    ], [0.6, 4.6, 0.7, 3.0, 3.0]),
    ("h2", "5.4 Weights and measuring instruments", "5.4 Weights aur napne ke yantra"),
    ("table", ["#", "Item", "Qty", "Used for", "Kis kaam ka"], [
        ["D1", "Slotted mass set with hanger: the hanger needs an OPEN hook that fits over the 8 mm peg (if it has a closed loop, add a small S-hook and never remove it); 20 g steps up to 250 g (50 g steps also work); at least 300 g in total; makes the 150 g and 200 g weights", "1 set",
         "calibration loads and the two weights W1, W2", "calibration loads aur do weights W1, W2"],
        ["D2", "Digital balance, 0.1 g or better (chemistry lab)", "1", "weighing rings, tabs, springs, hanger",
         "rings, tabs, springs, hanger tolna"],
        ["D3", "Steel rule 60 cm with mm marks, at most 31 mm wide and 1.8 mm thick (to fit the printed clips)", "1", "fixed on the board: pointer readings", "board par: pointer readings"],
        ["D4", "Steel rule 30 cm", "1", "string jig and checking b", "string jig aur b check karna"],
        ["D5", "Vernier caliper", "1", "measuring the link length a", "link ki lambai a napna"],
        ["D6", "Set square and spirit level (a phone level app is fine)", "1 each", "vertical and level checks",
         "seedha aur level check"],
        ["D7", "Phone with camera + a phone stand or tripod", "1", "photos of readings; backup video", "readings ki "
         "photo; backup video"],
        ["D8", "Plumb line: about 1 m of thread + a small weight (a pendulum bob or one slotted mass)", "1", "marking the true vertical", "asli vertical ka nishaan"],
        ["D9", "500 g test load: slotted masses, or a full 500 ml water bottle on a string", "1", "strength test of the pegs and the shelf", "pegs aur shelf ka strength test"],
    ], [0.6, 4.6, 0.7, 3.0, 3.0]),
    ("h2", "5.5 Tools and the string jig", "5.5 Tools aur string jig"),
    ("table", ["#", "Item", "Qty", "Used for", "Kis kaam ka"], [
        ["E1", "Saw (or ask the school carpenter to cut the wood to size)", "1", "cutting", "kaatna"],
        ["E2", "Hand drill with bits 2.5 mm (pilot), 3.5 mm and 4.5 mm", "1", "pilot holes; cleaning printed holes",
         "pilot holes; printed holes saaf karna"],
        ["E3", "Screwdriver, pliers, scissors, craft knife, small file", "1 each", "assembly", "jodna"],
        ["E4", "Plank 400 x 60 x 18 mm + thin nails 1.5-2 mm x 25 mm + hammer", "1", "the string jig", "string jig"],
        ["E5", "Masking tape, clear tape, marker, pencil, glue stick, logbook (bound notebook)", "-", "marking and records", "nishaan aur "
         "records"],
        ["E6", "Safety goggles", "2", "drilling, cutting, hammering", "drill, kaatna, hathoda"],
    ], [0.6, 4.6, 0.7, 3.0, 3.0]),
    ("h2", "5.6 Route game, computer and stall", "5.6 Route game, computer aur stall"),
    ("table", ["#", "Item", "Qty", "Used for", "Kis kaam ka"], [
        ["F1", "Route_Game_Kit.pdf printed (26 A4 pages; print page 2 on A3 if you can)", "1", "the game",
         "game"],
        ["F2", "20 pens, 20 paper clips, scissors, a bowl for slips, a green paper strip (the shortcut), a whiteboard or chart",
         "-", "running the game", "game chalana"],
        ["F3", "A small prize (for example chocolates)", "1", "the player with the lowest total time", "sabse kam "
         "total time wala player"],
        ["G1", "Laptop or desktop with Python 3.10 or newer, matplotlib and numpy", "1", "program and simulator",
         "program aur simulator"],
        ["G2", "Excel or Google Sheets", "1", "the spreadsheet", "spreadsheet"],
        ["G3", "Slicer software (Ultimaker Cura or PrusaSlicer, free)", "1", "printing", "printing"],
        ["G4", "Paper printer (A4; A3 if possible)", "1", "game kit, prediction graph, results (poster panels need a print shop)", "game kit, prediction graph, results (poster ke liye print shop)"],
        ["H1", "Tri-fold board 48 x 36 inches, or 3 chart papers, + prints of the poster panels", "1", "the stall "
         "poster", "stall ka poster"],
        ["H2", "Table cloth, extension board, chargers, power bank, pen drive, spare springs, rings, nails and strings", "-", "the stall",
         "stall"],
    ], [0.6, 4.6, 0.7, 3.0, 3.0]),
    ("note", "WARNING",
     "The springs decide whether the experiment works. Buy 8-10 from one pack and test them before anything else "
     "(chapter 9). If they are much stiffer than 20 N/m, the rise becomes small; if much softer, the stand may be too "
     "short. The spreadsheet re-plans everything for whatever springs you get.",
     "Springs hi tay karte hain ki experiment chalega ya nahi. Ek hi pack se 8-10 khareedo aur sabse pehle test karo "
     "(chapter 9). Agar woh 20 N/m se bahut sakht hain toh rise chhota ho jaayega; bahut naram hain toh stand chhota "
     "pad sakta hai. Spreadsheet jo bhi springs milein unke liye sab dobara plan kar deti hai."),

    # ================================================================== 6. MASTER PLAN
    ("h1", "6. The 4-week master plan", "6. 4 hafte ka master plan"),
    ("p", "Student A leads the hardware (stand, springs, measurements). Student B leads the computing (program, "
          "simulator, spreadsheet, game). Both of you must be able to explain EVERYTHING, so swap and teach each "
          "other every evening for 10 minutes.",
     "Student A hardware lead karega (stand, springs, measurements). Student B computing lead karega (program, "
     "simulator, spreadsheet, game). Tum dono ko SAB KUCH samjhana aana chahiye, isliye roz shaam 10 minute ek doosre "
     "ko sikhao."),
    ("table", ["Day", "Student A", "Student B", "Done when"], [
        ["1", "Read chapters 1-4 with B. Start the logbook.", "Read chapters 1-4 with A. Give the material list to "
         "Director Ma'am.", "both can explain the tent"],
        ["2", "Start printing B1 (top bar), then B3, B2.", "Install Python, matplotlib, the slicer; open the "
         "spreadsheet.", "parts printing; software works"],
        ["3", "Cut and assemble the stand (chapter 8).", "Print B4, B6, B5. Build the string jig.", "stand glued; jig "
         "ready"],
        ["4", "Fix top bar, ruler, tray. Quick-test all springs.", "Type program stages 1-2 (chapter 14).", "stand "
         "complete; springs numbered"],
        ["5", "Weigh small parts; measure H0; calibrate candidate springs.", "Help with readings; type them into the "
         "sheet.", "k and L0eff for every candidate"],
        ["6", "Choose the pair; final calibration; build the link; measure a.", "Type program stages 3-4.",
         "matched pair found"],
        ["7", "Prediction sheet: get the list of b values. Mentor signs the dated prediction.", "Run the program "
         "experiments 1-2.", "prediction signed BEFORE any test run"],
        ["8-9", "Make all string pairs; pre-stretch; re-check.", "Make string pairs with A; label them.", "every pair "
         "within 2 mm"],
        ["10", "Trial run at 3 values of b; fix problems.", "Photograph; check the readings in the sheet.", "routine "
         "works smoothly"],
        ["11-13", "Measure all b values with 200 g (3 repeats).", "Record and check data every hour.", "sheet 3 "
         "complete"],
        ["14", "Rest; tidy the logbook.", "Program stages 5-6; shortcut sweep graph.", "-"],
        ["15-16", "Measure all b values with 150 g.", "Record; start the simulator (chapter 15).", "sheet 4 complete"],
        ["17", "Help organise the game.", "Prepare the game kit; book 20 classmates.", "kit printed and cut"],
        ["18", "Run the route game (host).", "Recorder for the game.", "sheet 5 complete"],
        ["19-21", "Analyse spring results; write conclusions.", "Analyse game and program; graphs for the poster.",
         "results cards written"],
        ["22-23", "Poster panels printed; stall layout test.", "Poster graphs; backup video.", "poster ready"],
        ["24-25", "Practise scripts and judges' questions.", "Practise scripts and judges' questions.", "both pass a "
         "mock judging"],
        ["26", "School showcase: collect feedback.", "School showcase: collect feedback.", "feedback list"],
        ["27-28", "Fix issues, pack (chapter 20).", "Fix issues, pack.", "packed and checked"],
    ], [0.8, 3.6, 3.6, 2.3]),
    ("note", "IMPORTANT",
     "Keep a dated logbook from day 1. Write every reading the moment you take it, in pen, with the date and time. "
     "Never erase: cross out with one line and write the reason. Judges trust a messy honest logbook more than a "
     "clean poster.",
     "Pehle din se tareekh wali logbook rakho. Har reading lete hi pen se likho, tareekh aur samay ke saath. Kabhi mat "
     "mitao: ek line se kaato aur wajah likho. Judges saaf poster se zyada ek ganda lekin imaandar logbook par bharosa "
     "karte hain."),

    # ================================================================== 7. 3D PRINTING
    ("h1", "7. Printing the parts", "7. Parts print karna"),
    ("steps", [
        ("Install a slicer (Ultimaker Cura or PrusaSlicer) on the computer connected to the printer, and choose your "
         "printer model in it.", "Printer se jude computer par slicer (Ultimaker Cura ya PrusaSlicer) install karo aur "
         "usmein apna printer model chuno."),
        ("Load PLA filament. Settings for every part: layer height 0.2 mm; 3 walls (perimeters); 4 top and 4 bottom "
         "layers; nozzle 200-210 C; bed 60 C; **no supports**. Infill 30% for VP01 and VP03, 15% for the others.",
         "PLA filament daalo. Har part ki settings: layer height 0.2 mm; 3 walls (perimeters); 4 top aur 4 bottom "
         "layers; nozzle 200-210 C; bed 60 C; **supports nahi**. Infill VP01 aur VP03 ke liye 30%, baaki ke liye 15%."),
        ("Open VP01_top_bar.stl. It already lies flat with the pegs pointing up. Do not rotate it. Check the size the "
         "slicer shows: 140 x 45 x 20.5 mm. Slice, note the time, print.",
         "VP01_top_bar.stl kholo. Yeh pehle se flat leta hai, pegs upar ki taraf. Ghumana mat. Slicer jo size dikhaye "
         "check karo: 140 x 45 x 20.5 mm. Slice karo, time note karo, print karo."),
        ("Print the others the same way: VP03 (4 link tabs), VP02 twice (ruler clips), VP04 (tray; add a brim if the "
         "corners lift), VP06 (tags), VP05 (car tokens).",
         "Baaki parts bhi aise hi print karo: VP03 (4 link tabs), VP02 do baar (ruler clips), VP04 (tray; corners "
         "uthein toh brim lagao), VP06 (tags), VP05 (car tokens)."),
        ("After each print, let the bed cool, then remove the part gently. Peel off any stringy bits.",
         "Har print ke baad bed thanda hone do, phir part dheere se nikaalo. Dhaage jaise tukde hata do."),
    ]),
    ("h2", "7.1 Checks on the printed parts", "7.1 Printed parts ki jaanch"),
    ("steps", [
        ("**Pegs:** both straight, caps complete. Hang 500 g on each peg for one minute: nothing bends or cracks.",
         "**Pegs:** dono seedhe, caps poore. Har peg par ek minute ke liye 500 g latkao: kuch na mude na toote."),
        ("**Pin holes (3.4 mm) in the link tabs:** the 3 mm nail must slide through both stacked tabs with no force. "
         "If it sticks, turn a 3.5 mm drill bit through the hole BY HAND (no machine).",
         "**Link tabs ke pin holes (3.4 mm):** 3 mm ki keel dono jude tabs mein bina zor ke sarakni chahiye. Agar "
         "atke, toh 3.5 mm drill bit ko HAATH se hole mein ghumao (machine nahi)."),
        ("**Ring holes (4.5 mm):** a split ring must thread through easily. If tight, clean with a 4.5 mm bit by hand.",
         "**Ring holes (4.5 mm):** split ring aasani se andar jaani chahiye. Tight ho toh 4.5 mm bit se haath se saaf "
         "karo."),
        ("**Weigh** the two link tabs you will use (0.1 g balance). Write the mass of one tab in the logbook.",
         "Jo do link tabs use karoge unhe **tolo** (0.1 g balance). Ek tab ka mass logbook mein likho."),
    ]),
    ("note", "TIP", "Printed holes often come out 0.1-0.3 mm small. That is normal: clean them by hand with a drill bit.",
     "Printed holes aksar 0.1-0.3 mm chhote bante hain. Yeh normal hai: drill bit se haath se saaf kar lo."),

    # ================================================================== 8. STAND
    ("h1", "8. Building the stand", "8. Stand banana"),
    ("img", "fig_rig.png", 1.0,
     "Figure 5. The rig, front and side views. The network hangs about 7.3 cm in front of the board. The pointer on the "
     "weight hanger almost touches the steel rule, so readings have no parallax.",
     "Figure 5. Rig, saamne aur side se. Network board se lagbhag 7.3 cm aage latakta hai. Weight hanger ka pointer "
     "steel rule ko lagbhag chhoota hai, isliye readings mein parallax nahi aata."),
    ("note", "SAFETY", "Wear goggles when cutting, drilling or hammering. An adult must supervise the saw and the drill.",
     "Kaatte, drill karte ya hathoda chalaate samay goggles pehno. Saw aur drill ke samay koi bada saath ho."),
    ("steps", [
        ("Cut the pieces A1-A4 (or get them cut). Sand every edge until it does not scratch your hand.",
         "Pieces A1-A4 kaato (ya kataao). Har kinaara itna ghiso ki haath ko na chubhe."),
        ("On the base, draw a pencil line across its width 100 mm from the back edge. The backboard will stand with "
         "its BACK face on this line.", "Base par, peeche ke kinaare se 100 mm par chaudaai mein pencil line kheencho. "
         "Backboard ka PEECHE wala face isi line par khada hoga."),
        ("Glue the bottom edge of the backboard, stand it on the line, and hold it upright with two L-brackets at the "
         "front corners (screws 3.5 x 12 mm, pilot holes 2.5 mm).", "Backboard ke neeche wale kinaare par glue lagao, "
         "line par khada karo, aur saamne ke do kono par L-brackets se seedha pakdo (screws 3.5 x 12 mm, pilot holes "
         "2.5 mm)."),
        ("Glue and screw the two triangular braces behind the board, one near each side: one short edge on the base, "
         "the other against the board. Into each brace drive 2 screws 4 x 40 mm up through the base and 2 screws "
         "3.5 x 30 mm through the board.",
         "Dono triangle braces board ke peeche, har side ke paas, glue aur screw karo: ek chhota kinaara base par, "
         "doosra board se lagta hua. Har brace mein base ke neeche se 2 screws 4 x 40 mm aur board ke aar-paar se 2 "
         "screws 3.5 x 30 mm lagao."),
        ("**CHECK** with the set square (or a phone level) that the board is vertical before the glue sets.",
         "Glue sukhne se pehle set square (ya phone level) se **CHECK** karo ki board bilkul seedha khada hai."),
        ("Shelf: hold it against the FRONT face of the board at the very top, top surfaces level, so it sticks out "
         "60 mm. Fix it with glue and two L-brackets underneath, about 12 cm from each side (screws 3.5 x 12 mm).",
         "Shelf: board ke SAAMNE wale face par bilkul upar lagao, upar ki satah barabar, taaki 60 mm aage nikle. Glue "
         "aur neeche do L-brackets se lagao, har side se lagbhag 12 cm par."),
        ("Leave the glue to dry overnight. Next day, paste white chart paper on the front of the board.",
         "Glue ko raat bhar sookhne do. Agle din board ke aage safed chart paper chipka do."),
        ("**Top bar:** hold VP01 on the shelf's front edge, centred left-right, its top edge level with the shelf top, "
         "pegs pointing towards you. Mark the 4 holes, drill 2.5 mm pilot holes, and screw it on.",
         "**Top bar:** VP01 ko shelf ke aage wale kinaare par lagao, left-right beech mein, upar ka kinaara shelf ke "
         "upar barabar, pegs tumhari taraf. 4 holes ke nishaan lagao, 2.5 mm pilot holes karo, aur screw kar do."),
        ("**Plumb line:** hang a small weight on a thread from peg L. The thread shows the true vertical. Mark on the "
         "board where it hangs, from top to bottom.", "**Plumb line:** peg L se dhaage par chhota weight latkao. Dhaaga "
         "asli vertical dikhata hai. Board par upar se neeche tak nishaan lagao jahan woh latakta hai."),
        ("**Ruler:** place the 60 cm steel rule on the board along that mark, 0 at the top, its 0 close to the level "
         "of the peg tops. Fix it with the two VP02 clips (one near the top, one near 55 cm; pan-head screws 3.5 x 12 mm). Exact alignment of the "
         "0 is not needed (the hanger offset H0 cancels it, chapter 9).", "**Ruler:** 60 cm steel rule ko us nishaan "
         "ke saath board par rakho, 0 upar, aur 0 ko pegs ke top ke level ke paas. Do VP02 clips se lagao (ek upar ke "
         "paas, ek 55 cm ke paas; pan-head screws 3.5 x 12 mm). 0 ko bilkul theek milana zaroori nahi (hanger offset H0 ise cancel kar deta hai, "
         "chapter 9)."),
        ("**Tray:** put VP04 on the base under the plumb line, line it with a folded cloth, and screw it down (2 pan-head screws 3.5 x 12 mm). "
         "Measure the space from the peg tops down to the tray (about 69 cm) and write it in the logbook.",
         "**Tray:** VP04 ko base par plumb line ke neeche rakho, andar mudha hua kapda bichhao, aur screw kar do. "
         "Peg ke upar se tray tak ki jagah napo (lagbhag 69 cm) aur logbook mein likho."),
        ("**CHECK:** push the top of the stand gently: it must not wobble. Hang 500 g on peg L for a minute: the shelf "
         "must not bend.", "**CHECK:** stand ke upar dheere se dhakka do: hilna nahi chahiye. Peg L par ek minute 500 g "
         "latkao: shelf mudni nahi chahiye."),
    ]),

    # ================================================================== 9. SPRINGS
    ("h1", "9. Springs: test, weigh, calibrate, choose", "9. Springs: test, tolna, calibrate, chunna"),
    ("h2", "9.1 Quick test of every spring", "9.1 Har spring ka quick test"),
    ("steps", [
        ("Number the springs 1-10: put each in its own small labelled bag. Do not stick tape on the springs.",
         "Springs ko 1-10 number do: har ek ko apne label wale chhote bag mein rakho. Springs par tape mat chipkao."),
        ("Measure each spring's unloaded length with the 30 cm rule, from the inside of the top hook to the inside of "
         "the bottom hook.", "Har spring ki bina load lambai 30 cm rule se napo, upar wale hook ke andar se neeche wale "
         "hook ke andar tak."),
        ("Hang it on peg L and hang 200 g on it. It should stretch about 8-10 cm. Remove the load: it must go back to "
         "its unloaded length within 1 mm.", "Ise peg L par latkao aur us par 200 g latkao. Lagbhag 8-10 cm khinchna "
         "chahiye. Load hatao: 1 mm ke andar wapas apni bina load lambai par aana chahiye."),
        ("Reject any spring that does not return, has bent hooks, or rubs on itself. Keep 4-6 good ones.",
         "Jo spring wapas na aaye, jiske hooks mude hon, ya jo khud se ragde, use hata do. 4-6 achhe springs rakho."),
    ]),
    ("note", "TIP",
     "If 200 g stretches your springs only 3-5 cm, they are too stiff. Join two identical springs end to end and treat "
     "the pair as ONE softer spring (k halves). Check that the stand is still tall enough (sheet 2 does this).",
     "Agar 200 g se springs sirf 3-5 cm khinchte hain, toh woh bahut sakht hain. Do ek jaise springs ko sire se sira "
     "jodo aur us jodi ko EK naram spring maano (k aadha). Check karo ki stand ab bhi kaafi lamba hai (sheet 2 yeh "
     "karti hai)."),
    ("h2", "9.2 Weigh every small part", "9.2 Har chhota part tolo"),
    ("p", "On the 0.1 g balance weigh and write in the logbook: each candidate spring, each ring (P, Q, E), one link "
          "tab, the pointer with its tape, the empty hanger, and every slotted mass you will use. Use the balance "
          "values, not the numbers stamped on the masses.",
     "0.1 g balance par tolo aur logbook mein likho: har candidate spring, har ring (P, Q, E), ek link tab, tape ke "
     "saath pointer, khaali hanger, aur har slotted mass jo use karoge. Balance ki value use karo, masses par chhape "
     "number nahi."),
    ("h2", "9.3 Fit the pointer and measure H0", "9.3 Pointer lagao aur H0 napo"),
    ("steps", [
        ("Tape a bamboo skewer to the hanger's rod so that it points straight back towards the ruler. Cut it so that, "
         "when the hanger hangs from peg L, the tip is 2-3 mm from the ruler's face.", "Bamboo skewer ko hanger ki "
         "rod par tape karo taaki woh seedha peeche ruler ki taraf ho. Itna kaato ki jab hanger peg L se latke, tip "
         "ruler ki satah se 2-3 mm door ho."),
        ("Hang the EMPTY hanger directly on peg L (its hook resting on the top of the peg). Read where the top edge of "
         "the pointer meets the ruler, to 0.5 mm, with your eye level with the pointer.", "KHAALI hanger ko seedha "
         "peg L par latkao (uska hook peg ke upar tika ho). Pointer ka upar wala kinaara ruler par kahan milta hai, "
         "0.5 mm tak padho, aankh pointer ki seedh mein."),
        ("Lift it off and hang it again; read again. Do it 3 times. The average is **H0**. Every later length is "
         "L = reading - H0.", "Utaar kar dobara latkao; phir padho. 3 baar karo. Average **H0** hai. Aage har lambai "
         "L = reading - H0 hogi."),
    ]),
    ("note", "WHY", "H0 is the distance from the hook's resting point down to the pointer. Subtracting it turns every "
                    "pointer reading into a true length measured from the top of the peg, and it cancels any error in "
                    "where the ruler's 0 sits.",
     "H0 hook ke tikne ki jagah se pointer tak ki doori hai. Ise ghataane se har pointer reading peg ke upar se napi "
     "gayi asli lambai ban jaati hai, aur ruler ka 0 kahan hai uski galti bhi cancel ho jaati hai."),
    ("h2", "9.4 Calibrate each candidate spring", "9.4 Har candidate spring ko calibrate karo"),
    ("note", "IMPORTANT",
     "The peg caps are 12 mm wide. Most small springs have closed end loops narrower than that, which will not go "
     "onto a peg. Then use two extra identical rings: hang **ring S** on peg L and spring A from ring S; hang **ring "
     "B1** from ring Q and spring B from ring B1. Do this in calibration AND in the experiment, for both units. Each "
     "spring unit then contains two identical rings, so the units still match. In sheet 1, type ring Q's mass plus "
     "ring B1's mass in 'Mass of ring Q'. Ring S hangs on the peg, so its weight does not count.",
     "Peg ke caps 12 mm chaude hain. Zyaadatar chhote springs ke band loops isse patle hote hain, jo peg par nahi "
     "chadhenge. Tab do extra ek jaisi rings use karo: **ring S** ko peg L par latkao aur spring A ko ring S se; "
     "**ring B1** ko ring Q se latkao aur spring B ko ring B1 se. Yeh calibration AUR experiment dono mein, dono "
     "units ke liye karo. Tab har spring unit mein do ek jaisi rings hoti hain, isliye units match rehte hain. Sheet 1 "
     "mein 'Mass of ring Q' mein ring Q aur ring B1 ka mass jod kar likho. Ring S peg par latakti hai, isliye uska "
     "weight nahi ginte."),
    ("img", "fig_calibration.png", 1.0,
     "Figure 6. Calibration set-ups for spring unit A (spring + ring P below it) and spring unit B (ring Q above it), "
     "and the shape of graph to expect. The graph is a model drawing, not data.",
     "Figure 6. Spring unit A (spring + uske neeche ring P) aur spring unit B (upar ring Q) ke calibration set-ups, aur "
     "graph ka expected shape. Graph model drawing hai, data nahi."),
    ("steps", [
        ("Hang the spring's top hook on peg L. Put ring P on its bottom hook. Hang the hanger from ring P.",
         "Spring ka upar wala hook peg L par latkao. Uske neeche wale hook par ring P daalo. Hanger ring P se latkao."),
        ("Make the total hanging mass (hanger + slotted masses) 20 g, then 40, 60 ... 240, 250 g. At each mass, wait "
         "20 seconds for it to stop bouncing, then read the pointer to 0.5 mm. Write the mass and the reading.",
         "Kul latakta mass (hanger + slotted masses) 20 g banao, phir 40, 60 ... 240, 250 g. Har mass par 20 second "
         "ruko taaki uchhalna band ho, phir pointer 0.5 mm tak padho. Mass aur reading likho."),
        ("Go back to the lightest mass and read again (the 'returns?' check). Never go above 250 g.",
         "Wapas sabse halke mass par aao aur phir padho ('returns?' check). 250 g se upar kabhi mat jaana."),
        ("Type the readings into sheet '1 Calibration', block A: spring mass, ring P mass, H0, the lightest-load "
         "re-reading, and the 13 readings. Read off k, L0eff and the largest |L - line| (should be 1 mm or less).",
         "Readings sheet '1 Calibration', block A mein type karo: spring ka mass, ring P ka mass, H0, halke load ki "
         "dobara reading, aur 13 readings. k, L0eff aur sabse bada |L - line| padho (1 mm ya kam hona chahiye)."),
        ("Copy k and L0eff into a logbook table, one row per spring. Repeat for every candidate.",
         "k aur L0eff logbook ki table mein copy karo, har spring ki ek row. Har candidate ke liye repeat karo."),
    ]),
    ("note", "TIP", "If the first one or two readings are the same (the spring has not started to stretch: initial "
                    "tension), type 0 in 'Use?' for them so the straight line uses only the stretching part.",
     "Agar pehli ek-do readings same hain (spring abhi khincha hi nahi: initial tension), toh unke 'Use?' mein 0 likho "
     "taaki seedhi line sirf khinchne wale hisse ko use kare."),
    ("h2", "9.5 Choose the best pair and do the final calibration", "9.5 Best pair chuno aur final calibration karo"),
    ("steps", [
        ("From the logbook table, pick the two springs whose k values differ by 3% or less and whose L0eff values "
         "differ by 1 mm or less. Call them A and B.", "Logbook table se woh do springs chuno jinke k mein 3% ya kam "
         "aur L0eff mein 1 mm ya kam fark ho. Unhe A aur B kaho."),
        ("Spring A: its calibration in block A is already done (with ring P).", "Spring A: block A mein iska "
         "calibration ho chuka hai (ring P ke saath)."),
        ("Spring B: calibrate it again as unit B: hang ring Q on peg L, spring B from ring Q, and the hanger from "
         "spring B's bottom hook. Same masses. Type into block B.", "Spring B: ise unit B ki tarah dobara calibrate "
         "karo: ring Q ko peg L par latkao, ring Q se spring B, aur spring B ke neeche wale hook se hanger. Wahi "
         "masses. Block B mein type karo."),
        ("Look at 'matched pair?' at the bottom of the sheet. YES: continue. NO: try another pair.",
         "Sheet ke neeche 'matched pair?' dekho. YES: aage badho. NO: doosra pair try karo."),
        ("Also measure each chosen spring's unloaded length (hand rule) and type it: the sheet then shows F0. Check "
         "that F0 is less than half of your smaller weight's force (150 g gives 1.47 N, so F0 must be below 0.73 N).",
         "Chune hue har spring ki bina load lambai bhi (haath wale rule se) napo aur type karo: sheet tab F0 dikhati "
         "hai. Check karo ki F0 tumhare chhote weight ki force ke aadhe se kam hai (150 g ka 1.47 N, toh F0 0.73 N se "
         "kam hona chahiye)."),
    ]),

    # ================================================================== 10. LINK, RINGS, STRINGS
    ("h1", "10. The link, the rings and the safety strings", "10. Link, rings aur safety strings"),
    ("h2", "10.1 Assemble the release link", "10.1 Release link jodo"),
    ("steps", [
        ("Open ring P with the split-ring pliers and thread it through the ring hole of one tab: the upper tab.",
         "Split-ring pliers se ring P kholo aur ek tab ke ring hole mein daalo: yeh upar wala tab hai."),
        ("Thread ring Q through the ring hole of the second tab: the lower tab.", "Ring Q ko doosre tab ke ring hole "
         "mein daalo: yeh neeche wala tab hai."),
        ("Lay the tabs face to face so that their pin holes line up, and push the 3 mm nail through both.",
         "Dono tabs ko aamne-saamne rakho taaki pin holes ek line mein aayein, aur 3 mm keel dono mein se daalo."),
        ("Tie the sewing thread to the nail's head with a double knot. Leave 60 cm of thread.",
         "Silai wala dhaaga keel ke sir par double gaanth se baandho. 60 cm dhaaga chhodo."),
        ("**CHECK:** hold ring P, hang 200 g on ring Q, and pull the thread sideways gently. The nail must slide out "
         "smoothly and the tabs separate.", "**CHECK:** ring P pakdo, ring Q par 200 g latkao, aur dhaage ko side mein "
         "dheere kheencho. Keel aaram se nikalni chahiye aur tabs alag ho jaane chahiye."),
    ]),
    ("h2", "10.2 Measure the link length a", "10.2 Link ki lambai a napo"),
    ("p", "a is the distance from the TOP edge of the upper tab's ring hole to the BOTTOM edge of the lower tab's ring "
          "hole, with the pin in. Take rings P and Q out of the tab holes first (a ring and a nail may not both fit in one hole). Lay the link flat, push one spare nail through each ring hole, pull the "
          "two nails apart gently by hand, and measure across the OUTSIDE of the two nails with the vernier. That "
          "reading is a. Do it 3 times and average. Expect about 3.0 cm. Then put the rings back.",
     "a, pin lage hone par, upar wale tab ke ring hole ke UPAR wale kinaare se neeche wale tab ke ring hole ke NEECHE "
     "wale kinaare tak ki doori hai. Pehle rings P aur Q ko tab holes se nikaal lo (ring aur keel dono ek hole mein shayad na aayein). Link ko flat rakho, har ring hole mein ek spare keel daalo, dono keelon "
     "ko haath se dheere alag kheencho, aur vernier se dono keelon ke BAAHAR se napo. Wahi reading a hai. 3 baar karo "
     "aur average lo. Lagbhag 3.0 cm aana chahiye. Phir rings wapas laga do."),
    ("note", "WHY", "Each nail presses against the far edge of its hole, exactly where the ring will press. So the "
                    "outside distance across the nails equals the bearing-to-bearing length a.",
     "Har keel apne hole ke door wale kinaare par dabti hai, theek wahan jahan ring dabegi. Isliye keelon ke baahar ki "
     "doori bearing se bearing wali lambai a ke barabar hai."),
    ("h2", "10.3 Make the safety strings on the jig", "10.3 Jig par safety strings banao"),
    ("img", "fig_jig.png", 0.95, "Figure 7. The string jig. b is from the far side of nail 1 to the far side of nail 2.",
     "Figure 7. String jig. b, nail 1 ki door wali side se nail 2 ki door wali side tak."),
    ("steps", [
        ("Hammer one thin nail (nail 1) near one end of the plank, 15 mm deep, straight up. Fix the 30 cm rule beside "
         "the nail line with tape.", "Plank ke ek sire ke paas ek patli keel (nail 1) 15 mm gehri, seedhi thoko. Keel "
         "ki line ke bagal mein 30 cm rule tape se lagao."),
        ("For a length b, press nail 2 into the plank so that the distance from the FAR side of nail 1 to the FAR side "
         "of nail 2 is exactly b (read with the rule; check twice).", "Lambai b ke liye nail 2 ko aise gaado ki nail 1 "
         "ki DOOR wali side se nail 2 ki DOOR wali side tak doori theek b ho (rule se padho; do baar check karo)."),
        ("Cut 60 cm of braid. Tie a loop (eye) about 3 cm long at one end with a double overhand loop knot. Put this "
         "eye over nail 1.", "60 cm braid kaato. Ek sire par double overhand loop knot se lagbhag 3 cm ka loop (eye) "
         "baandho. Yeh eye nail 1 par daalo."),
        ("Take the line past nail 2, around it and back. Pull the line taut from nail 1. Holding it taut, tie the "
         "second double overhand loop knot about 3 cm from nail 2, with the new eye still around nail 2. Tighten "
         "slowly; the eye stays hugging the nail.", "Line ko nail 2 ke aage le jaao, uske chaaron taraf ghuma kar wapas. "
         "Nail 1 se line ko tight kheencho. Tight pakde hue, nail 2 se lagbhag 3 cm par doosri double overhand loop "
         "knot baandho, naya eye nail 2 ke chaaron taraf hi rahe. Dheere tight karo; eye keel se chipka rahe."),
        ("Put a tiny drop of super glue on each knot. Trim the tails to 5 mm.", "Har gaanth par super glue ki ek chhoti "
         "boond lagao. Bache sire 5 mm tak kaat do."),
        ("Make the second string of the pair on the same nails straight away. Both strings of a pair must be equal.",
         "Pair ki doosri string turant usi keelon par banao. Pair ki dono strings barabar honi chahiye."),
        ("When the glue is dry, hang 300 g on each string for 2 minutes (pre-stretch), then put it back on the jig. If "
         "the eyes no longer reach both far sides within 2 mm, make it again.", "Glue sookhne par har string par 2 "
         "minute 300 g latkao (pre-stretch), phir wapas jig par lagao. Agar eyes 2 mm ke andar dono door wali sides tak "
         "nahi pahunchti, toh dobara banao."),
        ("Store the pair on a labelled card with a VP06 tag showing b. Repeat for every b on your list (sheet 2 "
         "gives 'make strings from b = ... to ...').", "Pair ko label wale card par VP06 tag ke saath rakho jis par b "
         "likha ho. List ke har b ke liye repeat karo (sheet 2 'make strings from b = ... to ...' batati hai)."),
    ]),
    ("note", "TIP", "The eyes must slip over the peg cap (12 mm wide), so make them about 3 cm long (a 2 cm eye only just fits). Because each eye "
                    "is tied while it hugs a nail, b is set by the nails, not by where the knot lands.",
     "Eyes ko peg ke cap (12 mm chauda) par se nikalna hai, isliye lagbhag 3 cm lambi banao (2 cm wali mushkil se jaati hai). Kyunki har eye keel se "
     "chipke hue baandhi jaati hai, b keelon se tay hota hai, gaanth kahan padi usse nahi."),

    # ================================================================== 11. PREDICTION
    ("h1", "11. Your own prediction, made before measuring", "11. Tumhari apni prediction, measure karne se pehle"),
    ("steps", [
        ("Open sheet '2 Prediction'. Type into the yellow cells: a (from 10.2), the total masses W1 (about 200 g) and "
         "W2 (about 150 g) as weighed, ring E, one tab, the pointer, the space from the pegs down to the tray, and the "
         "height of the hanger with masses.", "Sheet '2 Prediction' kholo. Peeli cells mein type karo: a (10.2 se), "
         "tole hue kul mass W1 (lagbhag 200 g) aur W2 (lagbhag 150 g), ring E, ek tab, pointer, pegs se tray tak ki "
         "jagah, aur masses ke saath hanger ki oonchai."),
        ("Check that STATUS says 'Using YOUR measured k, L0eff and a'.", "Check karo ki STATUS mein 'Using YOUR measured "
         "k, L0eff and a' likha ho."),
        ("Write in the logbook, for each weight: lower edge, flat top, biggest rise, upper edge, where the fitted lines "
         "should cross, and the range of b to test. Print the prediction graph and stick it in.", "Logbook mein har "
         "weight ke liye likho: lower edge, flat top, sabse bada rise, upper edge, fitted lines kahan katni chahiye, "
         "aur test karne wali b ki range. Prediction graph print karke chipkao."),
        ("Check 'fits above the tray?' says YES. If not, use shorter strings or raise the top bar.", "Check karo "
         "'fits above the tray?' mein YES ho. Nahi toh chhoti strings use karo ya top bar ooncha karo."),
        ("Ask your mentor to sign and date the prediction page BEFORE the first measurement.", "Pehli measurement se "
         "PEHLE mentor se prediction page par sign aur tareekh karwao."),
    ]),
    ("note", "IMPORTANT",
     "The signed, dated prediction is the strongest thing on your stall. It proves the equations predicted the "
     "result before you measured it. Never change it afterwards; if you find a mistake, write a new dated version and "
     "keep the old one.",
     "Sign aur tareekh wali prediction tumhare stall ki sabse mazboot cheez hai. Yeh saabit karti hai ki equations ne "
     "result ko measure karne se pehle predict kiya. Baad mein ise kabhi mat badlo; galti mile toh nayi tareekh wala "
     "naya version likho aur purana rakho."),

    # ================================================================== 12. EXPERIMENT
    ("h1", "12. Running the experiment", "12. Experiment chalana"),
    ("h2", "12.1 Assemble the network", "12.1 Network jodo"),
    ("steps", [
        ("Hang spring A's top hook on peg L (or on ring S, if you use it). Ring P is on its bottom hook. The upper link tab hangs from ring P.",
         "Spring A ka upar wala hook peg L par latkao (ya ring S par, agar use kar rahe ho). Ring P uske neeche wale hook par hai. Upar wala link tab ring P "
         "se latakta hai."),
        ("With the nail in, the lower tab holds ring Q. Hang spring B's top hook on ring Q (or on ring B1 hanging from ring Q), ring E on spring B's "
         "bottom hook, and the hanger (with pointer) on ring E.", "Keel lagi ho toh neeche wala tab ring Q pakadta hai. "
         "Spring B ka upar wala hook ring Q par (ya ring Q se latki ring B1 par), ring E spring B ke neeche wale hook par, aur hanger (pointer ke saath) "
         "ring E par latkao."),
        ("Safety string S-Q: top eye over peg R, bottom eye onto ring Q. Safety string P-E: top eye onto ring P, bottom "
         "eye onto ring E. Use the split-ring pliers.", "Safety string S-Q: upar wali eye peg R par, neeche wali eye ring "
         "Q par. Safety string P-E: upar wali eye ring P par, neeche wali eye ring E par. Split-ring pliers use karo."),
        ("Lead the pin's thread sideways to the edge of the stand, so pulling it does not touch anything.",
         "Pin ka dhaaga side mein stand ke kinaare tak le jaao, taaki kheenchne par kisi cheez ko na chhue."),
        ("If a slack string touches a spring, move it gently aside. Nothing may touch the board or the ruler except "
         "the pointer's tip coming close.", "Agar dheeli string kisi spring ko chhoo rahi ho toh dheere se hata do. "
         "Board ya ruler ko kuch nahi chhoona chahiye, sirf pointer ki tip paas aati hai."),
    ]),
    ("h2", "12.2 One measurement (repeat 3 times for every b)", "12.2 Ek measurement (har b ke liye 3 baar)"),
    ("steps", [
        ("Make sure the nail is in. Let the weight hang still: wait 30 seconds after it stops swinging.",
         "Pakka karo ki keel lagi hai. Weight ko shaant latakne do: jhoolna band hone ke baad 30 second ruko."),
        ("Read the pointer (BEFORE) to 0.5 mm with your eye level with it, and take a photo with the fixed phone. "
         "Write it at once.", "Pointer (BEFORE) 0.5 mm tak aankh ki seedh mein padho, aur fixed phone se photo lo. "
         "Turant likho."),
        ("Pull the thread slowly sideways over about 1 second. The nail comes out and the weight jumps, then bounces.",
         "Dhaaga dheere se side mein lagbhag 1 second mein kheencho. Keel nikalti hai aur weight uchhalta hai, phir "
         "jhoolta hai."),
        ("Wait until it is still for 30 seconds. Read the pointer (AFTER), photograph, write.", "30 second shaant hone "
         "tak ruko. Pointer (AFTER) padho, photo lo, likho."),
        ("Later, open each photo on the computer, zoom in on the pointer tip and read it against the millimetre marks. "
         "If photo and eye readings differ by more than 0.5 mm, use the photo and write why.", "Baad mein har photo "
         "computer par kholo, pointer tip par zoom karo aur millimetre marks se padho. Agar photo aur aankh ki reading "
         "mein 0.5 mm se zyada fark ho, toh photo wali lo aur wajah likho."),
        ("Reset: lift the weight gently with one hand until the two tabs overlap, push the nail back through both "
         "holes, and lower the weight slowly.", "Reset: ek haath se weight ko dheere uthao jab tak dono tabs ek ke upar "
         "ek na aa jaayein, keel wapas dono holes mein daalo, aur weight dheere se neeche chhodo."),
        ("Do this 3 times in total for this b. Once per b, after a release, measure the true b with the 30 cm rule "
         "along the tight string S-Q: from the top of peg R to the inside top of ring Q. Write it as 'b checked'.",
         "Is b ke liye kul 3 baar karo. Har b par ek baar, release ke baad, tight string S-Q ke saath 30 cm rule se "
         "asli b napo: peg R ke upar se ring Q ke andar-upar tak. Ise 'b checked' likho."),
        ("Change to the next string pair and repeat. You may do the b values in a shuffled order to avoid slow drifts "
         "fooling you.", "Agli string pair lagao aur repeat karo. Chaho toh b values ko mix order mein karo taaki "
         "dheere-dheere hone wale badlaav dhokha na dein."),
    ]),
    ("table", ["b on jig", "b checked", "before 1", "before 2", "before 3", "after 1", "after 2", "after 3", "notes"],
     [["", "", "", "", "", "", "", "", ""]] * 4, [1, 1, 1, 1, 1, 1, 1, 1, 2]),
    ("p", "Copy this table into the logbook for each weight, one row per b. Then type the rows into sheet '3 Measure "
          "W1' (200 g) or '4 Measure W2' (150 g).",
     "Yeh table har weight ke liye logbook mein copy karo, har b ki ek row. Phir rows ko sheet '3 Measure W1' (200 g) "
     "ya '4 Measure W2' (150 g) mein type karo."),
    ("note", "CHECK",
     "Quality rules: (1) the three rises at one b should agree within about 2 mm; if not, measure that b again. "
     "(2) 'b checked' should be within 2 mm of the jig value; the sheet uses 'b checked' when you type it. (3) At "
     "the start and end of every session, hang the lightest load on spring A alone and check its reading has not "
     "changed by more than 1 mm (springs can get tired).",
     "Quality rules: (1) ek b par teeno rise lagbhag 2 mm ke andar milne chahiye; nahi toh woh b dobara napo. (2) 'b "
     "checked' jig value se 2 mm ke andar hona chahiye; type karne par sheet 'b checked' use karti hai. (3) Har session "
     "ke shuru aur end mein spring A par akela sabse halka load latka kar check karo ki reading 1 mm se zyada nahi "
     "badli (springs thak sakte hain)."),
    ("note", "SAFETY", "Keep fingers and faces away from the weight when you pull the pin. Never load a spring above "
                       "250 g. If a string breaks, the tray catches the weight.",
     "Pin kheenchte samay ungliyan aur chehra weight se door rakho. Kisi spring par 250 g se zyada mat daalo. Agar "
     "string toote toh tray weight pakad legi."),
]
