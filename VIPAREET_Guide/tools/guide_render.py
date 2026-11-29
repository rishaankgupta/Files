# -*- coding: utf-8 -*-
"""Renders the bilingual guide (English | Hinglish) to PDF, DOCX and Markdown.

Content lives in content_a.py ... content_d.py as lists of blocks:
  ("title", en, hi) ("h1", en, hi) ("h2", en, hi) ("h3", en, hi) ("p", en, hi)
  ("steps", [(en, hi), ...])  ("bul", [(en, hi), ...])  ("note", KIND, en, hi)
  ("table", headers, rows, widths)  ("img", file, width_frac, cap_en, cap_hi)
  ("code", text)  ("codefile", relpath, start_marker, end_marker)  ("out", text)
  ("outfile", relpath, start_marker, end_marker)  ("pb",)
"""
import re
import shutil
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (Image, KeepTogether, PageBreak, Paragraph, Preformatted, Spacer, Table, TableStyle)
from reportlab.platypus.doctemplate import BaseDocTemplate, PageTemplate
from reportlab.platypus.frames import Frame
from reportlab.platypus.tableofcontents import TableOfContents

HERE = Path(__file__).parent
ROOT = HERE.parent
FIG = HERE / "figs"
sys.path.insert(0, str(HERE))

PARTS = []
for name in ("content_a", "content_b", "content_c", "content_d"):
    try:
        PARTS += __import__(name).BLOCKS
    except ModuleNotFoundError:
        pass

NAVY = colors.HexColor("#1F3A68")
HICOL = colors.HexColor("#1B5E20")
NOTE = {"TIP": "#E8F5E9", "WARNING": "#FDECEA", "CHECK": "#E3F2FD", "WHY": "#FFF8E1", "IMPORTANT": "#FFF59D",
        "SAFETY": "#FDECEA"}


def lines_between(relpath, start, end):
    text = (ROOT / relpath).read_text().splitlines()
    i0 = next(i for i, l in enumerate(text) if start in l)
    i1 = next((i for i, l in enumerate(text) if end and end in l and i > i0), len(text)) if end else len(text)
    return "\n".join(text[i0:i1]).rstrip()


def expand(blocks):
    out = []
    for b in blocks:
        if b[0] == "codefile":
            out.append(("code", lines_between(b[1], b[2], b[3]), b[1]))
        elif b[0] == "outfile":
            out.append(("out", lines_between(b[1], b[2], b[3])))
        else:
            out.append(b)
    return out


BLOCKS = expand(PARTS)


def check_text():
    bad = []
    for b in BLOCKS:
        for piece in flatten(b):
            try:
                piece.encode("cp1252")
            except UnicodeEncodeError as e:
                bad.append((piece[max(0, e.start - 20):e.end + 20], piece[e.start:e.end]))
    return bad


def flatten(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, (list, tuple)):
        for y in x:
            yield from flatten(y)


def words(s):
    return len(re.findall(r"[A-Za-z0-9']+", s))


# ====================================================================== PDF
BASE = ParagraphStyle("b", fontName="Helvetica", fontSize=9.2, leading=12.2)
HI = ParagraphStyle("hi", parent=BASE, textColor=HICOL)
TT = ParagraphStyle("tt", parent=BASE, fontName="Helvetica-Bold", fontSize=26, leading=31, textColor=NAVY)
TTH = ParagraphStyle("tth", parent=BASE, fontName="Helvetica-Oblique", fontSize=14, leading=18, textColor=HICOL)
H1 = ParagraphStyle("h1", parent=BASE, fontName="Helvetica-Bold", fontSize=17, leading=21, textColor=NAVY,
                    spaceBefore=4)
H1H = ParagraphStyle("h1h", parent=BASE, fontName="Helvetica-Oblique", fontSize=11.5, leading=15, textColor=HICOL,
                     spaceAfter=6, keepWithNext=1)
