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
