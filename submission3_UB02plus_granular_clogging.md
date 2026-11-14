## At a glance

| Item | What you need to know |
| --- | --- |
| Sub-theme to select | **Mathematical Modelling and Computational Thinking (MMCT).** Choose it exactly as the portal writes it. The sub-theme, the project title and the team names cannot be changed after registration (FAQ Q23-Q24 and the circular text). |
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

Why do hoppers jam? A probability model of grain clogging at an outlet, tested with mustard seeds, and whether a peg or pillars above the outlet can reduce jams

## Problem explored (max 50 words)

Grains jam when they arch over a hopper's outlet, and whether that happens is chance. We will measure how many mustard seeds pass before a jam at different outlet sizes, test a probability model, and see whether a peg or pillars above the outlet reduce jams.

## Report (600-1,200 words)

### 1. The problem

Hoppers, seed boxes, feeders and spice shakers rely on grains flowing out of a hole, and jam when grains form an arch over it. Whether a jam happens is a matter of chance, so we will treat it as chance: each seed that passes has a small probability of starting a jam. We want a rule that says, for a given grain and outlet, how many grains pass before a jam.

### 2. What is known, and what we add

In a flat silo, Zuriguel and colleagues found that an obstacle above the outlet made a clog about two orders of magnitude (a factor of 100) less likely, with the best distance about the size of the outlet [1]. Lozano and colleagues used 1 mm steel beads and a disk above outlets 3.1 to 4.6 mm wide; the benefit grew with outlet size [2]. Thomas and Durian proposed that each grain near the hole has a constant chance of preceding a clog, giving exponentially distributed avalanche sizes and no sharp clogging threshold [3]. So whether an obstacle helps is known, and we claim no discovery. We add four things. We use seeds, which are natural and irregular. We compare side pillars with a central peg, since the two obstacle papers we read describe one obstacle. We fit a model on some outlet sizes and test it on one it has not seen. And we apply a design rule to a real dispenser.

### 3. Our question and expectations

**Question.** How does the average number of seeds that pass before a jam depend on outlet size and on obstacles above the outlet, and can a simple model predict it?

**Expectations.** Let R be the outlet width divided by the seed diameter, and s the number of seeds between jams. (1) The average of s rises very fast with R. We will fit ln(average s) = a + b x R^2, because Thomas and Durian report growth of this kind in two dimensions [3], and compare it with R^3. (2) A peg about one outlet width above the outlet raises the average of s [1]. (3) Two side pillars may help or hurt; we have no prior expectation.

### 4. Method

**Apparatus.** A flat, transparent cell: two clear sheets a little more than one seed-width apart, held by thin strips, with a hopper above an outlet whose width is set by printed flanges and measured with calipers. Mustard seeds are sieved to a narrow size range. We measure 50 seeds with calipers, weigh 100 to find the mass of one, and fill the hopper to the same height every run. A one-day pilot with a plastic bottle and printed orifice plates first shows which outlet widths give a jam about once in 100 to 2,000 seeds.

**Conditions.** Four outlet widths (chosen after the pilot) and three obstacle settings: none; a central peg (diameter about 2.5 outlet widths) one outlet width above the outlet; two side pillars at the same height. That is 12 conditions. A fifth width, without obstacle, is kept back to test the model.

**Counting.** Seeds fall onto a tray on a 0.01 g scale. A jam is no seed passing for 10 seconds. We read the tray's mass, clear the jam with a gentle tap, empty the tray and count again. Avalanche size is the mass divided by the mass of one seed. We record at least 40 avalanches per condition, using up to 100,000 seeds, and film every run.

### 5. Model and simulation

If each seed has probability p of starting a jam, avalanche sizes are exponential with mean 1/p. We fit a and b to the widths without obstacle and, for each obstacle setting, one benefit factor: the mean with the obstacle divided by the mean without. A short Python program simulates thousands of discharges with the fitted p, and we compare simulated and measured sizes with a Kolmogorov-Smirnov test, finding its p-value by simulation because the mean was fitted from the same data. We accept the model only if its predicted mean for the kept-back width lies within the 95% interval of the measured mean. The model also gives a design rule: the chance that a hopper empties N seeds without a jam is exp(-N divided by the mean avalanche size). We will apply it to one real dispenser, such as a spice shaker, and test its predicted number of seeds before a jam.

