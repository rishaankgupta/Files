# -*- coding: utf-8 -*-
"""Builds VIPAREET_Data_and_Prediction.xlsx (Excel / Google Sheets).

Yellow cells = you type. Green cells = calculated. Run with --test to also build a filled test copy
(work/test_filled.xlsx) whose numbers come from the exact solver, used only to check the formulas.
"""
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import Reference, ScatterChart, Series
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

OUT = Path(__file__).parent.parent / "Spreadsheet"
OUT.mkdir(exist_ok=True)
YEL = PatternFill("solid", fgColor="FFF59D")
GRN = PatternFill("solid", fgColor="C8E6C9")
GRY = PatternFill("solid", fgColor="ECEFF1")
B = Font(bold=True)
H1 = Font(bold=True, size=14, color="1F3A68")
thin = Side(style="thin", color="B0BEC5")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
LOADS = [20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 250]
R0 = 11                       # first calibration row
R1 = R0 + len(LOADS) - 1      # last calibration row


def put(ws, ref, value, fill=None, bold=False, fmt=None):
    c = ws[ref]
    c.value = value
    if fill:
        c.fill = fill
        c.border = BOX
    if bold:
        c.font = B
    if fmt:
        c.number_format = fmt
    return c


def widths(ws, w):
    for col, x in w.items():
        ws.column_dimensions[col].width = x


