# -*- coding: utf-8 -*-
"""Draws the build-guide figures (all dimensions in cm unless marked)."""
import os
import shutil
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", str(Path(__file__).parent / ".mpl"))
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

ROOT = Path(__file__).parent.parent
FIG = ROOT / "work" / "figs"
FIG.mkdir(parents=True, exist_ok=True)
NAVY, RED, GREEN, GREY, WOOD = "#1F3A68", "#B03A2E", "#2E7D32", "#555555", "#D7B98E"


def spring(ax, x, y0, y1, w=0.45, coils=8, lw=1.4):
    lead = 0.12 * (y0 - y1)
    ys = np.linspace(y0 - lead, y1 + lead, 2 * coils + 1)
    xs = [x + (w if i % 2 else -w) if 0 < i < len(ys) - 1 else x for i in range(len(ys))]
    ax.plot([x, x] + xs + [x, x], [y0, y0 - lead] + list(ys) + [y1 + lead, y1], color=NAVY, lw=lw)


def dim(ax, x0, y0, x1, y1, text, off=(0, 0), fs=7.5, color="k"):
    ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="<->", lw=0.8, color=color))
    ax.text((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], text, fontsize=fs, ha="center", va="center", color=color,
            bbox=dict(fc="white", ec="none", pad=0.6))


def clean(ax):
    ax.set_aspect("equal")
    ax.axis("off")


