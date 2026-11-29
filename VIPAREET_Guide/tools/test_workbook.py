# -*- coding: utf-8 -*-
"""Fills a COPY of the workbook with numbers made by the model, evaluates every formula with pycel,
and checks the results against Python. The shipped workbook stays empty (no invented data)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_workbook import LOADS, R0, build  # noqa: E402
from pycel import ExcelCompiler  # noqa: E402
from verify_guide_physics import rise_formula  # noqa: E402

g = 9.81
kA, LA, kB, LB, F0 = 19.6, 6.4, 20.2, 6.3, 0.15
mA = mB = 6.0
ringP = ringQ = ringE = 1.5
tab, pointer, a, W1 = 0.9, 0.6, 2.95, 201.3
k, L = (kA + kB) / 2, (LA + LB) / 2
wP = g * (ringP + mA / 2 + tab) / 1000
wQ = g * (ringQ + mB / 2 + tab) / 1000
wE = g * (W1 + ringE + pointer + mB / 2) / 1000


def depths(b):
    """Before/after depth (cm) of E from the same node-weight model, equal springs k, L."""
    after = L + 100 * (wE + wP) / (2 * k) + b
    return after + 100 * rise_formula(b / 100, k, L / 100, a / 100, wP, wQ, wE), after


def fill(wb):
    cal = wb["1 Calibration"]
    for col0, kk, LL, ring_in_load, ms in (("A", kA, LA, True, mA), ("I", kB, LB, False, mB)):
        c = ord(col0) - 65
        col = lambda n: chr(65 + c + n)
        cal[f"{col(1)}5"] = ms
        cal[f"{col(1)}6"] = ringP if col0 == "A" else ringQ
        H0 = 4.3
        cal[f"{col(1)}7"] = LL + 100 * F0 / kk
        cal[f"{col(1)}8"] = H0
        for i, m in enumerate(LOADS):
            F = g * (m + (ringP if ring_in_load else 0) + ms / 2) / 1000
            cal[f"{col(1)}{R0 + i}"] = LL + 100 * F / kk + H0
            if i == 0:
                cal[f"{col(1)}9"] = LL + 100 * F / kk + H0 + 0.05
    pr = wb["2 Prediction"]
    pr["C6"], pr["C7"], pr["C8"], pr["C11"], pr["C12"], pr["C15"] = a, W1, 150.8, ringE, tab, pointer
    me = wb["3 Measure W1"]
    for i, b in enumerate(range(11, 28)):
        r = 5 + i
        bef, aft = depths(b)
        me[f"A{r}"] = b
        for col in "DEF":
            me[f"{col}{r}"] = bef + 5.0
        for col in "GHI":
            me[f"{col}{r}"] = aft + 5.0
    rg = wb["5 Route game"]
    for r, (n1, n2, n3) in zip(range(8, 18), [(12, 8, 0), (10, 10, 0), (10, 10, 0), (9, 11, 0), (6, 6, 8),
                                              (3, 4, 13), (1, 2, 17), (0, 1, 19), (0, 0, 20), (0, 0, 20)]):
        rg[f"C{r}"], rg[f"D{r}"], rg[f"E{r}"] = n1, n2, n3


path = Path(__file__).parent / "test_filled.xlsx"
build(test=fill).save(path)
xl = ExcelCompiler(filename=str(path))
ev = lambda ref: xl.evaluate(ref)
fails = []


def close(name, got, want, tol=1e-6):
    ok = isinstance(got, (int, float)) and abs(got - want) <= tol
    print(("PASS " if ok else "FAIL ") + f"{name}: sheet {got!r}  python {want:.6f}")
    if not ok:
        fails.append(name)


close("k spring A", ev("'1 Calibration'!B28"), kA)
close("L0eff spring A", ev("'1 Calibration'!B27"), LA)
close("F0 spring A", ev("'1 Calibration'!B29"), F0)
close("k spring B", ev("'1 Calibration'!J28"), kB)
close("L0eff spring B", ev("'1 Calibration'!J27"), LB)
close("average k", ev("'1 Calibration'!B35"), k)
print("     matched pair says:", ev("'1 Calibration'!B39"), "| elastic check A:", ev("'1 Calibration'!B31"))
close("wP", ev("'2 Prediction'!B22"), wP)
close("wQ", ev("'2 Prediction'!B23"), wQ)
close("wE (W1)", ev("'2 Prediction'!B24"), wE)
lower = L + a + 100 * (wP + wE) / (2 * k)
upper = L + a + 100 * (1.5 * wE + wQ + wP / 2) / k
cross = L + a + 100 * (wP + wQ + 2 * wE) / (2 * k)
close("predicted lower edge", ev("'2 Prediction'!B26"), lower)
close("predicted upper edge", ev("'2 Prediction'!B30"), upper)
close("predicted peak", ev("'2 Prediction'!B29"), 100 * (wE - wP) / (2 * k))
for r in (41, 53, 61, 63, 70, 89):
    b = ev(f"'2 Prediction'!A{r}")
    close(f"prediction table b = {b}", ev(f"'2 Prediction'!B{r}"), 100 * rise_formula(b / 100, k, L / 100, a / 100, wP, wQ, wE))
close("measured lower edge (fit)", ev("'3 Measure W1'!G33"), lower, 1e-6)
close("measured upper edge (fit)", ev("'3 Measure W1'!G34"), upper, 1e-6)
close("lines cross at", ev("'3 Measure W1'!G35"), cross, 1e-6)
close("rise where lines cross", ev("'3 Measure W1'!G36"), 100 * (wQ + wE) / (2 * k), 1e-6)
close("rising slope", ev("'3 Measure W1'!G38"), 1.0, 1e-9)
close("falling slope", ev("'3 Measure W1'!H38"), -1.0, 1e-9)
print("     verdicts:", [ev(f"'3 Measure W1'!J{r}") for r in range(33, 37)])
close("game round 1 average", ev("'5 Route game'!M8"), (12 * 37 + 8 * 33) / 20)
close("game round 5 average", ev("'5 Route game'!M12"), (6 * (14 + 25) + 6 * (25 + 14) + 8 * 28) / 20)
close("game round 9 average", ev("'5 Route game'!M16"), 40)
print("     round 1 check:", ev("'5 Route game'!G8"))
print("\nFAILS:", fails if fails else "none")
