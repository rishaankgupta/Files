# -*- coding: utf-8 -*-
"""Materials checklist for the mentor: one data list -> Markdown, PDF and DOCX."""
from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

OUT = Path(__file__).parent.parent
HEAD = ["#", "Item", "Exact specification", "Qty", "Check first in (school may have it)", "Have?"]

CORE = [
    ["C1", "Base", "plywood or MDF, 450 x 300 x 18 mm", "1", "Workshop / carpenter (offcuts)"],
    ["C2", "Backboard", "plywood, 450 x 750 x 12 mm", "1", "Workshop / carpenter"],
    ["C3", "Top shelf", "plywood, 450 x 60 x 18 mm", "1", "Workshop / carpenter"],
    ["C4", "Braces", "plywood right triangles, 200 x 90 mm, 18 mm thick", "2", "Workshop / carpenter"],
    ["C5", "L-brackets", "steel, about 50 mm", "4", "Workshop / store"],
    ["C6", "Wood screws", "22 pan-head 3.5 x 12 mm (16 brackets, 4 ruler clips, 2 tray); 4 countersunk 3.5 x 20 mm "
     "(top bar); 4 of 3.5 x 30 mm (board into braces); 4 of 4 x 40 mm (base into braces)", "34", "Workshop / store"],
    ["C7", "White chart paper", "1 full sheet, covers the backboard", "1", "Stationery store"],
    ["C8", "Steel rule (the scale)", "60 cm, mm marks, at most 31 mm wide and 1.8 mm thick (fits the printed clips)",
     "1", "Physics lab"],
    ["C9", "Extension springs", "all from ONE pack; hook or loop at each end; unloaded 5-8 cm; wire about 0.5 mm; outer "
     "diameter 8-12 mm; 200 g stretches about 8-10 cm; returns to its length after 250 g", "8-10 (2 used)",
     "Physics lab, only if two identical ones pass test 9.1; otherwise buy"],
    ["C10", "Split rings (key rings)", "steel, all identical, inner diameter at least 13 mm (must slide over the 12 mm "
     "peg caps)", "8", "Buy"],
    ["C11", "Braided fishing line", "PE braid, 20-30 lb; about 25-30 m gets used (20 string pairs + remakes)",
     "1 spool", "Buy (fishing or sports shop)"],
    ["C12", "Pin", "smooth steel wire nail, 3 mm x 40 mm, with a head", "3", "Workshop / hardware shop"],
    ["C13", "Pull cord for the pin", "strong sewing thread", "1 m", "Home / store"],
    ["C14", "Weight hanger + slotted masses", "hanger with an OPEN hook that fits over the 8 mm peg (else add a "
     "permanent S-hook); 20 g steps (50 g also works) up to 250 g; at least 300 g in total; makes the 150 g and 200 g "
     "weights", "1 set", "Physics lab"],
    ["C15", "Pointer", "bamboo skewer + clear tape", "1", "Kitchen / stationery"],
    ["C16", "Tray lining", "small soft cloth", "1", "Anywhere"],
    ["C17", "3D-printed parts", "top bar, 2 ruler clips, 4 link tabs (2 used), catch tray, 24 string tags", "done",
     "You have them"],
]
HELP = [
    ["H1", "Digital balance", "0.1 g or better; weighs springs, rings, tabs, pointer, hanger and masses", "1",
     "Chemistry or physics lab"],
    ["H2", "Vernier caliper", "measures the link length a", "1", "Physics lab"],
    ["H3", "Steel rule 30 cm", "string jig, spring lengths, checking b", "1", "Physics lab / geometry box"],
    ["H4", "Set square", "checks that the board is vertical", "1", "Maths department / geometry box"],
    ["H5", "Spirit level", "or a phone level app", "1", "Workshop / phone"],
    ["H6", "Plumb line", "about 1 m of thread + a small weight (pendulum bob or one slotted mass)", "1", "Physics lab"],
    ["H7", "500 g test load", "strength test of pegs and shelf: slotted masses, or a full 500 ml water bottle on a "
     "string", "1", "Physics lab / anyone"],
    ["H8", "Phone + stand or tripod", "photo of every reading; backup video", "1", "Own phone; tripod from AV room"],
    ["H9", "Saw", "cuts the wood (or the school carpenter cuts it)", "1", "Workshop"],
    ["H10", "Hand drill + bits 2.5, 3.5 and 4.5 mm", "pilot holes; cleaning printed holes by hand", "1",
     "Workshop / maintenance"],
    ["H11", "Screwdriver, pliers, hammer, small file", "assembly; jig nails", "1 each", "Workshop"],
    ["H12", "Scissors, craft knife", "cutting line, thread and paper", "1 each", "Stationery"],
    ["H13", "Split-ring opener pliers", "opens the rings (a thin flat screwdriver also works)", "1", "Buy"],
    ["H14", "String jig", "plank about 400 x 60 x 18 mm + about 5 thin nails 1.5-2 mm x 25 mm", "1",
     "Workshop offcut"],
    ["H15", "Safety goggles", "drilling, cutting, hammering", "2", "Chemistry lab"],
    ["H16", "White wood glue", "wood joints; also pastes the chart paper", "1 small bottle", "Store"],
    ["H17", "Super glue", "locks every string knot", "1 tube", "Buy / store"],
    ["H18", "Sandpaper, 120 grit", "smooths the wood edges", "2 sheets", "Workshop / store"],
    ["H19", "Masking tape, clear tape, marker, pencil, glue stick", "marking, labels, sticking prints in the logbook",
     "-", "Stationery"],
    ["H20", "Small zip bags", "one per spring", "10", "Stationery"],
    ["H21", "Cards", "one per string pair, with its printed tag", "20", "Stationery"],
    ["H22", "Logbook", "bound notebook + pen", "1", "Stationery"],
]
OTHER = [
    ["O1", "Route game printout", "Route_Game_Kit.pdf, 26 A4 pages (map on A3 if possible)", "1", "School printer"],
    ["O2", "Game items", "20 pens, 20 paper clips, a bowl, a green paper strip, whiteboard or chart, a small prize", "-",
     "Stationery"],
    ["O3", "Car tokens", "printed", "20", "You have them"],
    ["O4", "Projector (optional)", "shows the game map", "1", "AV room / computer lab"],
    ["O5", "Computer", "Python 3.10 or newer with numpy and matplotlib; Excel or Google Sheets", "1", "Computer lab"],
    ["O6", "Printer", "prediction graph and results", "1", "Computer lab"],
    ["O7", "Tri-fold board", "48 x 36 inches, or 3 chart papers", "1", "Store / past exhibitions"],
    ["O8", "Poster panels", "printed at real size: 12 x 36, 24 x 36 and 12 x 36 inches", "3", "Print shop"],
    ["O9", "Stall extras", "table cloth, extension board, power bank, pen drive, spare-parts box", "-", "School / home"],
]
SECTIONS = [("1. Core components: these become the physical model", CORE),
            ("2. Helping items: tools, measuring and consumables (not part of the model)", HELP),
            ("3. Other parts of the project: route game, computer and stall", OTHER)]