# ------------------------------------------------------------------ Figure: the rig (front and side)
def fig_rig():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 7.2), gridspec_kw=dict(width_ratios=[1.35, 1]))
    a1.add_patch(Rectangle((-22.5, 0), 45, 1.8, fc=WOOD, ec="k"))
    a1.add_patch(Rectangle((-22.5, 1.8), 45, 75, fc="#FBFBF8", ec="k"))
    a1.add_patch(Rectangle((-22.5, 75), 45, 1.8, fc=WOOD, ec="k"))
    a1.add_patch(Rectangle((-7, 72.3), 14, 4.5, fc="#9FB4D6", ec=NAVY))
    for x in (-1, 1):
        a1.add_patch(Circle((x, 73.5), 0.4, fc=NAVY))
    a1.text(-1.2, 77.6, "L", fontsize=8, ha="center", weight="bold")
    a1.text(1.2, 77.6, "R", fontsize=8, ha="center", weight="bold")
    a1.add_patch(Rectangle((-1.5, 13.5), 3, 60, fc="#E8E8E8", ec="#888888", lw=0.8))
    for i in range(0, 61, 5):
        a1.plot([-1.5, -0.6 if i % 10 else 0.2], [73.5 - i, 73.5 - i], color="#666666", lw=0.6)
    y0 = 73.5
    p, q, e = 15.8, 18.8, 34.6
    spring(a1, -1, y0, y0 - p)
    a1.plot([-1, -1], [y0 - p, y0 - q], color=GREEN, lw=2.2)
    spring(a1, -1, y0 - q, y0 - e)
    t = np.linspace(0, 1, 40)
    a1.plot(1 + 2.2 * np.sin(np.pi * t), y0 - q * t, color=RED, ls="--", lw=1.2)
    a1.plot(-1 - 2.4 * np.sin(np.pi * t), y0 - p - (e - p) * t, color=RED, ls="--", lw=1.2)
    a1.add_patch(Rectangle((-3.5, y0 - e - 10), 5, 10, fc=GREY, ec="k"))
    a1.text(-1, y0 - e - 5, "weight\n200 g", color="w", fontsize=7, ha="center", va="center")
    a1.add_patch(Rectangle((-7.5, 1.8), 15, 2.5, fc="#9FB4D6", ec=NAVY))
    a1.text(0, 3.05, "catch tray", fontsize=7, ha="center", va="center")
    dim(a1, 24.5, 0, 24.5, 76.8, "75 cm\n+ base", off=(2.4, 0))
    dim(a1, -22.5, -3, 22.5, -3, "45 cm")
    a1.annotate("top bar (printed)\nscrewed to shelf edge", (5, 74.5), (11, 83), fontsize=7.5,
                arrowprops=dict(arrowstyle="-", lw=0.6))
    a1.annotate("steel rule, 0 at peg level\n(held by 2 printed clips)", (1.5, 45), (8, 52), fontsize=7.5,
                arrowprops=dict(arrowstyle="-", lw=0.6))
    a1.annotate("pegs L and R\n2 cm apart", (0, 73.5), (-19, 83), fontsize=7.5, arrowprops=dict(arrowstyle="-", lw=0.6))
    a1.annotate("backboard covered\nwith white chart paper", (-15, 30), (-21, 16), fontsize=7.5,
                arrowprops=dict(arrowstyle="-", lw=0.6))
    a1.set_xlim(-26, 31)
    a1.set_ylim(-6, 88)
    clean(a1)
    a1.set_title("FRONT VIEW (shown before release, b = 21 cm)", fontsize=9)
    # side view
    a2.add_patch(Rectangle((0, 0), 30, 1.8, fc=WOOD, ec="k"))
    a2.add_patch(Rectangle((10, 1.8), 1.2, 75, fc=WOOD, ec="k"))
    a2.add_patch(Rectangle((11.2, 75), 6, 1.8, fc=WOOD, ec="k"))
    a2.fill([10, 10, 2], [1.8, 21.8, 1.8], fc=WOOD, ec="k")
    a2.add_patch(Rectangle((17.2, 72.3), 0.6, 4.5, fc="#9FB4D6", ec=NAVY))
    a2.plot([17.8, 19.2], [73.5, 73.5], color=NAVY, lw=3)
    a2.add_patch(Rectangle((11.2, 13.5), 0.15, 60, fc="#888888", ec="#888888"))
    spring(a2, 18.5, 73.5, 57.7, w=0.4)
    a2.plot([18.5, 18.5], [57.7, 54.7], color=GREEN, lw=2.2)
    spring(a2, 18.5, 54.7, 38.9, w=0.4)
    a2.add_patch(Rectangle((16, 28.9), 5, 10, fc=GREY, ec="k"))
    a2.plot([11.4, 18.5], [34.0, 34.0], color="#8D6E63", lw=2)
    a2.annotate("pointer (bamboo skewer)\ntip 2-3 mm from the rule", (12, 34), (13, 22), fontsize=7.5,
                arrowprops=dict(arrowstyle="-", lw=0.6))
    a2.add_patch(Rectangle((13, 1.8), 11, 2.5, fc="#9FB4D6", ec=NAVY))
    a2.annotate("shelf 18 mm, sticks out 6 cm\non two L-brackets", (14, 76.8), (14, 85), fontsize=7.5, ha="center",
                arrowprops=dict(arrowstyle="-", lw=0.6))
    a2.annotate("brace", (6.5, 7), (0.5, 28), fontsize=7.5, arrowprops=dict(arrowstyle="-", lw=0.6))
    a2.text(25.5, 50, "camera on a\nstand, about\n1 m in front,\nlevel with\nthe pointer", fontsize=7.5)
    a2.annotate("", (21.5, 34), (25.3, 34), arrowprops=dict(arrowstyle="->", lw=0.8))
    dim(a2, 11.2, 66, 18.5, 66, "7.3 cm", off=(0, 1.8))
    dim(a2, 0, -3, 30, -3, "30 cm")
    a2.set_xlim(-1, 34)
    a2.set_ylim(-6, 88)
    clean(a2)
    a2.set_title("SIDE VIEW (from the right)", fontsize=9)
    fig.tight_layout()
    fig.savefig(FIG / "fig_rig.png", dpi=170)
    plt.close(fig)