def build(test=None):
    wb = Workbook()
    # ------------------------------------------------------------------ Start here
    ws = wb.active
    ws.title = "Start here"
    lines = [
        ("VIPAREET: data and prediction workbook", H1),
        ("Yellow cells: you type your measurements. Green cells: the sheet calculates. Do not type in green cells.", None),
        ("Units: lengths in cm, masses in g, forces in N, spring constant k in N/m. g = 9.81 m/s^2.", None),
        ("", None),
        ("Order of work", B),
        ("1. Sheet '1 Calibration': hang each spring unit with loads 20 g to 250 g and type each length.", None),
        ("   It finds k (spring constant), L0eff (natural length, with initial tension and the ring included) and F0.", None),
        ("2. Sheet '2 Prediction': type the link length a, the real weights and the small masses (rings, tabs, springs).", None),
        ("   It draws the predicted tent and tells you which string lengths b to make.", None),
        ("3. Sheets '3 Measure W1' and '4 Measure W2': type the pointer readings before and after pulling the pin.", None),
        ("   They work out the rise, the line fits, the measured peak and edges, and PASS / CHECK against the prediction.", None),
        ("4. Sheet '5 Route game': type how many players chose each route in each round.", None),
        ("", None),
        ("Never type a number you did not measure. Keep blank cells blank.", B),
        ("The prediction uses 'Planned' values (k = 20 N/m, L0 = 6 cm, a = 3 cm, no joint masses) until you enter yours.", None),
    ]
    for i, (t, f) in enumerate(lines, 1):
        c = ws.cell(row=i, column=1, value=t)
        if f:
            c.font = f
    widths(ws, {"A": 120})

    # ------------------------------------------------------------------ 1 Calibration
    cal = wb.create_sheet("1 Calibration")
    put(cal, "A1", "1. Spring calibration: length against total force", None).font = H1
    put(cal, "A2", "Type the POINTER reading for each total hanging mass. L = reading - H0 is the length from the "
                   "top of the peg to the bearing point. Use? = 0 for points where the spring has not started to stretch.")
    for col0, unit, ring, extra_note in (("A", "A", "P", "ring P hangs below spring A: its weight is part of the load"),
                                         ("I", "B", "Q", "ring Q is above spring B: not part of its load")):
        c = ord(col0) - 65
        col = lambda n: chr(65 + c + n)
        put(cal, f"{col(0)}4", f"SPRING UNIT {unit} (" + ("spring A + ring P" if unit == "A" else "ring Q + spring B") + ")",
            bold=True)
        put(cal, f"{col(0)}5", f"Mass of spring {unit} (g)")
        put(cal, f"{col(0)}6", f"Mass of ring {ring} (g)")
        put(cal, f"{col(0)}7", "Unloaded length, hand rule (cm)")
        put(cal, f"{col(0)}8", "H0: pointer with empty hanger on peg (cm)")
        put(cal, f"{col(0)}9", "Lightest load again after 250 g (cm)")
        for r in (5, 6, 7, 8, 9):
            put(cal, f"{col(1)}{r}", None, YEL, fmt="0.00")
        put(cal, f"{col(2)}6", extra_note)
        for j, h in enumerate(["Total hanging mass (g)", "Pointer reading (cm)", "Use? (1/0)", "F total (N)",
                               "used", "L = reading - H0", "Line L (cm)", "|L - line| (mm)"]):
            put(cal, f"{col(j)}10", h, GRY, bold=True)
        for i, m in enumerate(LOADS):
            r = R0 + i
            put(cal, f"{col(0)}{r}", m, YEL)
            put(cal, f"{col(1)}{r}", None, YEL, fmt="0.00")
            put(cal, f"{col(2)}{r}", 1, YEL)
            ring_part = f"+${col(1)}$6" if unit == "A" else ""
            put(cal, f"{col(3)}{r}", f"=9.81*({col(0)}{r}{ring_part}+${col(1)}$5/2)/1000", GRN, fmt="0.0000")
            put(cal, f"{col(4)}{r}", f"=IF(AND(ISNUMBER({col(5)}{r}),{col(2)}{r}=1),1,0)", GRN)
            put(cal, f"{col(5)}{r}", f"=IF(AND(ISNUMBER({col(1)}{r}),ISNUMBER(${col(1)}$8)),{col(1)}{r}-${col(1)}$8,\"\")",
                GRN, fmt="0.00")
            put(cal, f"{col(6)}{r}", f"=IF(ISNUMBER(${col(1)}$27),${col(1)}$27+${col(1)}$26*{col(3)}{r},\"\")", GRN,
                fmt="0.00")
            put(cal, f"{col(7)}{r}", f"=IF({col(4)}{r}=1,ABS({col(5)}{r}-{col(6)}{r})*10,\"\")", GRN, fmt="0.0")
        rng = lambda n: f"{col(n)}{R0}:{col(n)}{R1}"
        sums = [("n (points used)", f"=SUM({rng(4)})"), ("sum F", f"=SUMPRODUCT({rng(4)},{rng(3)})"),
                ("sum L", f"=SUMPRODUCT({rng(4)},{rng(5)})"),
                ("sum F*F", f"=SUMPRODUCT({rng(4)},{rng(3)},{rng(3)})"),
                ("sum F*L", f"=SUMPRODUCT({rng(4)},{rng(3)},{rng(5)})")]
        for j, (lab, f) in enumerate(sums):
            put(cal, f"{col(2)}{26 + j}", lab)
            put(cal, f"{col(3)}{26 + j}", f, GRN, fmt="0.0000")
        n, sx, sy, sxx, sxy = (f"${col(3)}${26 + j}" for j in range(5))
        res = [("slope (cm per N)", f"=IF({n}>=3,({n}*{sxy}-{sx}*{sy})/({n}*{sxx}-{sx}^2),\"need 3 points\")"),
               ("L0eff (cm)", f"=IF(ISNUMBER(${col(1)}$26),({sy}-${col(1)}$26*{sx})/{n},\"\")"),
               ("k (N/m)", f"=IF(ISNUMBER(${col(1)}$26),100/${col(1)}$26,\"\")"),
               ("F0 initial tension (N)",
                f"=IF(AND(ISNUMBER(${col(1)}$28),ISNUMBER(${col(1)}$7)),MAX(0,${col(1)}$28*(${col(1)}$7-${col(1)}$27)/100),\"\")"),
               ("largest |L - line| (mm)", f"=IF(${col(1)}$25>0,MAX({rng(7)}),\"\")"),
               ("returns to its length?",
                f"=IF(AND(ISNUMBER(${col(1)}$9),ISNUMBER(${col(1)}${R0})),IF(ABS(${col(1)}$9-${col(1)}${R0})<=0.1,"
                f"\"OK (within 1 mm)\",\"NO: do not use this spring\"),\"\")")]
        put(cal, f"{col(0)}25", "points used")
        put(cal, f"{col(1)}25", f"={n}", GRN)
        for j, (lab, f) in enumerate(res):
            put(cal, f"{col(0)}{26 + j}", lab, bold=True)
            put(cal, f"{col(1)}{26 + j}", f, GRN, fmt="0.000")
    put(cal, "A34", "PAIR", bold=True)
    pair = [("average k (N/m)", "=IF(AND(ISNUMBER(B28),ISNUMBER(J28)),(B28+J28)/2,\"\")"),
            ("average L0eff (cm)", "=IF(AND(ISNUMBER(B27),ISNUMBER(J27)),(B27+J27)/2,\"\")"),
            ("k difference (%)", "=IF(ISNUMBER(B35),ABS(B28-J28)/B35*100,\"\")"),
            ("L0eff difference (mm)", "=IF(ISNUMBER(B36),ABS(B27-J27)*10,\"\")"),
            ("matched pair?", "=IF(ISNUMBER(B37),IF(AND(B37<=3,B38<=1),\"YES: k within 3% and L0eff within 1 mm\","
                              "\"NO: try another pair\"),\"\")")]
    for j, (lab, f) in enumerate(pair):
        put(cal, f"A{35 + j}", lab, bold=True)
        put(cal, f"B{35 + j}", f, GRN, fmt="0.000")
    widths(cal, {"A": 34, "B": 14, "C": 12, "D": 12, "E": 7, "F": 14, "G": 11, "H": 13,
                 "I": 34, "J": 14, "K": 12, "L": 12, "M": 7, "N": 14, "O": 11, "P": 13})
    for unit, col_len, col_F in (("A", "F", "D"), ("B", "N", "L")):
        ch = ScatterChart()
        ch.title = f"Spring unit {unit}: length against force"
        ch.x_axis.title, ch.y_axis.title = "F total (N)", "length (cm)"
        xs = Reference(cal, min_col=ord(col_F) - 64, min_row=R0, max_row=R1)
        ys = Reference(cal, min_col=ord(col_len) - 64, min_row=R0, max_row=R1)
        s = Series(ys, xs, title="measured")
        s.marker.symbol, s.graphicalProperties.line.noFill = "circle", True
        ch.series.append(s)
        ys2 = Reference(cal, min_col=ord(col_len) - 64 + 1, min_row=R0, max_row=R1)
        ch.series.append(Series(ys2, xs, title="straight line"))
        ch.height, ch.width = 7, 12
        cal.add_chart(ch, "A42" if unit == "A" else "I42")

    # ------------------------------------------------------------------ 2 Prediction
    pr = wb.create_sheet("2 Prediction")
    put(pr, "A1", "2. Prediction of the tent", None).font = H1
    for j, h in enumerate(["Quantity", "Planned (report)", "Yours (measured)", "USED", "Where it comes from"]):
        put(pr, f"{'ABCDE'[j]}3", h, GRY, bold=True)
    rows = [("k (N/m)", 20, "='1 Calibration'!B35", "average of the two springs"),
            ("L0eff (cm)", 6, "='1 Calibration'!B36", "average of the two springs"),
            ("link length a (cm)", 3, None, "measure the assembled link (guide)"),
            ("weight W1 total (g)", 200, None, "hanger + slotted masses, weighed"),
            ("weight W2 total (g)", 150, None, "hanger + slotted masses, weighed"),
            ("ring P (g)", 0, "='1 Calibration'!B6", "from calibration sheet"),
            ("ring Q (g)", 0, "='1 Calibration'!J6", "from calibration sheet"),
            ("ring E (g)", 0, None, "weigh it"),
            ("each link tab (g)", 0, None, "weigh one tab"),
            ("spring A (g)", 0, "='1 Calibration'!B5", "from calibration sheet"),
            ("spring B (g)", 0, "='1 Calibration'!J5", "from calibration sheet"),
            ("pointer + tape (g)", 0, None, "weigh it"),
            ("space from pegs down to tray (cm)", 69, None, "measure on the stand"),
            ("height of hanger + masses (cm)", 12, None, "measure")]
    for i, (lab, plan, mine, note) in enumerate(rows):
        r = 4 + i
        put(pr, f"A{r}", lab, bold=True)
        put(pr, f"B{r}", plan, GRY)
        if mine:
            put(pr, f"C{r}", mine, GRN, fmt="0.000")
        else:
            put(pr, f"C{r}", None, YEL, fmt="0.00")
        put(pr, f"D{r}", f"=IF(ISNUMBER(C{r}),C{r},B{r})", GRN, fmt="0.000")
        put(pr, f"E{r}", note)
    put(pr, "A19", "STATUS", bold=True)
    put(pr, "B19", "=IF(AND(ISNUMBER(C4),ISNUMBER(C5),ISNUMBER(C6)),\"Using YOUR measured k, L0eff and a\","
                   "\"Using PLANNED values for some inputs: calibrate and measure a\")", GRN)
    k, L, a = "'2 Prediction'!$D$4", "'2 Prediction'!$D$5", "'2 Prediction'!$D$6"
    put(pr, "A21", "Weights at the joints (N)", bold=True)
    put(pr, "B21", "for W1", GRY, True)
    put(pr, "C21", "for W2", GRY, True)
    put(pr, "A22", "wP = ring P + half spring A + tab")
    put(pr, "A23", "wQ = ring Q + half spring B + tab")
    put(pr, "A24", "wE = W + ring E + pointer + half spring B")
    for col, wrow in (("B", 7), ("C", 8)):
        put(pr, f"{col}22", "=9.81*($D$9+$D$13/2+$D$12)/1000", GRN, fmt="0.0000")
        put(pr, f"{col}23", "=9.81*($D$10+$D$14/2+$D$12)/1000", GRN, fmt="0.0000")
        put(pr, f"{col}24", f"=9.81*($D${wrow}+$D$11+$D$15+$D$14/2)/1000", GRN, fmt="0.0000")
    keys = [("lower edge: rise starts at b =", "=$D$5+$D$6+100*({P}+{E})/(2*$D$4)"),
            ("flat top starts at b =", "=$D$5+$D$6+100*{E}/$D$4"),
            ("flat top ends at b =", "=$D$5+$D$6+100*({P}+{Q}+{E})/$D$4"),
            ("biggest rise (cm)", "=100*({E}-{P})/(2*$D$4)"),
            ("upper edge: rise ends at b =", "=$D$5+$D$6+100*(1.5*{E}+{Q}+{P}/2)/$D$4"),
            ("fitted lines should cross at b =", "=$D$5+$D$6+100*({P}+{Q}+2*{E})/(2*$D$4)"),
            ("...at a rise of (cm)", "=100*({Q}+{E})/(2*$D$4)"),
            ("make strings from b = (cm)", "=ROUNDDOWN(B26-3,0)"),
            ("...to b = (cm), 1 cm steps", "=ROUNDUP(B30+3,0)"),
            ("deepest bottom of weight (cm)",
             "=MAX(2*$D$5+$D$6+100*({P}+{Q}+2*{E})/$D$4,$D$5+100*({E}+{P})/(2*$D$4)+B34)+$D$17"),
            ("fits above the tray?", "=IF(B35<=$D$16-5,\"YES\",\"NO: raise the top bar or use shorter strings\")")]
    put(pr, "A26", "", None)
    for i, (lab, f) in enumerate(keys):
        r = 26 + i
        put(pr, f"A{r}", lab, bold=True)
        for col in ("B", "C"):
            P, Q, E = f"{col}$22", f"{col}$23", f"{col}$24"
            ff = f.format(P=P, Q=Q, E=E).replace("B26", f"{col}26").replace("B30", f"{col}30") \
                .replace("B34", f"{col}34").replace("B35", f"{col}35")
            put(pr, f"{col}{r}", ff, GRN, fmt="0.00")
    put(pr, "A39", "Predicted rise (cm) for each b", bold=True)
    for j, h in enumerate(["b (cm)", "rise W1 (cm)", "rise W2 (cm)"]):
        put(pr, f"{'ABC'[j]}40", h, GRY, True)
    rise = ("=IF({k}*({b}-{a}-{L})/100<=({P}+{E})/2,0,IF({k}*({b}-{a}-{L})/100<={E},(2*{b}-{a})-({L}+100*({E}+{P})/(2*{k})+{b}),"
            "IF({k}*({b}-{a}-{L})/100<={P}+{Q}+{E},100*({E}-{P})/(2*{k}),(2*{L}+{a}+100*({P}+{Q}+2*{E})/{k})-({L}+100*({E}+{P})/(2*{k})+{b}))))")
    for i in range(49):
        r = 41 + i
        put(pr, f"A{r}", 8 + 0.5 * i, GRY, fmt="0.0")
        for col, wc in (("B", "B"), ("C", "C")):
            put(pr, f"{col}{r}", rise.format(k="$D$4", L="$D$5", a="$D$6", b=f"$A{r}", P=f"${wc}$22",
                                             Q=f"${wc}$23", E=f"${wc}$24"), GRN, fmt="0.00")
    ch = ScatterChart()
    ch.title, ch.x_axis.title, ch.y_axis.title = "PREDICTED rise against b", "b (cm)", "rise (cm)"
    xs = Reference(pr, min_col=1, min_row=41, max_row=89)
    for col, t in ((2, "W1"), (3, "W2")):
        ch.series.append(Series(Reference(pr, min_col=col, min_row=41, max_row=89), xs, title=t))
    ch.height, ch.width = 8, 15
    pr.add_chart(ch, "G3")
    widths(pr, {"A": 36, "B": 18, "C": 18, "D": 12, "E": 36})

    # ------------------------------------------------------------------ 3 and 4 Measurements
    for sheet, wname, wc in (("3 Measure W1", "W1", "B"), ("4 Measure W2", "W2", "C")):
        me = wb.create_sheet(sheet)
        put(me, "A1", f"{sheet[0]}. Measurements with weight {wname}", None).font = H1
        put(me, "A2", "Pointer readings in cm (depth: the number grows downward). Rise = before - after. "
                      "Override: R = rising side, F = falling side, X = ignore this row.")
        heads = ["b on jig (cm)", "b checked (cm)", "b used", "before 1", "before 2", "before 3", "after 1", "after 2",
                 "after 3", "rise 1", "rise 2", "rise 3", "mean rise", "+/- (half range)", "predicted",
                 "measured - predicted", "case", "override", "rising?", "falling?"]
        for j, h in enumerate(heads):
            put(me, f"{chr(65 + j)}4", h, GRY, True)
        P, Q, E = (f"'2 Prediction'!${wc}${r}" for r in (22, 23, 24))
        for i in range(25):
            r = 5 + i
            for col in "ABDEFGHIR":
                put(me, f"{col}{r}", None, YEL, fmt="0.00")
            put(me, f"C{r}", f"=IF(ISNUMBER(B{r}),B{r},IF(ISNUMBER(A{r}),A{r},\"\"))", GRN, fmt="0.00")
            for j, (bc, ac) in enumerate((("D", "G"), ("E", "H"), ("F", "I"))):
                put(me, f"{'JKL'[j]}{r}", f"=IF(AND(ISNUMBER({bc}{r}),ISNUMBER({ac}{r})),{bc}{r}-{ac}{r},\"\")", GRN,
                    fmt="0.00")
            put(me, f"M{r}", f"=IF(COUNT(J{r}:L{r})>0,AVERAGE(J{r}:L{r}),\"\")", GRN, fmt="0.00")
            put(me, f"N{r}", f"=IF(COUNT(J{r}:L{r})>1,(MAX(J{r}:L{r})-MIN(J{r}:L{r}))/2,\"\")", GRN, fmt="0.00")
            T = f"{k}*(C{r}-{a}-{L})/100"
            put(me, f"O{r}", "=IF(ISNUMBER(C{r}),".format(r=r) + rise.format(k=k, L=L, a=a, b=f"C{r}", P=P, Q=Q, E=E)[1:]
                + ",\"\")", GRN, fmt="0.00")
            put(me, f"P{r}", f"=IF(AND(ISNUMBER(M{r}),ISNUMBER(O{r})),M{r}-O{r},\"\")", GRN, fmt="0.00")
            put(me, f"Q{r}", f"=IF(ISNUMBER(C{r}),IF({T}<=({P}+{E})/2,\"iii\",IF({T}<={E},\"ii\",IF({T}<={P}+{Q}+{E},"
                             f"\"flat\",\"i\"))),\"\")", GRN)
            put(me, f"S{r}", f"=IF(NOT(ISNUMBER(M{r})),0,IF(R{r}=\"X\",0,IF(R{r}=\"R\",1,IF(R{r}=\"F\",0,"
                             f"IF(AND(Q{r}=\"ii\",M{r}>0.2),1,0)))))", GRN)
            put(me, f"T{r}", f"=IF(NOT(ISNUMBER(M{r})),0,IF(R{r}=\"X\",0,IF(R{r}=\"F\",1,IF(R{r}=\"R\",0,"
                             f"IF(Q{r}=\"i\",1,0)))))", GRN)
        fits = []
        for side, flag, row0 in (("RISING side", "S", 32), ("FALLING side", "T", 39)):
            put(me, f"A{row0}", side + " straight line: rise = m x b + c", bold=True)
            f = f"{flag}5:{flag}29"
            cells = [("points", f"=SUM({f})"), ("sum b", f"=SUMPRODUCT({f},C5:C29)"),
                     ("sum rise", f"=SUMPRODUCT({f},M5:M29)"), ("sum b*b", f"=SUMPRODUCT({f},C5:C29,C5:C29)"),
                     ("sum b*rise", f"=SUMPRODUCT({f},C5:C29,M5:M29)")]
            for j, (lab, ff) in enumerate(cells):
                put(me, f"A{row0 + 1 + j}", lab)
                put(me, f"B{row0 + 1 + j}", ff, GRN, fmt="0.000")
            n, sx, sy, sxx, sxy = (f"$B${row0 + 1 + j}" for j in range(5))
            put(me, f"C{row0 + 1}", "slope m", bold=True)
            put(me, f"D{row0 + 1}", f"=IF({n}>=2,({n}*{sxy}-{sx}*{sy})/({n}*{sxx}-{sx}^2),\"need 2 points\")", GRN,
                fmt="0.000")
            put(me, f"C{row0 + 2}", "intercept c", bold=True)
            put(me, f"D{row0 + 2}", f"=IF(ISNUMBER(D{row0 + 1}),({sy}-D{row0 + 1}*{sx})/{n},\"\")", GRN, fmt="0.000")
            fits.append((f"D{row0 + 1}", f"D{row0 + 2}"))
        (m1, c1), (m2, c2) = fits
        put(me, "F32", "RESULT", GRY, True)
        put(me, "G32", "measured", GRY, True)
        put(me, "H32", "predicted", GRY, True)
        put(me, "I32", "difference", GRY, True)
        put(me, "J32", "within 1 cm?", GRY, True)
        ok = f"AND(ISNUMBER({m1}),ISNUMBER({m2}))"
        res = [("lower edge b (cm)", f"=IF(ISNUMBER({m1}),-{c1}/{m1},\"\")", f"='2 Prediction'!{wc}26"),
               ("upper edge b (cm)", f"=IF(ISNUMBER({m2}),-{c2}/{m2},\"\")", f"='2 Prediction'!{wc}30"),
               ("lines cross at b (cm)", f"=IF({ok},({c2}-{c1})/({m1}-{m2}),\"\")", f"='2 Prediction'!{wc}31"),
               ("rise where lines cross (cm)", f"=IF({ok},{m1}*G35+{c1},\"\")", f"='2 Prediction'!{wc}32")]
        for j, (lab, fm, fp) in enumerate(res):
            r = 33 + j
            put(me, f"F{r}", lab, bold=True)
            put(me, f"G{r}", fm, GRN, fmt="0.00")
            put(me, f"H{r}", fp, GRN, fmt="0.00")
            put(me, f"I{r}", f"=IF(AND(ISNUMBER(G{r}),ISNUMBER(H{r})),G{r}-H{r},\"\")", GRN, fmt="0.00")
            put(me, f"J{r}", f"=IF(ISNUMBER(I{r}),IF(ABS(I{r})<=1,\"PASS\",\"CHECK\"),\"\")", GRN)
        put(me, "F38", "slopes (expect +1 and -1)", bold=True)
        put(me, "G38", f"={m1}", GRN, fmt="0.00")
        put(me, "H38", f"={m2}", GRN, fmt="0.00")
        ch = ScatterChart()
        ch.title, ch.x_axis.title, ch.y_axis.title = f"{wname}: measured and predicted rise", "b (cm)", "rise (cm)"
        s = Series(Reference(me, min_col=13, min_row=5, max_row=29), Reference(me, min_col=3, min_row=5, max_row=29),
                   title="measured mean")
        s.marker.symbol, s.graphicalProperties.line.noFill = "circle", True
        ch.series.append(s)
        col = 2 if wc == "B" else 3
        ch.series.append(Series(Reference(pr, min_col=col, min_row=41, max_row=89),
                                Reference(pr, min_col=1, min_row=41, max_row=89), title="predicted"))
        ch.height, ch.width = 8, 15
        me.add_chart(ch, "L32")
        widths(me, {c: 10 for c in "BCDEFGHIJKLMNOPQRST"})
        me.column_dimensions["A"].width = 16
        me.column_dimensions["F"].width = 26

    # ------------------------------------------------------------------ 5 Route game
    rg = wb.create_sheet("5 Route game")
    put(rg, "A1", "5. Route game record", None).font = H1
    put(rg, "A3", "minutes per driver on S-P and Q-E", bold=True)
    put(rg, "D3", 1, YEL)
    put(rg, "A4", "minutes on fixed roads S-Q and P-E", bold=True)
    put(rg, "D4", 25, YEL)
    put(rg, "A5", "minutes on the shortcut P-Q", bold=True)
    put(rg, "D5", 0, YEL)
    heads = ["round", "shortcut open? (1/0)", "on S-P-E", "on S-Q-E", "on S-P-Q-E", "players", "check",
             "cars on S-P", "cars on Q-E", "time S-P-E", "time S-Q-E", "time S-P-Q-E", "average time", "theory"]
    for j, h in enumerate(heads):
        put(rg, f"{chr(65 + j)}7", h, GRY, True)
    for i in range(12):
        r = 8 + i
        put(rg, f"A{r}", i + 1, GRY)
        put(rg, f"B{r}", (0 if i < 4 else 1) if i < 10 else None, YEL)
        for col in "CDE":
            put(rg, f"{col}{r}", None, YEL)
        put(rg, f"F{r}", f"=IF(COUNT(C{r}:E{r})>0,SUM(C{r}:E{r}),\"\")", GRN)
        put(rg, f"G{r}", f"=IF(ISNUMBER(F{r}),IF(AND(B{r}=0,N(E{r})>0),\"CHECK: shortcut closed\","
                         f"IF(F{r}=20,\"ok\",\"CHECK: not 20 players\")),\"\")", GRN)
        put(rg, f"H{r}", f"=IF(ISNUMBER(F{r}),N(C{r})+N(E{r}),\"\")", GRN)
        put(rg, f"I{r}", f"=IF(ISNUMBER(F{r}),N(D{r})+N(E{r}),\"\")", GRN)
        put(rg, f"J{r}", f"=IF(ISNUMBER(F{r}),$D$3*H{r}+$D$4,\"\")", GRN)
        put(rg, f"K{r}", f"=IF(ISNUMBER(F{r}),$D$4+$D$3*I{r},\"\")", GRN)
        put(rg, f"L{r}", f"=IF(AND(ISNUMBER(F{r}),B{r}=1),$D$3*H{r}+$D$5+$D$3*I{r},\"\")", GRN)
        put(rg, f"M{r}", f"=IF(ISNUMBER(F{r}),(N(C{r})*J{r}+N(D{r})*K{r}+IF(B{r}=1,N(E{r})*L{r},0))/F{r},\"\")", GRN,
            fmt="0.00")
        put(rg, f"N{r}", f"=IF(ISNUMBER(B{r}),IF(B{r}=1,40,35),\"\")", GRN)
    ch = ScatterChart()
    ch.title, ch.x_axis.title, ch.y_axis.title = "Average travel time per round", "round", "minutes"
    xs = Reference(rg, min_col=1, min_row=8, max_row=19)
    s = Series(Reference(rg, min_col=13, min_row=8, max_row=19), xs, title="measured average")
    s.marker.symbol = "circle"
    ch.series.append(s)
    ch.series.append(Series(Reference(rg, min_col=14, min_row=8, max_row=19), xs, title="theory (35 or 40)"))
    ch.height, ch.width = 8, 15
    rg.add_chart(ch, "B22")
    widths(rg, {c: 12 for c in "ABCDEFGHIJKLMN"})
    rg.column_dimensions["G"].width = 24

    for wsx in wb.worksheets:
        for row in wsx.iter_rows():
            for c in row:
                if c.alignment is None or not c.alignment.wrap_text:
                    c.alignment = Alignment(vertical="center")
    if test:
        test(wb)
    return wb


if __name__ == "__main__":
    build().save(OUT / "VIPAREET_Data_and_Prediction.xlsx")
    print("saved", OUT / "VIPAREET_Data_and_Prediction.xlsx")
