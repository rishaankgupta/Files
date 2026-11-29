# -*- coding: utf-8 -*-
"""Generates the VIPAREET 3D-print files (STL, millimetres) and a preview image.

All parts print flat, in PLA, with no supports. Run:  research/.venv/bin/python work/parts.py
"""
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", str(Path(__file__).parent / ".mpl"))
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import trimesh  # noqa: E402
from manifold3d import Manifold  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

OUT = Path(__file__).parent.parent / "3D_print_files"
OUT.mkdir(parents=True, exist_ok=True)
SEG = 64


def box(x, y, z, cx=0, cy=0, z0=0):
    return Manifold.cube([x, y, z]).translate([cx - x / 2, cy - y / 2, z0])


def cyl(h, r, x=0, y=0, z0=0, r2=None):
    return Manifold.cylinder(h, r, r if r2 is None else r2, SEG).translate([x, y, z0])


def stadium(length, width, h, z0=0):
    """Rounded bar along Y: circle centres at y = 0 and y = -length."""
    r = width / 2
    return box(width, length, h, 0, -length / 2, z0) + cyl(h, r, 0, 0, z0) + cyl(h, r, 0, -length, z0)


# ---------------------------------------------------------------- VP01 top bar (support S)
def top_bar():
    plate = box(140, 45, 6, 0, 22.5)                      # mounted: Y up, Z forward; Y=0 bottom edge
    for x in (-55, -25, 25, 55):                           # countersunk screw holes in the top band (shelf edge)
        plate -= cyl(8, 2.1, x, 36, -1)
        plate -= cyl(2.3, 2.1, x, 36, 3.71, r2=4.4)       # countersink cone at the front face
    for x in (-10, 10):                                    # the two hanging pegs, 20 mm apart, same height
        plate += cyl(11.5, 4, x, 12, 5.5)                  # peg body, front face z = 6 to 17
        plate += cyl(2, 4, x, 12, 17, r2=6)                # 45 degree flare: no supports needed
        plate += cyl(1.5, 6, x, 12, 19)                    # cap
    for x, n in ((-10, 1), (10, 2)):                       # 1 dot above peg L, 2 dots above peg R
        for i in range(n):
            plate += cyl(0.8, 1.2, x + (i - (n - 1) / 2) * 4, 24, 5.9)
    return plate


# ---------------------------------------------------------------- VP02 ruler clip
def scale_clip():
    part = box(56, 12, 3, 0, 0)                            # bridge (printed on the bed, faces outward)
    part += box(12, 12, 1.8, -22, 0, 3) + box(12, 12, 1.8, 22, 0, 3)   # feet: 1.8 mm gap for the ruler
    for x in (-22, 22):
        part -= cyl(10, 2.1, x, 0, -1)
    return part


# ---------------------------------------------------------------- VP03 link tab (print 2 + 2 spares)
def link_tab():
    tab = stadium(12.5, 12, 3)
    tab -= cyl(5, 2.25, 0, 0, -1)                           # ring hole, 4.5 mm
    tab -= cyl(5, 1.7, 0, -12.5, -1)                        # pin hole, 3.4 mm
    return tab


def plate_of(part, nx, ny, dx, dy):
    out = None
    for i in range(nx):
        for j in range(ny):
            p = part.translate([i * dx, j * dy, 0])
            out = p if out is None else out + p
    return out


# ---------------------------------------------------------------- VP04 catch tray
def catch_tray():
    t = box(150, 110, 25) - box(146, 106, 24, 0, 0, 2)
    for x in (-55, 55):
        t -= cyl(5, 2.1, x, 0, -1)
    return t


# ---------------------------------------------------------------- VP05 car token (x20 for the route game)
def car():
    body = box(14, 12, 5) + cyl(5, 6, -7, 0) + cyl(5, 6, 7, 0)
    return body + box(10, 9, 3, -1, 0, 5)


# ---------------------------------------------------------------- VP06 string tag (x24)
def tag():
    return box(18, 10, 1.6) - cyl(3, 1.25, -6, 0, -1)


PARTS = [
    ("VP01_top_bar.stl", top_bar(), 1, "Top bar (support S) with pegs L and R, 20 mm apart"),
    ("VP02_ruler_clip.stl", scale_clip(), 2, "Ruler clip (print 2)"),
    ("VP03_link_tabs_x4.stl", plate_of(link_tab(), 4, 1, 18, 0), 1, "Release-link tabs (2 used + 2 spare)"),
    ("VP04_catch_tray.stl", catch_tray(), 1, "Catch tray"),
    ("VP05_car_tokens_x20.stl", plate_of(car(), 5, 4, 34, 18), 1, "20 car tokens for the route game"),
    ("VP06_string_tags_x24.stl", plate_of(tag(), 6, 4, 22, 14), 1, "24 string tags"),
]

rows = []
for name, m, copies, desc in PARTS:
    mesh = m.to_mesh()
    tm = trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3], faces=np.asarray(mesh.tri_verts))
    tm.export(OUT / name)
    ext = tm.bounding_box.extents
    grams = tm.volume / 1000 * 1.24
    rows.append((name, desc, copies, ext, tm.is_watertight, grams, tm))
    print(f"{name:28s} {ext[0]:6.1f} x {ext[1]:6.1f} x {ext[2]:5.1f} mm  watertight={tm.is_watertight}  "
          f"solid PLA {grams:5.1f} g  x{copies}")

fig = plt.figure(figsize=(12, 7.4), dpi=110)
for i, (name, desc, copies, ext, ok, grams, tm) in enumerate(rows):
    ax = fig.add_subplot(2, 3, i + 1, projection="3d")
    v, f = tm.vertices, tm.faces
    n = tm.face_normals
    shade = 0.45 + 0.55 * np.clip(n @ np.array([0.3, -0.5, 0.8]) / np.linalg.norm([0.3, -0.5, 0.8]), 0, 1)
    ax.add_collection3d(Poly3DCollection(v[f], facecolors=[(0.18 * s, 0.36 * s, 0.62 * s) for s in shade],
                                         edgecolor="none"))
    lo, hi = v.min(0), v.max(0)
    c, r = (lo + hi) / 2, (hi - lo).max() / 2
    ax.set_xlim(c[0] - r, c[0] + r)
    ax.set_ylim(c[1] - r, c[1] + r)
    ax.set_zlim(c[2] - r, c[2] + r)
    ax.view_init(elev=38, azim=-62)
    ax.set_axis_off()
    ax.set_title(f"{name.replace('.stl', '')}\n{ext[0]:.0f} x {ext[1]:.0f} x {ext[2]:.0f} mm", fontsize=9)
fig.tight_layout()
fig.savefig(OUT / "parts_preview.png")
print("preview written")