# ------------------------------------------------------------------ Figure: joints, link and bearing points
def ring(ax, x, y, r=0.75):
    ax.add_patch(Circle((x, y), r, fc="none", ec="#444444", lw=2.2))


def fig_joints():
    fig, ax = plt.subplots(figsize=(10, 4.6))
    items = [(0, "RING P", [("spring A", "up")], [("link (upper tab)", "down"), ("string P-E", "down")]),
             (6, "RING Q", [("link (lower tab)", "up"), ("string S-Q", "up")], [("spring B", "down")]),
             (12, "RING E", [("spring B", "up"), ("string P-E", "up")], [("weight hanger", "down")])]
    for x, name, ups, downs in items:
        ring(ax, x, 0)
        ax.text(x, 4.3, name, ha="center", fontsize=10, weight="bold")
        for i, (lab, _) in enumerate(ups):
            dx = (i - (len(ups) - 1) / 2) * 2.1
            ax.annotate("", (x + dx, 2.7), (x + dx * 0.2, 0.75), arrowprops=dict(arrowstyle="->", lw=1.2, color=RED))
            ax.text(x + dx, 2.8, lab.replace(" (", "\n("), ha="center", fontsize=7, color=RED, va="bottom")
        for i, (lab, _) in enumerate(downs):
            dx = (i - (len(downs) - 1) / 2) * 2.1
            ax.annotate("", (x + dx, -3.0), (x + dx * 0.3, -0.75), arrowprops=dict(arrowstyle="->", lw=1.2, color=NAVY))
            ax.text(x + dx, -3.1, lab.replace(" (", "\n("), ha="center", fontsize=7, color=NAVY, va="top")
        ax.plot([x - 1.6, x + 1.6], [0.75 - 0.15, 0.75 - 0.15], color="#999999", lw=0.6, ls=":")
        ax.plot([x - 1.6, x + 1.6], [-0.75 + 0.15, -0.75 + 0.15], color="#999999", lw=0.6, ls=":")
    ax.text(-2.6, 0.6, "top-inside:\nthings pulling UP\nrest here", fontsize=7, ha="right", va="center", color=RED)
    ax.text(-2.6, -0.8, "bottom-inside:\nthings pulling DOWN\nrest here", fontsize=7, ha="right", va="center", color=NAVY)
    # link detail
    lx = 18.5
    for y, holes in ((1.0, ("ring", "pin")), (-0.55, ("pin", "ring"))):
        pass
    ax.add_patch(FancyBboxPatch((lx - 0.6, -0.1), 1.2, 2.45, boxstyle="round,pad=0,rounding_size=0.6", fc="#9FB4D6",
                                ec=NAVY))
    ax.add_patch(FancyBboxPatch((lx - 0.45, -2.35), 1.2, 2.45, boxstyle="round,pad=0,rounding_size=0.6",
                                fc="#C5D3EA", ec=NAVY, alpha=0.9))
    ax.add_patch(Circle((lx, 1.75), 0.225, fc="white", ec=NAVY))
    ax.add_patch(Circle((lx + 0.15, -1.75), 0.225, fc="white", ec=NAVY))
    ax.add_patch(Circle((lx + 0.07, 0.5), 0.17, fc="#777777", ec="k"))
    ax.plot([lx + 0.07, lx + 2.6], [0.5, 0.2], color="#6D4C41", lw=1)
    ax.text(lx + 2.7, 0.2, "thread\n(pull sideways)", fontsize=7, va="center")
    ax.text(lx + 0.9, 1.75, "upper tab\n(to ring P)", fontsize=7, va="center")
    ax.text(lx + 1.1, -1.75, "lower tab\n(to ring Q)", fontsize=7, va="center")
    ax.text(lx - 0.6, 0.5, "3 mm nail\n= the pin ", fontsize=7, ha="right", va="center")
    dim(ax, lx - 3.3, 1.75 + 0.225, lx - 3.3, -1.75 - 0.225, "a\n(about\n3 cm)", off=(-0.75, 0), fs=7)
    ax.plot([lx - 3.5, lx], [1.975, 1.975], color="#999999", lw=0.6, ls=":")
    ax.plot([lx - 3.5, lx + 0.15], [-1.975, -1.975], color="#999999", lw=0.6, ls=":")
    ax.text(lx, 4.3, "RELEASE LINK", ha="center", fontsize=10, weight="bold")
    ax.text(lx, -3.6, "a = top of upper ring hole\nto bottom of lower ring hole", ha="center", fontsize=7, va="top")
    ax.set_xlim(-6.5, 24.5)
    ax.set_ylim(-5, 4.9)
    clean(ax)
    fig.tight_layout()
    fig.savefig(FIG / "fig_joints.png", dpi=170)
    plt.close(fig)