H2 = ParagraphStyle("h2", parent=BASE, fontName="Helvetica-Bold", fontSize=12.5, leading=16, textColor=NAVY,
                    spaceBefore=8, keepWithNext=1)
H2H = ParagraphStyle("h2h", parent=BASE, fontName="Helvetica-Oblique", fontSize=9.6, leading=12.5, textColor=HICOL,
                     spaceAfter=3, keepWithNext=1)
H3 = ParagraphStyle("h3", parent=BASE, fontName="Helvetica-Bold", fontSize=10.3, leading=13, spaceBefore=5,
                    keepWithNext=1)
H3H = ParagraphStyle("h3h", parent=BASE, fontName="Helvetica-Oblique", fontSize=8.8, leading=11.5, textColor=HICOL,
                     spaceAfter=2, keepWithNext=1)
CAP = ParagraphStyle("cap", parent=BASE, fontName="Helvetica-Oblique", fontSize=8.2, leading=10.4)
CAPH = ParagraphStyle("caph", parent=CAP, textColor=HICOL)
CELL = ParagraphStyle("cell", parent=BASE, fontSize=8.2, leading=10.3)
CELLB = ParagraphStyle("cellb", parent=CELL, fontName="Helvetica-Bold")
CODE = ParagraphStyle("code", fontName="Courier", fontSize=7.1, leading=8.6)
LAB = ParagraphStyle("lab", parent=BASE, fontName="Helvetica-Bold", fontSize=7.5, textColor=colors.grey)


def md(s):
    """Tiny markup: **bold**, *italic*, `code`."""
    s = escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", s)
    s = re.sub(r"`(.+?)`", r'<font name="Courier">\1</font>', s)
    return s.replace("\n", "<br/>")


class Doc(BaseDocTemplate):
    def __init__(self, path, **kw):
        super().__init__(str(path), pagesize=A4, leftMargin=1.5 * cm, rightMargin=1.5 * cm, topMargin=1.6 * cm,
                         bottomMargin=1.6 * cm, **kw)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="f")
        self.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=self.deco)])

    def deco(self, canv, doc):
        canv.saveState()
        canv.setFont("Helvetica", 7.5)
        canv.setFillColor(colors.grey)
        canv.drawString(1.5 * cm, 1.0 * cm, "VIPAREET - complete build, experiment and exhibition guide (English | Hinglish)")
        canv.drawRightString(A4[0] - 1.5 * cm, 1.0 * cm, f"page {doc.page}")
        canv.restoreState()

    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name in ("h1", "h2"):
            self.notify("TOCEntry", (0 if f.style.name == "h1" else 1, f.getPlainText(), self.page))


