# VIPAREET: the complete guide, from zero to the exhibition stall
*VIPAREET: poora guide, zero se exhibition stall tak (English aur Hinglish dono mein)*

**Project:** VIPAREET: When Adding a Road Can Slow Everyone Down - Modelling the Braess Paradox with Springs and Strings. **Sub-theme:** Mathematical Modelling and Computational Thinking. **Competition:** CBSE Science Exhibition 2026-27 (regional round).

> **Hinglish:** **Project:** VIPAREET: jab ek naya road banane se sab log slow ho jaate hain - Braess Paradox ko springs aur strings se model karna. **Sub-theme:** Mathematical Modelling and Computational Thinking. **Competition:** CBSE Science Exhibition 2026-27 (regional round).

**Team:** [Student A], [Student B] (Class 11). **Mentor:** [name]. **School:** [name]. Write your real names here. This guide calls you Student A and Student B.

> **Hinglish:** **Team:** [Student A], [Student B] (Class 11). **Mentor:** [naam]. **School:** [naam]. Yahan apne asli naam likho. Is guide mein tum dono ko Student A aur Student B kaha gaya hai.

> **IMPORTANT:** Everything in this guide matches the report you submitted: two springs, a link of about 3 cm, weights of 150 g and 200 g, springs calibrated up to 250 g, a route game with 1 minute per car and 25-minute fixed roads (theory: 35 and 40 minutes), and a Python program that moves one driver at a time. Do not change the title or the sub-theme: CBSE does not allow it.
>
> *Is guide ki har cheez tumhari submit ki hui report se match karti hai: do springs, lagbhag 3 cm ka link, 150 g aur 200 g ke weights, 250 g tak calibrate kiye springs, route game jismein har car ke liye 1 minute aur fixed roads 25 minute (theory: 35 aur 40 minute), aur ek Python program jo ek baar mein ek driver ko move karta hai. Title ya sub-theme mat badalna: CBSE iski permission nahi deta.*

### How to use this guide
*Is guide ko kaise use karein*

- Each row has English on the left and Hinglish on the right. Both say the same thing. Read whichever is easier; use the Hinglish column to explain to friends, teachers and judges in Hindi.  
   *Har row mein left side English hai aur right side Hinglish. Dono ek hi baat kehte hain. Jo aasaan lage woh padho; Hinglish wala column dosto, teachers aur judges ko Hindi mein samjhane ke kaam aayega.*
- Do the chapters in order. Chapters 1-4 are understanding. Chapters 5-12 are building and measuring. Chapters 13-16 are the game, the program, the simulator and the spreadsheet. Chapters 17-22 are results, the stall and the judges.  
   *Chapters order mein karo. Chapter 1-4 samajhne ke liye hain. Chapter 5-12 banane aur measure karne ke liye. Chapter 13-16 game, program, simulator aur spreadsheet ke liye. Chapter 17-22 results, stall aur judges ke liye.*
- Coloured boxes: **TIP** = makes it easier; **WARNING** / **SAFETY** = do not skip; **CHECK** = test before you continue; **WHY** = the reason behind a step; **IMPORTANT** = affects your marks or honesty.  
   *Rangeen boxes: **TIP** = kaam aasaan karta hai; **WARNING** / **SAFETY** = skip mat karna; **CHECK** = aage badhne se pehle test karo; **WHY** = step ke peeche ki wajah; **IMPORTANT** = marks ya honesty par asar.*
- Units: lengths in cm (centimetres) unless written mm; masses in g (grams); forces in N (newtons); spring constant k in N/m. We use g = 9.81 m/s^2.  
   *Units: lambai cm mein (jab tak mm na likha ho); mass g (gram) mein; force N (newton) mein; spring constant k N/m mein. Hum g = 9.81 m/s^2 lete hain.*
- Never write a number you did not measure. If something fails, write that it failed. A failed test told honestly is worth more marks than a perfect-looking test you cannot explain.  
   *Koi bhi number mat likhna jo tumne khud measure nahi kiya. Agar kuch fail ho, toh likho ki fail hua. Imaandari se bataya gaya failed test ek aise perfect test se zyada marks laata hai jise tum samjha nahi sakte.*

### What is in this pack
*Is pack mein kya-kya hai*

| File or folder | What it is | Kya hai (Hinglish) |
|---|---|---|
| VIPAREET_Complete_Guide (.pdf, .docx, .md) | This guide | Yeh guide |
| 3D_print_files/ (6 .stl files) | Parts to print: top bar, ruler clips, link tabs, catch tray, car tokens, string tags | Print karne wale parts: top bar, ruler clips, link tabs, catch tray, car tokens, string tags |
| Programs/route_equilibrium.py | Investigation 3: the route program you will type | Investigation 3: route program jo tum khud type karoge |
| Programs/viparet_simulator.py | Slider simulator for the stall | Stall ke liye slider wala simulator |
| Spreadsheet/VIPAREET_Data_and_Prediction.xlsx | Calibration, prediction, measurements, line fits, game record | Calibration, prediction, measurements, line fits, game record |
| Route_Game/Route_Game_Kit.pdf (26 pages) | Host rules, big map, player rules, slips, record sheets | Host ke rules, bada map, player rules, slips, record sheets |
| Poster/Poster_Layout.pdf | Tri-fold poster panels at real size, with boxes for your own graphs | Tri-fold poster ke panels asli size mein, apne graphs ke liye khaali boxes ke saath |

## Contents

- 1. The idea in very simple words
- 2. The science you need, from zero
- 3. The derivation, step by step
- 4. The real world: what changes the numbers, and by how much
- 5. Every material, part and tool you need
- 6. The 4-week master plan
- 7. Printing the parts
- 8. Building the stand
- 9. Springs: test, weigh, calibrate, choose
- 10. The link, the rings and the safety strings
- 11. Your own prediction, made before measuring
- 12. Running the experiment
- 13. Investigation 2: the route game
- 14. Investigation 3: the program, stage by stage
- 15. The slider simulator (for the stall)
- 16. The spreadsheet, sheet by sheet
- 17. Reading and judging your results
- 18. The exhibition stall
- 19. Judges' questions and strong answers
- 20. School showcase, rules and packing
- 21. Troubleshooting
- 22. Appendices

## 1. The idea in very simple words
*1. Idea bilkul aasaan shabdon mein*

### 1.1 The story of the shortcut
*1.1 Shortcut ki kahani*

Imagine 4,000 people drive every morning from S (home) to E (office). There are two routes. The top route goes S to P and then P to E. The bottom route goes S to Q and then Q to E.

> **Hinglish:** Socho har subah 4,000 log S (ghar) se E (office) tak gaadi chalate hain. Do raste hain. Upar wala rasta S se P aur phir P se E jaata hai. Neeche wala rasta S se Q aur phir Q se E jaata hai.

Two of the roads are narrow city roads: the more cars on them, the slower they get. S to P takes T/100 minutes when T cars use it. Q to E is the same. The other two roads are wide highways: they always take 45 minutes, however many cars use them.

> **Hinglish:** Do roads patli city roads hain: jitni zyada cars, utni dheemi. S se P ko T/100 minute lagte hain jab T cars us par hon. Q se E bhi waisa hi hai. Baaki do roads chaude highways hain: chahe kitni bhi cars hon, hamesha 45 minute lagte hain.

People are smart, so they split equally: 2,000 cars on each route. Each driver takes 2000/100 = 20 minutes on the city road plus 45 minutes on the highway = **65 minutes**. Nobody can do better by switching, because the other route also takes 65 minutes.

> **Hinglish:** Log samajhdaar hain, isliye barabar baat jaate hain: har raste par 2,000 cars. Har driver ko city road par 2000/100 = 20 minute aur highway par 45 minute lagte hain = **65 minute**. Koi bhi rasta badal kar fayda nahi utha sakta, kyunki doosre raste par bhi 65 minute hi lagte hain.

Now the city builds a free, super-fast shortcut from P to Q (0 minutes). A driver thinks: 'S to P is at most 40 minutes, and the highway S to Q is 45. So S to P is always better. Same at the end: Q to E is at most 40, better than the 45-minute P to E highway. So I will go S, P, shortcut, Q, E.' Every driver thinks the same.

> **Hinglish:** Ab shehar P se Q tak ek free, bahut tez shortcut bana deta hai (0 minute). Ek driver sochta hai: 'S se P zyada se zyada 40 minute ka hai, aur highway S se Q 45 ka. Toh S se P hamesha behtar. Aakhir mein bhi: Q se E zyada se zyada 40, jo 45 minute wale P se E highway se behtar. Toh main S, P, shortcut, Q, E jaaunga.' Har driver yahi sochta hai.

So all 4,000 cars go through both city roads. Each city road now takes 4000/100 = 40 minutes. Everyone takes 40 + 0 + 40 = **80 minutes**. The new road made everybody 15 minutes slower!

> **Hinglish:** Toh saari 4,000 cars dono city roads se guzarti hain. Ab har city road 4000/100 = 40 minute leti hai. Sabko 40 + 0 + 40 = **80 minute** lagte hain. Naye road ne sabko 15 minute slow kar diya!

Can one driver escape? If she alone goes back to the old top route, she takes 40 (S to P is still full) + 45 = **85 minutes**: even worse. So nobody switches, and everybody is stuck at 80. This surprising result is called the **Braess paradox**, after the German mathematician Dietrich Braess, who showed it in 1968.

> **Hinglish:** Kya ek driver bach sakti hai? Agar woh akeli purane upar wale raste par jaaye, toh 40 (S se P abhi bhi bhara hai) + 45 = **85 minute**: aur bhi bura. Isliye koi nahi badalta, aur sab 80 par atke rehte hain. Is hairaan karne wale result ko **Braess paradox** kehte hain, German mathematician Dietrich Braess ke naam par, jinhone ise 1968 mein dikhaya.

> **WHY:** Each driver makes the choice that is best for himself. Nobody makes the choice that is best for everyone. When everyone chooses selfishly, the group can end up worse off. The shortcut is not bad; the way everyone uses it is the problem.
>
> *Har driver woh choice karta hai jo uske liye best hai. Koi woh choice nahi karta jo sabke liye best ho. Jab sab selfish choice karte hain, toh poora group nuksaan mein aa sakta hai. Shortcut bura nahi hai; problem yeh hai ki sab use kaise use karte hain.*

### 1.2 The key word: equilibrium (balance)
*1.2 Sabse zaroori shabd: equilibrium (santulan)*

A **Nash equilibrium** is a situation where nobody can do better by changing only his own choice. At 65 minutes (no shortcut) and at 80 minutes (with the shortcut), nobody wants to switch alone. That is why traffic settles there. Our program finds this point; our classroom game tests whether real people reach it.

> **Hinglish:** **Nash equilibrium** woh situation hai jahan koi bhi sirf apni choice badal kar behtar nahi kar sakta. 65 minute (bina shortcut) aur 80 minute (shortcut ke saath), dono par koi akela badalna nahi chahta. Isi liye traffic wahan ruk jaata hai. Hamara program yeh point dhoondta hai; hamara classroom game test karta hai ki kya asli log wahan pahunchte hain.

### 1.3 The magic trick with springs
*1.3 Springs wala jaadu*

Hang two springs one below the other (in a line), joined by a short string called the **link**. The weight hangs at the bottom. Each spring carries the whole weight, so each stretches a lot. This is like all cars using both city roads.

> **Hinglish:** Do springs ek ke neeche ek latkao (ek line mein), ek chhoti string se jude hue jise **link** kehte hain. Weight sabse neeche latakta hai. Har spring poora weight uthata hai, isliye har spring bahut khinchta hai. Yeh waisa hai jaise saari cars dono city roads use karein.

Two extra **safety strings** hang beside the springs: one from the top support to the joint between the link and the lower spring, and one from the joint above the link down to the weight. At the start they are loose.

> **Hinglish:** Springs ke bagal mein do extra **safety strings** latakti hain: ek upar wale support se link aur neeche wale spring ke jod tak, aur ek link ke upar wale jod se neeche weight tak. Shuru mein yeh dheeli hoti hain.

Now remove the link (we pull out a pin). Common sense says the weight must fall: we removed a support! But the weight **rises**. Why? Now the weight hangs from two paths side by side (each path = one spring + one safety string). Each spring carries only half the weight, so each stretches only half as much. The springs get shorter, and the weight goes up.

> **Hinglish:** Ab link hata do (hum ek pin kheench lete hain). Common sense kehta hai weight girna chahiye: humne ek support hata diya! Lekin weight **upar uthta hai**. Kyun? Ab weight do raston se latakta hai, side by side (har rasta = ek spring + ek safety string). Har spring sirf aadha weight uthata hai, isliye sirf aadha khinchta hai. Springs chhote ho jaate hain, aur weight upar chala jaata hai.

This is exactly the traffic story. Pulling the pin = closing the shortcut. The weight rising = everyone reaching home faster. Scientists Joel Cohen and Paul Horowitz described this spring network in the journal Nature in 1991, for ideal springs. We do it with **real** springs and predict exactly when it happens.

> **Hinglish:** Yeh bilkul traffic wali kahani hai. Pin kheenchna = shortcut band karna. Weight ka upar uthna = sabka jaldi ghar pahunchna. Scientists Joel Cohen aur Paul Horowitz ne yeh spring network 1991 mein Nature journal mein ideal springs ke liye bataya tha. Hum ise **asli** springs se karte hain aur pehle se predict karte hain ki yeh kab hoga.

![Figure 1. (a) The road network; the shortcut P-Q is dashed. (b) The spring network before the pin is pulled: springs in a line, safety strings loose. (c) After: two paths side by side, the weight is higher. Depths are to scale for 200 g, k = 20 N/m, L0 = 6 cm, a = 3 cm, b = 21 cm; sideways positions are only a sketch.](figs/fig1_networks.png)

*Figure 1. (a) The road network; the shortcut P-Q is dashed. (b) The spring network before the pin is pulled: springs in a line, safety strings loose. (c) After: two paths side by side, the weight is higher. Depths are to scale for 200 g, k = 20 N/m, L0 = 6 cm, a = 3 cm, b = 21 cm; sideways positions are only a sketch.*

*Figure 1. (a) Road network; shortcut P-Q dashed line hai. (b) Pin kheenchne se pehle spring network: springs ek line mein, safety strings dheeli. (c) Baad mein: do raste side by side, weight upar. Gehraai (depth) 200 g, k = 20 N/m, L0 = 6 cm, a = 3 cm, b = 21 cm ke liye scale par hai; side ki positions sirf sketch hain.*

### 1.4 The same story in two worlds
*1.4 Ek hi kahani, do duniya mein*

| Roads | Springs and strings | Hinglish mein |
|---|---|---|
| number of cars on a road (traffic) | force (tension) in a part | road par cars ki ginti = part mein force |
| city road: slower with more cars (T/100 min) | spring: longer with more force (L0 + T/k) | city road = spring: zyada force, zyada lamba |
| highway: always 45 minutes | string: always the same length b | highway = string: lambai fixed |
| free shortcut P to Q | link string P-Q with a pin | free shortcut = pin wala link |
| all 4,000 cars | the whole weight W | saari cars = poora weight |
| travel time from S to E | depth of the weight below the support | travel time = weight ki gehraai |
| a road nobody uses (it is slower) | a slack (loose) string | khaali road = dheeli string |
| closing the shortcut | pulling the pin | shortcut band = pin kheencho |
| everyone reaches faster | the weight rises | sab jaldi pahunche = weight upar utha |

### 1.5 What our project does (three investigations)
*1.5 Hamara project kya karta hai (teen investigations)*

1. **The spring model (main experiment).** We build the spring network, measure our real springs, predict BEFORE measuring how much the weight will rise for each safety-string length b, and then test the prediction. Our prediction is a graph shaped like a tent.  
   ***Spring model (main experiment).** Hum spring network banate hain, apne asli springs ko measure karte hain, measure karne se PEHLE predict karte hain ki har safety-string length b par weight kitna uthega, aur phir prediction test karte hain. Hamara prediction ek tent jaisa graph hai.*
2. **The route game.** 20 classmates play drivers for 10 rounds. Theory says they should settle at 35 minutes without the shortcut and 40 minutes with it. We test whether real people behave like the mathematics.  
   ***Route game.** 20 classmates 10 rounds tak drivers bante hain. Theory kehti hai ki bina shortcut 35 minute aur shortcut ke saath 40 minute par rukna chahiye. Hum test karte hain ki kya asli log maths jaisa behave karte hain.*
3. **The program.** A Python program moves one driver at a time to a faster route until nobody wants to move. It checks the textbook numbers (65 and 80), then tests new roads to see if they help or hurt.  
   ***Program.** Ek Python program ek baar mein ek driver ko tez raste par bhejta hai jab tak koi move na karna chahe. Yeh textbook numbers (65 aur 80) check karta hai, phir naye roads test karta hai ki woh madad karte hain ya nuksaan.*

### 1.6 The name
*1.6 Naam ka matlab*

VIPAREET comes from the Hindi word viparit, which means opposite or contrary. The result is the opposite of what common sense expects: adding a road slows traffic, and removing a support raises the weight.

> **Hinglish:** VIPAREET Hindi shabd viparit se aaya hai, jiska matlab hai ulta ya opposite. Result common sense ki umeed ka ulta hai: road jodne se traffic slow hota hai, aur support hatane se weight upar uthta hai.

### 1.7 Explain it to a 10-year-old in 20 seconds
*1.7 Ise 10 saal ke bacche ko 20 second mein samjhao*

'If everybody rushes to the same new shortcut, it gets jammed and everybody is late. Watch: I pull this pin, and instead of falling, the weight goes UP. The springs show the same thing as the roads.'

> **Hinglish:** 'Agar sab log ek hi naye shortcut ki taraf bhaagein, toh woh jam ho jaata hai aur sab late ho jaate hain. Dekho: main yeh pin kheenchta hoon, aur girne ki jagah weight UPAR jaata hai. Springs wahi dikhate hain jo roads.'

> **IMPORTANT:** What we claim: extra capacity CAN make a network worse, and simple equations can predict when. What we do NOT claim: that new roads are bad, or that our tiny model predicts a real city. Real cases such as a one-day closure of 42nd Street in New York are anecdotes; a computer study of Boston, London and New York (Youn and others, 2008) found streets whose closure would cut total travel time.
>
> *Hum kya claim karte hain: extra capacity network ko bura BANA SAKTI hai, aur simple equations bata sakti hain ki kab. Hum kya claim NAHI karte: ki naye roads bure hain, ya hamara chhota model asli shehar predict karta hai. New York ki 42nd Street ka ek din band hona jaise asli cases sirf kisse hain; Boston, London aur New York ki ek computer study (Youn aur saathi, 2008) ne aisi streets paayi jinhe band karne se total travel time ghat jaata.*

## 2. The science you need, from zero
*2. Zaroori science, zero se*

### 2.1 Force, weight and the newton
*2.1 Force, weight aur newton*

A force is a push or a pull. We measure it in newtons (N). The weight of a mass m is W = m x g, with m in kilograms and g = 9.81 m/s^2. So 200 g = 0.200 kg weighs 0.200 x 9.81 = **1.962 N**, and 150 g weighs **1.472 N**. A 1 g ring weighs 0.00981 N: small, but we still count it.

> **Hinglish:** Force ek dhakka ya kheenchav hai. Ise newton (N) mein napte hain. Mass m ka weight W = m x g hota hai, m kilogram mein aur g = 9.81 m/s^2. Toh 200 g = 0.200 kg ka weight 0.200 x 9.81 = **1.962 N**, aur 150 g ka **1.472 N**. 1 g ki ring ka weight 0.00981 N: chhota hai, phir bhi hum ise ginte hain.

### 2.2 Springs and Hooke's law
*2.2 Springs aur Hooke's law*

A spring with no force on it has its **natural length** L0. Pull it with a force T and it gets longer by the **extension** x. For a good spring, x grows in a straight line with T: T = k x. This is **Hooke's law** (Class 11 physics). k is the **spring constant**, in N/m: a big k means a stiff spring.

> **Hinglish:** Jab spring par koi force nahi hoti, toh uski **natural length** L0 hoti hai. Use force T se kheencho toh woh **extension** x jitna lamba ho jaata hai. Achhe spring mein x, T ke saath seedhi line mein badhta hai: T = k x. Yeh **Hooke's law** hai (Class 11 physics). k ko **spring constant** kehte hain, N/m mein: bada k matlab sakht spring.

So the length of a spring is **length = L0 + T/k**. Example: k = 20 N/m and T = 1.962 N give x = 1.962/20 = 0.0981 m = 9.81 cm. A 6 cm spring becomes 15.81 cm long.