# ------------------------------------------------------------------ Figure: calibration set-ups and the graph shape
def fig_calibration():
    fig = plt.figure(figsize=(10, 4.4))
    ax = fig.add_axes([0.0, 0.02, 0.5, 0.92])
    for x, title in ((0, "SPRING UNIT A"), (5.5, "SPRING UNIT B")):
        ax.add_patch(Rectangle((x - 1.2, 0), 2.4, 0.5, fc="#9FB4D6", ec=NAVY))
        ax.add_patch(Circle((x, -0.25), 0.25, fc=NAVY))
        ax.text(x, 1.2, title, ha="center", fontsize=9, weight="bold")
    spring(ax, 0, -0.5, -7.5, w=0.4)
    ring(ax, 0, -8.1, 0.55)
    ax.plot([0, 0], [-8.65, -9.6], color="#444444", lw=1.5)
    ax.add_patch(Rectangle((-1, -12.6), 2, 3, fc=GREY, ec="k"))
    dim(ax, -2.0, -0.5, -2.0, -8.5, "L", off=(-0.5, 0), fs=9, color=RED)
    ax.plot([-2.2, 0], [-8.5, -8.5], color=RED, lw=0.6, ls=":")
    ax.text(0.9, -8.1, "ring P", fontsize=7.5, va="center")
    ax.text(1.2, -11.1, "hanger +\nslotted masses", fontsize=7.5, va="center")
    ring(ax, 5.5, -1.05, 0.55)
    spring(ax, 5.5, -1.6, -8.6, w=0.4)
    ax.plot([5.5, 5.5], [-8.6, -9.6], color="#444444", lw=1.5)
    ax.add_patch(Rectangle((4.5, -12.6), 2, 3, fc=GREY, ec="k"))
    dim(ax, 3.5, -0.5, 3.5, -8.6, "L", off=(-0.5, 0), fs=9, color=RED)
    ax.plot([3.3, 5.5], [-8.6, -8.6], color=RED, lw=0.6, ls=":")
    ax.text(6.3, -1.05, "ring Q", fontsize=7.5, va="center")
    ax.text(6.2, -8.6, "inside of\nlower hook", fontsize=7.5, va="center")
    ax.text(2.75, -14.0, "L starts at the TOP of the peg and ends where the next part will rest.", fontsize=7.5,
            ha="center")
    ax.set_xlim(-3.5, 8.5)
    ax.set_ylim(-14.8, 2)
    clean(ax)
    g = fig.add_axes([0.58, 0.16, 0.39, 0.72])
    F = np.linspace(0, 2.6, 200)
    F0, L0e, k = 0.25, 6.0, 20.0
    Lun = L0e + 100 * F0 / k
    Ls = np.where(F < F0, Lun, L0e + 100 * F / k)
    g.plot(F, Ls, color=NAVY, lw=2, label="a spring with initial tension")
    g.plot([0, F0], [L0e, Lun], color=NAVY, ls=":", lw=1.2)
    g.plot(0, L0e, "o", color=RED)
    g.annotate("L0eff = where the straight\npart, extended, meets F = 0", (0, L0e), (0.35, 5.0), fontsize=7.5,
               arrowprops=dict(arrowstyle="-", lw=0.6))
    g.annotate("flat: the coils are\nstill pressed together\n(force below F0)", (0.12, Lun), (0.5, 10.2), fontsize=7.5,
               arrowprops=dict(arrowstyle="-", lw=0.6))
    g.annotate("slope = 1/k\n(cm per newton x 100 = 1/k in m/N)", (1.6, L0e + 100 * 1.6 / k), (1.25, 17.5),
               fontsize=7.5, arrowprops=dict(arrowstyle="-", lw=0.6))
    g.set_xlabel("total force on the spring F (N)", fontsize=8)
    g.set_ylabel("length L (cm)", fontsize=8)
    g.set_ylim(4, 21)
    g.tick_params(labelsize=7)
    g.set_title("SHAPE TO EXPECT (model, not measured data)", fontsize=8.5)
    fig.savefig(FIG / "fig_calibration.png", dpi=170)
    plt.close(fig)


