# -*- coding: utf-8 -*-
"""Checks the new real-world formulas used in the guide and spreadsheet against exact solvers.

1. Node-weight tent formula (rings, link tabs, half-spring weights) vs exact 1D energy minimisation.
2. Unequal springs: equal-average formula vs exact 1D solver.
3. 2D geometry: pegs 20 mm apart, strings at small angles, vs the 1D formula.
"""
import itertools

import numpy as np
from scipy.optimize import minimize

g = 9.81


def solve1d(W, kA, kB, LA, LB, a, b, link, wP=0.0, wQ=0.0):
    """Exact 1D equilibrium; returns depths p, q, e. W includes everything at E."""
    H = np.array([[kA, 0, 0], [0, kB, -kB], [0, -kB, kB]], float)
    gv = np.array([-kA * LA - wP, kB * LB - wQ, -kB * LB - W], float)
    cons = [(np.array([0, 1, 0.]), b), (np.array([-1, 0, 1.]), b),
            (np.array([-1, 0, 0.]), -LA), (np.array([0, 1, -1.]), -LB)]
    if link:
        cons.append((np.array([-1, 1, 0.]), a))
    best = None
    for r in range(len(cons) + 1):
        for act in itertools.combinations(range(len(cons)), r):
            A = np.array([cons[i][0] for i in act]).reshape(len(act), 3)
            d = np.array([cons[i][1] for i in act])
            K = np.block([[H, A.T], [A, np.zeros((len(act), len(act)))]])
            try:
                sol = np.linalg.solve(K, np.concatenate([-gv, d]))
            except np.linalg.LinAlgError:
                continue
            x, lam = sol[:3], sol[3:]
            if np.any(lam < -1e-9) or any(c @ x > dd + 1e-9 for c, dd in cons):
                continue
            U = 0.5 * x @ H @ x + gv @ x
            if best is None or U < best[0] - 1e-12:
                best = (U, x)
    return best[1]


def rise_formula(b, k, L, a, wP, wQ, wE):
    """The guide / spreadsheet formula (equal springs, node weights). Lengths in m, forces in N."""
    after = L + (wE + wP) / (2 * k) + b
    T = k * (b - a - L)
    if T <= (wP + wE) / 2:
        return 0.0
    if T <= wE:
        return (2 * b - a) - after
    if T <= wP + wQ + wE:
        return (wE - wP) / (2 * k)
    return (2 * L + a + (wP + wQ + 2 * wE) / k) - after


def solve2d(W, k, L, a, b, link, s, x0):
    """2D equilibrium. Pegs at (0,0) [spring A] and (s,0) [string S-Q]; y is depth (down)."""
    Ks = 2e5
    SL, SR = np.array([0.0, 0.0]), np.array([s, 0.0])

    def spring(u, v):
        d = np.linalg.norm(v - u)
        return 0.5 * k * (d - L) ** 2 if d > L else 0.5 * 50 * k * (d - L) ** 2

    def string(u, v, ell):
        d = np.linalg.norm(v - u)
        return 0.5 * Ks * (d - ell) ** 2 if d > ell else 0.0

    def U(z):
        P, Q, E = z[0:2], z[2:4], z[4:6]
        u = spring(SL, P) + spring(Q, E) + string(SR, Q, b) + string(P, E, b) - W * E[1]
        if link:
            u += string(P, Q, a)
        return u

    res = minimize(U, x0, method="BFGS", options={"gtol": 1e-10, "maxiter": 20000})
    return res.x


if __name__ == "__main__":
    bs = np.arange(0.08, 0.32, 0.0005)
    print("== 1. node weights: formula vs exact solver (k = 20 N/m, L0eff = 6 cm, a = 3 cm)")
    for mW, mring, mspring, mtab in ((200, 1.5, 6.0, 0.9), (150, 1.5, 6.0, 0.9), (200, 3.0, 12.0, 1.0), (150, 0, 0, 0)):
        wP = g * (mring + mspring / 2 + mtab) / 1000
        wQ = g * (mring + mspring / 2 + mtab) / 1000
        wE = g * (mW + mring + 0.5 + mspring / 2) / 1000      # weight + ring E + pointer + half spring B
        err = 0
        for b in bs:
            p0, q0, e0 = solve1d(wE, 20, 20, .06, .06, .03, b, True, wP, wQ)
            p1, q1, e1 = solve1d(wE, 20, 20, .06, .06, .03, b, False, wP, wQ)
            err = max(err, abs((e0 - e1) - rise_formula(b, 20, .06, .03, wP, wQ, wE)))
        r = [rise_formula(b, 20, .06, .03, wP, wQ, wE) for b in bs]
        i = int(np.argmax(r))
        flat = [b for b, v in zip(bs, r) if v > max(r) - 1e-9]
        pos = [b for b, v in zip(bs, r) if v > 1e-9]
        print(f"   {mW} g, ring {mring} g, spring {mspring} g, tab {mtab} g: max |formula - exact| = {err * 1000:.4f} mm;"
              f" rise from {min(pos)*100:.2f} to {max(pos)*100:.2f} cm, peak {max(r)*100:.2f} cm,"
              f" flat top {min(flat)*100:.2f}-{max(flat)*100:.2f} cm")

    print("== 2. unequal springs: equal-average formula vs exact (200 g, L0eff 6 cm, a 3 cm)")
    W = g * 0.2
    for dk in (0.01, 0.03, 0.05):
        kA, kB = 20 * (1 - dk / 2), 20 * (1 + dk / 2)
        worst = 0
        for b in bs:
            ex = solve1d(W, kA, kB, .06, .06, .03, b, True)[2] - solve1d(W, kA, kB, .06, .06, .03, b, False)[2]
            worst = max(worst, abs(ex - rise_formula(b, 20, .06, .03, 0, 0, W)))
        print(f"   k differs by {dk*100:.0f}%: worst error of the average-k formula {worst*1000:.2f} mm")
    for dL in (0.001, 0.002):
        worst = 0
        for b in bs:
            ex = solve1d(W, 20, 20, .06 - dL / 2, .06 + dL / 2, .03, b, True)[2] - \
                solve1d(W, 20, 20, .06 - dL / 2, .06 + dL / 2, .03, b, False)[2]
            worst = max(worst, abs(ex - rise_formula(b, 20, .06, .03, 0, 0, W)))
        print(f"   L0eff differs by {dL*1000:.0f} mm: worst error {worst*1000:.2f} mm")


    print("== 3. 2D geometry: pegs 20 mm apart (200 g, k 20 N/m, L0eff 6 cm, a 3 cm)")
    worst, rows = 0, []
    for b in np.arange(0.12, 0.27, 0.01):
        p, q, e = solve1d(W, 20, 20, .06, .06, .03, b, True)
        p2, q2, e2 = solve1d(W, 20, 20, .06, .06, .03, b, False)
        zb = solve2d(W, 20, .06, .03, b, True, 0.02, np.array([0.0, p, 0.0, q, 0.0, e]))
        za = solve2d(W, 20, .06, .03, b, False, 0.02, np.array([0.0, p2, 0.02, q2, 0.01, e2]))
        r2, r1 = zb[5] - za[5], e - e2
        worst = max(worst, abs(r2 - r1))
        rows.append((b, r1, r2, za[4]))
    for b, r1, r2, xe in rows:
        print(f"   b {b*100:4.0f} cm: 1D rise {r1*100:6.2f} cm, 2D rise {r2*100:6.2f} cm, weight x after release {xe*1000:5.1f} mm")
    print(f"   worst 2D - 1D difference: {worst*1000:.2f} mm")