### 6. Checking the plan on paper

We checked the plan with exponential avalanche sizes. With 40 avalanches per condition, the true mean lies between about 0.75 and 1.4 times the measured mean (95% interval). A doubling of the mean is detected 87% of the time and a tripling 99.8% of the time. An effect as small as 1.5 times would need about 95 avalanches per condition, which we cannot afford, so we will not claim one. With 100,000 seeds per condition we can still see 20 or more jams when the mean avalanche is up to about 2,000 seeds. Wider outlets are beyond direct measurement and will be marked as extrapolation.

### 7. Why it matters, and the cost

A tested rule for outlet size could help anyone designing a seed box, feeder or dispenser, and an obstacle is a cheap part to add. The cost is about Rs 800 to 1,500 (our estimate) for two clear sheets, printed parts, mustard seeds, calipers and a 0.01 g scale. Seeds are reused and then composted, and printed parts are plant-based PLA.

### 8. Limits

The physics is published; we add seeds, pillars, a tested model and a rule. Seeds differ in shape, moisture and static charge, so we sieve them, fill to a fixed height and work in a dry room. Results from a flat cell may not carry over to a three-dimensional hopper, and the dispenser test will show how far they do. We cannot measure jams rarer than about one in 2,000 seeds. We test seeds, not people, and make no claim about crowds.

### 9. What we will show, and when

A table-top cell with swap-in outlet plates and obstacles, so visitors can try to make it jam, and a graph of predicted and measured survival curves, within the 36 x 48 inch, 5 ft limit. Week 1: pilot and build. Weeks 2-3: runs. Week 4: model and simulation. Week 5: practice.

### References

[1] Zuriguel I. et al. (2011). Silo clogging reduction by the presence of an obstacle. Phys. Rev. Lett. 107, 278001 (read through the APS Physics synopsis).
[2] Lozano C. et al. (2012). Flow and clogging in a silo with an obstacle above the orifice. arXiv:1209.3911.
[3] Thomas C. C., Durian D. J. Fraction of clogging configurations sampled by granular hopper flow. arXiv:1410.0933.

## Project recommendation: briefing for the mentor teacher

CBSE's own mentor form must be filled in and signed by the mentor teacher in the mentor's words. This briefing only lists facts the mentor can check.

- **The project in one line.** Students measure how many mustard seeds pass before a hopper jams, fit and test a probability model, and compare a central peg with side pillars above the outlet.
- **Check that the work is the team's own.** Both students should be able to explain the jam probability per seed, the ratio R, the model, the simulation and every number in the report.
- **Check honest framing.** The report says plainly that the effect of an obstacle is already published and that the team's part is the seeds, the pillars, the tested model and the rule.
- **Check safety.** An adult supervises printing and cutting. Glass edges are taped or acrylic is used. Mustard dust or allergy risks are considered. Spilled seeds are swept up at once.
- **Check the claims.** No claim about crowds, exits or evacuation appears anywhere.
- **Logistics.** The mentor accompanies the team and attends all exhibition days (FAQ Q33-Q34). The reproduced circular says that if a student is female, the accompanying mentor must be female or a guardian must come.

## Before you submit: checklist for the team