# ------------------------------------------------------------------ Figure: string jig
def fig_jig():
    fig, ax = plt.subplots(figsize=(9, 2.8))
    ax.add_patch(Rectangle((0, 0), 34, 5, fc=WOOD, ec="k"))
    ax.add_patch(Rectangle((1, 3.4), 32, 1.2, fc="#E0E0E0", ec="#888888", lw=0.6))
    for i in range(0, 33, 1):
        ax.plot([1 + i, 1 + i], [3.4, 3.4 + (0.9 if i % 5 == 0 else 0.45)], color="#666666", lw=0.5)
    n1, n2 = 3.0, 3.0 + 21 - 0.3
    for x in (n1, n2):
        ax.add_patch(Circle((x, 1.8), 0.15, fc="#444444"))
    ax.plot([n1 - 0.15, n2 + 0.15], [1.95, 1.95], color=RED, lw=1.2)
    ax.plot([n1 - 0.15, n2 + 0.15], [1.65, 1.65], color=RED, lw=1.2)
    ax.plot([n1 - 0.15, n1 - 0.15], [1.65, 1.95], color=RED, lw=1.2)
    ax.plot([n2 + 0.15, n2 + 0.15], [1.65, 1.95], color=RED, lw=1.2)
    ax.add_patch(Rectangle((11.5, 1.55), 1.0, 0.5, fc=RED))
    ax.text(12.0, 1.0, "knot", fontsize=7.5, ha="center")
    dim(ax, n1 - 0.15, -1.0, n2 + 0.15, -1.0, "b = from the FAR side of nail 1 to the FAR side of nail 2", fs=8)
    ax.plot([n1 - 0.15, n1 - 0.15], [-1.2, 1.6], color="#999999", lw=0.6, ls=":")
    ax.plot([n2 + 0.15, n2 + 0.15], [-1.2, 1.6], color="#999999", lw=0.6, ls=":")
    ax.text(17, 5.6, "STRING JIG: two thin nails in a plank, a steel rule beside them", ha="center", fontsize=9,
            weight="bold")
    ax.set_xlim(-0.5, 34.5)
    ax.set_ylim(-2.2, 6.4)
    clean(ax)
    fig.tight_layout()
    fig.savefig(FIG / "fig_jig.png", dpi=170)
    plt.close(fig)


