# -*- coding: utf-8 -*-
"""Builds Route_Game_Kit.pdf (A4) and Poster_Layout.pdf (tri-fold panels, real size)."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import cm, inch
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

ROOT = Path(__file__).parent.parent
FIG = ROOT / "work" / "figs"
NAVY = colors.HexColor("#1F3A68")
RED = colors.HexColor("#B03A2E")
GREEN = colors.HexColor("#2E7D32")
LIGHT = colors.HexColor("#E3EAF5")
YELLOW = colors.HexColor("#FFF59D")


def wrap(c, text, x, y, width, font="Helvetica", size=11, leading=None, color=colors.black):
    """Draw wrapped text; returns the y below the last line."""
    leading = leading or size * 1.3
    c.setFont(font, size)
    c.setFillColor(color)
    for para in text.split("\n"):
        words, line = para.split(" "), ""
        for w in words:
            trial = (line + " " + w).strip()
            if c.stringWidth(trial, font, size) <= width:
                line = trial
            else:
                c.drawString(x, y, line)
                y -= leading
                line = w
        c.drawString(x, y, line)
        y -= leading
    c.setFillColor(colors.black)
    return y


def image(c, path, x, y_top, width):
    ir = ImageReader(str(path))
    w, h = ir.getSize()
    height = width * h / w
    c.drawImage(ir, x, y_top - height, width, height)
    return y_top - height


# ====================================================================== ROUTE GAME KIT
def game_kit():
    path = ROOT / "Route_Game" / "Route_Game_Kit.pdf"
    path.parent.mkdir(exist_ok=True)
    c = canvas.Canvas(str(path), pagesize=A4)
    W, H = A4
    # ---- page 1: host instructions
    c.setFont("Helvetica-Bold", 18)
    c.drawString(2 * cm, H - 2.3 * cm, "VIPAREET Route Game - host instructions")
    steps = [
        "YOU NEED: 20 players; 1 host (reads rules, announces times); 1 collector (collects slips); 1 recorder "
        "(fills the round record sheet or the spreadsheet); the big map (page 2) on a wall or projector; 20 car "
        "tokens; this kit printed; pens; a small prize for the lowest total time. Time: about 40 minutes.",
        "BEFORE: cut out each player's 10 slips (pages 4-23: one page per player). Write player numbers 1-20 on "
        "the car tokens. Put the shortcut strip (green, P to Q) away: it is CLOSED in rounds 1-4.",
        "1. Read the player rules (page 3) aloud. Show the map. Say: the shortcut is closed for now.",
        "2. Each round: every player secretly circles ONE route on that round's slip and folds it. No talking.",
        "3. The collector collects all 20 slips. The recorder counts how many chose TOP, BOTTOM and ZIGZAG.",
        "4. Work out the times (or type the counts into the spreadsheet, sheet '5 Route game'):\n"
        "   cars on S-P = TOP + ZIGZAG;   cars on Q-E = BOTTOM + ZIGZAG\n"
        "   TOP time = (cars on S-P) + 25;   BOTTOM time = 25 + (cars on Q-E)\n"
        "   ZIGZAG time = (cars on S-P) + 0 + (cars on Q-E)",
        "5. Announce the three times loudly and write them on the board. Each player writes their own time on "
        "the score sheet (page 25). Move the car tokens onto the routes so everybody sees the traffic.",
        "6. Rounds 1-4: shortcut CLOSED. Before round 5, open the shortcut (put the green strip on the map) and "
        "say: 'a new free road has opened'. Rounds 5-10: shortcut OPEN.",
        "7. After round 10: add up each player's 10 times. Lowest total wins the prize. Then show the graph of the "
        "average time per round (spreadsheet) and ask: did the new road make us faster or slower?",
        "THEORY TO COMPARE WITH (do not tell the players before the game): with the shortcut closed, players "
        "should settle at 10 TOP and 10 BOTTOM, 35 minutes each. With it open, everyone should end on ZIGZAG at "
        "40 minutes, because ZIGZAG beats both other routes whatever the others do.",
        "FAIRNESS: slips are secret; nobody may change a slip after handing it in; the host never hints. If two "
        "players finish level, the one with the lower time in round 10 wins.",
    ]
    y = H - 3.3 * cm
    for s in steps:
        y = wrap(c, s, 2 * cm, y, W - 4 * cm, size=10.5, leading=13.5) - 4
    c.showPage()
    # ---- page 2: the map (landscape)
    c.setPageSize(landscape(A4))
    LW, LH = landscape(A4)
    image(c, FIG / "game_map_big.png", 1 * cm, LH - 1 * cm, LW - 2 * cm)
    c.showPage()
    c.setPageSize(A4)
    # ---- page 3: player rules
    c.setFont("Helvetica-Bold", 22)
    c.drawString(2 * cm, H - 2.6 * cm, "Player rules")
    rules = ["You are a driver. You want to get from S to E as fast as you can.",
             "Each round you secretly choose ONE route and circle it on your slip:",
             "   TOP = S - P - E          BOTTOM = S - Q - E          ZIGZAG = S - P - Q - E (only when open)",
             "Roads S-P and Q-E take 1 minute for EVERY car on that road. 10 cars on S-P means 10 minutes.",
             "Roads S-Q and P-E always take 25 minutes.",
             "The shortcut P-Q takes 0 minutes, but it is open only from round 5.",
             "After each round the times are announced. Write your time on the score sheet.",
             "After 10 rounds, the player with the LOWEST total time wins.",
             "No talking about your choice. Think for yourself."]
    y = H - 4 * cm
    for r in rules:
        y = wrap(c, r, 2 * cm, y, W - 4 * cm, size=13, leading=17) - 8
    c.showPage()
    # ---- pages 4-23: slips (10 per player)
    for player in range(1, 21):
        c.setFont("Helvetica-Bold", 12)
        c.drawString(2 * cm, H - 1.4 * cm, f"PLAYER {player}  -  cut along the lines; hand in ONE slip per round")
        sw, sh = (W - 3 * cm) / 2, (H - 3 * cm) / 5
        for i in range(10):
            col, row = i % 2, i // 2
            x0, y0 = 1.5 * cm + col * sw, H - 2 * cm - (row + 1) * sh
            c.setDash(3, 3)
            c.rect(x0, y0, sw, sh)
            c.setDash()
            c.setFont("Helvetica-Bold", 13)
            c.drawString(x0 + 0.4 * cm, y0 + sh - 0.9 * cm, f"Player {player}     Round {i + 1}")
            c.setFont("Helvetica", 9)
            c.drawString(x0 + 0.4 * cm, y0 + sh - 1.5 * cm, "Circle ONE route:")
            opts = ["TOP   (S - P - E)", "BOTTOM   (S - Q - E)",
                    "ZIGZAG   (S - P - Q - E)" + ("   closed this round" if i < 4 else "")]
            for j, o in enumerate(opts):
                c.setFont("Helvetica-Bold" if j < 2 or i >= 4 else "Helvetica-Oblique", 11)
                if j == 2 and i < 4:
                    c.setFillColor(colors.grey)
                c.drawString(x0 + 0.8 * cm, y0 + sh - (2.3 + 0.75 * j) * cm, o)
                c.setFillColor(colors.black)
        c.showPage()
    # ---- page 24: round record sheet
    c.setPageSize(landscape(A4))
    c.setFont("Helvetica-Bold", 15)
    c.drawString(1.5 * cm, LH - 1.6 * cm, "Round record sheet (recorder)  -  same columns as spreadsheet sheet '5 Route game'")
    heads = ["Round", "Shortcut\nopen?", "TOP", "BOTTOM", "ZIGZAG", "Total\n(=20?)", "Cars on\nS-P", "Cars on\nQ-E",
             "TOP\ntime", "BOTTOM\ntime", "ZIGZAG\ntime", "Average\ntime", "Theory"]
    colw = (LW - 3 * cm) / len(heads)
    y_top = LH - 2.4 * cm
    rowh = 1.25 * cm
    for j, h in enumerate(heads):
        c.setFillColor(LIGHT)
        c.rect(1.5 * cm + j * colw, y_top - rowh, colw, rowh, fill=1)
        c.setFillColor(colors.black)
        for k, part in enumerate(h.split("\n")):
            c.setFont("Helvetica-Bold", 9)
            c.drawCentredString(1.5 * cm + (j + 0.5) * colw, y_top - 0.5 * cm - k * 0.4 * cm, part)
    for r in range(10):
        y = y_top - (r + 2) * rowh
        for j in range(len(heads)):
            c.rect(1.5 * cm + j * colw, y, colw, rowh)
        c.setFont("Helvetica", 11)
        c.drawCentredString(1.5 * cm + 0.5 * colw, y + 0.45 * cm, str(r + 1))
        c.drawCentredString(1.5 * cm + 1.5 * colw, y + 0.45 * cm, "no" if r < 4 else "YES")
        c.drawCentredString(1.5 * cm + 12.5 * colw, y + 0.45 * cm, "35" if r < 4 else "40")
    wrap(c, "Average time = (TOP count x TOP time + BOTTOM count x BOTTOM time + ZIGZAG count x ZIGZAG time) / 20",
         1.5 * cm, y - 0.8 * cm, LW - 3 * cm, size=10)
    c.showPage()
    # ---- page 25: player score sheet
    c.setFont("Helvetica-Bold", 15)
    c.drawString(1.5 * cm, LH - 1.6 * cm, "Player score sheet: each player's time in each round (lowest total wins)")
    heads = ["Player"] + [f"R{i}" for i in range(1, 11)] + ["TOTAL"]
    colw = (LW - 3 * cm) / len(heads)
    rowh = 0.8 * cm
    y_top = LH - 2.3 * cm
    for j, h in enumerate(heads):
        c.setFillColor(LIGHT)
        c.rect(1.5 * cm + j * colw, y_top - rowh, colw, rowh, fill=1)
        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 9)
        c.drawCentredString(1.5 * cm + (j + 0.5) * colw, y_top - 0.55 * cm, h)
    for p in range(20):
        y = y_top - (p + 2) * rowh
        for j in range(len(heads)):
            c.rect(1.5 * cm + j * colw, y, colw, rowh)
        c.setFont("Helvetica", 9)
        c.drawCentredString(1.5 * cm + 0.5 * colw, y + 0.27 * cm, str(p + 1))
    c.showPage()
    # ---- page 26: time board
    c.setFont("Helvetica-Bold", 30)
    c.drawCentredString(LW / 2, LH - 3 * cm, "THIS ROUND")
    for i, (name, route) in enumerate((("TOP", "S - P - E"), ("BOTTOM", "S - Q - E"), ("ZIGZAG", "S - P - Q - E"))):
        y = LH - (6.5 + 4.5 * i) * cm
        c.setFont("Helvetica-Bold", 34)
        c.drawString(3 * cm, y, f"{name}")
        c.setFont("Helvetica", 18)
        c.drawString(3 * cm, y - 1 * cm, route)
        c.rect(13 * cm, y - 1.4 * cm, 7 * cm, 3 * cm)
        c.setFont("Helvetica-Bold", 30)
        c.drawString(20.6 * cm, y - 0.2 * cm, "minutes")
    c.showPage()
    c.save()
    return path


# ====================================================================== POSTER
def box(c, x, y, w, h, title, fill=LIGHT):
    c.setFillColor(fill)
    c.setStrokeColor(NAVY)
    c.roundRect(x, y, w, h, 12, fill=1)
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 26)
    c.drawString(x + 18, y + h - 38, title)
    c.setFillColor(colors.black)


def placeholder(c, x, y, w, h, text):
    c.setFillColor(YELLOW)
    c.setStrokeColor(RED)
    c.setDash(10, 6)
    c.rect(x, y, w, h, fill=1)
    c.setDash()
    wrap(c, text, x + 20, y + h / 2 + 20, w - 40, font="Helvetica-Bold", size=22, leading=28, color=RED)


def poster():
    path = ROOT / "Poster" / "Poster_Layout.pdf"
    path.parent.mkdir(exist_ok=True)
    side, mid, H = 12 * inch, 24 * inch, 36 * inch
    c = canvas.Canvas(str(path))
    m = 0.6 * inch
    # ------------------------------------------------ LEFT panel
    c.setPageSize((side, H))
    y = H - m
    c.setFont("Helvetica-Bold", 44)
    c.setFillColor(RED)
    c.drawString(m, y - 44, "Can a NEW road")
    c.drawString(m, y - 96, "make EVERYONE")
    c.drawString(m, y - 148, "slower?")
    c.setFillColor(colors.black)
    y = wrap(c, "In 1968 Dietrich Braess showed with an example that it can. Each driver picks the route that is "
                "fastest for himself, not for everyone.", m, y - 200, side - 2 * m, size=20, leading=26)
    y = image(c, FIG / "fig_game_map.png", m, y - 10, side - 2 * m) - 10
    box(c, m, y - 330, side - 2 * m, 320, "Textbook example [Easley & Kleinberg]")
    wrap(c, "4,000 cars. Roads S-P and Q-E take T/100 minutes (T = cars on them); S-Q and P-E take 45 minutes.\n"
            "No shortcut: 2,000 + 2,000 cars, 20 + 45 = 65 minutes each.\n"
            "Free shortcut P-Q: everyone takes S-P-Q-E: 40 + 0 + 40 = 80 minutes each.\n"
            "Switching back alone: 40 + 45 = 85 minutes, so nobody does.", m + 18, y - 70, side - 2 * m - 36,
         size=18, leading=24)
    y -= 350
    box(c, m, m, side - 2 * m, y - 10 - m, "Investigation 2: our route game")
    yy = wrap(c, "20 classmates, 10 rounds of secret choices. 1 minute per car on S-P and Q-E; 25 minutes on S-Q "
                 "and P-E. Theory: 35 minutes with the shortcut closed (rounds 1-4), 40 with it open (rounds 5-10).",
              m + 18, y - 70, side - 2 * m - 36, size=18, leading=24)
    placeholder(c, m + 18, m + 18, side - 2 * m - 36, yy - m - 40,
                "PASTE: graph of average time per round (spreadsheet sheet 5) + one line on what we saw")
    c.showPage()
    # ------------------------------------------------ CENTRE panel
    c.setPageSize((mid, H))
    y = H - m
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 96)
    c.drawCentredString(mid / 2, y - 96, "VIPAREET")
    c.setFont("Helvetica-Bold", 34)
    c.drawCentredString(mid / 2, y - 150, "When Adding a Road Can Slow Everyone Down -")
    c.drawCentredString(mid / 2, y - 192, "Modelling the Braess Paradox with Springs and Strings")
    c.setFillColor(colors.black)
    c.setFont("Helvetica", 22)
    c.drawCentredString(mid / 2, y - 232, "Mathematical Modelling and Computational Thinking  |  [Team ID]  |  "
                                          "[School]  |  [Student 1], [Student 2]  |  Mentor: [name]")
    y -= 270
    box(c, m, y - 610, mid - 2 * m, 600, "Investigation 1: the spring and string model")
    image(c, FIG / "fig1_networks.png", m + 18, y - 55, (mid - 2 * m) * 0.62)
    wrap(c, "Springs act like roads that slow down with traffic (Hooke's law: length = L0 + T/k). Strings act like "
            "fixed-time roads. Force = traffic, depth of the weight = travel time, the link P-Q = the shortcut.\n"
            "PULL THE PIN (close the shortcut) and the weight RISES: everyone becomes faster.",
         m + 18 + (mid - 2 * m) * 0.64, y - 80, (mid - 2 * m) * 0.33, size=20, leading=27)
    y -= 630
    box(c, m, y - 520, mid - 2 * m, 510, "Our derivation and prediction (made BEFORE measuring)")
    image(c, FIG / "fig2_tent.png", m + 18, y - 55, (mid - 2 * m) * 0.58)
    wrap(c, "After release each path carries W/2:  depth = L0 + W/(2k) + b.\n"
            "Before release: three cases (strings slack, all tight, link slack).\n"
            "Rise = b - (L0 + W/(2k) + a)  or  (L0 + 1.5W/k + a) - b:  a TENT.\n"
            "Peak W/(2k) at b = L0 + W/k + a.\n"
            "Check: the road numbers give 15 minutes = 80 - 65.",
         m + 18 + (mid - 2 * m) * 0.60, y - 85, (mid - 2 * m) * 0.37, size=20, leading=28)
    y -= 540
    box(c, m, y - (y - m), mid - 2 * m, y - m, "What we measured", fill=colors.white)
    placeholder(c, m + 18, m + 18, (mid - 2 * m) * 0.62, y - m - 80,
                "PASTE: measured rise against b with error bars, on top of the predicted tent (spreadsheet sheets 3 and 4)")
    placeholder(c, m + 36 + (mid - 2 * m) * 0.62, m + 18, (mid - 2 * m) * 0.38 - 54, y - m - 80,
                "PASTE: table of predicted vs measured lower edge, peak and upper edge, with PASS / CHECK")
    c.showPage()
    # ------------------------------------------------ RIGHT panel
    c.setPageSize((side, H))
    y = H - m
    box(c, m, y - 700, side - 2 * m, 690, "Investigation 3: our program")
    yy = wrap(c, "Python moves ONE driver at a time to a faster route until nobody wants to move. It always stops "
                 "because every move lowers Rosenthal's potential.", m + 18, y - 70, side - 2 * m - 36, size=18,
              leading=24)
    image(c, FIG / "shortcut_sweep.png", m + 18, yy - 10, side - 2 * m - 36)
    y -= 720
    box(c, m, y - 520, side - 2 * m, 510, "What it means")
    wrap(c, "Extra capacity can make a network WORSE when everyone chooses selfishly.\n"
            "Simple equations can predict when, before anything is built.\n"
            "So new links should be MODELLED before they are built.\n"
            "We do NOT claim that new roads are bad: real delays are not exactly proportional to traffic, and "
            "demand changes.", m + 18, y - 70, side - 2 * m - 36, size=18, leading=25)
    y -= 540
    box(c, m, y - (y - m), side - 2 * m, y - m, "Limits, errors and sources")
    wrap(c, "Real springs: initial tension, own weight, small mismatch (we measured and included them).\n"
            "Our model network is tiny; real cities are not.\n"
            "Sources: Braess (1968); Cohen & Horowitz, Nature (1991); Penchina & Penchina, Am. J. Phys. (2003); "
            "Youn, Gastner & Jeong, PRL (2008); Rapoport et al. (2009); Easley & Kleinberg (2010); Rosenthal (1973).",
         m + 18, y - 70, side - 2 * m - 36, size=16, leading=22)
    c.showPage()
    c.save()
    return path


print(game_kit())
print(poster())