> **Hinglish:** Toh spring ki lambai hai **length = L0 + T/k**. Example: k = 20 N/m aur T = 1.962 N se x = 1.962/20 = 0.0981 m = 9.81 cm. 6 cm ka spring 15.81 cm lamba ho jaata hai.

### 2.3 Initial tension: real springs are not perfect
*2.3 Initial tension: asli springs perfect nahi hote*

Many extension springs are wound with their coils pressed together. They do not stretch at all until the force passes a starting value F0, called the **initial tension**. Above F0: length = L0 + (T - F0)/k.

> **Hinglish:** Kai extension springs ki coils aapas mein dabi hui banti hain. Jab tak force ek shuruaati value F0 se zyada na ho, woh bilkul nahi khinchte. Ise **initial tension** kehte hain. F0 ke upar: length = L0 + (T - F0)/k.

Trick: write L0eff = L0 - F0/k. Then length = L0eff + T/k, the same simple formula. On a graph of length against force, L0eff is where the straight part, extended backwards, meets force = 0. Our spreadsheet finds L0eff and k for you. The trick works only while every spring carries more than F0, so we always use weights heavier than 2 x F0.

> **Hinglish:** Trick: L0eff = L0 - F0/k likho. Tab length = L0eff + T/k, wahi simple formula. Length vs force ke graph par, L0eff woh jagah hai jahan seedha hissa peeche badhane par force = 0 se milta hai. Hamari spreadsheet tumhare liye L0eff aur k nikaal deti hai. Yeh trick tabhi chalti hai jab har spring F0 se zyada force uthaye, isliye hum hamesha 2 x F0 se bhaari weights use karte hain.

### 2.4 Strings: they can only pull
*2.4 Strings: sirf kheench sakti hain*

A string never pushes. If it is pulled straight, it is **taut** (tight) and has a fixed length. If it is loose and curved, it is **slack** and carries zero force. Braided fishing line hardly stretches, so we treat its length as fixed.

> **Hinglish:** String kabhi dhakka nahi deti. Agar woh seedhi khinchi hai toh **taut** (tight) hai aur lambai fixed hai. Agar dheeli aur mudi hui hai toh **slack** hai aur us mein force zero hai. Braided fishing line lagbhag nahi khinchti, isliye hum uski lambai fixed maante hain.

### 2.5 Equilibrium: forces balance at every joint
*2.5 Equilibrium: har jod par forces barabar*

When everything has stopped moving, every joint is in **equilibrium**: the total upward pull equals the total downward pull. We use this at the joints P, Q and E to find every force.

> **Hinglish:** Jab sab hilna band kar de, toh har jod **equilibrium** mein hota hai: upar ki taraf kul kheenchav = neeche ki taraf kul kheenchav. Hum P, Q aur E jodon par isi se har force nikaalte hain.

### 2.6 Springs in a line and side by side
*2.6 Springs ek line mein aur side by side*

**In a line (series):** each spring carries the whole weight W, so each stretches W/k. **Side by side (parallel):** they share the weight, each carries W/2, and each stretches only W/(2k). For 200 g and k = 20 N/m: 9.81 cm each in a line, but only 4.9 cm each side by side. This change is the heart of the paradox.

> **Hinglish:** **Ek line mein (series):** har spring poora weight W uthata hai, isliye har spring W/k khinchta hai. **Side by side (parallel):** weight baant lete hain, har ek W/2 uthata hai, aur sirf W/(2k) khinchta hai. 200 g aur k = 20 N/m ke liye: line mein har ek 9.81 cm, lekin side by side sirf 4.9 cm. Yahi badlaav paradox ka dil hai.

### 2.7 Bearing points: where we measure from
*2.7 Bearing points: kahan se napna hai*

A force passes from one part to the next only where they touch. We call these touching points **bearing points**. A hook resting on a peg touches the TOP of the peg. Something pulling UP on a ring touches the ring's TOP-INSIDE. Something pulling DOWN touches the ring's BOTTOM-INSIDE. Every length in this project (L0, a, b) is measured from bearing point to bearing point, otherwise the ring sizes would shift our prediction by a whole centimetre.

> **Hinglish:** Force ek part se doosre mein sirf wahin jaati hai jahan woh chhoote hain. In chhoone wale points ko **bearing points** kehte hain. Peg par tika hook peg ke UPAR wale hisse ko chhoota hai. Ring ko UPAR kheenchne wali cheez ring ke ANDAR-UPAR ko chhooti hai. NEECHE kheenchne wali cheez ring ke ANDAR-NEECHE ko chhooti hai. Is project ki har lambai (L0, a, b) bearing point se bearing point tak napi jaati hai, warna rings ka size hamari prediction ko poore ek centimetre khiska dega.

