# VIPAREET: complete build, experiment and exhibition pack

Start with **VIPAREET_Complete_Guide.pdf**. It has 59 pages, in English and Hinglish side by side. The `.docx` version is editable, and the `.md` version is readable on GitHub.

*Shuru karo VIPAREET_Complete_Guide.pdf se: 59 pages, English aur Hinglish side by side.*

| Folder / file | What it is |
|---|---|
| `VIPAREET_Complete_Guide.*` | The guide: idea, science, derivation, real-world effects, materials, 4-week plan, build, calibration, experiment, game, program, simulator, spreadsheet, results, stall, judges' questions, troubleshooting, appendices |
| `Materials_Checklist.pdf` / `.docx` / `.md` | Every material in 3 tables (core parts of the model, helping items, game and stall), each with its exact specification, quantity and where to check in school first |
| `3D_print_files/` | 6 STL files (top bar, ruler clip, link tabs, catch tray, 20 car tokens, 24 string tags); all print flat with no supports |
| `Programs/route_equilibrium.py` | Investigation 3. Type it yourselves, stage by stage (guide chapter 14) |
| `Programs/viparet_simulator.py` | Slider simulator for the stall (guide chapter 15) |
| `Spreadsheet/VIPAREET_Data_and_Prediction.xlsx` | Calibration, prediction (including the weights of rings and springs), measurements, line fits with PASS/CHECK, and the route-game record. It is empty: type only numbers you measured |
| `Route_Game/Route_Game_Kit.pdf` | 26 pages: host rules, map, player rules, 20 slip pages, record sheet, score sheet, time board |
| `Poster/Poster_Layout.pdf` | Tri-fold panels at real size (12 + 24 + 12 by 36 inches), with yellow boxes for your own graphs |
| `tools/` | The scripts that generated and checked everything (not needed to build the project) |

## What was checked
- **The tent formulas:** checked against an exact energy-minimisation solver, both the ideal version and the version that includes the weights of the joints. The largest difference was below 0.001 mm.
- **Small real-world effects:**
  - springs whose k differs by 3%: 1.35 mm;
  - pegs 20 mm apart, in a 2D solution: 0.93 mm.
- **Simulator:** it matches the exact solver.
- **Spreadsheet:** every formula was evaluated with `pycel` on a test copy filled with numbers from the model. All checks passed.
- **Route program:** run in full. It gives 35 and 40 minutes for the game and 65 and 80 for the textbook network. Its shortcut-time sweep with 2,000 drivers matches the spring formula within 0.02 minutes.
- **STL files:** all are closed (watertight) solids.

## Not checked (honest limits)
- Real printing of the STL files on your printer, including hole sizes. Clean the holes by hand, as the guide says.
- Which springs you can buy, and their real k and initial tension. Calibrate them before you trust any number.
- Prices: these are rough estimates.
- The current stall-size rule. Ask your venue.