# ------------------------------------------------------------------ Figure: route-game map
def game_map(path, big=False):
    fig, ax = plt.subplots(figsize=(11, 7.4) if big else (8, 5.4))
    pts = {"S": (0, 0), "P": (5, 3), "Q": (5, -3), "E": (10, 0)}
    fs = 16 if big else 11

    def road(u, v, label, color="k", ls="-", off=(0, 0)):
        (x0, y0), (x1, y1) = pts[u], pts[v]
        ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", lw=4 if big else 2.5, color=color,
                                                             ls=ls, shrinkA=22, shrinkB=22, mutation_scale=22))
        ax.text((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], label, fontsize=fs * 0.75, ha="center",
                va="center", color=color, bbox=dict(fc="white", ec=color, boxstyle="round", lw=1))

    road("S", "P", "1 minute for EACH car\non this road", off=(-1.3, 0.75))
    road("Q", "E", "1 minute for EACH car\non this road", off=(1.3, -0.75))
    road("S", "Q", "25 minutes\n(always)", off=(-1.3, -0.7))
    road("P", "E", "25 minutes\n(always)", off=(1.3, 0.7))
    road("P", "Q", "SHORTCUT\n0 minutes\n(only when open)", color=GREEN, ls="--", off=(0, 0))
    for n, (x, y) in pts.items():
        ax.add_patch(Circle((x, y), 0.55, fc=NAVY))
        ax.text(x, y, n, color="w", fontsize=fs, ha="center", va="center", weight="bold")
    ax.text(0, -0.95, "START", ha="center", fontsize=fs * 0.6)
    ax.text(10, -0.95, "END", ha="center", fontsize=fs * 0.6)
    ax.text(5, 4.25, "VIPAREET ROUTE GAME: 20 drivers go from S to E. Lowest total time wins.", ha="center",
            fontsize=fs * 0.8, weight="bold")
    ax.text(5, -4.4, "Routes:  TOP = S-P-E     BOTTOM = S-Q-E     ZIGZAG = S-P-Q-E (only when the shortcut is open)",
            ha="center", fontsize=fs * 0.65)
    ax.set_xlim(-1.5, 11.5)
    ax.set_ylim(-4.9, 4.8)
    clean(ax)
    fig.tight_layout()
    fig.savefig(path, dpi=170)
    plt.close(fig)


# ------------------------------------------------------------------ Figure: program flowchart
def fig_flow():
    fig, ax = plt.subplots(figsize=(9, 6.2))
    boxes = [(5, 9.2, "START: build the roads; find every route from S to E (Stage 1-2)"),
             (5, 7.7, "Put the drivers on the routes (spread evenly)"),
             (5, 6.2, "Work out every route's travel time (Stage 3)"),
             (5, 4.7, "Can ONE driver switch to a strictly faster route?"),
             (2.3, 3.0, "YES: move that one driver.\nRosenthal's potential falls\n(Stage 4-5). Go back up."),
             (8.3, 3.0, "NO: stop. Nobody can gain\nby switching alone:\nthis is the equilibrium."),
             (8.3, 1.2, "Print counts, times, average.\nThen add a new road and repeat\nto see if it helps or hurts (Stage 6).")]
    for x, y, t in boxes:
        dia = t.startswith("Can")
        ax.add_patch(FancyBboxPatch((x - 2.9, y - 0.5), 5.8, 1.0, boxstyle="round,pad=0.1",
                                    fc="#FFF59D" if dia else "#E3EAF5", ec=NAVY))
        ax.text(x, y, t, ha="center", va="center", fontsize=8.5)
    arr = lambda a, b: ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=12, lw=1.1, color=NAVY))
    arr((5, 8.6), (5, 8.3))
    arr((5, 7.1), (5, 6.8))
    arr((5, 5.6), (5, 5.3))
    arr((3.9, 4.2), (3.0, 3.6))
    arr((6.4, 4.2), (7.6, 3.6))
    arr((8.3, 2.4), (8.3, 1.8))
    ax.add_patch(FancyArrowPatch((-0.6, 3.0), (2.1, 6.2), connectionstyle="arc3,rad=-0.45", arrowstyle="-|>",
                                 mutation_scale=12, lw=1.1, color=NAVY))
    ax.text(3.2, 4.05, "yes", fontsize=8)
    ax.text(6.75, 4.05, "no", fontsize=8)
    ax.set_xlim(-1.8, 11.6)
    ax.set_ylim(0.3, 9.9)
    clean(ax)
    fig.tight_layout()
    fig.savefig(FIG / "fig_flowchart.png", dpi=170)
    plt.close(fig)