1. **Today, ask your school coordinator** whether your school has already registered teams (the limit is 2) and who holds the school login. The deadline is 14 November.
2. **Pick the sub-theme exactly:** Mathematical Modelling and Computational Thinking. It cannot be changed afterwards.
3. **Write it in your own words.** CBSE runs a plagiarism check and the exhibit must be the team's own creation (FAQ Q9, Q15). Use this file as a draft: keep the plan, change the sentences. You must be able to explain every number.
4. **Read the three sources yourselves.** Source 1 was checked here only through its APS synopsis; read the paper if you can. Repeat the prior-art search (Google Scholar: "silo clogging obstacle", "granular jamming pillars outlet"). If side pillars are already studied, change point (ii) in section 2.
5. **Be comfortable with the honest framing.** The obstacle effect is published physics. Judges with a physics background will know it. The report says so first, which is your protection.
6. **Do the one-day pilot** (plastic bottle, printed orifice plates, mustard seeds, a kitchen scale). It sets the outlet widths. If you do it before you submit, add one sentence with the real result. Never add a number you did not measure.
7. **Write the simulation early.** A short Python or spreadsheet program that draws avalanche sizes with a chosen jam probability is half a day's work.
8. **Pick the real dispenser by week 3** and measure its outlet and the seed size.
9. **Make no claim about crowds or exits**, in the report or at the stall. If asked, say you study seeds, that others have studied people, and that you claim nothing about safety.
10. **Use CBSE's templates.** Download the student report template and the mentor form from the FAQ page. If the template has separate boxes, use this map: sections 1 and 2 for the introduction; section 3 for the aim; sections 4 and 5 for the method; section 6 for expected results; sections 7 to 9 for use and conclusion. Keep to 600-1,200 words in total, counted the way the template counts (this draft is between about 1,000 and 1,160 words, depending on whether headings and references are counted, so check yours after rewriting).

## Sources and claim ledger

Access labels: **O** = page opened and read; **L** = seen only in a search listing. Status: cited, computed (by my script, seed 2026), assumption, plan, or own estimate.

| Claim in the report | Basis | Access | Status |
| --- | --- | --- | --- |
| Obstacle above the outlet made a clog about two orders of magnitude less likely; best distance about the outlet size | APS Physics synopsis of Zuriguel et al., PRL 107, 278001 | O, 12 Nov (synopsis only) | cited |
| 1 mm steel beads; disk obstacle; outlets 3.1 to 4.6 mm; 800 to 3,000 avalanches per condition; benefit grows with outlet size | Lozano et al., arXiv:1209.3911 (read as an HTML copy) | O, 12 Nov | cited |
| Constant per-grain chance of preceding a clog; exponential avalanche sizes; no sharp clogging threshold; growth like exp(D^2) in two dimensions "per prior work" | Thomas and Durian, arXiv:1410.0933 (read as an HTML copy) | O, 12 Nov | cited |
| The two obstacle papers describe one obstacle | Synopsis and abstract page | O | cited, limited |
| Side pillars not covered by those two papers | Those two papers only; no wider search | O (two sources) | negative result, limited |
| 40 avalanches: the true mean lies within 0.75 to 1.4 times the measured mean (95%) | Exact chi-square interval for exponential data (N=40: 80 divided by chi-square values with 80 degrees of freedom) | | computed |
| Doubling detected 87%, tripling 99.8%; 1.5 times needs about 95 | Simulation of the exact F test, 40,000 trials per cell | | computed |
| 20 or more jams visible up to a mean of about 2,000 seeds with 100,000 seeds | Poisson calculation; probability 1.00 at 2,000 and 0.53 at 5,000 | | computed |
| Hopper survival exp(-N / mean) | Follows from the per-seed jam model | | computed (model consequence) |
| Cost Rs 800 to 1,500 | My estimate | | own estimate |
| 10-second jam rule; 40 avalanches; 100,000-seed cap; 12 conditions plus one kept back | Chosen by the team before testing | | plan |
| Display limit 36 x 48 inches, 5 ft | CBSE portal FAQ Q16 | O, 12 Nov | cited |
| Kolmogorov-Smirnov p-value found by simulation | Method choice: the mean is fitted from the same data, so the standard table does not apply | | plan |

**Links to open:** APS Physics synopsis of source 1: https://physics.aps.org/synopsis-for/10.1103/PhysRevLett.107.278001 | Lozano et al.: https://arxiv.org/abs/1209.3911 | Thomas and Durian: https://arxiv.org/abs/1410.0933 | CBSE FAQ: https://academic.cbseit.in/science_ex/Home/faq | Templates: https://academic.cbseit.in/science_ex/Home/stu_projreport.pdf and https://academic.cbseit.in/science_ex/Home/mentor_projreport.pdf

**Not verified:** the circular itself and CBSE's two templates (blocked to automated readers); whether side pillars have been studied; the journal reference of source 2 and source 3; whether a flat-cell curve carries over to a real three-dimensional dispenser.

## How this file was reviewed

To be filled in at the end of the review programme.