def pdf(path):
    doc = Doc(path, title="VIPAREET complete guide", author="VIPAREET team")
    W = doc.width
    story, pairs, first_h1 = [], [], True

    def flush():
        if not pairs:
            return
        for row in pairs:
            t = Table([row], colWidths=[W / 2, W / 2])
            t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                                   ("BACKGROUND", (1, 0), (1, -1), colors.HexColor("#F4F9F4")),
                                   ("LINEBELOW", (0, 0), (-1, -1), 0.25, colors.HexColor("#DDDDDD")),
                                   ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                                   ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
            story.append(t)
        story.append(Spacer(1, 3))
        pairs.clear()

    for b in BLOCKS:
        kind = b[0]
        if kind == "p":
            pairs.append([Paragraph(md(b[1]), BASE), Paragraph(md(b[2]), HI)])
            continue
        if kind in ("steps", "bul"):
            for i, (en, hi) in enumerate(b[1], 1):
                mark = f"<b>{i}.</b>&nbsp;" if kind == "steps" else "&bull;&nbsp;"
                st, sth = ParagraphStyle("s", parent=BASE, leftIndent=13, firstLineIndent=-13), \
                    ParagraphStyle("sh", parent=HI, leftIndent=13, firstLineIndent=-13)
                pairs.append([Paragraph(mark + md(en), st), Paragraph(mark + md(hi), sth)])
            continue
        flush()
        if kind == "title":
            story += [Spacer(1, 3 * cm), Paragraph(md(b[1]), TT), Spacer(1, 6), Paragraph(md(b[2]), TTH),
                      Spacer(1, 1 * cm)]
        elif kind == "h1":
            if not first_h1:
                story.append(PageBreak())
            first_h1 = False
            story += [Paragraph(md(b[1]), H1), Paragraph(md(b[2]), H1H)]
            lab = Table([[Paragraph("ENGLISH", LAB), Paragraph("HINGLISH", LAB)]], colWidths=[W / 2, W / 2])
            story.append(lab)
        elif kind == "h2":
            story += [Paragraph(md(b[1]), H2), Paragraph(md(b[2]), H2H)]
        elif kind == "h3":
            story += [Paragraph(md(b[1]), H3), Paragraph(md(b[2]), H3H)]
        elif kind == "note":
            t = Table([[Paragraph(f"<b>{b[1]}:</b> " + md(b[2]), BASE), Paragraph(f"<b>{b[1]}:</b> " + md(b[3]), HI)]],
                      colWidths=[W / 2, W / 2])
            t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(NOTE[b[1]])),
                                   ("VALIGN", (0, 0), (-1, -1), "TOP"), ("BOX", (0, 0), (-1, -1), 0.5, colors.grey),
                                   ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
            story += [t, Spacer(1, 4)]
        elif kind == "table":
            heads, rows, wid = b[1], b[2], b[3]
            tot = sum(wid)
            data = [[Paragraph(md(h), CELLB) for h in heads]] + [[Paragraph(md(str(c)), CELL) for c in r] for r in rows]
            t = Table(data, colWidths=[W * w / tot for w in wid], repeatRows=1, splitByRow=1)
            t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#AAAAAA")),
                                   ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E3EAF5")),
                                   ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 2),
                                   ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
            story += [t, Spacer(1, 5)]
        elif kind == "img":
            ir = ImageReader(str(FIG / b[1]))
            iw, ih = ir.getSize()
            w = W * b[2]
            h = w * ih / iw
            if h > 21 * cm:
                h, w = 21 * cm, 21 * cm * iw / ih
            cap = Table([[Paragraph(md(b[3]), CAP), Paragraph(md(b[4]), CAPH)]], colWidths=[W / 2, W / 2])
            story += [KeepTogether([Image(str(FIG / b[1]), width=w, height=h), cap]), Spacer(1, 5)]
        elif kind in ("code", "out"):
            text = b[1]
            label = f"FILE: {b[2]}" if kind == "code" and len(b) > 2 else ("PROGRAM OUTPUT" if kind == "out" else "")
            chunks, cur = [], []
            for line in text.split("\n"):
                cur.append(line)
                if len(cur) >= 60:
                    chunks.append("\n".join(cur))
                    cur = []
            if cur:
                chunks.append("\n".join(cur))
            for j, ch in enumerate(chunks):
                cell = [Preformatted(ch, CODE)]
                if j == 0 and label:
                    cell.insert(0, Paragraph(label, LAB))
                t = Table([[cell]], colWidths=[W])
                t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1),
                                        colors.HexColor("#F2F2F2" if kind == "code" else "#E8EEF6")),
                                       ("BOX", (0, 0), (-1, -1), 0.4, colors.grey)]))
                story.append(t)
            story.append(Spacer(1, 5))
        elif kind == "pb":
            story.append(PageBreak())
        elif kind == "toc":
            toc = TableOfContents()
            toc.levelStyles = [ParagraphStyle("t0", parent=BASE, fontName="Helvetica-Bold", fontSize=9.5, leading=13),
                               ParagraphStyle("t1", parent=BASE, fontSize=8.4, leading=10.5, leftIndent=14)]
            th = ParagraphStyle("toch", parent=H1)
            story += [Paragraph("Contents", th), Paragraph("Vishay soochi", H1H), toc, PageBreak()]
            first_h1 = True
    flush()
    doc.multiBuild(story)


