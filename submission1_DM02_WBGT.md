## At a glance

| Item | What you need to know |
| --- | --- |
| Sub-theme to select | **Disaster Management.** Choose it exactly as written. The sub-theme, the project title and the team names cannot be changed after registration (FAQ Q23-Q24 and the circular text). |
| Category and team | Category I (Classes 6-8) or Category II (Classes 9-11). Up to 2 students from the same category plus 1 mentor science teacher. One project per team (FAQ Q11-Q13). A school can register at most 2 teams (FAQ Q10). |
| Deadline | **14 November 2026** for registration, fee and submission, as stated in the circular of 27 October 2026 (Acad-69/2026), which two web pages reproduce. I could not open the circular itself, so confirm the date on the portal. |
| Fee | Rs 3,000. The reproduced circular says "per school"; earlier circulars said "per registering team". Ask your school. |
| What to upload (FAQ Q20) | 1. Title, up to 40 words. 2. Problem explored, up to 50 words. 3. Report, 600-1,200 words, on CBSE's student report template. 4. A project recommendation PDF, filled in by the mentor teacher, on CBSE's mentor template. The FAQ does not ask for photos, a video or a materials list. |
| Where | academic.cbseit.in/science_ex (school login, then team login). Both templates are linked on the portal's FAQ page. The site blocks automated readers, so I could not read the template headings; paste your text under whatever headings they show. |
| Rejection reasons to avoid (FAQ Q15) | Ideas copied from the internet or a failed plagiarism check; a repeat of a project shown at earlier CBSE exhibitions; unnecessary environment-unfriendly materials; several ideas without one clear focus. |
| Judging weights (FAQ Q19) | Creativity 20%; originality 15%; scientific thought 15%; technical skill 15%; educational value, scalability and use for society 15%; low cost, portability and durability 10%; presentation 10%. |
| Display limit (FAQ Q16) | 36 in deep, 48 in wide, 5 ft high above the table top. |

Paste Parts 1 to 3 below into the portal. Everything after the report is for your team and your mentor, not for upload. A team can submit only one project (FAQ Q12), so choose one of the three files this project produced.

## Title (max 40 words)

Heat waves and schools: how far can a Rs 2,000 student-built wet-bulb globe temperature (WBGT) meter be trusted? Testing it against a reference meter

## Problem explored (max 50 words)

India's heat-wave criteria use air temperature. Wet-bulb globe temperature (WBGT) also counts humidity and sun, but the WBGT meters we found cost Rs 7,895 or more. We will build one for about Rs 2,000, test it against a borrowed reference meter, and report where it fails.

## Report (600-1,200 words)

### 1. The problem and our aim

India's Meteorological Department (IMD) declares a heat wave from maximum air temperature and its departure from normal, not from humidity [1]. But sweat cools us only if it can evaporate, so humid air is more dangerous at the same temperature, and sunshine adds heat. Wet-bulb globe temperature (WBGT) combines three readings: natural wet-bulb temperature (a thermometer in a wet cotton wick, in still air), black-globe temperature (a thermometer inside a 150 mm black sphere that warms in sun) and shaded air temperature. In sun, WBGT = 0.7 x wet-bulb + 0.2 x globe + 0.1 x air; without sun, WBGT = 0.7 x wet-bulb + 0.3 x globe [2]. The WBGT meters we found listed in India cost Rs 7,895 to Rs 40,100 [5], so few schools own one. Our aim is to find out how far a meter we build for about Rs 2,000 can be trusted, and where it fails.

### 2. What exists, and what we add

A retailer's guide (Zbotic, 2026) shows how to build a similar meter from an ESP32 board and DS18B20 probes [4], but does not describe checking it against a reference instrument. We do not claim to have invented the meter. What we add is the test: pass marks fixed before we measure, failure tests meant to break the meter, and a plain statement of where it cannot be trusted.

### 3. Our question and pass marks

Can a student-built meter that costs about Rs 2,000 agree with a reference WBGT meter closely enough to be useful for learning and planning, and where does it fail?

We fix the pass marks before testing. A difference is our WBGT minus the reference's, for one pair of readings. (a) The average difference is within 0.5 degrees C; we also report its 95% interval and call (a) uncertain if the interval passes 0.5. (b) At least 26 of 27 differences are within 1.5 degrees C. (c) A reading within 0.5 degrees C below a band edge is shown in the stricter band (a caution margin). Among readings within 1.5 degrees C of a band edge, the meter then shows a milder band than the reference in at most 5%, and never two bands milder. We count (c) only if we collect at least 8 such readings; otherwise we report it as untested, not passed. If a mark is missed, we report where and why.

### 4. Method