NOTE = ("If a spring's end loop will not go over the 12 mm peg cap, use two extra rings: ring S on peg L (spring A "
        "hangs from it) and ring B1 hanging from ring Q (spring B hangs from it), in calibration and in the experiment. "
        "See guide chapter 9.4.")
BUY = ("Probably must be bought: extension springs (unless the lab has two identical ones), split rings, braided "
       "fishing line, split-ring pliers, super glue, bamboo skewers, 3 mm nails (if the store has none), poster printing.")


def markdown():
    L = ["# VIPAREET: materials checklist", "", NOTE, "", BUY, ""]
    for title, rows in SECTIONS:
        L += [f"## {title}", "", "| " + " | ".join(HEAD[:-1]) + " |", "|" + "---|" * (len(HEAD) - 1)]
        L += ["| " + " | ".join(r) + " |" for r in rows]
        L.append("")
    return "\n".join(L)


def pdf(path):
    doc = SimpleDocTemplate(str(path), pagesize=landscape(A4), leftMargin=1.2 * cm, rightMargin=1.2 * cm,
                            topMargin=1.2 * cm, bottomMargin=1.2 * cm, title="VIPAREET materials checklist")
    base = ParagraphStyle("b", fontName="Helvetica", fontSize=8.4, leading=10.4)
    bold = ParagraphStyle("bb", parent=base, fontName="Helvetica-Bold")
    h = ParagraphStyle("h", parent=base, fontName="Helvetica-Bold", fontSize=11.5, leading=14,
                       textColor=colors.HexColor("#1F3A68"), spaceBefore=6, spaceAfter=3)
    S = [Paragraph("VIPAREET: materials checklist", ParagraphStyle("t", parent=h, fontSize=16, leading=20)),
         Paragraph(NOTE, base), Spacer(1, 3), Paragraph(BUY, base)]
    W = landscape(A4)[0] - 2.4 * cm
    widths = [0.9, 4.2, 10.0, 2.2, 5.2, 1.3]
    for title, rows in SECTIONS:
        data = [[Paragraph(x, bold) for x in HEAD]] + [[Paragraph(c, base) for c in r] + [Paragraph("[ ]", base)]
                                                       for r in rows]
        t = Table(data, colWidths=[W * w / sum(widths) for w in widths], repeatRows=1)
        t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#999999")),
                               ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E3EAF5")),
                               ("VALIGN", (0, 0), (-1, -1), "TOP"),
                               ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
        S += [Paragraph(title, h), t]
    doc.build(S)


def docx_out(path):
    d = Document()
    for s in d.sections:
        s.orientation = 1
        s.page_width, s.page_height = s.page_height, s.page_width
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(1.3)
    d.styles["Normal"].font.size = Pt(9)
    d.add_heading("VIPAREET: materials checklist", level=1)
    d.add_paragraph(NOTE)
    d.add_paragraph(BUY)
    for title, rows in SECTIONS:
        d.add_heading(title, level=2)
        t = d.add_table(rows=1, cols=len(HEAD))
        t.style = "Table Grid"
        for c, x in zip(t.rows[0].cells, HEAD):
            c.paragraphs[0].add_run(x).bold = True
        for r in rows:
            cells = t.add_row().cells
            for c, x in zip(cells, r + ["[ ]"]):
                c.paragraphs[0].add_run(x)
    d.save(path)


if __name__ == "__main__":
    md = markdown()
    for r in [r for _, rows in SECTIONS for r in rows]:
        r_text = " ".join(r)
        r_text.encode("cp1252")
    (OUT / "Materials_Checklist.md").write_text(md, encoding="utf-8")
    pdf(OUT / "Materials_Checklist.pdf")
    docx_out(OUT / "Materials_Checklist.docx")
    print("rows:", {t: len(r) for t, r in SECTIONS})