# ====================================================================== DOCX
def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), hexcolor.lstrip("#"))
    tcPr.append(sh)


def runs(par, text, color=None, size=None, italic=False):
    parts = re.split(r"(\*\*.+?\*\*|`.+?`)", text)
    for p in parts:
        if not p:
            continue
        if p.startswith("**") and p.endswith("**"):
            r = par.add_run(p[2:-2])
            r.bold = True
        elif p.startswith("`") and p.endswith("`"):
            r = par.add_run(p[1:-1])
            r.font.name = "Consolas"
        else:
            r = par.add_run(p.replace("*", ""))
        if color:
            r.font.color.rgb = RGBColor.from_string(color)
        if size:
            r.font.size = Pt(size)
        if italic:
            r.italic = True
    return par


def docx_out(path):
    d = Document()
    st = d.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(10)
    st.paragraph_format.space_after = Pt(2)
    for s in d.sections:
        s.left_margin = s.right_margin = Cm(1.6)
        s.top_margin = s.bottom_margin = Cm(1.5)
    pairs = []

    def flush():
        if not pairs:
            return
        t = d.add_table(rows=0, cols=2)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for en, hi, prefix in pairs:
            c = t.add_row().cells
            c[0].width = c[1].width = Cm(8.9)
            runs(c[0].paragraphs[0], prefix + en)
            runs(c[1].paragraphs[0], prefix + hi, color="1B5E20")
            shade(c[1], "#F4F9F4")
        pairs.clear()
        d.add_paragraph()

    first = True
    for b in BLOCKS:
        k = b[0]
        if k == "p":
            pairs.append((b[1], b[2], ""))
            continue
        if k in ("steps", "bul"):
            for i, (en, hi) in enumerate(b[1], 1):
                pairs.append((en, hi, f"{i}. " if k == "steps" else "- "))
            continue
        flush()
        if k == "title":
            runs(d.add_paragraph(), b[1], color="1F3A68", size=26).runs[0].bold = True
            runs(d.add_paragraph(), b[2], color="1B5E20", size=14, italic=True)
        elif k in ("h1", "h2", "h3"):
            lvl = int(k[1])
            if k == "h1" and not first:
                d.add_page_break()
            first = first and k != "h1"
            d.add_heading(b[1].replace("**", ""), level=lvl)
            runs(d.add_paragraph(), b[2], color="1B5E20", italic=True, size={1: 12, 2: 10.5, 3: 9.5}[lvl])
        elif k == "note":
            t = d.add_table(rows=1, cols=2)
            runs(t.rows[0].cells[0].paragraphs[0], f"**{b[1]}:** " + b[2])
            runs(t.rows[0].cells[1].paragraphs[0], f"**{b[1]}:** " + b[3], color="1B5E20")
            for c in t.rows[0].cells:
                shade(c, NOTE[b[1]])
            d.add_paragraph()
        elif k == "table":
            t = d.add_table(rows=1, cols=len(b[1]))
            t.style = "Table Grid"
            for c, h in zip(t.rows[0].cells, b[1]):
                runs(c.paragraphs[0], f"**{h}**", size=8.5)
                shade(c, "#E3EAF5")
            for r in b[2]:
                cells = t.add_row().cells
                for c, v in zip(cells, r):
                    runs(c.paragraphs[0], str(v), size=8.5)
            d.add_paragraph()
        elif k == "img":
            d.add_picture(str(FIG / b[1]), width=Cm(17.5 * b[2]))
            runs(d.add_paragraph(), b[3], size=8.5, italic=True)
            runs(d.add_paragraph(), b[4], size=8.5, italic=True, color="1B5E20")
        elif k in ("code", "out"):
            t = d.add_table(rows=1, cols=1)
            p = t.rows[0].cells[0].paragraphs[0]
            if k == "code" and len(b) > 2:
                r = p.add_run(f"FILE: {b[2]}\n")
                r.bold = True
                r.font.size = Pt(7.5)
            r = p.add_run(b[1])
            r.font.name, r.font.size = "Consolas", Pt(7.5)
            shade(t.rows[0].cells[0], "#F2F2F2" if k == "code" else "#E8EEF6")
            d.add_paragraph()
        elif k == "pb":
            d.add_page_break()
        elif k == "toc":
            d.add_heading("Contents / Vishay soochi", level=1)
            p = d.add_paragraph()
            r = p.add_run()
            for tag, text in (("begin", None), (None, 'TOC \\o "1-2" \\h \\z \\u'), ("separate", None), ("end", None)):
                if tag:
                    e = OxmlElement("w:fldChar")
                    e.set(qn("w:fldCharType"), tag)
                    r._r.append(e)
                else:
                    e = OxmlElement("w:instrText")
                    e.set(qn("xml:space"), "preserve")
                    e.text = text
                    r._r.append(e)
            runs(d.add_paragraph(), "In Word: right-click here and choose 'Update Field' to fill in the page numbers. "
                                    "(Word mein yahan right-click karke 'Update Field' dabao.)", size=8.5, italic=True)
    flush()
    d.save(path)