**Build.** An ESP32 board reads three DS18B20 probes. One sits in a clean cotton wick that dips into a bottle of distilled water (wet-bulb in still air, not fanned). One hangs at the centre of a 150 mm hollow sphere that we print in thin-walled halves and paint matt black. One measures air temperature in a ventilated shield, in shade, away from the ESP32's heat. A display and a power bank complete the meter, and it writes a time-stamped reading every 10 seconds to a microSD card. Before field use we check each probe against a non-mercury glass thermometer in ice water and in stirred water at about 30 and 40 degrees C, and apply each offset in software (raw readings are kept too).

**Test.** We borrow a calibrated reference WBGT meter, with its certificate, from a college laboratory, sports academy or safety officer, and note its globe size (if smaller than 150 mm, we also print a globe of that size). Both meters stand 1.1 m above ground, at least 1 m apart. We run 27 sessions of 30 minutes (13.5 hours): 9 days, 3 sessions a day (late morning, midday, mid-afternoon), each day at one of three sites (open sun, shade, beside a sunlit wall), each site on three days, on weekends, holidays and free days. Thirty minutes lets the wick and globe settle; the last 5 minutes are averaged into one pair of readings per session. We note wind with a hand-held anemometer or a simple scale, and cloud and wick state, and run failure tests: a dry wick, still air, the shield in sun.

**Analysis.** For every session we compute the difference from the reference and report the mean, spread and worst case, also grouped by day. We plot differences against WBGT, sun and wind, and mark the band each meter showed. We also plot WBGT against air temperature, to show how often the same air temperature falls in different bands. No person or animal is heated to test the meter.

### 5. The band card (an illustration)

Our meter will show the five WBGT bands that Iowa's school-sport associations use for grades 9-12 (about ages 14 to 18) [3], converted from degrees F to degrees C: from normal activity (up to 26.5) to no outdoor activity (above 32.06). We know of no Indian school standard. The card copies existing guidance; it is not a new standard and not medical advice. A doctor and our PE teacher will check it before it is shown.

### 6. Checking the plan on paper

We assumed each probe reads within about 0.5 degrees C (to be checked on the data sheet). Adding independent errors as the square root of the sum of squares gives a WBGT error of about 0.4 degrees C, before wick and globe effects, which we expect to be larger. A computer simulation (not our meter) of 400,000 readings, with a random error of 0.6 degrees C and true WBGT spread evenly from 26 to 36 degrees C, showed a milder band than the reference in about 1 reading in 10. The 0.5 degree margin cut that to about 3 in 100, at the price of about 11 more cautious readings in 100. If differences spread by about 0.8 degrees C (an assumption), the mean of 27 independent sessions is known to about 0.3 degrees C (95% interval), or about 0.6 if sessions on one day behave as one. With 27 pairs, mark (b) would pass about 96 times in 100 at an error of 0.6 and about 50 in 100 at 0.8, so it can fail.

### 7. Why it matters, cost and safety

A checked meter would let schools learn how heat stress differs from air temperature, and other schools could repeat our check if a science centre lends a reference meter. Our meter is a learning and research tool: it must never replace school heat rules or a certified meter. Parts cost about Rs 1,500 to 2,500 (our estimate; a probe is Rs 149 [4]), excluding the printer, the reference meter and tools. We reuse a bottle and a power bank, use cotton for the wick and plant-based PLA for printed parts, recycle failed prints, reuse the electronics after the exhibition, and use no mains power. For safety we use a non-mercury thermometer and a water bath below 45 degrees C, an adult supervises soldering and printing, every session has shade and water, and we stop a session if the reference shows the top band.

### 8. Limits

Our test days may be cooler than a summer afternoon, so we will state the WBGT range covered and claim nothing outside it. The reference has its own error, which is inside our differences; one listed hand-held meter states a globe accuracy of 2 to 3.5 degrees C [5], too loose for a reference, so we ask for a certificate. Without any reference meter we cannot answer our question; we would then report only how each probe agrees with a thermometer and how WBGT responds to sun, wind and a dry wick. The card's limits come from older American students, and children in classes 6-8 may differ. A wick can dry or get dirty, and the large globe is slow. A black globe in strong sun can pass 55 degrees C, where PLA softens, so we test it in a sunny window first and switch to PETG if it warps.

### 9. What we will show, and when

A working meter, a graph of its differences from the reference, the air-temperature plot and the card, inside the 36 x 48 inch, 5 ft limit. Week 1: build and check probes. Weeks 2-4: the 9 test days. Week 5: analysis, card and practice.

### References

[1] India Meteorological Department. Heat wave definition and criteria; FAQ on heat wave (mausam.imd.gov.in, both undated).
[2] Engineering ToolBox. Wet Bulb Globe Temperature (WBGT).
[3] Iowa high-school associations. Wet Bulb Globe Thermometer (WBGT) Heat Modification Guidance, grades 9-12.
[4] Zbotic (1 April 2026). Wet Bulb Temperature: Heat Stress Monitor for India.
[5] Seller listings checked 14 November 2026: Poshace (Rs 7,894.66), Industrybuying (Metravi WBGT-188, Rs 19,990), Cart2india (HOJILA, Rs 35,700 and Rs 40,100).