![Figure 2. What rests where on each ring, and the release link. Things pulling up rest on a ring's top-inside; things pulling down rest on its bottom-inside.](figs/fig_joints.png)

*Figure 2. What rests where on each ring, and the release link. Things pulling up rest on a ring's top-inside; things pulling down rest on its bottom-inside.*

*Figure 2. Har ring par kya kahan tikta hai, aur release link. Upar kheenchne wali cheezein ring ke andar-upar tikti hain; neeche kheenchne wali andar-neeche.*

### 2.8 Traffic maths and Rosenthal's potential
*2.8 Traffic maths aur Rosenthal ka potential*

In our game a city road takes 1 minute for each car on it, and a highway always takes 25 minutes. With 20 players and no shortcut, the routes split 10 and 10: 10 + 25 = **35 minutes**. With a free shortcut, zigzag S-P-Q-E is best whatever the others do, so all 20 take it: 20 + 0 + 20 = **40 minutes**. A player who leaves alone needs 20 + 25 = 45 minutes.

> **Hinglish:** Hamare game mein city road par har car ke liye 1 minute lagta hai, aur highway hamesha 25 minute. 20 players aur bina shortcut, raste 10 aur 10 mein bant jaate hain: 10 + 25 = **35 minute**. Free shortcut ke saath zigzag S-P-Q-E best hai chahe baaki kuch bhi karein, toh saare 20 use lete hain: 20 + 0 + 20 = **40 minute**. Akela chhodne wala player 20 + 25 = 45 minute leta hai.

How do we know that drivers moving one at a time must stop somewhere? Robert Rosenthal (1973) found a score called a **potential**: for each road, add the time the 1st car would take, plus the time the 2nd car would take, up to the last car; then add up all roads. Whenever ONE driver moves to a strictly faster route, this score goes DOWN by exactly the time he saves. A whole number that keeps going down cannot go down forever, so the moving must stop. Where it stops, nobody can gain by switching alone: a Nash equilibrium.

> **Hinglish:** Hum kaise jaante hain ki ek-ek karke move karne wale drivers kahin na kahin ruk jaayenge? Robert Rosenthal (1973) ne ek score dhoonda jise **potential** kehte hain: har road ke liye, pehli car ka time, plus doosri car ka time, aakhri car tak jodo; phir saari roads jodo. Jab bhi EK driver strictly tez raste par jaata hai, yeh score theek utna hi GHATTA hai jitna time woh bachata hai. Jo number lagataar ghat raha ho woh hamesha ke liye nahi ghat sakta, isliye moving rukni hi hai. Jahan rukti hai, wahan koi akela badal kar fayda nahi utha sakta: Nash equilibrium.

### 2.9 Mathematical modelling and computational thinking
*2.9 Mathematical modelling aur computational thinking*

- **Model:** replace the real thing by simpler parts with rules (roads become springs and strings).  
   ***Model:** asli cheez ko rules wale simple parts se badlo (roads ban jaati hain springs aur strings).*
- **Predict:** use the equations to say what will happen before you measure.  
   ***Predict:** measure karne se pehle equations se batao ki kya hoga.*
- **Test:** measure and compare, without adjusting anything to fit.  
   ***Test:** measure karo aur compare karo, fit karne ke liye kuch bhi adjust kiye bina.*
- **Decomposition, abstraction, algorithm:** break the network into roads, describe each road by a rule, and let a step-by-step method (our program) find the answer.  
   ***Decomposition, abstraction, algorithm:** network ko roads mein todo, har road ko ek rule se batao, aur ek step-by-step tareeka (hamara program) jawab dhoondhe.*

## 3. The derivation, step by step
*3. Derivation, step by step*

This is the working you wrote for your evidence. Here every line is explained. Use Figure 1: support S at the top, spring A from S to P, the link (length a) from P to Q, spring B from Q to E where the weight W hangs, and two safety strings of length b: S to Q and P to E. 'Depth' means how far a point is below S.

> **Hinglish:** Yeh wahi working hai jo tumne evidence ke liye likhi thi. Yahan har line samjhaayi gayi hai. Figure 1 use karo: upar support S, spring A S se P tak, link (lambai a) P se Q tak, spring B Q se E tak jahan weight W latakta hai, aur lambai b ki do safety strings: S se Q aur P se E. 'Depth' matlab koi point S se kitna neeche hai.

### Step 1: after the pin is pulled
*Step 1: pin kheenchne ke baad*

There is no link now, so the weight hangs from two paths. Path 1 = spring A then string P-E. Path 2 = string S-Q then spring B. Both start at S and end at E, so they have the same total length. Each path has one spring and one string of length b, so the two springs must stretch equally. Equal stretch means equal force: each spring carries W/2.

> **Hinglish:** Ab link nahi hai, toh weight do raston se latakta hai. Rasta 1 = spring A phir string P-E. Rasta 2 = string S-Q phir spring B. Dono S se shuru hokar E par khatam hote hain, toh dono ki kul lambai barabar hai. Har raste mein ek spring aur b lambai ki ek string hai, toh dono springs barabar khinchne chahiye. Barabar khinchav matlab barabar force: har spring W/2 uthata hai.

```python
Depth after  =  L0 + W/(2k) + b                                   ... (1)
```

### Step 2: before the pin is pulled (three cases)
*Step 2: pin kheenchne se pehle (teen cases)*

**Case (i), long strings: b is at least L0 + W/k + a.** The safety strings are loose. Spring A, the link and spring B hang in one line, and each spring carries the whole weight W.

> **Hinglish:** **Case (i), lambi strings: b kam se kam L0 + W/k + a.** Safety strings dheeli hain. Spring A, link aur spring B ek line mein latakte hain, aur har spring poora weight W uthata hai.

```python
Depth before = (L0 + W/k) + a + (L0 + W/k)  =  2(L0 + W/k) + a          ... (2)
```

**Case (ii), medium strings: b between L0 + W/(2k) + a and L0 + W/k + a.** All three strings are tight. String S-Q holds Q, so Q is at depth b. P is a above Q, so P is at b - a. String P-E holds E, so E is at (b - a) + b.

> **Hinglish:** **Case (ii), medium strings: b, L0 + W/(2k) + a aur L0 + W/k + a ke beech.** Teeno strings tight hain. String S-Q, Q ko pakadti hai, toh Q depth b par hai. P, Q se a upar hai, toh P depth b - a par. String P-E, E ko pakadti hai, toh E (b - a) + b par.

```python
Depth before = 2b - a                                               ... (3)
Each spring is (b - a) long, so it pulls with  T = k(b - a - L0)
Link carries 2T - W;  each safety string carries W - T
```

Where do 2T - W and W - T come from? At E: spring B pulls up T and string P-E pulls up the rest, so string P-E carries W - T. At P: spring A pulls up T; below P hang the link and string P-E; so the link carries T - (W - T) = 2T - W. A string cannot push, so both must be zero or more: 2T - W >= 0 means T >= W/2, and W - T >= 0 means T <= W. Putting T = k(b - a - L0) into these gives exactly the two ends of case (ii).

> **Hinglish:** 2T - W aur W - T kahan se aaye? E par: spring B upar T kheenchta hai aur baaki string P-E kheenchti hai, toh string P-E par W - T hai. P par: spring A upar T kheenchta hai; P ke neeche link aur string P-E latakte hain; toh link par T - (W - T) = 2T - W. String dhakka nahi de sakti, toh dono zero ya zyada hone chahiye: 2T - W >= 0 matlab T >= W/2, aur W - T >= 0 matlab T <= W. Inmein T = k(b - a - L0) daalne se case (ii) ke theek do kinaare milte hain.

**Case (iii), short strings: b at most L0 + W/(2k) + a.** The link is already loose before you touch it, so pulling the pin changes nothing.

> **Hinglish:** **Case (iii), chhoti strings: b zyada se zyada L0 + W/(2k) + a.** Link pehle se hi dheela hai, toh pin kheenchne se kuch nahi badalta.

### Step 3: the rise = depth before - depth after
*Step 3: rise = pehle ki depth - baad ki depth*

```python
Case (i):    rise = (2) - (1) = (L0 + 1.5W/k + a) - b      falls 1 cm for each 1 cm more b
Case (ii):   rise = (3) - (1) = b - (L0 + W/(2k) + a)      grows 1 cm for each 1 cm more b
Case (iii):  rise = 0
Peak: where (ii) meets (i), at b = L0 + W/k + a;   peak rise = W/(2k)
```

Plot rise against b and you get a **tent**: flat at zero, then a straight climb with slope +1, a peak, and a straight fall with slope -1. Past the right edge the rise becomes negative: the weight drops. That is the case where the shortcut was really helping.

> **Hinglish:** Rise ko b ke against plot karo toh **tent** milta hai: pehle zero par flat, phir +1 slope wali seedhi chadhai, ek peak, aur -1 slope wali seedhi utraai. Right edge ke baad rise negative ho jaata hai: weight girta hai. Yeh woh case hai jahan shortcut sach mein madad kar raha tha.

### Step 4: check with the road numbers
*Step 4: road numbers se check karo*

Roads: L0 = 0 (an empty city road takes 0 minutes), W/k = 40 minutes (all 4,000 cars on one city road), a = 0 (free shortcut), b = 45 minutes (highway). Is 45 at least 40? Yes, so this is case (i): rise = 0 + 1.5 x 40 + 0 - 45 = **15 minutes = 80 - 65**. The spring formula reproduces the traffic answer.

> **Hinglish:** Roads: L0 = 0 (khaali city road 0 minute leti hai), W/k = 40 minute (saari 4,000 cars ek city road par), a = 0 (free shortcut), b = 45 minute (highway). Kya 45, 40 se zyada ya barabar hai? Haan, toh yeh case (i) hai: rise = 0 + 1.5 x 40 + 0 - 45 = **15 minute = 80 - 65**. Spring formula traffic wala jawab de deta hai.

### Step 5: numbers for the planned springs
*Step 5: planned springs ke numbers*

|  | 200 g (W = 1.962 N) | 150 g (W = 1.472 N) |
|---|---|---|
| W/k (stretch in a line) | 9.81 cm | 7.36 cm |
| rise starts at b = | 6 + 4.9 + 3 = 13.9 cm | 12.7 cm |
| peak at b = | 6 + 9.8 + 3 = 18.8 cm | 16.4 cm |
| peak rise W/(2k) | 4.9 cm | 3.7 cm |
| rise ends at b = | 6 + 14.7 + 3 = 23.7 cm | 20.0 cm |

![Figure 3. The predicted tent for the planned springs (k = 20 N/m, L0 = 6 cm, a = 3 cm). A prediction, not data. Your own prediction will come from your own calibrated springs (chapter 11).](figs/fig2_tent.png)

*Figure 3. The predicted tent for the planned springs (k = 20 N/m, L0 = 6 cm, a = 3 cm). A prediction, not data. Your own prediction will come from your own calibrated springs (chapter 11).*

*Figure 3. Planned springs ke liye predicted tent (k = 20 N/m, L0 = 6 cm, a = 3 cm). Yeh prediction hai, data nahi. Tumhari apni prediction tumhare calibrate kiye springs se aayegi (chapter 11).*

### Step 6: link length is the shortcut's travel time
*Step 6: link ki lambai = shortcut ka travel time*

The formulas also work if we change the link length a instead of b. In roads, a is the time on the shortcut, c minutes. For our classroom game (L0 = 0, W/k = 20, b = 25): average time = 40 + c if c <= 5; 50 - c if c is between 5 and 15; and 35 if c >= 15. The worst shortcut takes 5 minutes (45 minutes for everyone), and any shortcut faster than 15 minutes makes everyone slower. Our program finds the same curve by moving drivers one at a time (chapter 14): two completely different methods agree.

> **Hinglish:** Formulas tab bhi chalte hain jab hum b ki jagah link ki lambai a badlein. Roads mein a shortcut par lagne wala time hai, c minute. Hamare classroom game ke liye (L0 = 0, W/k = 20, b = 25): average time = 40 + c agar c <= 5; 50 - c agar c 5 aur 15 ke beech; aur 35 agar c >= 15. Sabse bura shortcut 5 minute ka hai (sabke liye 45 minute), aur 15 minute se tez koi bhi shortcut sabko slow kar deta hai. Hamara program drivers ko ek-ek karke move karke wahi curve dhoondhta hai (chapter 14): do bilkul alag tareeke ek hi jawab dete hain.

> **CHECK:** Before you go on, explain these in your own words without looking: (1) why the two paths share the weight equally after release; (2) why Q is at depth b in case (ii); (3) why the graph is a tent; (4) why the road numbers give 15 minutes. If you cannot, read the step again or ask your mentor.
>
> *Aage badhne se pehle bina dekhe apne shabdon mein samjhao: (1) release ke baad dono raste weight barabar kyun baant-te hain; (2) case (ii) mein Q depth b par kyun hai; (3) graph tent kyun hai; (4) road numbers 15 minute kyun dete hain. Agar nahi kar paa rahe, toh step dobara padho ya mentor se poocho.*

## 4. The real world: what changes the numbers, and by how much
*4. Asli duniya: numbers ko kya badalta hai, aur kitna*

The formulas above assume perfect parts. Real parts are a little different. We checked each effect with an exact computer solution (in the work folder) so you know its size and what to do about it.

> **Hinglish:** Upar ke formulas perfect parts maante hain. Asli parts thode alag hote hain. Humne har asar ko ek exact computer solution se check kiya (work folder mein) taaki tumhe uska size pata ho aur kya karna hai.

| Effect | Size (200 g, planned springs) | What we do | Hinglish |
|---|---|---|---|
| Weight of rings, link tabs and springs | moves the upper edge about 0.75 cm right; the peak becomes a short flat top about 0.45 cm wide | weigh them; the spreadsheet includes them exactly | inko tolo; spreadsheet inhe exact jod deti hai |
| Initial tension F0 | shifts the whole tent left by F0/k, same height | calibration gives L0eff; use W > 2 F0 | calibration L0eff deta hai; W > 2 F0 rakho |
| Springs not identical (k differs 3%) | about 1.4 mm | pick the best-matched pair | sabse milta-julta pair chuno |
| L0eff differs 1 mm between springs | about 0.4 mm | pick the best-matched pair | best pair chuno |
| Pegs 2 cm apart (strings at small angles) | at most about 0.9 mm | nothing needed | kuch nahi karna |
| Ring inner size (about 1-1.5 cm) | up to 1.5 cm if ignored | measure bearing to bearing | bearing se bearing tak napo |
| Reading the pointer | about 0.5 mm each reading | pointer tip close to the rule; photo at eye level | pointer tip rule ke paas; aankh ki seedh mein photo |
| String stretch and knot slip | about 1 mm if pre-stretched | pre-stretch with 300 g; check b after release | 300 g se pehle khincho; release ke baad b check karo |
| Friction and bouncing | up to a few mm | wait for it to stop; repeat 3 times | rukne ka intezaar; 3 baar repeat |

### 4.1 The real-world formula used by the spreadsheet
*4.1 Spreadsheet wala real-world formula*

Call wP the weight hanging at P (ring P + half of spring A + the upper link tab), wQ the weight at Q (ring Q + half of spring B + the lower tab) and wE the weight at E (your weight + ring E + pointer + half of spring B). Half a spring's weight acts at each of its ends. With T = k(b - a - L0eff):

> **Hinglish:** wP ko P par latakne wala weight kaho (ring P + spring A ka aadha + upar wala link tab), wQ ko Q par weight (ring Q + spring B ka aadha + neeche wala tab) aur wE ko E par weight (tumhara weight + ring E + pointer + spring B ka aadha). Spring ke weight ka aadha uske har sire par lagta hai. T = k(b - a - L0eff) ke saath:

```python
after release:  depth = L0eff + (wE + wP)/(2k) + b
if T <= (wP + wE)/2        rise = 0                                  (link already slack)
if T <= wE                 rise = (2b - a) - depth after             (all strings tight)
if T <= wP + wQ + wE       rise = (wE - wP)/(2k)                     (short flat top)
otherwise                  rise = 2 L0eff + a + (wP + wQ + 2wE)/k - depth after   (strings slack)
```

With wP = wQ = 0 these become exactly the formulas of chapter 3. We checked them against the exact solver: they agree to better than 0.001 mm. Example with typical small parts (ring 1.5 g, spring 6 g, tab 0.9 g, 200 g weight): the rise runs from 14.2 to 24.45 cm with a flat top 19.1 to 19.55 cm at 4.9 cm.

> **Hinglish:** wP = wQ = 0 rakhne par yeh bilkul chapter 3 wale formulas ban jaate hain. Humne inhe exact solver se check kiya: 0.001 mm se bhi kam ka fark. Typical chhote parts ke saath example (ring 1.5 g, spring 6 g, tab 0.9 g, 200 g weight): rise 14.2 se 24.45 cm tak, flat top 19.1 se 19.55 cm par 4.9 cm.

> **WHY:** Why bother with a few grams? Because the report promises that the peak and edges will match the prediction within 1 cm WITHOUT fitting anything. The joint weights alone move the upper edge by about 0.75 cm, which would use up most of that 1 cm. Counting them is what makes the test fair.
>
> *Kuch gram ki itni chinta kyun? Kyunki report promise karti hai ki peak aur edges prediction se 1 cm ke andar milenge, BINA kuch fit kiye. Sirf joints ke weights upper edge ko lagbhag 0.75 cm khiska dete hain, jo us 1 cm ka zyada hissa kha jaata. Inhe ginna hi test ko fair banata hai.*

## 5. Every material, part and tool you need
*5. Har material, part aur tool jo chahiye*

Give these tables to Director Ma'am. 'Qty' includes spares. Costs are rough estimates, not checked in shops; the report's budget was about Rs 2,000 for the main kit, not counting the printer, laptop and lab items.

> **Hinglish:** Yeh tables Director Ma'am ko de do. 'Qty' mein spare bhi shaamil hain. Keemat sirf andaaza hai, dukaan mein check nahi ki gayi; report ka budget main kit ke liye lagbhag Rs 2,000 tha, printer, laptop aur lab items ko chhod kar.

### 5.1 The stand (wood and fixings)
*5.1 Stand (lakdi aur fittings)*

| # | Item and exact size | Qty | Used for | Kis kaam ka |
|---|---|---|---|---|
| A1 | Plywood or MDF base, 450 x 300 x 18 mm | 1 | base that carries everything | neeche ka base |
| A2 | Plywood backboard, 450 x 750 x 12 mm | 1 | upright board; holds shelf and ruler | khada board; shelf aur ruler isi par |
| A3 | Plywood shelf, 450 x 60 x 18 mm | 1 | top arm; the top bar is screwed to its front edge | upar ki patti; top bar iske aage wale kinaare par |
| A4 | Plywood braces, right triangles 200 x 90 mm, 18 mm thick | 2 | keep the backboard upright (behind it) | backboard ko seedha rakhne ke liye (peeche) |
| A5 | Steel L-brackets about 50 mm, with screws | 4 | 2 under the shelf, 2 at the board's foot | 2 shelf ke neeche, 2 board ke pair par |
| A6 | Wood screws: 16 pan-head 3.5 x 12 mm (L-brackets); 4 of 3.5 x 30 mm (through the board into the braces); 4 of 4 x 40 mm (up through the base into the braces) | 24 | joining wood (longer screws would come out of the 12 mm board) | lakdi jodna (lambe screws 12 mm board ke peeche se nikal jaayenge) |
| A7 | White wood glue (small bottle) | 1 | wood joints; also pastes the chart paper | lakdi ke jod; chart paper bhi chipkaata hai |
| A8 | White chart paper (full sheet) or white paint | 1 | clean white background for photos | photo ke liye saaf safed background |
| A9 | Sandpaper, 120 grit | 2 | smooth edges | kinaare chikne karne |

### 5.2 3D-printed parts (files in 3D_print_files)
*5.2 3D-printed parts (files 3D_print_files mein)*

| # | File | Print | Used for | Kis kaam ka |
|---|---|---|---|---|
| B1 | VP01_top_bar.stl (140 x 45 x 20 mm) | 1 | support S with pegs L and R, 20 mm apart | support S, pegs L aur R 20 mm door |
| B2 | VP02_ruler_clip.stl | 2 | hold the 60 cm steel rule on the board | 60 cm steel rule ko board par pakadna |
| B3 | VP03_link_tabs_x4.stl | 1 plate (4 tabs) | the release link (2 tabs) + 2 spares | release link (2 tabs) + 2 spare |
| B4 | VP04_catch_tray.stl (150 x 110 x 25 mm) | 1 | catches the weight if anything breaks | kuch toote toh weight pakadti hai |
| B5 | VP05_car_tokens_x20.stl | 1 plate (20 cars) | cars on the game map | game map par cars |
| B6 | VP06_string_tags_x24.stl | 1 plate (24 tags) | labels for stored string pairs | rakhi hui string pairs ke labels |
| B7 | PLA filament (about 250 g in total) + screws: 4 countersunk 3.5 x 20 mm (top bar), 6 pan-head 3.5 x 12 mm (4 for the ruler clips, 2 for the tray) | - | printing and fixing | print aur fitting |

![Figure 4. The six print files (rendered previews).](figs/parts_preview.png)

*Figure 4. The six print files (rendered previews).*

*Figure 4. Chhah print files (preview).*

### 5.3 The hanging network
*5.3 Latakne wala network*

| # | Item and specification | Qty | Used for | Kis kaam ka |
|---|---|---|---|---|
| C1 | Extension (tension) springs with a hook at each end, all from ONE pack: unloaded length about 5-8 cm, wire about 0.5 mm, outer diameter 8-12 mm, stretching about 8-10 cm under 200 g (k near 20 N/m), safe to at least 250 g | 8-10 | springs A and B (you choose the best pair) | springs A aur B (best pair chunoge) |
| C2 | Steel split rings (key rings), all the same size, inner diameter at least 13 mm (they must slide over the 12 mm peg caps) | 8 | joints P, Q, E; rings S and B1 if needed (chapter 9.4); spares | jod P, Q, E; zaroorat ho toh rings S aur B1 (chapter 9.4); spare |
| C3 | Split-ring opener pliers (fishing or jewellery shop) or a thin flat screwdriver | 1 | opening the rings | rings kholne ke liye |
| C4 | Braided fishing line (PE braid), 20-30 lb, at least 30 m | 1 spool | the safety strings | safety strings |
| C5 | Smooth steel wire nails, 3 mm x 40 mm, with a head | 3 | the pull-out pin (+2 spares) | nikaalne wala pin (+2 spare) |
| C6 | Strong sewing thread | 1 m | tied to the pin's head for pulling | pin ke sir par baandh kar kheenchne ke liye |
| C7 | Super glue (cyanoacrylate) | 1 tube | locks the string knots | string ki gaanth pakki karna |
| C8 | Bamboo skewer + clear tape | 1 | the pointer on the weight hanger | weight hanger par pointer |
| C9 | Small zip bags (one per spring) and cards (one per string pair, with a printed tag) | 10 bags + 20 cards | storing springs and string pairs | springs aur string pairs rakhna |
| C10 | Small soft cloth | 1 | lines the catch tray | catch tray ke andar bichhana |

### 5.4 Weights and measuring instruments
*5.4 Weights aur napne ke yantra*

| # | Item | Qty | Used for | Kis kaam ka |
|---|---|---|---|---|
| D1 | Slotted mass set with hanger: the hanger needs an OPEN hook that fits over the 8 mm peg (if it has a closed loop, add a small S-hook and never remove it); 20 g steps up to 250 g (50 g steps also work); at least 300 g in total; makes the 150 g and 200 g weights | 1 set | calibration loads and the two weights W1, W2 | calibration loads aur do weights W1, W2 |
| D2 | Digital balance, 0.1 g or better (chemistry lab) | 1 | weighing rings, tabs, springs, hanger | rings, tabs, springs, hanger tolna |
| D3 | Steel rule 60 cm with mm marks, at most 31 mm wide and 1.8 mm thick (to fit the printed clips) | 1 | fixed on the board: pointer readings | board par: pointer readings |
| D4 | Steel rule 30 cm | 1 | string jig and checking b | string jig aur b check karna |
| D5 | Vernier caliper | 1 | measuring the link length a | link ki lambai a napna |
| D6 | Set square and spirit level (a phone level app is fine) | 1 each | vertical and level checks | seedha aur level check |
| D7 | Phone with camera + a phone stand or tripod | 1 | photos of readings; backup video | readings ki photo; backup video |
| D8 | Plumb line: about 1 m of thread + a small weight (a pendulum bob or one slotted mass) | 1 | marking the true vertical | asli vertical ka nishaan |
| D9 | 500 g test load: slotted masses, or a full 500 ml water bottle on a string | 1 | strength test of the pegs and the shelf | pegs aur shelf ka strength test |

### 5.5 Tools and the string jig
*5.5 Tools aur string jig*

| # | Item | Qty | Used for | Kis kaam ka |
|---|---|---|---|---|
| E1 | Saw (or ask the school carpenter to cut the wood to size) | 1 | cutting | kaatna |
| E2 | Hand drill with bits 2.5 mm (pilot), 3.5 mm and 4.5 mm | 1 | pilot holes; cleaning printed holes | pilot holes; printed holes saaf karna |
| E3 | Screwdriver, pliers, scissors, craft knife, small file | 1 each | assembly | jodna |
| E4 | Plank 400 x 60 x 18 mm + thin nails 1.5-2 mm x 25 mm + hammer | 1 | the string jig | string jig |
| E5 | Masking tape, clear tape, marker, pencil, glue stick, logbook (bound notebook) | - | marking and records | nishaan aur records |
| E6 | Safety goggles | 2 | drilling, cutting, hammering | drill, kaatna, hathoda |

### 5.6 Route game, computer and stall
*5.6 Route game, computer aur stall*

| # | Item | Qty | Used for | Kis kaam ka |
|---|---|---|---|---|
| F1 | Route_Game_Kit.pdf printed (26 A4 pages; print page 2 on A3 if you can) | 1 | the game | game |
| F2 | 20 pens, 20 paper clips, scissors, a bowl for slips, a green paper strip (the shortcut), a whiteboard or chart | - | running the game | game chalana |
| F3 | A small prize (for example chocolates) | 1 | the player with the lowest total time | sabse kam total time wala player |
| G1 | Laptop or desktop with Python 3.10 or newer, matplotlib and numpy | 1 | program and simulator | program aur simulator |
| G2 | Excel or Google Sheets | 1 | the spreadsheet | spreadsheet |
| G3 | Slicer software (Ultimaker Cura or PrusaSlicer, free) | 1 | printing | printing |
| G4 | Paper printer (A4; A3 if possible) | 1 | game kit, prediction graph, results (poster panels need a print shop) | game kit, prediction graph, results (poster ke liye print shop) |
| H1 | Tri-fold board 48 x 36 inches, or 3 chart papers, + prints of the poster panels | 1 | the stall poster | stall ka poster |
| H2 | Table cloth, extension board, chargers, power bank, pen drive, spare springs, rings, nails and strings | - | the stall | stall |

> **WARNING:** The springs decide whether the experiment works. Buy 8-10 from one pack and test them before anything else (chapter 9). If they are much stiffer than 20 N/m, the rise becomes small; if much softer, the stand may be too short. The spreadsheet re-plans everything for whatever springs you get.
>
> *Springs hi tay karte hain ki experiment chalega ya nahi. Ek hi pack se 8-10 khareedo aur sabse pehle test karo (chapter 9). Agar woh 20 N/m se bahut sakht hain toh rise chhota ho jaayega; bahut naram hain toh stand chhota pad sakta hai. Spreadsheet jo bhi springs milein unke liye sab dobara plan kar deti hai.*

## 6. The 4-week master plan
*6. 4 hafte ka master plan*

Student A leads the hardware (stand, springs, measurements). Student B leads the computing (program, simulator, spreadsheet, game). Both of you must be able to explain EVERYTHING, so swap and teach each other every evening for 10 minutes.

> **Hinglish:** Student A hardware lead karega (stand, springs, measurements). Student B computing lead karega (program, simulator, spreadsheet, game). Tum dono ko SAB KUCH samjhana aana chahiye, isliye roz shaam 10 minute ek doosre ko sikhao.

| Day | Student A | Student B | Done when |
|---|---|---|---|
| 1 | Read chapters 1-4 with B. Start the logbook. | Read chapters 1-4 with A. Give the material list to Director Ma'am. | both can explain the tent |
| 2 | Start printing B1 (top bar), then B3, B2. | Install Python, matplotlib, the slicer; open the spreadsheet. | parts printing; software works |
| 3 | Cut and assemble the stand (chapter 8). | Print B4, B6, B5. Build the string jig. | stand glued; jig ready |
| 4 | Fix top bar, ruler, tray. Quick-test all springs. | Type program stages 1-2 (chapter 14). | stand complete; springs numbered |
| 5 | Weigh small parts; measure H0; calibrate candidate springs. | Help with readings; type them into the sheet. | k and L0eff for every candidate |
| 6 | Choose the pair; final calibration; build the link; measure a. | Type program stages 3-4. | matched pair found |
| 7 | Prediction sheet: get the list of b values. Mentor signs the dated prediction. | Run the program experiments 1-2. | prediction signed BEFORE any test run |
| 8-9 | Make all string pairs; pre-stretch; re-check. | Make string pairs with A; label them. | every pair within 2 mm |
| 10 | Trial run at 3 values of b; fix problems. | Photograph; check the readings in the sheet. | routine works smoothly |
| 11-13 | Measure all b values with 200 g (3 repeats). | Record and check data every hour. | sheet 3 complete |
| 14 | Rest; tidy the logbook. | Program stages 5-6; shortcut sweep graph. | - |
| 15-16 | Measure all b values with 150 g. | Record; start the simulator (chapter 15). | sheet 4 complete |
| 17 | Help organise the game. | Prepare the game kit; book 20 classmates. | kit printed and cut |
| 18 | Run the route game (host). | Recorder for the game. | sheet 5 complete |
| 19-21 | Analyse spring results; write conclusions. | Analyse game and program; graphs for the poster. | results cards written |
| 22-23 | Poster panels printed; stall layout test. | Poster graphs; backup video. | poster ready |
| 24-25 | Practise scripts and judges' questions. | Practise scripts and judges' questions. | both pass a mock judging |
| 26 | School showcase: collect feedback. | School showcase: collect feedback. | feedback list |
| 27-28 | Fix issues, pack (chapter 20). | Fix issues, pack. | packed and checked |

> **IMPORTANT:** Keep a dated logbook from day 1. Write every reading the moment you take it, in pen, with the date and time. Never erase: cross out with one line and write the reason. Judges trust a messy honest logbook more than a clean poster.
>
> *Pehle din se tareekh wali logbook rakho. Har reading lete hi pen se likho, tareekh aur samay ke saath. Kabhi mat mitao: ek line se kaato aur wajah likho. Judges saaf poster se zyada ek ganda lekin imaandar logbook par bharosa karte hain.*

## 7. Printing the parts
*7. Parts print karna*

1. Install a slicer (Ultimaker Cura or PrusaSlicer) on the computer connected to the printer, and choose your printer model in it.  
   *Printer se jude computer par slicer (Ultimaker Cura ya PrusaSlicer) install karo aur usmein apna printer model chuno.*
2. Load PLA filament. Settings for every part: layer height 0.2 mm; 3 walls (perimeters); 4 top and 4 bottom layers; nozzle 200-210 C; bed 60 C; **no supports**. Infill 30% for VP01 and VP03, 15% for the others.  
   *PLA filament daalo. Har part ki settings: layer height 0.2 mm; 3 walls (perimeters); 4 top aur 4 bottom layers; nozzle 200-210 C; bed 60 C; **supports nahi**. Infill VP01 aur VP03 ke liye 30%, baaki ke liye 15%.*
3. Open VP01_top_bar.stl. It already lies flat with the pegs pointing up. Do not rotate it. Check the size the slicer shows: 140 x 45 x 20.5 mm. Slice, note the time, print.  
   *VP01_top_bar.stl kholo. Yeh pehle se flat leta hai, pegs upar ki taraf. Ghumana mat. Slicer jo size dikhaye check karo: 140 x 45 x 20.5 mm. Slice karo, time note karo, print karo.*
4. Print the others the same way: VP03 (4 link tabs), VP02 twice (ruler clips), VP04 (tray; add a brim if the corners lift), VP06 (tags), VP05 (car tokens).  
   *Baaki parts bhi aise hi print karo: VP03 (4 link tabs), VP02 do baar (ruler clips), VP04 (tray; corners uthein toh brim lagao), VP06 (tags), VP05 (car tokens).*
5. After each print, let the bed cool, then remove the part gently. Peel off any stringy bits.  
   *Har print ke baad bed thanda hone do, phir part dheere se nikaalo. Dhaage jaise tukde hata do.*

### 7.1 Checks on the printed parts
*7.1 Printed parts ki jaanch*

1. **Pegs:** both straight, caps complete. Hang 500 g on each peg for one minute: nothing bends or cracks.  
   ***Pegs:** dono seedhe, caps poore. Har peg par ek minute ke liye 500 g latkao: kuch na mude na toote.*
2. **Pin holes (3.4 mm) in the link tabs:** the 3 mm nail must slide through both stacked tabs with no force. If it sticks, turn a 3.5 mm drill bit through the hole BY HAND (no machine).  
   ***Link tabs ke pin holes (3.4 mm):** 3 mm ki keel dono jude tabs mein bina zor ke sarakni chahiye. Agar atke, toh 3.5 mm drill bit ko HAATH se hole mein ghumao (machine nahi).*
3. **Ring holes (4.5 mm):** a split ring must thread through easily. If tight, clean with a 4.5 mm bit by hand.  
   ***Ring holes (4.5 mm):** split ring aasani se andar jaani chahiye. Tight ho toh 4.5 mm bit se haath se saaf karo.*
4. **Weigh** the two link tabs you will use (0.1 g balance). Write the mass of one tab in the logbook.  
   *Jo do link tabs use karoge unhe **tolo** (0.1 g balance). Ek tab ka mass logbook mein likho.*

> **TIP:** Printed holes often come out 0.1-0.3 mm small. That is normal: clean them by hand with a drill bit.
>
> *Printed holes aksar 0.1-0.3 mm chhote bante hain. Yeh normal hai: drill bit se haath se saaf kar lo.*

## 8. Building the stand
*8. Stand banana*

![Figure 5. The rig, front and side views. The network hangs about 7.3 cm in front of the board. The pointer on the weight hanger almost touches the steel rule, so readings have no parallax.](figs/fig_rig.png)

*Figure 5. The rig, front and side views. The network hangs about 7.3 cm in front of the board. The pointer on the weight hanger almost touches the steel rule, so readings have no parallax.*

*Figure 5. Rig, saamne aur side se. Network board se lagbhag 7.3 cm aage latakta hai. Weight hanger ka pointer steel rule ko lagbhag chhoota hai, isliye readings mein parallax nahi aata.*

> **SAFETY:** Wear goggles when cutting, drilling or hammering. An adult must supervise the saw and the drill.
>
> *Kaatte, drill karte ya hathoda chalaate samay goggles pehno. Saw aur drill ke samay koi bada saath ho.*

1. Cut the pieces A1-A4 (or get them cut). Sand every edge until it does not scratch your hand.  
   *Pieces A1-A4 kaato (ya kataao). Har kinaara itna ghiso ki haath ko na chubhe.*
2. On the base, draw a pencil line across its width 100 mm from the back edge. The backboard will stand with its BACK face on this line.  
   *Base par, peeche ke kinaare se 100 mm par chaudaai mein pencil line kheencho. Backboard ka PEECHE wala face isi line par khada hoga.*
3. Glue the bottom edge of the backboard, stand it on the line, and hold it upright with two L-brackets at the front corners (screws 3.5 x 12 mm, pilot holes 2.5 mm).  
   *Backboard ke neeche wale kinaare par glue lagao, line par khada karo, aur saamne ke do kono par L-brackets se seedha pakdo (screws 3.5 x 12 mm, pilot holes 2.5 mm).*
4. Glue and screw the two triangular braces behind the board, one near each side: one short edge on the base, the other against the board. Into each brace drive 2 screws 4 x 40 mm up through the base and 2 screws 3.5 x 30 mm through the board.  
   *Dono triangle braces board ke peeche, har side ke paas, glue aur screw karo: ek chhota kinaara base par, doosra board se lagta hua. Har brace mein base ke neeche se 2 screws 4 x 40 mm aur board ke aar-paar se 2 screws 3.5 x 30 mm lagao.*
5. **CHECK** with the set square (or a phone level) that the board is vertical before the glue sets.  
   *Glue sukhne se pehle set square (ya phone level) se **CHECK** karo ki board bilkul seedha khada hai.*
6. Shelf: hold it against the FRONT face of the board at the very top, top surfaces level, so it sticks out 60 mm. Fix it with glue and two L-brackets underneath, about 12 cm from each side (screws 3.5 x 12 mm).  
   *Shelf: board ke SAAMNE wale face par bilkul upar lagao, upar ki satah barabar, taaki 60 mm aage nikle. Glue aur neeche do L-brackets se lagao, har side se lagbhag 12 cm par.*
7. Leave the glue to dry overnight. Next day, paste white chart paper on the front of the board.  
   *Glue ko raat bhar sookhne do. Agle din board ke aage safed chart paper chipka do.*
8. **Top bar:** hold VP01 on the shelf's front edge, centred left-right, its top edge level with the shelf top, pegs pointing towards you. Mark the 4 holes, drill 2.5 mm pilot holes, and screw it on.  
   ***Top bar:** VP01 ko shelf ke aage wale kinaare par lagao, left-right beech mein, upar ka kinaara shelf ke upar barabar, pegs tumhari taraf. 4 holes ke nishaan lagao, 2.5 mm pilot holes karo, aur screw kar do.*
9. **Plumb line:** hang a small weight on a thread from peg L. The thread shows the true vertical. Mark on the board where it hangs, from top to bottom.  
   ***Plumb line:** peg L se dhaage par chhota weight latkao. Dhaaga asli vertical dikhata hai. Board par upar se neeche tak nishaan lagao jahan woh latakta hai.*
10. **Ruler:** place the 60 cm steel rule on the board along that mark, 0 at the top, its 0 close to the level of the peg tops. Fix it with the two VP02 clips (one near the top, one near 55 cm; pan-head screws 3.5 x 12 mm). Exact alignment of the 0 is not needed (the hanger offset H0 cancels it, chapter 9).  
   ***Ruler:** 60 cm steel rule ko us nishaan ke saath board par rakho, 0 upar, aur 0 ko pegs ke top ke level ke paas. Do VP02 clips se lagao (ek upar ke paas, ek 55 cm ke paas; pan-head screws 3.5 x 12 mm). 0 ko bilkul theek milana zaroori nahi (hanger offset H0 ise cancel kar deta hai, chapter 9).*
11. **Tray:** put VP04 on the base under the plumb line, line it with a folded cloth, and screw it down (2 pan-head screws 3.5 x 12 mm). Measure the space from the peg tops down to the tray (about 69 cm) and write it in the logbook.  
   ***Tray:** VP04 ko base par plumb line ke neeche rakho, andar mudha hua kapda bichhao, aur screw kar do. Peg ke upar se tray tak ki jagah napo (lagbhag 69 cm) aur logbook mein likho.*
12. **CHECK:** push the top of the stand gently: it must not wobble. Hang 500 g on peg L for a minute: the shelf must not bend.  
   ***CHECK:** stand ke upar dheere se dhakka do: hilna nahi chahiye. Peg L par ek minute 500 g latkao: shelf mudni nahi chahiye.*

## 9. Springs: test, weigh, calibrate, choose
*9. Springs: test, tolna, calibrate, chunna*

### 9.1 Quick test of every spring
*9.1 Har spring ka quick test*

1. Number the springs 1-10: put each in its own small labelled bag. Do not stick tape on the springs.  
   *Springs ko 1-10 number do: har ek ko apne label wale chhote bag mein rakho. Springs par tape mat chipkao.*
2. Measure each spring's unloaded length with the 30 cm rule, from the inside of the top hook to the inside of the bottom hook.  
   *Har spring ki bina load lambai 30 cm rule se napo, upar wale hook ke andar se neeche wale hook ke andar tak.*
3. Hang it on peg L and hang 200 g on it. It should stretch about 8-10 cm. Remove the load: it must go back to its unloaded length within 1 mm.  
   *Ise peg L par latkao aur us par 200 g latkao. Lagbhag 8-10 cm khinchna chahiye. Load hatao: 1 mm ke andar wapas apni bina load lambai par aana chahiye.*
4. Reject any spring that does not return, has bent hooks, or rubs on itself. Keep 4-6 good ones.  
   *Jo spring wapas na aaye, jiske hooks mude hon, ya jo khud se ragde, use hata do. 4-6 achhe springs rakho.*

> **TIP:** If 200 g stretches your springs only 3-5 cm, they are too stiff. Join two identical springs end to end and treat the pair as ONE softer spring (k halves). Check that the stand is still tall enough (sheet 2 does this).
>
> *Agar 200 g se springs sirf 3-5 cm khinchte hain, toh woh bahut sakht hain. Do ek jaise springs ko sire se sira jodo aur us jodi ko EK naram spring maano (k aadha). Check karo ki stand ab bhi kaafi lamba hai (sheet 2 yeh karti hai).*

### 9.2 Weigh every small part
*9.2 Har chhota part tolo*

On the 0.1 g balance weigh and write in the logbook: each candidate spring, each ring (P, Q, E), one link tab, the pointer with its tape, the empty hanger, and every slotted mass you will use. Use the balance values, not the numbers stamped on the masses.

> **Hinglish:** 0.1 g balance par tolo aur logbook mein likho: har candidate spring, har ring (P, Q, E), ek link tab, tape ke saath pointer, khaali hanger, aur har slotted mass jo use karoge. Balance ki value use karo, masses par chhape number nahi.

### 9.3 Fit the pointer and measure H0
*9.3 Pointer lagao aur H0 napo*

1. Tape a bamboo skewer to the hanger's rod so that it points straight back towards the ruler. Cut it so that, when the hanger hangs from peg L, the tip is 2-3 mm from the ruler's face.  
   *Bamboo skewer ko hanger ki rod par tape karo taaki woh seedha peeche ruler ki taraf ho. Itna kaato ki jab hanger peg L se latke, tip ruler ki satah se 2-3 mm door ho.*
2. Hang the EMPTY hanger directly on peg L (its hook resting on the top of the peg). Read where the top edge of the pointer meets the ruler, to 0.5 mm, with your eye level with the pointer.  
   *KHAALI hanger ko seedha peg L par latkao (uska hook peg ke upar tika ho). Pointer ka upar wala kinaara ruler par kahan milta hai, 0.5 mm tak padho, aankh pointer ki seedh mein.*
3. Lift it off and hang it again; read again. Do it 3 times. The average is **H0**. Every later length is L = reading - H0.  
   *Utaar kar dobara latkao; phir padho. 3 baar karo. Average **H0** hai. Aage har lambai L = reading - H0 hogi.*

> **WHY:** H0 is the distance from the hook's resting point down to the pointer. Subtracting it turns every pointer reading into a true length measured from the top of the peg, and it cancels any error in where the ruler's 0 sits.
>
> *H0 hook ke tikne ki jagah se pointer tak ki doori hai. Ise ghataane se har pointer reading peg ke upar se napi gayi asli lambai ban jaati hai, aur ruler ka 0 kahan hai uski galti bhi cancel ho jaati hai.*

### 9.4 Calibrate each candidate spring
*9.4 Har candidate spring ko calibrate karo*

> **IMPORTANT:** The peg caps are 12 mm wide. Most small springs have closed end loops narrower than that, which will not go onto a peg. Then use two extra identical rings: hang **ring S** on peg L and spring A from ring S; hang **ring B1** from ring Q and spring B from ring B1. Do this in calibration AND in the experiment, for both units. Each spring unit then contains two identical rings, so the units still match. In sheet 1, type ring Q's mass plus ring B1's mass in 'Mass of ring Q'. Ring S hangs on the peg, so its weight does not count.
>
> *Peg ke caps 12 mm chaude hain. Zyaadatar chhote springs ke band loops isse patle hote hain, jo peg par nahi chadhenge. Tab do extra ek jaisi rings use karo: **ring S** ko peg L par latkao aur spring A ko ring S se; **ring B1** ko ring Q se latkao aur spring B ko ring B1 se. Yeh calibration AUR experiment dono mein, dono units ke liye karo. Tab har spring unit mein do ek jaisi rings hoti hain, isliye units match rehte hain. Sheet 1 mein 'Mass of ring Q' mein ring Q aur ring B1 ka mass jod kar likho. Ring S peg par latakti hai, isliye uska weight nahi ginte.*

![Figure 6. Calibration set-ups for spring unit A (spring + ring P below it) and spring unit B (ring Q above it), and the shape of graph to expect. The graph is a model drawing, not data.](figs/fig_calibration.png)

*Figure 6. Calibration set-ups for spring unit A (spring + ring P below it) and spring unit B (ring Q above it), and the shape of graph to expect. The graph is a model drawing, not data.*

*Figure 6. Spring unit A (spring + uske neeche ring P) aur spring unit B (upar ring Q) ke calibration set-ups, aur graph ka expected shape. Graph model drawing hai, data nahi.*

1. Hang the spring's top hook on peg L. Put ring P on its bottom hook. Hang the hanger from ring P.  
   *Spring ka upar wala hook peg L par latkao. Uske neeche wale hook par ring P daalo. Hanger ring P se latkao.*
2. Make the total hanging mass (hanger + slotted masses) 20 g, then 40, 60 ... 240, 250 g. At each mass, wait 20 seconds for it to stop bouncing, then read the pointer to 0.5 mm. Write the mass and the reading.  
   *Kul latakta mass (hanger + slotted masses) 20 g banao, phir 40, 60 ... 240, 250 g. Har mass par 20 second ruko taaki uchhalna band ho, phir pointer 0.5 mm tak padho. Mass aur reading likho.*
3. Go back to the lightest mass and read again (the 'returns?' check). Never go above 250 g.  
   *Wapas sabse halke mass par aao aur phir padho ('returns?' check). 250 g se upar kabhi mat jaana.*
4. Type the readings into sheet '1 Calibration', block A: spring mass, ring P mass, H0, the lightest-load re-reading, and the 13 readings. Read off k, L0eff and the largest |L - line| (should be 1 mm or less).  
   *Readings sheet '1 Calibration', block A mein type karo: spring ka mass, ring P ka mass, H0, halke load ki dobara reading, aur 13 readings. k, L0eff aur sabse bada |L - line| padho (1 mm ya kam hona chahiye).*
5. Copy k and L0eff into a logbook table, one row per spring. Repeat for every candidate.  
   *k aur L0eff logbook ki table mein copy karo, har spring ki ek row. Har candidate ke liye repeat karo.*

> **TIP:** If the first one or two readings are the same (the spring has not started to stretch: initial tension), type 0 in 'Use?' for them so the straight line uses only the stretching part.
>
> *Agar pehli ek-do readings same hain (spring abhi khincha hi nahi: initial tension), toh unke 'Use?' mein 0 likho taaki seedhi line sirf khinchne wale hisse ko use kare.*

### 9.5 Choose the best pair and do the final calibration
*9.5 Best pair chuno aur final calibration karo*

1. From the logbook table, pick the two springs whose k values differ by 3% or less and whose L0eff values differ by 1 mm or less. Call them A and B.  
   *Logbook table se woh do springs chuno jinke k mein 3% ya kam aur L0eff mein 1 mm ya kam fark ho. Unhe A aur B kaho.*
2. Spring A: its calibration in block A is already done (with ring P).  
   *Spring A: block A mein iska calibration ho chuka hai (ring P ke saath).*
3. Spring B: calibrate it again as unit B: hang ring Q on peg L, spring B from ring Q, and the hanger from spring B's bottom hook. Same masses. Type into block B.  
   *Spring B: ise unit B ki tarah dobara calibrate karo: ring Q ko peg L par latkao, ring Q se spring B, aur spring B ke neeche wale hook se hanger. Wahi masses. Block B mein type karo.*
4. Look at 'matched pair?' at the bottom of the sheet. YES: continue. NO: try another pair.  
   *Sheet ke neeche 'matched pair?' dekho. YES: aage badho. NO: doosra pair try karo.*
5. Also measure each chosen spring's unloaded length (hand rule) and type it: the sheet then shows F0. Check that F0 is less than half of your smaller weight's force (150 g gives 1.47 N, so F0 must be below 0.73 N).  
   *Chune hue har spring ki bina load lambai bhi (haath wale rule se) napo aur type karo: sheet tab F0 dikhati hai. Check karo ki F0 tumhare chhote weight ki force ke aadhe se kam hai (150 g ka 1.47 N, toh F0 0.73 N se kam hona chahiye).*

## 10. The link, the rings and the safety strings
*10. Link, rings aur safety strings*

### 10.1 Assemble the release link
*10.1 Release link jodo*

1. Open ring P with the split-ring pliers and thread it through the ring hole of one tab: the upper tab.  
   *Split-ring pliers se ring P kholo aur ek tab ke ring hole mein daalo: yeh upar wala tab hai.*
2. Thread ring Q through the ring hole of the second tab: the lower tab.  
   *Ring Q ko doosre tab ke ring hole mein daalo: yeh neeche wala tab hai.*
3. Lay the tabs face to face so that their pin holes line up, and push the 3 mm nail through both.  
   *Dono tabs ko aamne-saamne rakho taaki pin holes ek line mein aayein, aur 3 mm keel dono mein se daalo.*
4. Tie the sewing thread to the nail's head with a double knot. Leave 60 cm of thread.  
   *Silai wala dhaaga keel ke sir par double gaanth se baandho. 60 cm dhaaga chhodo.*
5. **CHECK:** hold ring P, hang 200 g on ring Q, and pull the thread sideways gently. The nail must slide out smoothly and the tabs separate.  
   ***CHECK:** ring P pakdo, ring Q par 200 g latkao, aur dhaage ko side mein dheere kheencho. Keel aaram se nikalni chahiye aur tabs alag ho jaane chahiye.*

### 10.2 Measure the link length a
*10.2 Link ki lambai a napo*

a is the distance from the TOP edge of the upper tab's ring hole to the BOTTOM edge of the lower tab's ring hole, with the pin in. Take rings P and Q out of the tab holes first (a ring and a nail may not both fit in one hole). Lay the link flat, push one spare nail through each ring hole, pull the two nails apart gently by hand, and measure across the OUTSIDE of the two nails with the vernier. That reading is a. Do it 3 times and average. Expect about 3.0 cm. Then put the rings back.

> **Hinglish:** a, pin lage hone par, upar wale tab ke ring hole ke UPAR wale kinaare se neeche wale tab ke ring hole ke NEECHE wale kinaare tak ki doori hai. Pehle rings P aur Q ko tab holes se nikaal lo (ring aur keel dono ek hole mein shayad na aayein). Link ko flat rakho, har ring hole mein ek spare keel daalo, dono keelon ko haath se dheere alag kheencho, aur vernier se dono keelon ke BAAHAR se napo. Wahi reading a hai. 3 baar karo aur average lo. Lagbhag 3.0 cm aana chahiye. Phir rings wapas laga do.

> **WHY:** Each nail presses against the far edge of its hole, exactly where the ring will press. So the outside distance across the nails equals the bearing-to-bearing length a.
>
> *Har keel apne hole ke door wale kinaare par dabti hai, theek wahan jahan ring dabegi. Isliye keelon ke baahar ki doori bearing se bearing wali lambai a ke barabar hai.*

### 10.3 Make the safety strings on the jig
*10.3 Jig par safety strings banao*

![Figure 7. The string jig. b is from the far side of nail 1 to the far side of nail 2.](figs/fig_jig.png)

*Figure 7. The string jig. b is from the far side of nail 1 to the far side of nail 2.*

*Figure 7. String jig. b, nail 1 ki door wali side se nail 2 ki door wali side tak.*

1. Hammer one thin nail (nail 1) near one end of the plank, 15 mm deep, straight up. Fix the 30 cm rule beside the nail line with tape.  
   *Plank ke ek sire ke paas ek patli keel (nail 1) 15 mm gehri, seedhi thoko. Keel ki line ke bagal mein 30 cm rule tape se lagao.*
2. For a length b, press nail 2 into the plank so that the distance from the FAR side of nail 1 to the FAR side of nail 2 is exactly b (read with the rule; check twice).  
   *Lambai b ke liye nail 2 ko aise gaado ki nail 1 ki DOOR wali side se nail 2 ki DOOR wali side tak doori theek b ho (rule se padho; do baar check karo).*
3. Cut 60 cm of braid. Tie a loop (eye) about 3 cm long at one end with a double overhand loop knot. Put this eye over nail 1.  
   *60 cm braid kaato. Ek sire par double overhand loop knot se lagbhag 3 cm ka loop (eye) baandho. Yeh eye nail 1 par daalo.*
4. Take the line past nail 2, around it and back. Pull the line taut from nail 1. Holding it taut, tie the second double overhand loop knot about 3 cm from nail 2, with the new eye still around nail 2. Tighten slowly; the eye stays hugging the nail.  
   *Line ko nail 2 ke aage le jaao, uske chaaron taraf ghuma kar wapas. Nail 1 se line ko tight kheencho. Tight pakde hue, nail 2 se lagbhag 3 cm par doosri double overhand loop knot baandho, naya eye nail 2 ke chaaron taraf hi rahe. Dheere tight karo; eye keel se chipka rahe.*
5. Put a tiny drop of super glue on each knot. Trim the tails to 5 mm.  
   *Har gaanth par super glue ki ek chhoti boond lagao. Bache sire 5 mm tak kaat do.*
6. Make the second string of the pair on the same nails straight away. Both strings of a pair must be equal.  
   *Pair ki doosri string turant usi keelon par banao. Pair ki dono strings barabar honi chahiye.*
7. When the glue is dry, hang 300 g on each string for 2 minutes (pre-stretch), then put it back on the jig. If the eyes no longer reach both far sides within 2 mm, make it again.  
   *Glue sookhne par har string par 2 minute 300 g latkao (pre-stretch), phir wapas jig par lagao. Agar eyes 2 mm ke andar dono door wali sides tak nahi pahunchti, toh dobara banao.*
8. Store the pair on a labelled card with a VP06 tag showing b. Repeat for every b on your list (sheet 2 gives 'make strings from b = ... to ...').  
   *Pair ko label wale card par VP06 tag ke saath rakho jis par b likha ho. List ke har b ke liye repeat karo (sheet 2 'make strings from b = ... to ...' batati hai).*

> **TIP:** The eyes must slip over the peg cap (12 mm wide), so make them about 3 cm long (a 2 cm eye only just fits). Because each eye is tied while it hugs a nail, b is set by the nails, not by where the knot lands.
>
> *Eyes ko peg ke cap (12 mm chauda) par se nikalna hai, isliye lagbhag 3 cm lambi banao (2 cm wali mushkil se jaati hai). Kyunki har eye keel se chipke hue baandhi jaati hai, b keelon se tay hota hai, gaanth kahan padi usse nahi.*

## 11. Your own prediction, made before measuring
*11. Tumhari apni prediction, measure karne se pehle*

1. Open sheet '2 Prediction'. Type into the yellow cells: a (from 10.2), the total masses W1 (about 200 g) and W2 (about 150 g) as weighed, ring E, one tab, the pointer, the space from the pegs down to the tray, and the height of the hanger with masses.  
   *Sheet '2 Prediction' kholo. Peeli cells mein type karo: a (10.2 se), tole hue kul mass W1 (lagbhag 200 g) aur W2 (lagbhag 150 g), ring E, ek tab, pointer, pegs se tray tak ki jagah, aur masses ke saath hanger ki oonchai.*
2. Check that STATUS says 'Using YOUR measured k, L0eff and a'.  
   *Check karo ki STATUS mein 'Using YOUR measured k, L0eff and a' likha ho.*
3. Write in the logbook, for each weight: lower edge, flat top, biggest rise, upper edge, where the fitted lines should cross, and the range of b to test. Print the prediction graph and stick it in.  
   *Logbook mein har weight ke liye likho: lower edge, flat top, sabse bada rise, upper edge, fitted lines kahan katni chahiye, aur test karne wali b ki range. Prediction graph print karke chipkao.*
4. Check 'fits above the tray?' says YES. If not, use shorter strings or raise the top bar.  
   *Check karo 'fits above the tray?' mein YES ho. Nahi toh chhoti strings use karo ya top bar ooncha karo.*
5. Ask your mentor to sign and date the prediction page BEFORE the first measurement.  
   *Pehli measurement se PEHLE mentor se prediction page par sign aur tareekh karwao.*

> **IMPORTANT:** The signed, dated prediction is the strongest thing on your stall. It proves the equations predicted the result before you measured it. Never change it afterwards; if you find a mistake, write a new dated version and keep the old one.
>
> *Sign aur tareekh wali prediction tumhare stall ki sabse mazboot cheez hai. Yeh saabit karti hai ki equations ne result ko measure karne se pehle predict kiya. Baad mein ise kabhi mat badlo; galti mile toh nayi tareekh wala naya version likho aur purana rakho.*

## 12. Running the experiment
*12. Experiment chalana*

### 12.1 Assemble the network
*12.1 Network jodo*

1. Hang spring A's top hook on peg L (or on ring S, if you use it). Ring P is on its bottom hook. The upper link tab hangs from ring P.  
   *Spring A ka upar wala hook peg L par latkao (ya ring S par, agar use kar rahe ho). Ring P uske neeche wale hook par hai. Upar wala link tab ring P se latakta hai.*
2. With the nail in, the lower tab holds ring Q. Hang spring B's top hook on ring Q (or on ring B1 hanging from ring Q), ring E on spring B's bottom hook, and the hanger (with pointer) on ring E.  
   *Keel lagi ho toh neeche wala tab ring Q pakadta hai. Spring B ka upar wala hook ring Q par (ya ring Q se latki ring B1 par), ring E spring B ke neeche wale hook par, aur hanger (pointer ke saath) ring E par latkao.*
3. Safety string S-Q: top eye over peg R, bottom eye onto ring Q. Safety string P-E: top eye onto ring P, bottom eye onto ring E. Use the split-ring pliers.  
   *Safety string S-Q: upar wali eye peg R par, neeche wali eye ring Q par. Safety string P-E: upar wali eye ring P par, neeche wali eye ring E par. Split-ring pliers use karo.*
4. Lead the pin's thread sideways to the edge of the stand, so pulling it does not touch anything.  
   *Pin ka dhaaga side mein stand ke kinaare tak le jaao, taaki kheenchne par kisi cheez ko na chhue.*
5. If a slack string touches a spring, move it gently aside. Nothing may touch the board or the ruler except the pointer's tip coming close.  
   *Agar dheeli string kisi spring ko chhoo rahi ho toh dheere se hata do. Board ya ruler ko kuch nahi chhoona chahiye, sirf pointer ki tip paas aati hai.*

### 12.2 One measurement (repeat 3 times for every b)
*12.2 Ek measurement (har b ke liye 3 baar)*

1. Make sure the nail is in. Let the weight hang still: wait 30 seconds after it stops swinging.  
   *Pakka karo ki keel lagi hai. Weight ko shaant latakne do: jhoolna band hone ke baad 30 second ruko.*
2. Read the pointer (BEFORE) to 0.5 mm with your eye level with it, and take a photo with the fixed phone. Write it at once.  
   *Pointer (BEFORE) 0.5 mm tak aankh ki seedh mein padho, aur fixed phone se photo lo. Turant likho.*
3. Pull the thread slowly sideways over about 1 second. The nail comes out and the weight jumps, then bounces.  
   *Dhaaga dheere se side mein lagbhag 1 second mein kheencho. Keel nikalti hai aur weight uchhalta hai, phir jhoolta hai.*
4. Wait until it is still for 30 seconds. Read the pointer (AFTER), photograph, write.  
   *30 second shaant hone tak ruko. Pointer (AFTER) padho, photo lo, likho.*
5. Later, open each photo on the computer, zoom in on the pointer tip and read it against the millimetre marks. If photo and eye readings differ by more than 0.5 mm, use the photo and write why.  
   *Baad mein har photo computer par kholo, pointer tip par zoom karo aur millimetre marks se padho. Agar photo aur aankh ki reading mein 0.5 mm se zyada fark ho, toh photo wali lo aur wajah likho.*
6. Reset: lift the weight gently with one hand until the two tabs overlap, push the nail back through both holes, and lower the weight slowly.  
   *Reset: ek haath se weight ko dheere uthao jab tak dono tabs ek ke upar ek na aa jaayein, keel wapas dono holes mein daalo, aur weight dheere se neeche chhodo.*
7. Do this 3 times in total for this b. Once per b, after a release, measure the true b with the 30 cm rule along the tight string S-Q: from the top of peg R to the inside top of ring Q. Write it as 'b checked'.  
   *Is b ke liye kul 3 baar karo. Har b par ek baar, release ke baad, tight string S-Q ke saath 30 cm rule se asli b napo: peg R ke upar se ring Q ke andar-upar tak. Ise 'b checked' likho.*
8. Change to the next string pair and repeat. You may do the b values in a shuffled order to avoid slow drifts fooling you.  
   *Agli string pair lagao aur repeat karo. Chaho toh b values ko mix order mein karo taaki dheere-dheere hone wale badlaav dhokha na dein.*

| b on jig | b checked | before 1 | before 2 | before 3 | after 1 | after 2 | after 3 | notes |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |

Copy this table into the logbook for each weight, one row per b. Then type the rows into sheet '3 Measure W1' (200 g) or '4 Measure W2' (150 g).

> **Hinglish:** Yeh table har weight ke liye logbook mein copy karo, har b ki ek row. Phir rows ko sheet '3 Measure W1' (200 g) ya '4 Measure W2' (150 g) mein type karo.

> **CHECK:** Quality rules: (1) the three rises at one b should agree within about 2 mm; if not, measure that b again. (2) 'b checked' should be within 2 mm of the jig value; the sheet uses 'b checked' when you type it. (3) At the start and end of every session, hang the lightest load on spring A alone and check its reading has not changed by more than 1 mm (springs can get tired).
>
> *Quality rules: (1) ek b par teeno rise lagbhag 2 mm ke andar milne chahiye; nahi toh woh b dobara napo. (2) 'b checked' jig value se 2 mm ke andar hona chahiye; type karne par sheet 'b checked' use karti hai. (3) Har session ke shuru aur end mein spring A par akela sabse halka load latka kar check karo ki reading 1 mm se zyada nahi badli (springs thak sakte hain).*

> **SAFETY:** Keep fingers and faces away from the weight when you pull the pin. Never load a spring above 250 g. If a string breaks, the tray catches the weight.
>
> *Pin kheenchte samay ungliyan aur chehra weight se door rakho. Kisi spring par 250 g se zyada mat daalo. Agar string toote toh tray weight pakad legi.*

## 13. Investigation 2: the route game
*13. Investigation 2: route game*

The game tests one thing: do real people, choosing only for themselves, end up where the mathematics says? Theory: 35 minutes each with the shortcut closed, 40 minutes each with it open. It takes about 40 minutes.

> **Hinglish:** Game ek cheez test karta hai: kya asli log, sirf apne liye choose karte hue, wahin pahunchte hain jahan maths kehti hai? Theory: shortcut band ho toh har ek ko 35 minute, khula ho toh har ek ko 40 minute. Lagbhag 40 minute lagte hain.

![Figure 8. The game map (page 2 of the kit, printed large).](figs/fig_game_map.png)

*Figure 8. The game map (page 2 of the kit, printed large).*

*Figure 8. Game ka map (kit ka page 2, bada print).*

### 13.1 Prepare (the day before)
*13.1 Taiyaari (ek din pehle)*

1. Book 20 classmates for 40 minutes and a room with a wall or projector. Ask a teacher to be present.  
   *20 classmates ko 40 minute ke liye bulao aur ek kamra jahan deewar ya projector ho. Ek teacher ko saath rakho.*
2. Print Route_Game_Kit.pdf: page 1 (host), page 2 (map, A3 if possible), page 3 (player rules, 2 copies), pages 4-23 (one slip page per player), pages 24-26 (record sheet, score sheet, time board).  
   *Route_Game_Kit.pdf print karo: page 1 (host), page 2 (map, ho sake toh A3), page 3 (player rules, 2 copies), pages 4-23 (har player ka ek slip page), pages 24-26 (record sheet, score sheet, time board).*
3. Cut each player's 10 slips and clip them together with the player's number on top. Write numbers 1-20 on the car tokens with a marker.  
   *Har player ki 10 slips kaato aur unke number ke saath clip kar do. Car tokens par marker se 1-20 number likho.*
4. Cut a green paper strip long enough to lie on the map from P to Q: this is the shortcut. Keep it hidden.  
   *Hari kaagaz ki patti kaato jo map par P se Q tak aa jaaye: yeh shortcut hai. Ise chhupa kar rakho.*
5. Decide roles: Student A = host (reads rules, announces times); Student B = recorder (types counts into sheet '5 Route game' on the laptop); one friend = collector (collects slips).  
   *Roles tay karo: Student A = host (rules padhta hai, times announce karta hai); Student B = recorder (laptop par sheet '5 Route game' mein counts type karta hai); ek dost = collector (slips ikattha karta hai).*
6. Decide the prize (for the lowest total time) and tell the players only that: lowest total time wins.  
   *Prize tay karo (sabse kam total time ke liye) aur players ko sirf itna batao: sabse kam total time jeetega.*

### 13.2 What the host says
*13.2 Host kya bolega*

'You are 20 drivers going from S to E. Each round, secretly circle one route on your slip. S-P and Q-E are city roads: 1 minute for every car on them. S-Q and P-E are highways: always 25 minutes. Your time is the sum of your roads. After 10 rounds, the lowest total wins. No talking about your choice.'

> **Hinglish:** 'Tum 20 drivers ho jo S se E jaa rahe ho. Har round mein apni slip par chupke se ek rasta gol karo. S-P aur Q-E city roads hain: har car ke liye 1 minute. S-Q aur P-E highways hain: hamesha 25 minute. Tumhara time tumhare roads ka jod hai. 10 rounds ke baad sabse kam total jeetega. Apni choice ke baare mein baat mat karna.'

### 13.3 Each round (about 3 minutes)
*13.3 Har round (lagbhag 3 minute)*

1. Host: 'Round n. Circle your route now.' Give 30 seconds.  
   *Host: 'Round n. Ab apna rasta gol karo.' 30 second do.*
2. Collector collects all 20 slips into the bowl. Recorder counts TOP, BOTTOM and ZIGZAG (the total must be 20).  
   *Collector saari 20 slips bowl mein ikattha karta hai. Recorder TOP, BOTTOM aur ZIGZAG ginta hai (kul 20 hona chahiye).*
3. Recorder types the three counts into sheet 5 (it computes the times). Or compute by hand: cars on S-P = TOP + ZIGZAG; cars on Q-E = BOTTOM + ZIGZAG; TOP time = cars on S-P + 25; BOTTOM time = 25 + cars on Q-E; ZIGZAG time = cars on S-P + cars on Q-E.  
   *Recorder teeno counts sheet 5 mein type karta hai (woh times nikaal deti hai). Ya haath se: S-P par cars = TOP + ZIGZAG; Q-E par cars = BOTTOM + ZIGZAG; TOP time = S-P par cars + 25; BOTTOM time = 25 + Q-E par cars; ZIGZAG time = S-P par cars + Q-E par cars.*
4. Host announces the three times, writes them on the time board, and places the car tokens on the routes.  
   *Host teeno times announce karta hai, time board par likhta hai, aur car tokens raston par rakhta hai.*
5. Each player writes his own time on the score sheet (pass it around, or call names).  
   *Har player apna time score sheet par likhta hai (sheet ghumao, ya naam bulao).*
6. Rounds 1-4: shortcut closed. Before round 5, put the green strip on the map and say: 'A new free road P to Q has opened.' Rounds 5-10: open.  
   *Round 1-4: shortcut band. Round 5 se pehle hari patti map par rakho aur bolo: 'P se Q tak ek naya free road khul gaya hai.' Round 5-10: khula.*

### 13.4 After round 10
*13.4 Round 10 ke baad*

1. Add up each player's 10 times; give the prize to the lowest total.  
   *Har player ke 10 times jodo; sabse kam total wale ko prize do.*
2. Show the sheet-5 graph of the average time per round against the theory lines (35 and 40).  
   *Sheet 5 ka graph dikhao: har round ka average time, theory lines (35 aur 40) ke saath.*
3. Ask the players: 'Did the new road make us faster or slower? Why did you choose zigzag?' Write down 3-5 answers word for word in the logbook.  
   *Players se poocho: 'Naye road ne hamein tez kiya ya slow? Tumne zigzag kyun chuna?' Logbook mein 3-5 jawaab shabd-sha-shabd likho.*
4. Optional, if time allows: play 2 more rounds with the shortcut closed again. Theory says times drop back to 35. Sheet 5 has rows for rounds 11 and 12 (type 0 under 'shortcut open?').  
   *Optional, time ho toh: shortcut phir band karke 2 aur rounds khelo. Theory kehti hai times wapas 35 ho jaayenge. Sheet 5 mein round 11 aur 12 ki rows hain ('shortcut open?' mein 0 likho).*

### 13.5 How to read the results
*13.5 Results kaise padhein*

- **Rounds 1-4 near 35** and **rounds 5-10 moving towards 40**: people behaved like the theory. Count how many rounds it took to reach 40 (or how close they got).  
   ***Round 1-4 ke paas 35** aur **round 5-10 mein 40 ki taraf**: log theory jaisa behave kiye. Gino kitne rounds mein 40 pahunche (ya kitne paas aaye).*
- **Some players stay on top or bottom:** they may be cautious, or trying to help the group, or guessing. The theory assumes everybody is selfish and thinks clearly. Report what you saw honestly.  
   ***Kuch players top ya bottom par ruke rahe:** shayad woh savdhaan the, ya group ki madad kar rahe the, ya guess kar rahe the. Theory maanti hai ki sab selfish hain aur saaf sochte hain. Jo dekha imaandari se batao.*
- A laboratory study with paid volunteers (Rapoport and others, 2009) also found that, with experience, players moved towards the worse equilibrium after the new road was added. Your class is a much smaller test of the same idea.  
   *Paise lekar khelne wale volunteers ki ek lab study (Rapoport aur saathi, 2009) ne bhi paaya ki anubhav ke saath players naya road judne ke baad bure equilibrium ki taraf gaye. Tumhari class usi idea ka bahut chhota test hai.*
- Average time with the shortcut open above 35 means the shortcut made the group slower: the Braess paradox in real people.  
   *Shortcut khule hone par average time 35 se zyada matlab shortcut ne group ko slow kiya: asli logon mein Braess paradox.*

> **TIP:** Keep the slips: they are your raw data. Photograph the filled score sheet and record sheet for the logbook and the stall.
>
> *Slips sambhaal kar rakho: yeh tumhara raw data hai. Bhari hui score sheet aur record sheet ki photo logbook aur stall ke liye lo.*

## 14. Investigation 3: the program, stage by stage
*14. Investigation 3: program, stage by stage*

You will TYPE the program yourselves, one stage at a time, and test each stage before the next. Typing it (not copy-pasting) is how you learn it well enough to explain every line to a judge. The finished file is Programs/route_equilibrium.py: compare with it if you get stuck.

> **Hinglish:** Tum program KHUD TYPE karoge, ek stage ek baar mein, aur agla stage shuru karne se pehle har stage test karoge. Type karna (copy-paste nahi) hi tumhe itna sikhata hai ki judge ko har line samjha sako. Poori file Programs/route_equilibrium.py hai: atak jao toh usse milao.

### 14.1 Set up Python
*14.1 Python set up karo*

1. Install Python 3.10 or newer from python.org. On Windows, tick 'Add Python to PATH' in the installer.  
   *python.org se Python 3.10 ya naya install karo. Windows par installer mein 'Add Python to PATH' tick karo.*
2. Open a terminal (Windows: Command Prompt) and type: `python -m pip install matplotlib numpy`  
   *Terminal kholo (Windows: Command Prompt) aur type karo: `python -m pip install matplotlib numpy`*
3. Make a folder VIPAREET_program. Open IDLE (comes with Python), choose File > New File, and save it there as route_equilibrium.py.  
   *VIPAREET_program naam ka folder banao. IDLE kholo (Python ke saath aata hai), File > New File chuno, aur use wahan route_equilibrium.py naam se save karo.*
4. To run: in IDLE press F5. Or in the terminal, inside the folder: `python route_equilibrium.py`  
   *Chalane ke liye: IDLE mein F5 dabao. Ya terminal mein, folder ke andar: `python route_equilibrium.py`*

> **TIP:** No laptop free? Google Colab (colab.research.google.com) runs Python in a browser, even on a phone. Paste each stage into a cell. The slider simulator needs a real computer, though.
>
> *Laptop free nahi? Google Colab (colab.research.google.com) browser mein Python chalata hai, phone par bhi. Har stage ek cell mein daalo. Lekin slider simulator ke liye asli computer chahiye.*

### 14.2 Stage 1: describe the roads
*14.2 Stage 1: roads ka varnan*

```python
# VIPAREET - route program
# Finds where selfish drivers settle in a small road network, one driver at a time,
# and tests whether adding a new road helps or hurts.
# Run:  python route_equilibrium.py      (Python 3.8 or newer; matplotlib is optional)

# ------------------------------------------------------------------ STAGE 1: the network
# A road is "variable" (minutes = per_driver x number of drivers on it)
# or "fixed" (always the same minutes).
def make_roads(per_driver, fixed, extra=None):
    roads = {
        "S-P": ("variable", per_driver),
        "P-E": ("fixed", fixed),
        "S-Q": ("fixed", fixed),
        "Q-E": ("variable", per_driver),
    }
    if extra:                                   # extra = {"P-Q": ("fixed", 0)} adds a shortcut
        roads.update(extra)
    return roads
```

A **dictionary** maps each road's name to a pair (kind, value). 'variable' roads take value x drivers minutes; 'fixed' roads take value minutes. The game uses per_driver = 1 and fixed = 25; the textbook uses 0.01 (that is T/100) and 45. `extra` lets us add a new road such as the shortcut P-Q.

> **Hinglish:** **Dictionary** har road ke naam ko ek pair (kind, value) se jodta hai. 'variable' roads value x drivers minute leti hain; 'fixed' roads value minute. Game mein per_driver = 1 aur fixed = 25; textbook mein 0.01 (yaani T/100) aur 45. `extra` se hum naya road jod sakte hain, jaise shortcut P-Q.

**Test it.** At the end of the file type `print(make_roads(1, 25))` and run. You should see the four roads. Delete the test line afterwards.

> **Hinglish:** **Test karo.** File ke end mein `print(make_roads(1, 25))` type karke chalao. Chaaron roads dikhne chahiye. Baad mein test line hata do.

```text
{'S-P': ('variable', 1), 'P-E': ('fixed', 25), 'S-Q': ('fixed', 25), 'Q-E': ('variable', 1)}
```

### 14.3 Stage 2: find every route
*14.3 Stage 2: har rasta dhoondho*

```python
# ------------------------------------------------------------------ STAGE 2: all routes from S to E
def all_routes(roads, start="S", end="E"):
    """Every path from start to end that never visits a place twice."""
    found = {}

    def walk(place, path, visited):
        if place == end:
            name = "-".join([start] + [r.split("-")[1] for r in path])
            found[name] = path
            return
        for road in roads:
            a, b = road.split("-")
            if a == place and b not in visited:
                walk(b, path + [road], visited | {b})

    walk(start, [], {start})
    return found
```

`walk` is a **recursive** function: from a place, it tries every road that starts there and leads somewhere not yet visited, and calls itself from the new place. When it reaches E, it saves the path. This is how the program discovers that the shortcut creates a new route without being told.

> **Hinglish:** `walk` ek **recursive** function hai: kisi jagah se, woh har road try karta hai jo wahan se shuru hokar kisi nayi jagah jaata hai, aur nayi jagah se khud ko call karta hai. E pahunchne par path save karta hai. Isi tarah program khud pata laga leta hai ki shortcut ne naya rasta bana diya, bina bataye.

**Test:** `print(all_routes(make_roads(1, 25, {"P-Q": ("fixed", 0)})))` should show three routes:

> **Hinglish:** **Test:** `print(all_routes(make_roads(1, 25, {"P-Q": ("fixed", 0)})))` teen raste dikhane chahiye:

```text
{'S-P-E': ['S-P', 'P-E'], 'S-P-Q-E': ['S-P', 'P-Q', 'Q-E'], 'S-Q-E': ['S-Q', 'Q-E']}
```

### 14.4 Stage 3: travel times
*14.4 Stage 3: travel times*

```python
# ------------------------------------------------------------------ STAGE 3: travel times
def road_loads(routes, counts):
    """How many drivers use each road. counts = {route name: number of drivers}."""
    loads = {}
    for name, used in routes.items():
        for road in used:
            loads[road] = loads.get(road, 0) + counts[name]
    return loads


def road_time(roads, road, drivers):
    kind, value = roads[road]
    return value * drivers if kind == "variable" else value


def route_times(roads, routes, counts):
    loads = road_loads(routes, counts)
    times = {}
    for name, used in routes.items():
        times[name] = sum(road_time(roads, r, loads.get(r, 0)) for r in used)
    return times


def average_time(roads, routes, counts):
    times = route_times(roads, routes, counts)
    return sum(counts[r] * times[r] for r in routes) / sum(counts.values())
```

`counts` says how many drivers use each route. `road_loads` adds them up road by road (a driver on S-P-Q-E uses three roads). `route_times` adds the times of a route's roads. `average_time` weights each route's time by its number of drivers.

> **Hinglish:** `counts` batata hai har raste par kitne drivers hain. `road_loads` unhe road-wise jodta hai (S-P-Q-E wala driver teen roads use karta hai). `route_times` raste ki roads ke times jodta hai. `average_time` har raste ke time ko uske drivers ki ginti se weight karta hai.

**Test:** `roads = make_roads(1, 25)`, `routes = all_routes(roads)`, then `print(route_times(roads, routes, {"S-P-E": 12, "S-Q-E": 8}))` gives 37 and 33 minutes (12 + 25 and 25 + 8), and `average_time` gives 35.4.

> **Hinglish:** **Test:** `roads = make_roads(1, 25)`, `routes = all_routes(roads)`, phir `print(route_times(roads, routes, {"S-P-E": 12, "S-Q-E": 8}))` 37 aur 33 minute deta hai (12 + 25 aur 25 + 8), aur `average_time` 35.4 deta hai.

```text
{'S-P-E': 37, 'S-Q-E': 33}
35.4
```

### 14.5 Stage 4: Rosenthal's potential
*14.5 Stage 4: Rosenthal ka potential*

```python
# ------------------------------------------------------------------ STAGE 4: Rosenthal's potential
def potential(roads, routes, counts):
    """Sum over roads of (time for the 1st driver + 2nd driver + ... + last driver)."""
    loads = road_loads(routes, counts)
    return sum(sum(road_time(roads, r, i) for i in range(1, loads.get(r, 0) + 1)) for r in roads)
```

For each road it adds the time the 1st, 2nd, ... last driver would take on it. **Test:** with 10 and 10 the potential is 610 (55 + 250 + 250 + 55); with 11 and 9 it is 611. Moving one driver from 11/9 to 10/10 saves him 1 minute (36 to 35), and the potential falls by exactly 1.

> **Hinglish:** Har road ke liye woh 1st, 2nd, ... aakhri driver ka time jodta hai. **Test:** 10 aur 10 par potential 610 hai (55 + 250 + 250 + 55); 11 aur 9 par 611. Ek driver ko 11/9 se 10/10 karne par uske 1 minute bachte hain (36 se 35), aur potential theek 1 ghatta hai.

### 14.6 Stage 5: one driver at a time
*14.6 Stage 5: ek baar mein ek driver*

```python
# ------------------------------------------------------------------ STAGE 5: one driver at a time
def one_better_move(roads, routes, counts):
    """Return new counts if ONE driver can switch to a strictly faster route, else None."""
    now = route_times(roads, routes, counts)
    for frm in routes:
        if counts[frm] == 0:
            continue
        for to in routes:
            if to == frm:
                continue
            trial = dict(counts)
            trial[frm] -= 1
            trial[to] += 1
            if route_times(roads, routes, trial)[to] < now[frm] - 1e-9:
                return trial, frm, to
    return None


def find_equilibrium(roads, routes, drivers, show=False):
    names = list(routes)
    counts = {}
    for i, r in enumerate(names):            # spread the drivers as evenly as possible
        counts[r] = drivers // len(names) + (1 if i < drivers % len(names) else 0)
    moves = 0
    while True:
        step = one_better_move(roads, routes, counts)
        if step is None:
            return counts, moves
        new, frm, to = step
        before, after = potential(roads, routes, counts), potential(roads, routes, new)
        assert after < before, "the potential must fall at every move"
        moves += 1
        if show:
            print(f"   move {moves:2d}: one driver {frm} -> {to}"
                  f"   potential {before:g} -> {after:g}")
        counts = new


def settle(roads, drivers):
    """Average travel time after the drivers have settled."""
    routes = all_routes(roads)
    counts, _ = find_equilibrium(roads, routes, drivers)
    return average_time(roads, routes, counts)


def spring_formula(c, full, fixed, no_shortcut):
    """Tent formula: L0 = 0, W/k = full, b = fixed, link length a = c (all in minutes)."""
    if c <= fixed - full:                       # case (i): everybody uses the shortcut
        return no_shortcut + 1.5 * full + c - fixed
    if c <= fixed - full / 2:                   # case (ii): some drivers use it
        return no_shortcut + fixed - full / 2 - c
    return no_shortcut                          # case (iii): nobody uses it


def report(title, roads, drivers, show=False):
    routes = all_routes(roads)
    counts, moves = find_equilibrium(roads, routes, drivers, show)
    times = route_times(roads, routes, counts)
    print(f"{title}: {moves} moves")
    for r in routes:
        print(f"   {r:8s} {counts[r]:5d} drivers   {times[r]:6.2f} min")
    avg = average_time(roads, routes, counts)
    print(f"   average {avg:.2f} min")
    return avg
```

`one_better_move` looks for ONE driver who would be strictly faster on another route, counting the fact that he himself adds to the new route's traffic. `find_equilibrium` starts with the drivers spread evenly and keeps making such moves until none is left. The `assert` line stops the program if the potential ever fails to fall: it never does. `settle` returns just the final average; `spring_formula` is the tent formula of chapter 3 written for roads; `report` prints a neat table.

> **Hinglish:** `one_better_move` EK aisa driver dhoondhta hai jo doosre raste par strictly tez hoga, yeh bhi ginte hue ki woh khud naye raste ka traffic badhayega. `find_equilibrium` drivers ko barabar baant kar shuru karta hai aur aise moves karta rehta hai jab tak koi na bache. `assert` line program rok deti hai agar potential kabhi na ghate: aisa kabhi nahi hota. `settle` sirf aakhri average deta hai; `spring_formula` chapter 3 ka tent formula roads ke liye hai; `report` saaf table print karta hai.

### 14.7 Stage 6: the experiments
*14.7 Stage 6: experiments*

```python
# ------------------------------------------------------------------ STAGE 6: experiments
if __name__ == "__main__":
    print("1. CLASSROOM GAME: 20 drivers, 1 min per driver, fixed roads 25 min")
    game = report(" without shortcut", make_roads(1, 25), 20)
    shortcut = {"P-Q": ("fixed", 0)}
    report(" with free shortcut P-Q", make_roads(1, 25, shortcut), 20, show=True)

    print("\n2. TEXTBOOK CHECK: 4,000 cars, T/100 min, fixed roads 45 min")
    report(" without shortcut", make_roads(0.01, 45), 4000)
    report(" with free shortcut P-Q", make_roads(0.01, 45, {"P-Q": ("fixed", 0)}), 4000)

    print("\n3. TEST EACH POSSIBLE NEW ROAD (classroom game)")
    for link in ("P-Q", "Q-P"):
        new_avg = settle(make_roads(1, 25, {link: ("fixed", 0)}), 20)
        if new_avg > game + 1e-9:
            verdict = "HURTS"
        elif new_avg < game - 1e-9:
            verdict = "HELPS"
        else:
            verdict = "no change"
        print(f"   add {link} (0 min): average {game:.2f} -> {new_avg:.2f} min  {verdict}")

    print("\n4. A SHORTCUT THAT TAKES c MINUTES, compared with the spring formula")
    print("   (2,000 drivers at 0.01 min each: same totals as the game, smoother changes)")
    print("    c   20 drivers   2,000 drivers   spring formula")
    sweep = []
    for c in range(0, 21):
        small = settle(make_roads(1, 25, {"P-Q": ("fixed", c)}), 20)
        big = settle(make_roads(0.01, 25, {"P-Q": ("fixed", c)}), 2000)
        formula = spring_formula(c, full=20, fixed=25, no_shortcut=35)
        sweep.append((c, small, big, formula))
        print(f"   {c:2d}     {small:6.2f}       {big:6.2f}          {formula:6.2f}")
    try:
        import matplotlib.pyplot as plt
        cs, sm, bg, fm = zip(*sweep)
        plt.figure(figsize=(7, 4))
        plt.plot(cs, fm, "-", color="#1F3A68", label="spring formula")
        plt.plot(cs, bg, "o", ms=5, color="#1F3A68", label="program, 2,000 drivers")
        plt.plot(cs, sm, "x", ms=6, color="#B03A2E", label="program, 20 drivers")
        plt.axhline(35, ls=":", color="grey", label="no shortcut (35 min)")
        plt.xlabel("time on the shortcut P-Q, c (min)")
        plt.ylabel("average travel time (min)")
        plt.legend(fontsize=8)
        plt.title("When does a shortcut make everyone slower?")
        plt.tight_layout()
        plt.savefig("shortcut_sweep.png", dpi=150)
        print("\n   graph saved as shortcut_sweep.png")
    except ImportError:
        print("\n   (install matplotlib to draw the graph: pip install matplotlib)")
```

Run the whole file (it takes about half a minute because of part 4). This is the output you should get:

> **Hinglish:** Poori file chalao (part 4 ki wajah se lagbhag aadha minute lagta hai). Tumhe yeh output milna chahiye:

```text
1. CLASSROOM GAME: 20 drivers, 1 min per driver, fixed roads 25 min
 without shortcut: 0 moves
   S-P-E       10 drivers    35.00 min
   S-Q-E       10 drivers    35.00 min
   average 35.00 min
   move  1: one driver S-P-E -> S-P-Q-E   potential 521 -> 510
   move  2: one driver S-P-E -> S-P-Q-E   potential 510 -> 500
   move  3: one driver S-P-E -> S-P-Q-E   potential 500 -> 491
   move  4: one driver S-P-E -> S-P-Q-E   potential 491 -> 483
   move  5: one driver S-P-E -> S-P-Q-E   potential 483 -> 476
   move  6: one driver S-P-E -> S-P-Q-E   potential 476 -> 470
   move  7: one driver S-P-E -> S-P-Q-E   potential 470 -> 465
   move  8: one driver S-Q-E -> S-P-E   potential 465 -> 460
   move  9: one driver S-P-E -> S-P-Q-E   potential 460 -> 455
   move 10: one driver S-Q-E -> S-P-E   potential 455 -> 451
   move 11: one driver S-P-E -> S-P-Q-E   potential 451 -> 446
   move 12: one driver S-Q-E -> S-P-E   potential 446 -> 443
   move 13: one driver S-P-E -> S-P-Q-E   potential 443 -> 438
   move 14: one driver S-Q-E -> S-P-E   potential 438 -> 436
   move 15: one driver S-P-E -> S-P-Q-E   potential 436 -> 431
   move 16: one driver S-Q-E -> S-P-E   potential 431 -> 430
   move 17: one driver S-P-E -> S-P-Q-E   potential 430 -> 425
   move 18: one driver S-Q-E -> S-P-Q-E   potential 425 -> 420
 with free shortcut P-Q: 18 moves
   S-P-E        0 drivers    45.00 min
   S-P-Q-E     20 drivers    40.00 min
   S-Q-E        0 drivers    45.00 min
   average 40.00 min

2. TEXTBOOK CHECK: 4,000 cars, T/100 min, fixed roads 45 min
 without shortcut: 0 moves
   S-P-E     2000 drivers    65.00 min
   S-Q-E     2000 drivers    65.00 min
   average 65.00 min
 with free shortcut P-Q: 3999 moves
   S-P-E        0 drivers    85.00 min
   S-P-Q-E   4000 drivers    80.00 min
   S-Q-E        0 drivers    85.00 min
   average 80.00 min
```

```text
3. TEST EACH POSSIBLE NEW ROAD (classroom game)
   add P-Q (0 min): average 35.00 -> 40.00 min  HURTS
   add Q-P (0 min): average 35.00 -> 35.00 min  no change

4. A SHORTCUT THAT TAKES c MINUTES, compared with the spring formula
   (2,000 drivers at 0.01 min each: same totals as the game, smoother changes)
    c   20 drivers   2,000 drivers   spring formula
    0      40.00        40.00           40.00
    1      41.00        41.00           41.00
    2      42.00        42.00           42.00
    3      43.00        43.00           43.00
    4      44.00        44.00           44.00
    5      43.10        44.98           45.00
    6      42.20        43.98           44.00
    7      41.30        42.98           43.00
    8      40.40        41.98           42.00
    9      39.50        40.98           41.00
   10      38.60        39.99           40.00
   11      38.35        38.99           39.00
   12      38.00        38.00           38.00
   13      37.00        37.00           37.00
   14      36.00        36.00           36.00
   15      35.00        35.00           35.00
   16      35.00        35.00           35.00
   17      35.00        35.00           35.00
   18      35.00        35.00           35.00
   19      35.00        35.00           35.00
   20      35.00        35.00           35.00

   graph saved as shortcut_sweep.png
```

### 14.8 What the output means
*14.8 Output ka matlab*

- **Part 1:** without the shortcut the drivers are already settled (0 moves) at 35 minutes. With it, 18 single moves take everybody to zigzag at 40 minutes, and the potential falls at every move (521 down to 420).  
   ***Part 1:** bina shortcut drivers pehle se settled hain (0 moves) 35 minute par. Shortcut ke saath 18 single moves sabko zigzag par 40 minute pe le jaate hain, aur har move par potential ghatta hai (521 se 420 tak).*
- **Part 2:** the program reproduces the textbook: 65 minutes, then 80 with the shortcut; a lone switcher would need 85.  
   ***Part 2:** program textbook dohraata hai: 65 minute, phir shortcut ke saath 80; akela badalne wala 85 lega.*
- **Part 3:** a free road P to Q HURTS (35 to 40). A free road Q to P changes nothing: its route S-Q-P-E takes 50 minutes, so nobody uses it. Not every new road matters.  
   ***Part 3:** free road P se Q NUKSAAN karta hai (35 se 40). Free road Q se P kuch nahi badalta: uska rasta S-Q-P-E 50 minute leta hai, toh koi use nahi karta. Har naya road farak nahi daalta.*
- **Part 4:** with 2,000 drivers the program agrees with the spring formula within 0.02 minutes for every shortcut time c. The shortcut hurts whenever c is below 15 minutes, worst at c = 5 (45 minutes).  
   ***Part 4:** 2,000 drivers ke saath program har shortcut time c par spring formula se 0.02 minute ke andar milta hai. Shortcut tab nuksaan karta hai jab c 15 minute se kam ho, sabse bura c = 5 par (45 minute).*
- **With only 20 drivers**, for c between 5 and 11 the program settles a little lower (for example 43.1 instead of 45 at c = 5). Each driver changes a road's time by a whole minute, so several different settled states exist and the program stops at one of them. With many drivers this effect disappears. This is a real insight about small groups, not an error.  
   ***Sirf 20 drivers ke saath**, c 5 se 11 ke beech program thoda neeche settle hota hai (jaise c = 5 par 45 ki jagah 43.1). Har driver road ka time poore ek minute se badalta hai, isliye kai alag settled states hote hain aur program unmein se ek par rukta hai. Bahut drivers ke saath yeh asar gayab ho jaata hai. Yeh chhote groups ke baare mein ek asli samajh hai, galti nahi.*

![Figure 9. Average travel time against the shortcut's time c, computed by the program (points) and by the spring formula (line). Computed results of the model, not measured data.](figs/shortcut_sweep.png)

*Figure 9. Average travel time against the shortcut's time c, computed by the program (points) and by the spring formula (line). Computed results of the model, not measured data.*

*Figure 9. Shortcut ke time c ke against average travel time, program (points) aur spring formula (line) se nikala gaya. Model ke computed results, measured data nahi.*

> **TIP:** Experiments to try (we ran them): with 20 drivers, a free shortcut HURTS only when the fixed roads take between 10 and 30 minutes. Fixed 12 gives 22 to 24 minutes; fixed 30 gives 40 and 40 (no change); fixed 35 gives 45 to 40 (the shortcut HELPS); fixed 8 changes nothing. A direct road S-E of 50 minutes is never used.
>
> *Try karne wale experiments (humne chalaaye): 20 drivers ke saath free shortcut tabhi NUKSAAN karta hai jab fixed roads 10 se 30 minute ke beech hon. Fixed 12 par 22 se 24 minute; fixed 30 par 40 aur 40 (koi badlaav nahi); fixed 35 par 45 se 40 (shortcut MADAD karta hai); fixed 8 par kuch nahi badalta. 50 minute ka seedha road S-E kabhi use nahi hota.*

## 15. The slider simulator (for the stall)
*15. Slider simulator (stall ke liye)*

![Figure 10. The simulator: the network before and after (left), the predicted tent with the current b as a red dot (top right), and the forces in every part (bottom right).](figs/sim_b21.png)

*Figure 10. The simulator: the network before and after (left), the predicted tent with the current b as a red dot (top right), and the forces in every part (bottom right).*

*Figure 10. Simulator: network pehle aur baad (left), predicted tent jismein abhi ka b laal dot hai (upar right), aur har part ki force (neeche right).*

1. Copy Programs/viparet_simulator.py to the laptop. Install matplotlib and numpy (chapter 14.1).  
   *Programs/viparet_simulator.py laptop par copy karo. matplotlib aur numpy install karo (chapter 14.1).*
2. Run `python viparet_simulator.py`. A window opens. Drag the sliders with the mouse.  
   *`python viparet_simulator.py` chalao. Ek window khulegi. Mouse se sliders khiskao.*
3. **string length b:** watch the red dot move along the tent; the drawing shows strings going slack or tight.  
   ***string length b:** laal dot ko tent par chalte dekho; drawing dikhati hai strings dheeli ya tight ho rahi hain.*
4. **weight, k, L0, a:** the whole tent moves and changes height (peak = W/(2k)).  
   ***weight, k, L0, a:** poora tent khisakta hai aur oonchai badalti hai (peak = W/(2k)).*
5. **initial tension F0:** the tent slides left; if F0 reaches W/2 a warning appears.  
   ***initial tension F0:** tent left khisakta hai; F0, W/2 tak pahunche toh warning aati hai.*
6. **joint mass:** adds rings, tabs and half-springs; the peak gets a short flat top, like the spreadsheet.  
   ***joint mass:** rings, tabs aur aadhe springs jodta hai; peak par chhota flat top banta hai, spreadsheet jaisa.*
7. Set the sliders to YOUR measured k, L0eff, a, weight and joint mass to show your own prediction. Reset returns to the planned values.  
   *Apne measured k, L0eff, a, weight aur joint mass par sliders set karo taaki tumhari apni prediction dikhe. Reset planned values par wapas le jaata hai.*
8. To save a picture for the poster: `python viparet_simulator.py --save pic.png --b 19 --m 150`  
   *Poster ke liye picture save karne ke liye: `python viparet_simulator.py --save pic.png --b 19 --m 150`*

**Stall demo with the simulator (60 seconds):** 'This is our model on the computer. When b is short, the link is loose and nothing happens. As b grows, the weight rises more and more after the pin is pulled, up to this peak. Then the safety strings were already loose, everybody used the shortcut, and the rise shrinks. Past here the weight drops: the shortcut was really helping. Now compare with our real measurements on the poster.'

> **Hinglish:** **Simulator ke saath stall demo (60 second):** 'Yeh computer par hamara model hai. Jab b chhota hai, link dheela hai aur kuch nahi hota. b badhne par, pin kheenchne ke baad weight zyada se zyada uthta hai, is peak tak. Phir safety strings pehle se dheeli thi, sab shortcut use kar rahe the, aur rise ghatta hai. Yahan ke baad weight girta hai: shortcut sach mein madad kar raha tha. Ab poster par hamare asli measurements se milao.'

> **IMPORTANT:** The simulator is a teaching tool built from the same equations. It is not data. Always say 'the model predicts', never 'we measured', when you show it.
>
> *Simulator unhi equations se bana ek teaching tool hai. Yeh data nahi hai. Dikhate samay hamesha 'model predict karta hai' bolo, kabhi 'humne measure kiya' nahi.*

## 16. The spreadsheet, sheet by sheet
*16. Spreadsheet, sheet by sheet*

Open Spreadsheet/VIPAREET_Data_and_Prediction.xlsx in Excel, or upload it to Google Drive and open it with Google Sheets. **Yellow cells: you type. Green cells: calculated; never type in them.** Keep a copy of the empty file.

> **Hinglish:** Spreadsheet/VIPAREET_Data_and_Prediction.xlsx ko Excel mein kholo, ya Google Drive par upload karke Google Sheets se kholo. **Peeli cells: tum type karo. Hari cells: calculate hoti hain; inmein kabhi type mat karo.** Khaali file ki ek copy rakh lo.

| Sheet | You type | It gives you | Hinglish |
|---|---|---|---|
| 1 Calibration | spring and ring masses, H0, pointer readings for 20-250 g, the re-reading, unloaded length | k, L0eff, F0, largest misfit, 'returns?' check, matched-pair check, graphs | k, L0eff, F0, sabse bada misfit, 'returns?' aur matched-pair check, graphs |
| 2 Prediction | a, W1, W2, ring E, tab, pointer, space to tray, hanger height | joint weights, lower edge, flat top, peak, upper edge, where lines should cross, b range to make, tray check, tent table and graph | joint weights, edges, peak, b ki range, tray check, tent table aur graph |
| 3 Measure W1 / 4 Measure W2 | b on jig, b checked, 3 before and 3 after readings, optional override | rises, mean, +/-, predicted, difference, case, line fits, measured edges and peak, PASS / CHECK, graph | rise, mean, +/-, predicted, fark, case, line fits, measured edges, PASS / CHECK, graph |
| 5 Route game | per-driver and fixed minutes, shortcut open (1/0), three counts per round | times, average, theory, checks, graph | times, average, theory, checks, graph |

### 16.1 How the line fits work
*16.1 Line fits kaise kaam karte hain*

The sheet finds the straight line rise = m x b + c that passes closest to your points (least squares), separately for the rising side (case ii points, rise above 0.2 cm) and the falling side (case i points). Where the rising line meets zero is your measured lower edge; where the falling line meets zero, the upper edge; where the two lines cross, the peak. The slopes should be close to +1 and -1. Type R, F or X in 'override' only if a point is clearly on the wrong side (write why in the logbook).

> **Hinglish:** Sheet woh seedhi line rise = m x b + c dhoondhti hai jo tumhare points ke sabse paas se guzre (least squares), rising side (case ii points, rise 0.2 cm se upar) aur falling side (case i points) ke liye alag-alag. Jahan rising line zero se milti hai woh tumhara measured lower edge hai; jahan falling line zero se milti hai, upper edge; jahan dono lines katti hain, peak. Slopes +1 aur -1 ke paas hone chahiye. 'override' mein R, F ya X tabhi likho jab koi point saaf galat side par ho (logbook mein wajah likho).

> **CHECK:** 'need 3 points' or 'need 2 points' means you have not typed enough readings yet. A #DIV/0! or #VALUE! usually means text was typed in a number cell: retype it as a plain number.
>
> *'need 3 points' ya 'need 2 points' matlab abhi kaafi readings type nahi ki. #DIV/0! ya #VALUE! ka matlab aksar hai ki number cell mein text type hua: use saade number ki tarah dobara type karo.*

## 17. Reading and judging your results
*17. Apne results padhna aur parakhna*

### 17.1 The spring results
*17.1 Spring results*

1. Open sheet 3. Look at the graph: your measured points (with their +/- spread) on top of the predicted tent.  
   *Sheet 3 kholo. Graph dekho: tumhare measured points (unke +/- spread ke saath) predicted tent ke upar.*
2. Read the RESULT box: measured and predicted lower edge, upper edge, where the lines cross, and the rise there, each with PASS (within 1 cm) or CHECK.  
   *RESULT box padho: measured aur predicted lower edge, upper edge, lines kahan katti hain, aur wahan ka rise, har ek ke saath PASS (1 cm ke andar) ya CHECK.*
3. Look at the two slopes: close to +1 and -1 means the shape matches the model.  
   *Dono slopes dekho: +1 aur -1 ke paas matlab shape model se milta hai.*
4. Do the same for sheet 4 (150 g). The 150 g tent should be smaller and further left. Does it move as predicted?  
   *Sheet 4 (150 g) ke liye bhi yahi karo. 150 g ka tent chhota aur zyada left hona chahiye. Kya woh prediction jaisa khisakta hai?*
5. Write a results card in the logbook: the numbers, PASS/CHECK, and one sentence on what they mean.  
   *Logbook mein results card likho: numbers, PASS/CHECK, aur ek line ki inka matlab kya hai.*

| You see | It means | What to say or do |
|---|---|---|
| All PASS, slopes near +1 and -1 | the model predicted the real springs | 'Our equations predicted the edges and the peak within 1 cm before we measured.' |
| Shape right, whole tent shifted 1-2 cm | a length is off (L0eff, a or b) or initial tension changed | re-measure a and b checked; recalibrate one spring; report both results |
| Peak lower than predicted | springs not matched, or friction | check the matched-pair numbers; mention the size from chapter 4 |
| Points scattered (big +/-) | not waiting long enough, or touching parts | repeat those b values more carefully |
| A CHECK you cannot explain | something you do not yet understand | say so honestly and show what you tested; this is still science |

> **IMPORTANT:** If your result does not match, do NOT change the prediction or leave points out to make it match. Report it, show your checks, and explain the most likely cause. Judges reward honest analysis.
>
> *Agar result match na kare, toh prediction mat badlo aur points mat hatao taaki match ho jaaye. Report karo, apne checks dikhao, aur sabse sambhav wajah samjhao. Judges imaandar analysis ko reward karte hain.*

### 17.2 The game and the program
*17.2 Game aur program*

- Game: the average with the shortcut open (rounds 5-10) compared with 35 and 40. Say how many players ended on zigzag, and quote 2-3 things players said.  
   *Game: shortcut khule rounds (5-10) ka average, 35 aur 40 se compare. Batao kitne players zigzag par khatam hue, aur players ki 2-3 baatein quote karo.*
- Program: it reproduces 65/80 and 35/40, and its shortcut-time curve matches the spring formula. Two methods, one answer: that is the modelling result.  
   *Program: yeh 65/80 aur 35/40 dohraata hai, aur iska shortcut-time curve spring formula se milta hai. Do tareeke, ek jawaab: yahi modelling ka result hai.*
- Final conclusion (careful wording): 'Extra capacity can make a network worse when users choose selfishly, and simple models can predict when. New links should be modelled before they are built.'  
   *Aakhri nishkarsh (dhyaan se shabd): 'Jab users selfish choose karte hain toh extra capacity network ko bura bana sakti hai, aur simple models bata sakte hain ki kab. Naye links banane se pehle unka model banana chahiye.'*

## 18. The exhibition stall
*18. Exhibition stall*

![Figure 11. A stall layout (top view) that fits a 48 x 36 inch table.](figs/fig_stall.png)

*Figure 11. A stall layout (top view) that fits a 48 x 36 inch table.*

*Figure 11. Stall layout (upar se), 48 x 36 inch table mein fit.*

### 18.1 Poster
*18.1 Poster*

1. Open Poster/Poster_Layout.pdf. It has three panels at real size for a 48 x 36 inch tri-fold board: left 12 x 36, centre 24 x 36, right 12 x 36 inches.  
   *Poster/Poster_Layout.pdf kholo. Ismein 48 x 36 inch tri-fold board ke liye asli size ke teen panels hain: left 12 x 36, centre 24 x 36, right 12 x 36 inch.*
2. Fill the yellow boxes with YOUR graphs from the spreadsheet (right-click a chart > copy, paste into the PDF editor or print and glue) and your own results table.  
   *Peele boxes mein spreadsheet se APNE graphs daalo (chart par right-click > copy, PDF editor mein paste ya print karke chipkao) aur apni results table.*
3. Fill the team line (Team ID, school, names). Rewrite any sentence you would not say yourself.  
   *Team line bharo (Team ID, school, naam). Jo line tum khud na bolo, use apne shabdon mein likho.*
4. Print at a print shop (flex or paper) or on three chart papers. Check: title and sub-theme EXACTLY as registered.  
   *Print shop se print karao (flex ya paper) ya teen chart papers par. Check: title aur sub-theme BILKUL registered jaise.*

### 18.2 Setting up on the day
*18.2 Us din setup*

1. Arrive early. Put the poster board at the back of the table and the rig in the centre, the board facing the visitors.  
   *Jaldi pahuncho. Poster board table ke peeche aur rig beech mein rakho, board visitors ki taraf.*
2. Assemble the network with your DEMO string pair (choose a b near your measured peak for the biggest rise). Do 3 practice releases.  
   *Apni DEMO string pair ke saath network jodo (sabse bade rise ke liye measured peak ke paas ka b chuno). 3 practice releases karo.*
3. Laptop: open the simulator, the spreadsheet and the program output. Charge everything.  
   *Laptop: simulator, spreadsheet aur program output khol ke rakho. Sab charge karo.*
4. Lay out the game map with the car tokens, the logbook, the signed prediction and the spare parts box.  
   *Game map car tokens ke saath, logbook, signed prediction aur spare parts box rakho.*
5. Keep the backup video (a clean release filmed at the school) ready on the phone.  
   *Backup video (school mein film kiya ek saaf release) phone par taiyaar rakho.*

### 18.3 The live demo (90 seconds)
*18.3 Live demo (90 second)*

1. Point to the springs: 'Two springs in a line carry this weight. These two strings are loose. Guess: when I pull this pin, will the weight go up or down?' Let the visitor guess.  
   *Springs dikhao: 'Do springs ek line mein yeh weight utha rahe hain. Yeh do strings dheeli hain. Andaaza lagao: main yeh pin kheenchun toh weight upar jaayega ya neeche?' Visitor ko guess karne do.*
2. Read the pointer aloud, pull the pin, wait, read again: 'It ROSE by ... cm.'  
   *Pointer zor se padho, pin kheencho, ruko, phir padho: 'Yeh ... cm UPAR utha.'*
3. Explain: 'Before, each spring held the whole weight. Now the weight hangs on two paths side by side, each spring holds half and stretches half as much.'  
   *Samjhao: 'Pehle har spring poora weight utha raha tha. Ab weight do raston par side by side latakta hai, har spring aadha uthata hai aur aadha khinchta hai.'*
4. Connect: 'The pin is a shortcut road. Closing it made everyone faster. We predicted exactly when this happens before measuring, and here is the proof.' Show the signed prediction and the graph.  
   *Jodo: 'Pin ek shortcut road hai. Use band karne se sab tez ho gaye. Humne measure karne se pehle predict kiya tha ki yeh kab hota hai, aur yeh saboot hai.' Signed prediction aur graph dikhao.*
5. Reset while you talk (lift, pin in, lower).  
   *Baat karte hue reset karo (uthao, pin lagao, neeche karo).*

### 18.4 Ready-made explanations
*18.4 Taiyaar explanations*

#### 30 seconds (for any visitor)
*30 second (kisi bhi visitor ke liye)*

'Can a new road make everyone slower? Yes: if every driver chooses only for himself, they can all crowd onto the new shortcut and everyone takes longer. This is the Braess paradox. Our springs show it: when I pull this pin, a support is removed, but the weight goes UP. We predicted when this happens with our own equations, and our measurements test it.'

> **Hinglish:** 'Kya naya road sabko slow kar sakta hai? Haan: agar har driver sirf apne liye choose kare, toh sab naye shortcut par bhid laga sakte hain aur sabko zyada time lagta hai. Ise Braess paradox kehte hain. Hamare springs yahi dikhate hain: jab main yeh pin kheenchta hoon, ek support hat jaata hai, lekin weight UPAR jaata hai. Humne apni equations se predict kiya ki yeh kab hota hai, aur hamare measurements use test karte hain.'

#### 2 minutes (for a judge)
*2 minute (judge ke liye)*

'Our question: when can adding a road make every driver slower, and can we predict it exactly? Braess showed it in 1968 with this network: 65 minutes without the shortcut, 80 with it. We model roads with springs and strings: a spring is a road that slows with traffic, a string a fixed-time road, the depth of the weight is the travel time. We derived, for real springs, a tent-shaped prediction of the rise against the safety-string length, including initial tension and the weights of the rings. We calibrated our springs, signed the prediction, then measured. [Show the graph and PASS/CHECK.] Second, 20 classmates played the route game: theory 35 then 40 minutes; we saw [...]. Third, our Python program moves one driver at a time; it always stops because Rosenthal's potential falls, and its results match the spring formula. Conclusion: new links should be modelled before they are built.'

> **Hinglish:** 'Hamara sawaal: kab ek road jodna har driver ko slow kar sakta hai, aur kya hum ise theek predict kar sakte hain? Braess ne 1968 mein is network se dikhaya: bina shortcut 65 minute, shortcut ke saath 80. Hum roads ko springs aur strings se model karte hain: spring woh road hai jo traffic se slow hoti hai, string fixed-time road, weight ki depth travel time hai. Humne asli springs ke liye tent jaisi prediction derive ki, rise vs safety-string length, initial tension aur rings ke weight ke saath. Springs calibrate kiye, prediction sign karwaayi, phir measure kiya. [Graph aur PASS/CHECK dikhao.] Doosra, 20 classmates ne route game khela: theory 35 phir 40 minute; humne dekha [...]. Teesra, hamara Python program ek baar mein ek driver move karta hai; Rosenthal ka potential ghatne ki wajah se hamesha rukta hai, aur iske results spring formula se milte hain. Nishkarsh: naye links banane se pehle unka model banana chahiye.'

#### 5 minutes (a judge with time)
*5 minute (jab judge ke paas samay ho)*

- Add the derivation on the poster: after release W/2 per path; the three cases; the 15 = 80 - 65 check.  
   *Poster par derivation jodo: release ke baad har raste par W/2; teen cases; 15 = 80 - 65 check.*
- Show calibration: the straight-line graph, k and L0eff, why bearing points and H0 matter.  
   *Calibration dikhao: seedhi line graph, k aur L0eff, bearing points aur H0 kyun zaroori hain.*
- Show the error table (chapter 4) and how big each effect is.  
   *Error table (chapter 4) dikhao aur har asar kitna bada hai.*
- Run the simulator: move b across the tent; then the program's shortcut-time sweep with 20 and 2,000 drivers.  
   *Simulator chalao: b ko tent par khiskao; phir program ka shortcut-time sweep 20 aur 2,000 drivers ke saath.*
- End with limits and real-world meaning (chapter 1.7 note).  
   *Limits aur asli duniya ke matlab ke saath khatam karo (chapter 1.7 ka note).*

### 18.5 What the judges score, and how you show it
*18.5 Judges kya score karte hain, aur tum kaise dikhaoge*

| Criterion (weight) | What to show | Hinglish |
|---|---|---|
| Creativity and imagination (20%) | the surprising live demo; three linked investigations; the road-spring analogy | hairaan karne wala demo; teen jude investigations; road-spring analogy |
| Originality and innovativeness (15%) | your own real-spring derivation with initial tension and joint weights; prediction signed before measuring; your game | apni real-spring derivation; measure se pehle signed prediction; apna game |
| Scientific thought (15%) | model, predict, test; error table; PASS/CHECK; honest limits | model, predict, test; error table; PASS/CHECK; imaandar limits |
| Technical skill (15%) | neat rig, printed parts, calibration graphs, the program and simulator | saaf rig, printed parts, calibration graphs, program aur simulator |
| Educational value and use (15%) | teaching tool for schools; planning lesson: model before building | schools ke liye teaching tool; planning ka sabak: banane se pehle model |
| Economics, portability (10%) | about Rs 2,000, reusable parts, fits one table, no mains power for the rig | lagbhag Rs 2,000, dobara use hone wale parts, ek table par fit, rig ko bijli nahi chahiye |
| Presentation (10%) | clear poster, 30 s / 2 min / 5 min scripts, both students explain | saaf poster, 30 s / 2 min / 5 min scripts, dono students samjhaate hain |

## 19. Judges' questions and strong answers
*19. Judges ke sawaal aur mazboot jawaab*

Practise these aloud with a teacher playing a strict judge. Answer in your own words; these are guides, not scripts to memorise.

> **Hinglish:** Inhe ek teacher ke saath zor se practise karo jo sakht judge bane. Apne shabdon mein jawaab do; yeh guide hain, rattne wali script nahi.

| Question | Strong answer (English) | Mazboot jawaab (Hinglish) |
|---|---|---|
| Isn't this a famous demo? What is yours? | The paradox (1968) and the ideal-spring version (1991) are known; we say so. Ours: the derivation for real springs with initial tension and joint weights, a prediction signed before measuring, the measured tent, the classroom game and the program. | Paradox (1968) aur ideal-spring version (1991) pehle se pata hain; hum yeh maante hain. Hamara: real springs ke liye derivation, measure se pehle signed prediction, measured tent, classroom game aur program. |
| Why does the weight rise? | Before: springs in a line, each carries W. After: two paths side by side, each spring carries W/2 and stretches half as much, so they shorten more than the strings add. | Pehle: springs line mein, har ek W uthata hai. Baad mein: do raste side by side, har spring W/2 aur aadha khinchta hai, isliye woh utna chhota hota hai jitna strings nahi jodti. |
| Why is the analogy exact? | At every joint force in = force out, like cars in = cars out; and every used path between two points has the same length, like equal travel times on used routes (Cohen and Horowitz). | Har jod par aane wali force = jaane wali, jaise aane wali cars = jaane wali; aur do points ke beech har use hone wale raste ki lambai barabar, jaise use hone wale raston par barabar time (Cohen aur Horowitz). |
| Why a tent? | Three cases: link slack (no change), all strings tight (rise grows 1 cm per cm), safety strings slack (rise falls 1 cm per cm). | Teen cases: link dheela (koi badlaav nahi), sab strings tight (rise 1 cm per cm badhta hai), safety strings dheeli (rise 1 cm per cm ghatta hai). |
| How accurate are your readings? | About 0.5 mm per reading; the pointer almost touches the rule, so no parallax; three repeats; we show the spread. | Har reading lagbhag 0.5 mm; pointer rule ko lagbhag chhoota hai, toh parallax nahi; teen repeats; spread dikhate hain. |
| Why count a few grams of rings? | They move the upper edge about 0.75 cm, most of our 1 cm tolerance. | Woh upper edge ko lagbhag 0.75 cm khiskaate hain, hamare 1 cm tolerance ka zyada hissa. |
| What is initial tension? | Coils pressed together need a starting force F0 before stretching. We use L0eff = L0 - F0/k, valid while every spring carries more than F0. | Dabi coils ko khinchne se pehle shuruaati force F0 chahiye. Hum L0eff = L0 - F0/k use karte hain, jab tak har spring F0 se zyada uthaye. |
| What is a Nash equilibrium? | A state where no one can do better by changing only his own choice. | Aisi sthiti jahan koi sirf apni choice badal kar behtar nahi kar sakta. |
| Why must your program stop? | Each improving move lowers Rosenthal's potential by the time saved; it cannot fall forever. | Har sudhaar wala move Rosenthal ka potential bachaye time jitna ghatata hai; yeh hamesha nahi ghat sakta. |
| Why do 20 and 2,000 drivers differ? | With 20, one driver changes a road by a whole minute, so several settled states exist. With many, the steps are tiny and the formula is reached. | 20 mein ek driver road ko poore minute se badalta hai, isliye kai settled states hote hain. Bahut drivers mein kadam chhote hain aur formula mil jaata hai. |
| Does this happen in real cities? | Some reported cases are anecdotes (New York, 1990). A computer study of Boston, London and New York (2008) found streets whose closure would cut total time. It also appears in power-grid studies. | Kuch bataye gaye cases sirf kisse hain (New York, 1990). Boston, London aur New York ki computer study (2008) ne aisi streets paayi jinhe band karne se total time ghatta. Power-grid studies mein bhi dikhta hai. |
| So should we stop building roads? | No. Real delays are not exactly proportional to traffic and demand changes. Our point: model new links before building them. | Nahi. Asli delays traffic ke bilkul proportional nahi hote aur demand badalti hai. Hamari baat: naye links banane se pehle model karo. |
| How is this useful? | A low-cost teaching kit that makes a deep idea visible, and a habit of predicting before building. | Kam kharch wala teaching kit jo gehri baat dikhata hai, aur banane se pehle predict karne ki aadat. |
| What did each of you do? | Say exactly: who built, calibrated, measured, coded, ran the game, analysed. | Theek batao: kisne banaya, calibrate kiya, measure kiya, code kiya, game chalaya, analyse kiya. |
| Did you use AI? | Answer truthfully: for example, 'we used an AI assistant for planning and explanations; we built, measured, typed the program and analysed the data ourselves.' | Sach bolo: jaise, 'humne planning aur explanations ke liye AI assistant use kiya; banaya, measure kiya, program type kiya aur data analyse khud kiya.' |
| What next? | Bigger networks; the electrical version with resistors and Zener diodes (low voltage); traffic counts on a real junction with permission. | Bade networks; resistors aur Zener diodes wala electrical version (low voltage); permission ke saath asli chauraahe par traffic counts. |

> **IMPORTANT:** If you do not know an answer, say 'We have not tested that yet; we think ... because ...'. Never invent a number at the stall.
>
> *Agar jawaab na pata ho, toh bolo 'Humne yeh abhi test nahi kiya; hamara andaaza hai ... kyunki ...'. Stall par kabhi koi number mat banao.*

## 20. School showcase, rules and packing
*20. School showcase, rules aur packing*

### 20.1 Show it at school first
*20.1 Pehle school mein dikhao*

1. Set up the full stall in a classroom one week before the regional round.  
   *Regional round se ek hafta pehle ek classroom mein poora stall lagao.*
2. Invite 3 teachers (one physics, one maths, one other) and some juniors. Each asks questions for 10 minutes.  
   *3 teachers (ek physics, ek maths, ek koi aur) aur kuch juniors ko bulao. Har ek 10 minute sawaal pooche.*
3. Write every question you could not answer well. Fix each one before the regional round.  
   *Har woh sawaal likho jiska achha jawaab nahi de paaye. Regional round se pehle har ek theek karo.*
4. Time your 2-minute talk with a stopwatch. Both students must give it.  
   *Stopwatch se 2-minute talk ka time lo. Dono students ko dena aana chahiye.*

### 20.2 Rules to remember
*20.2 Yaad rakhne wale rules*

- Title, sub-theme and team names stay exactly as registered.  
   *Title, sub-theme aur team ke naam bilkul registered jaise rahenge.*
- Use eco-friendly materials (wood, PLA, cotton, paper: yes).  
   *Eco-friendly materials use karo (lakdi, PLA, cotton, kaagaz: haan).*
- Each team is accompanied by a parent or guardian or the mentor teacher; if a student is a girl, the accompanying mentor must be a woman or a guardian must come (Circular Acad-69/2026).  
   *Har team ke saath parent ya guardian ya mentor teacher jaayega; agar student ladki hai, toh saath jaane wali mentor mahila ho ya guardian aaye (Circular Acad-69/2026).*
- The school must take parents' consent (NOC) before the event.  
   *Event se pehle school ko parents ki consent (NOC) leni hai.*
- Display size: earlier CBSE guidance gave about 36 inches deep, 48 inches wide and 5 feet high. Check the current instructions from your venue.  
   *Display size: pehle ki CBSE guidance mein lagbhag 36 inch gehraai, 48 inch chaudaai aur 5 feet oonchai thi. Apne venue ke current instructions check karo.*

### 20.3 Packing list
*20.3 Packing list*

| Pack | Check |
|---|---|
| Rig (stand with top bar, ruler, tray), wrapped in cloth | [ ] |
| Chosen springs A and B in labelled bags + 2 spare matched springs | [ ] |
| Rings, link tabs, 3 nails, thread, split-ring pliers | [ ] |
| Demo string pair + 3 other pairs + spare braid and glue | [ ] |
| Hanger with pointer, slotted masses (150 g and 200 g sets) | [ ] |
| Laptop + charger, files copied to a pen drive too | [ ] |
| Poster panels, tape, pins, scissors | [ ] |
| Game map, 20 car tokens, record sheets | [ ] |
| Logbook with the signed prediction, evidence notebook, printed results | [ ] |
| Phone with backup video, power bank, extension board | [ ] |

## 21. Troubleshooting
*21. Troubleshooting (dikkat aur hal)*

| Problem | Likely cause | Fix | Hinglish |
|---|---|---|---|
| The weight does not rise at all | b is too short (case iii) or too long | use a b inside the predicted range (sheet 2) | predicted range ka b lo |
| The rise is much smaller than predicted | springs touching each other or the strings; friction at rings | separate the parts; check nothing rubs | parts alag karo; kuch ragad na raha ho |
| The pin will not come out | holes too tight, tabs twisted | ream with 3.5 mm bit by hand; pull sideways, slowly | 3.5 mm bit se haath se saaf karo; side mein dheere kheencho |
| Readings jump between repeats | not waiting; weight swinging; draughts | wait 30 s after still; close fans and windows | shaant hone ke 30 s baad padho; pankhe aur khidkiyan band |
| A spring does not return to its length | overloaded or damaged | replace it with a spare and recalibrate | spare se badlo aur recalibrate karo |
| Knots slip | PE braid is slippery | double overhand loop + super glue; pre-stretch | double overhand loop + super glue; pre-stretch |
| Sheet shows #DIV/0! or 'need 3 points' | not enough readings, or text in a number cell | type more readings; retype numbers | aur readings type karo; numbers dobara type |
| Program window or graph does not appear | matplotlib missing | `python -m pip install matplotlib numpy` | matplotlib install karo |
| Game players talk or copy | rules not clear | repeat the rules; seat them apart; collect slips quickly | rules dohrao; door bithao; slips jaldi lo |
| The rig fails at the stall | transport damage | use spares; show the backup video and the simulator; explain honestly | spares lagao; backup video aur simulator dikhao; imaandari se batao |

## 22. Appendices
*22. Appendices*

### A. Formula sheet
*A. Formula sheet*

```python
Weight:                W = m x g            (m in kg, g = 9.81 m/s^2)
Spring:                length = L0eff + T/k,   L0eff = L0 - F0/k   (valid if T > F0)
After release:         depth = L0 + W/(2k) + b
Case (i)  b >= L0 + W/k + a:            before = 2(L0 + W/k) + a;   rise = (L0 + 1.5W/k + a) - b
Case (ii) L0 + W/(2k) + a <= b <= L0 + W/k + a:  before = 2b - a;  T = k(b - a - L0)
                                         link = 2T - W;  safety strings = W - T;  rise = b - (L0 + W/(2k) + a)
Case (iii) b <= L0 + W/(2k) + a:         rise = 0
Peak: rise W/(2k) at b = L0 + W/k + a
Road check: L0 = 0, W/k = 40, a = 0, b = 45  ->  rise = 15 = 80 - 65
Game: 10 + 25 = 35 (closed);  20 + 0 + 20 = 40 (open);  lone switcher 20 + 25 = 45
Shortcut time c (game): 40 + c (c <= 5);  50 - c (5 <= c <= 15);  35 (c >= 15)
Joint weights: see chapter 4.1
```

### B. Glossary
*B. Shabdkosh*

| Word | Meaning | Hinglish |
|---|---|---|
| Braess paradox | adding a road can make every driver slower | road jodne se har driver slow ho sakta hai |
| Nash equilibrium | no one gains by changing only his own choice | koi akela badal kar fayda nahi utha sakta |
| Hooke's law | extension is proportional to force: T = k x | khinchav force ke proportional: T = k x |
| Spring constant k | force per metre of stretch (N/m) | har metre khinchav ki force (N/m) |
| Natural length L0 | length with no force | bina force ki lambai |
| Initial tension F0 | force needed before a closed-coil spring starts to stretch | khinchna shuru hone se pehle ki force |
| Taut / slack | tight and straight / loose with zero force | tight aur seedhi / dheeli aur zero force |
| Series / parallel | in a line / side by side | ek line mein / side by side |
| Bearing point | where two parts touch and pass force | jahan do parts chhoote aur force dete hain |
| Calibration | measuring an instrument's behaviour before using it | use karne se pehle instrument ka behaviour napna |
| Least squares fit | the straight line closest to the points | points ke sabse paas wali seedhi line |
| Rosenthal potential | a score that falls with every improving move | har sudhaar wale move par ghatne wala score |
| Parallax | reading error from looking at an angle | tirchhi nazar se padhne ki galti |

### C. References
*C. References*

- Braess D. (1968). Ueber ein Paradoxon aus der Verkehrsplanung. Unternehmensforschung 12, 258-268.  
   *Braess (1968): paradox ka asli paper (German).*
- Cohen J.E., Horowitz P. (1991). Paradoxical behaviour of mechanical and electrical networks. Nature 352, 699-701.  
   *Cohen aur Horowitz (1991): springs aur strings wala version.*
- Penchina C.M., Penchina L.J. (2003). The Braess paradox in mechanical, traffic, and other networks. American Journal of Physics 71(5), 479-482.  
   *Penchina (2003): mechanical networks ka vistaar.*
- Youn H., Gastner M.T., Jeong H. (2008). Price of anarchy in transportation networks. Physical Review Letters 101, 128701.  
   *Youn aur saathi (2008): Boston, London, New York ki computer study.*
- Witthaut D., Timme M. (2012). New Journal of Physics 14, 083036; Schaefer B. et al. (2022). Nature Communications 13, 5396.  
   *Power grids mein paradox.*
- Rapoport A. et al. (2009). Choice of routes in congested traffic networks. Games and Economic Behavior 65, 538-571.  
   *Rapoport (2009): volunteers ke saath lab game.*
- Easley D., Kleinberg J. (2010). Networks, Crowds, and Markets, chapter 8. Cambridge University Press.  
   *Easley aur Kleinberg (2010): 4,000 cars wala textbook example.*
- Rosenthal R.W. (1973). International Journal of Game Theory 2, 65-67.  
   *Rosenthal (1973): potential.*
- Kolata G. (25 December 1990). What if they closed 42d Street and nobody noticed? The New York Times.  
   *Kolata (1990): 42nd Street wala kissa.*

### D. Logbook page and blank record tables
*D. Logbook page aur khaali record tables*

Every logbook page: date and time; who worked; what you planned; what you did; every reading as you took it; anything that went wrong and what you changed; next step. Number the pages and never tear one out.

> **Hinglish:** Har logbook page: tareekh aur samay; kisne kaam kiya; kya plan tha; kya kiya; har reading jaise li; kya galat hua aur kya badla; agla step. Pages par number daalo aur kabhi koi page mat phaado.

| Part | Mass (g) | Part | Mass (g) |
|---|---|---|---|
| spring A |  | ring P |  |
| spring B |  | ring Q |  |
| one link tab |  | ring E |  |
| pointer + tape |  | empty hanger |  |
| weight W1 total |  | weight W2 total |  |

| Total hanging mass (g) | Pointer reading, spring unit A (cm) | Pointer reading, spring unit B (cm) | Notes |
|---|---|---|---|
| 20 |  |  |  |
| 40 |  |  |  |
| 60 |  |  |  |
| 80 |  |  |  |
| 100 |  |  |  |
| 120 |  |  |  |
| 140 |  |  |  |
| 160 |  |  |  |
| 180 |  |  |  |
| 200 |  |  |  |
| 220 |  |  |  |
| 240 |  |  |  |
| 250 |  |  |  |
| lightest again |  |  |  |

Also record: H0 (3 readings and the average), the link length a (3 readings), and the space from the pegs to the tray.

> **Hinglish:** Yeh bhi likho: H0 (3 readings aur average), link ki lambai a (3 readings), aur pegs se tray tak ki jagah.

### E. The simulator code
*E. Simulator ka code*

You do not have to type the simulator. Read it to understand how the drawing and the numbers come from the formulas of chapter 4.1.

> **Hinglish:** Simulator type karna zaroori nahi. Ise padho taaki samjho drawing aur numbers chapter 4.1 ke formulas se kaise aate hain.

```python
# VIPAREET - spring-network simulator (for the stall and for checking predictions)
# Move the sliders: the drawing, the tent graph and the numbers update at once.
# Run:  python viparet_simulator.py                 (needs: pip install matplotlib numpy)
#       python viparet_simulator.py --save pic.png  (saves one picture instead of opening a window)
# The model: light springs and strings that do not stretch, joints at single points.
# "Joint mass" adds the weight of each ring + half a spring + link tab, like the spreadsheet does.
import sys

import matplotlib
if "--save" in sys.argv:
    matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Button, Slider

G = 9.81


def network(b, mass_g, k, L0, a, F0, joint_g):
    """Depths (cm) and tensions (N) before and after the link is released."""
    L = 100 * (L0 / 100 - F0 / k)    # effective natural length L0eff in cm
    wP = wQ = joint_g / 1000 * G                       # weight hanging at P and at Q (N)
    wE = (mass_g + joint_g) / 1000 * G                 # weight hanging at E (N)
    ext = lambda T: 100 * T / k                         # stretch in cm for tension T newtons
    TA = (wE + wP) / 2               # after release, each path carries about half
    after = dict(p=L + ext(TA), q=b, e=L + ext(TA) + b,
                 A=TA, B=TA, link=None, SQ=wQ + TA, PE=wE - TA)
    T = k * (b - a - L) / 100        # spring tension if all three strings are tight
    if T <= (wP + wE) / 2:
        case, before = "iii", dict(after, link=0.0)
    elif T <= wE:
        case = "ii"
        before = dict(p=b - a, q=b, e=2 * b - a, A=T, B=T,
                      link=2 * T - wP - wE, SQ=wP + wQ + wE - T, PE=wE - T)
    elif T <= wP + wQ + wE:
        case = "i'"
        before = dict(p=b - a, q=b, e=b + L + ext(wE), A=T, B=wE,
                      link=T - wP, SQ=wP + wQ + wE - T, PE=0.0)
    else:
        case = "i"
        p = L + ext(wP + wQ + wE)
        before = dict(p=p, q=p + a, e=p + a + L + ext(wE), A=wP + wQ + wE, B=wE,
                      link=wQ + wE, SQ=0.0, PE=0.0)
    valid = F0 < (wE + wP) / 2
    return case, before, after, before["e"] - after["e"], valid


def tent_edges(mass_g, k, L0, a, F0, joint_g):
    L = 100 * (L0 / 100 - F0 / k)
    wP = wQ = joint_g / 1000 * G
    wE = (mass_g + joint_g) / 1000 * G
    lo = L + a + 100 * (wP + wE) / (2 * k)
    top1, top2 = L + a + 100 * wE / k, L + a + 100 * (wP + wQ + wE) / k
    hi = L + a + 100 * (1.5 * wE + wQ + wP / 2) / k  # where the falling side crosses zero
    return lo, top1, top2, hi


def draw_spring(ax, x, y0, y1, w=0.32, coils=7):
    lead = 0.12 * (y1 - y0)
    ys = np.linspace(y0 + lead, y1 - lead, 2 * coils + 1)
    xs = [x + (w if i % 2 else -w) if 0 < i < len(ys) - 1 else x for i in range(len(ys))]
    ax.plot([x, x] + xs + [x, x], [y0, y0 + lead] + list(ys) + [y1 - lead, y1],
            color="#1F3A68", lw=1.6)


def draw_string(ax, x0, y0, x1, y1, length, side):
    d = np.hypot(x1 - x0, y1 - y0)
    if length <= d + 1e-6:                                   # tight: straight line
        ax.plot([x0, x1], [y0, y1], color="#B03A2E", lw=1.5)
        return
    t = np.linspace(0, 1, 50)
    sag = min(0.22 * np.sqrt(length ** 2 - d ** 2), 1.2)     # slack: draw a loose curve
    ax.plot(x0 + (x1 - x0) * t + side * sag * np.sin(np.pi * t), y0 + (y1 - y0) * t,
            color="#B03A2E", lw=1.3, ls="--")


def draw_state(ax, cx, s, b, link_on, title):
    p, q, e = s["p"], s["q"], s["e"]
    ax.plot([cx - 1.6, cx + 1.6], [0, 0], color="k", lw=5)
    draw_spring(ax, cx, 0, p)                                       # spring A: S to P
    ax.plot([cx, cx + 0.9], [p, p], color="k", lw=1)                # P arm
    ax.plot([cx - 0.9, cx], [q, q], color="k", lw=1)                # Q arm
    if link_on:
        ax.plot([cx, cx], [p, q], color="#2E7D32", lw=2.6)          # link a with its pin
        ax.plot(cx, (p + q) / 2, "o", color="#2E7D32", ms=5)
    draw_spring(ax, cx, q, e)                                       # spring B: Q to E
    draw_string(ax, cx - 0.9, 0, cx - 0.9, q, b, -1)                # safety string S-Q
    draw_string(ax, cx + 0.9, p, cx + 0.9, e, b, 1)                 # safety string P-E
    ax.add_patch(plt.Rectangle((cx - 1.0, e), 2.0, 3.0, color="#555555"))
    ax.text(cx, e + 1.5, "W", color="w", ha="center", va="center", weight="bold")
    for name, y, dx in (("P", p, 1.05), ("Q", q, -1.35), ("E", e, 1.1)):
        ax.text(cx + dx, y - 0.4, name, fontsize=9, weight="bold")
    ax.text(cx, -2.2, title, ha="center", fontsize=10, weight="bold")


def update(_=None):
    b, m, k, L0, a, F0, jm = (sl[n].val for n in ("b", "m", "k", "L0", "a", "F0", "jm"))
    case, bef, aft, rise, valid = network(b, m, k, L0, a, F0, jm)
    ax_net.clear()
    draw_state(ax_net, 0, bef, b, case != "iii", "BEFORE (link on)")
    draw_state(ax_net, 5, aft, b, False, "AFTER (pin pulled)")
    ax_net.axhline(bef["e"], xmin=0.55, color="grey", ls=":", lw=1)
    word = "RISES" if rise > 0.005 else ("DROPS" if rise < -0.005 else "does not move")
    ax_net.text(7.0, (bef["e"] + aft["e"]) / 2 + 1.5, f"weight\n{word}\n{abs(rise):.2f} cm",
                fontsize=10, color="#B03A2E" if rise > 0.005 else "k")
    ax_net.set_xlim(-2.5, 8.8)
    ax_net.set_ylim(max(bef["e"], aft["e"]) + 6, -4)
    ax_net.set_ylabel("depth below the pegs (cm)")
    ax_net.set_xticks([])

    lo, t1, t2, hi = tent_edges(m, k, L0, a, F0, jm)
    xs = np.linspace(max(0.5, lo - 8), hi + 8, 600)
    ys = [network(x, m, k, L0, a, F0, jm)[3] for x in xs]
    ax_tent.clear()
    ax_tent.plot(xs, ys, color="#1F3A68", lw=2)
    ax_tent.axhline(0, color="k", lw=0.7)
    ax_tent.plot(b, rise, "o", color="#B03A2E", ms=8)
    ax_tent.set_xlabel("safety-string length b (cm)")
    ax_tent.set_ylabel("predicted rise (cm)")
    peak = 100 * ((m + jm) / 1000 * G - jm / 1000 * G) / (2 * k)
    ax_tent.set_title(f"rise for b between {lo:.1f} and {hi:.1f} cm, biggest {peak:.2f} cm",
                      fontsize=9)

    meaning = {"iii": "nobody used the shortcut: closing it changes nothing",
               "ii": "some drivers used the shortcut",
               "i'": "almost everyone used the shortcut",
               "i": "everyone used the shortcut"}[case]
    effect = ("closing it makes everyone FASTER" if rise > 0.005 else
              "closing it makes everyone SLOWER" if rise < -0.005 else "")
    f = lambda v: "   -  " if v is None else f"{v:6.2f}"
    lines = [f"Case ({case}) before release", "",
             "                     before   after",
             f"depth of W (cm)      {bef['e']:6.2f}  {aft['e']:6.2f}",
             f"spring A (N)         {f(bef['A'])}  {f(aft['A'])}",
             f"spring B (N)         {f(bef['B'])}  {f(aft['B'])}",
             f"link P-Q (N)         {f(bef['link'])}  {f(None)}",
             f"string S-Q (N)       {f(bef['SQ'])}  {f(aft['SQ'])}",
             f"string P-E (N)       {f(bef['PE'])}  {f(aft['PE'])}", "",
             f"Traffic: {meaning}", f"         {effect}"]
    if not valid:
        lines += ["", "WARNING: F0 is not less than W/2.",
                  "Use a heavier weight: this model is not valid."]
    ax_txt.clear()
    ax_txt.axis("off")
    ax_txt.text(0, 1, "\n".join(lines), family="monospace", fontsize=8.6, va="top")
    fig.canvas.draw_idle()


fig = plt.figure("VIPAREET simulator", figsize=(12.5, 7.2))
ax_net = fig.add_axes([0.05, 0.33, 0.42, 0.62])
ax_tent = fig.add_axes([0.55, 0.62, 0.42, 0.32])
ax_txt = fig.add_axes([0.55, 0.30, 0.42, 0.27])
specs = [("b", "string length b (cm)", 5, 40, 21, 0.1),
         ("m", "weight (g)", 50, 300, 200, 5),
         ("k", "spring constant k (N/m)", 5, 60, 20, 0.5),
         ("L0", "natural length L0 (cm)", 2, 12, 6, 0.1),
         ("a", "link length a (cm)", 0.5, 8, 3, 0.1),
         ("F0", "initial tension F0 (N)", 0, 1.5, 0, 0.01),
         ("jm", "joint mass (g)", 0, 15, 0, 0.5)]
sl = {}
for i, (key, label, lo_, hi_, init, step) in enumerate(specs):
    box = fig.add_axes([0.18, 0.235 - i * 0.031, 0.62, 0.02])
    sl[key] = Slider(box, label, lo_, hi_, valinit=init, valstep=step)
    sl[key].on_changed(update)
btn = Button(fig.add_axes([0.85, 0.05, 0.1, 0.05]), "Reset")
btn.on_clicked(lambda _: [s.reset() for s in sl.values()])
update()

if "--save" in sys.argv:
    pos = sys.argv.index("--save")
    target = sys.argv[pos + 1] if len(sys.argv) > pos + 1 else "sim.png"
    for key in ("b", "m", "k", "L0", "a", "F0", "jm"):
        flag = "--" + key
        if flag in sys.argv:
            sl[key].set_val(float(sys.argv[sys.argv.index(flag) + 1]))
    fig.savefig(target, dpi=110)
    print("saved", target)
else:
    plt.show()
```