# ====================================================================== MARKDOWN
def md_out(path):
    L = []
    for b in BLOCKS:
        k = b[0]
        if k == "title":
            L += [f"# {b[1]}", f"*{b[2]}*", ""]
        elif k in ("h1", "h2", "h3"):
            L += ["#" * (int(k[1]) + 1) + " " + b[1], f"*{b[2]}*", ""]
        elif k == "p":
            L += [b[1], "", "> **Hinglish:** " + b[2].replace("\n", "\n> "), ""]
        elif k in ("steps", "bul"):
            for i, (en, hi) in enumerate(b[1], 1):
                L.append(f"{i}. {en}  " if k == "steps" else f"- {en}  ")
                L.append(f"   *{hi}*")
            L.append("")
        elif k == "note":
            L += [f"> **{b[1]}:** {b[2]}", ">", f"> *{b[3]}*", ""]
        elif k == "table":
            L += ["| " + " | ".join(b[1]) + " |", "|" + "---|" * len(b[1])]
            L += ["| " + " | ".join(str(c).replace("|", "/").replace("\n", " ") for c in r) + " |" for r in b[2]]
            L.append("")
        elif k == "img":
            L += [f"![{b[3]}](figs/{b[1]})", "", f"*{b[3]}*", "", f"*{b[4]}*", ""]
        elif k in ("code", "out"):
            L += ["```" + ("python" if k == "code" else "text"), b[1], "```", ""]
        elif k == "toc":
            L += ["## Contents", ""] + [f"- {x[1]}" for x in BLOCKS if x[0] == "h1"] + [""]
    path.write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    bad = check_text()
    if bad:
        print("NON-WINANSI CHARACTERS:", bad[:20])
        sys.exit(1)
    out = ROOT
    pdf(out / "VIPAREET_Complete_Guide.pdf")
    docx_out(out / "VIPAREET_Complete_Guide.docx")
    md_out(out / "VIPAREET_Complete_Guide.md")
    figs_out = out / "figs"
    figs_out.mkdir(exist_ok=True)
    for b in BLOCKS:
        if b[0] == "img":
            shutil.copy(FIG / b[1], figs_out / b[1])
    en = sum(words(b[1]) for b in BLOCKS if b[0] in ("p", "h1", "h2", "h3", "title")) + \
        sum(words(e) for b in BLOCKS if b[0] in ("steps", "bul") for e, _ in b[1]) + \
        sum(words(b[2]) for b in BLOCKS if b[0] == "note")
    hi = sum(words(b[2]) for b in BLOCKS if b[0] in ("p", "h1", "h2", "h3", "title")) + \
        sum(words(h) for b in BLOCKS if b[0] in ("steps", "bul") for _, h in b[1]) + \
        sum(words(b[3]) for b in BLOCKS if b[0] == "note")
    print(f"blocks {len(BLOCKS)} | English words {en} | Hinglish words {hi}")