## Project recommendation: briefing for the mentor teacher

CBSE's own mentor form must be filled in and signed by the mentor teacher in the mentor's words. This briefing only lists facts the mentor can check.

- **The project in one line.** Students build a low-cost WBGT meter, compare it with a borrowed reference meter in 27 sessions on 9 days, and report where it fails.
- **Check that the work is the team's own.** Both students should be able to explain the formula, the three sensors, every pass mark and every number in the report.
- **Check the gate.** A reference WBGT meter with a calibration certificate has been agreed with a named lender before the field sessions start, for the 9 days (about 13.5 hours of sessions). Without it the project loses its main point (the report's section 8 says what would be reported instead). Some listed hand-held meters state a globe accuracy of 2 to 3.5 degrees C, which is too loose.
- **Check safety.** Soldering iron and 3D-printer hot end: adult supervision. Paint in a ventilated place. Non-mercury thermometer only. Water bath below 45 degrees C, away from mains sockets. Power bank kept in shade. Sessions outdoors with shade and water; stop when the reference shows the top band. The meter is never used to decide real school activities.
- **Check the card.** It copies US guidance for grades 9-12 (degrees F converted to degrees C) and must say so, and say it is not medical advice. The PE teacher and a doctor review it before it is shown.
- **Logistics.** The mentor accompanies the team and attends all exhibition days (FAQ Q33-Q34). The reproduced circular says that if a student is female, the accompanying mentor must be female or a guardian must come.

## Before you submit: checklist for the team

1. **Today, ask your school coordinator** whether your school has already registered teams (the limit is 2) and who holds the school login. The deadline is 14 November.
2. **Pick the sub-theme exactly:** Disaster Management. It cannot be changed afterwards.
3. **Write it in your own words.** CBSE runs a plagiarism check and the exhibit must be the team's own creation (FAQ Q9, Q15). Use this file as a draft: keep the plan, change the sentences. You must be able to explain every number, including the simulation: if you cannot, delete that part of section 6 and keep the hand calculations.
4. **Read the sources yourselves** (links in the ledger below), especially the two IMD pages and the Iowa guidance, and repeat the prior-art search: Google Scholar ("low-cost WBGT sensor validation"), YouTube, Instructables, and past CBSE, state and INSPIRE exhibits. If you find a meter that was already checked against a reference, change section 2 to say so and say what you add, and add one sentence saying what you searched.
5. **Secure the reference meter first.** Ask a sports academy, a college laboratory, an industrial safety officer or your state disaster-management office. Ask how many days you may keep it, its calibration certificate and its globe size. When you have a lender, name them in section 4. If you cannot get one, change the title and section 3 to the fallback in section 8.
6. **Use CBSE's templates.** Download the student report template and the mentor form from the FAQ page. If the template has separate boxes, use this map: section 1 for the introduction; section 3 for the aim; sections 4 and 5 for the method; section 6 for expected results; sections 7 to 9 for use and conclusion. Keep to 600-1,200 words in total, counted the way the template counts (this draft is about 1,100 to 1,160 words, depending on whether headings and references are counted, so recount yours after rewriting).
7. **Optional one-day pilot before you submit:** one probe in a wet wick next to the reference. If you do it, add one sentence with the real numbers. Never add a number you did not measure.
8. **Plan hot hours.** In northern and hill regions, November to January can stay below the first band edge (26.5 degrees C WBGT). Test near sunlit walls in the warmest hours. If you collect fewer than 8 readings near a band edge, report mark (c) as untested and plan a hot-season repeat.
9. **The card:** print it in degrees C with the source line, the age group, the "not medical advice" line and the date.
10. **Check the prices again** (they were read on 14 November 2026) and change section 1 and the problem if they differ.

## Sources and claim ledger

Access labels: **O** = page opened and read; **L** = seen only in a search listing; "earlier" = opened in an earlier session of this project. Status: cited, computed (by my script, seed 2026, or by exact formula), assumption, plan, or own estimate.

| Claim in the report | Basis | Access | Status |
| --- | --- | --- | --- |
| IMD declares a heat wave from maximum air temperature and its departure from normal; humidity is not part of that rule | IMD "Definition" PDF and "FAQ on Heat Wave" on mausam.imd.gov.in (both undated); the FAQ lists a separate "hot and humid weather" category | O, 14 Nov | cited |
| Sweat cools only if it evaporates, so humid air is more dangerous | Textbook physiology, not sourced here | | general knowledge |
| WBGT formulas; 150 mm globe; wick and shaded-air readings | Engineering ToolBox WBGT page | O, 12 Nov | cited |
| Five bands from normal activity to no outdoor activity; grades 9-12 | Iowa associations' WBGT guidance | O, 12 Nov | cited |
| Band limits 26.5 and 32.06 degrees C | Conversion of 79.7 and 89.7 degrees F | O (source), computed | computed |
| Simulation band edges 26.5, 29.25, 30.92, 32.06 degrees C | The two middle edges are midpoints of the gaps between Iowa bands (my choice) | | computed, assumption |
| A similar DIY meter exists and does not describe checking against a reference | Zbotic guide, 1 April 2026 | O, 12 Nov | cited |
| WBGT meters on sale in India cost Rs 7,894.66 (taxes included), Rs 19,990 (GST not stated), Rs 35,700 and Rs 40,100 | Four seller pages (Poshace, Industrybuying, Cart2india x2), prices on that day | O, 14 Nov | listing |
| One listed hand-held meter states globe accuracy of 2 to 3.5 degrees C (and a 40 mm or 75 mm ball) | Cart2india HOJILA pages; vendor's own claim | O, 14 Nov | listing |
| Probe price Rs 149 | Zbotic guide | O, 12 Nov | cited |
| Parts Rs 1,500 to 2,500; target about Rs 2,000 | My estimate | | own estimate |
| Each probe reads within about 0.5 degrees C | Typical stated accuracy of a DS18B20 probe; not checked on a data sheet in this project | | assumption |
| WBGT error about 0.4 degrees C | Formula with three probes at 0.5: 0.367 (sun formula), 0.381 (no-sun formula) | | computed |
| About 1 reading in 10 milder band, cut to about 3 in 100 by a 0.5 degree margin; 11 more cautious readings in 100 | 400,000 simulated readings at 0.6 degree error, true WBGT 26-36 degrees C; 9.5%, 2.7%, 8.8% to 19.9% | | computed |
| Mean error known to about 0.3, or about 0.6 degrees C | t-intervals at a spread of 0.8 (assumed): 27 sessions 0.317; 9 day-groups 0.615 | | computed |
| Mark (b) passes about 96 in 100 at error 0.6 and 50 in 100 at 0.8 | Exact binomial, 27 pairs, at most 1 outside 1.5 degrees C, normal error: 0.956 and 0.505 (0.607 at 0.765) | | computed |
| Pass marks (a), (b), (c) and the 8-reading rule | Chosen by the team before testing | | plan |
| 27 sessions on 9 days, 30 minutes each (13.5 hours); last 5 minutes averaged | Team plan; 27 x 0.5 hours | | plan, computed |
| The reference meter has its own error | General measurement principle; its size is not known | | assumption |
| PLA softens near 55 degrees C; a black globe in sun can pass it | General knowledge; check the filament data sheet | | assumption |
| Display limit 36 x 48 inches, 5 ft | CBSE portal FAQ Q16 | O, 12 Nov | cited |

**Links to open:** IMD definition: https://mausam.imd.gov.in/pdfs/heatcolduser/Definition.pdf | IMD FAQ: https://mausam.imd.gov.in/pdfs/heatcolduser/FAQ_heat_wave.pdf | Engineering ToolBox: https://www.engineeringtoolbox.com/wet-bulb-globe-temperature-WBGT-d_1630.html | Iowa guidance: https://www.iahsaa.org/wp-content/uploads/2024/08/WBGT-Guidance8.5.24.pdf | Zbotic: https://zbotic.in/wet-bulb-temperature-heat-stress-monitor-for-india/ | Listings: https://poshace.com/2-in-1-wbgt-hi-heat-index-checker-accurate-wet-bulb-globe-temperature-meter-with-alarm-for-heat-stress-safety.html | https://www.industrybuying.com/metravi-FAM131031/ | https://www.cart2india.com/temperature-indicators/hojila-wbgt-meter-heat-stress-monitor-wet-bulb-globe-thermometer-heat-index-checker-with-40-mm-black-ball/00000000004391256032 | https://www.cart2india.com/temperature-indicators/hojila-heat-stress-monitor-portable-wet-bulb-globe-temperature-wbgt-heat-stress-monitor-with-75-mm-black-ball/00000000004391255365 | CBSE FAQ: https://academic.cbseit.in/science_ex/Home/faq | Templates: https://academic.cbseit.in/science_ex/Home/stu_projreport.pdf and https://academic.cbseit.in/science_ex/Home/mentor_projreport.pdf

**Not verified:** the circular itself (blocked to automated readers); the text of CBSE's two templates (blocked); the international standard ISO 7243 (not read; the formulas come from [2]); how acclimatised Indian schoolchildren differ from the Iowa students; the probe accuracies on the data sheets; the reference meter's accuracy; how a printed globe behaves compared with a standard one.

## How this file was reviewed

To be filled in at the end of the review programme.