# ------------------------------------------------------------------ Figure: stall layout (top view)
def fig_stall():
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.add_patch(Rectangle((0, 0), 122, 91, fc="#F5F5F5", ec="k", lw=1.5))
    ax.add_patch(Rectangle((0, 84), 122, 4, fc="#9FB4D6", ec=NAVY))
    ax.text(61, 89.5, "TRI-FOLD POSTER BOARD at the back (left | centre | right panels)", ha="center", fontsize=8)
    ax.add_patch(Rectangle((38, 50), 45, 30, fc=WOOD, ec="k"))
    ax.text(60.5, 65, "SPRING RIG\n(45 x 30 cm base)", ha="center", va="center", fontsize=8)
    ax.add_patch(Rectangle((88, 52), 30, 22, fc="#CFD8DC", ec="k"))
    ax.text(103, 63, "LAPTOP\nsimulator + program\n+ spreadsheet", ha="center", va="center", fontsize=7.5)
    ax.add_patch(Rectangle((4, 48), 30, 30, fc="white", ec="k"))
    ax.text(19, 63, "ROUTE GAME\nmap + 20 car\ntokens", ha="center", va="center", fontsize=7.5)
    ax.add_patch(Rectangle((6, 8), 26, 20, fc="#FFF59D", ec="k"))
    ax.text(19, 18, "LOGBOOK +\ndata printouts\n(spare strings,\nspare pins)", ha="center", va="center", fontsize=7.5)
    ax.add_patch(Rectangle((40, 10), 40, 16, fc="white", ec="k"))
    ax.text(60, 18, "printed handout:\nthe idea in one page", ha="center", va="center", fontsize=7.5)
    ax.add_patch(Rectangle((90, 10), 26, 16, fc="#E8F5E9", ec="k"))
    ax.text(103, 18, "phone on stand\n(backup video)", ha="center", va="center", fontsize=7.5)
    ax.text(61, -6, "FRONT EDGE: judges and visitors stand here", ha="center", fontsize=8.5, weight="bold")
    dim(ax, 0, -2.5, 122, -2.5, "122 cm (48 in) wide")
    dim(ax, 125, 0, 125, 91, "91 cm\n(36 in)\ndeep", off=(4, 0))
    ax.set_xlim(-3, 136)
    ax.set_ylim(-9, 94)
    clean(ax)
    fig.tight_layout()
    fig.savefig(FIG / "fig_stall.png", dpi=170)
    plt.close(fig)


fig_rig()
fig_joints()
fig_calibration()
fig_jig()
game_map(FIG / "fig_game_map.png")
game_map(FIG / "game_map_big.png", big=True)
fig_flow()
fig_stall()
for src in (ROOT.parent / "CBSE_Submission_Files/2_VIPAREET/fig1_networks.png",
            ROOT.parent / "CBSE_Submission_Files/2_VIPAREET/fig2_tent.png",
            ROOT / "Programs/shortcut_sweep.png", ROOT / "3D_print_files/parts_preview.png",
            ROOT / "work/sim_b21.png"):
    shutil.copy(src, FIG / src.name)
names = ["fig_rig", "fig_joints", "fig_calibration", "fig_jig", "fig_game_map", "fig_flowchart", "fig_stall"]
fig, axs = plt.subplots(3, 3, figsize=(15, 13))
for ax, n in zip(axs.flat, names):
    ax.imshow(plt.imread(FIG / f"{n}.png"))
    ax.set_title(n)
    ax.axis("off")
for ax in axs.flat[len(names):]:
    ax.axis("off")
fig.tight_layout()
fig.savefig(ROOT / "work/contact_sheet.png", dpi=80)
print("figures:", sorted(p.name for p in FIG.glob("*.png")))
