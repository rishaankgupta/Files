# VIPAREET - route program
# Finds where selfish drivers settle in a small road network, one driver at a time,
# and tests whether adding a new road helps or hurts.
# Run:  python route_equilibrium.py      (Python 3.8 or newer; matplotlib is optional)

# ------------------------------------------------------------------ STAGE 1: the network
# A road is "variable" (minutes = per_driver x number of drivers on it)
# or "fixed" (always the same minutes).
def make_roads(per_driver, fixed, extra=None):
    roads = {
        "S-P": ("variable", per_driver),
        "P-E": ("fixed", fixed),
        "S-Q": ("fixed", fixed),
        "Q-E": ("variable", per_driver),
    }
    if extra:                                   # extra = {"P-Q": ("fixed", 0)} adds a shortcut
        roads.update(extra)
    return roads


# ------------------------------------------------------------------ STAGE 2: all routes from S to E
def all_routes(roads, start="S", end="E"):
    """Every path from start to end that never visits a place twice."""
    found = {}

    def walk(place, path, visited):
        if place == end:
            name = "-".join([start] + [r.split("-")[1] for r in path])
            found[name] = path
            return
        for road in roads:
            a, b = road.split("-")
            if a == place and b not in visited:
                walk(b, path + [road], visited | {b})

    walk(start, [], {start})
    return found


# ------------------------------------------------------------------ STAGE 3: travel times
def road_loads(routes, counts):
    """How many drivers use each road. counts = {route name: number of drivers}."""
    loads = {}
    for name, used in routes.items():
        for road in used:
            loads[road] = loads.get(road, 0) + counts[name]
    return loads


def road_time(roads, road, drivers):
    kind, value = roads[road]
    return value * drivers if kind == "variable" else value


def route_times(roads, routes, counts):
    loads = road_loads(routes, counts)
    times = {}
    for name, used in routes.items():
        times[name] = sum(road_time(roads, r, loads.get(r, 0)) for r in used)
    return times


def average_time(roads, routes, counts):
    times = route_times(roads, routes, counts)
    return sum(counts[r] * times[r] for r in routes) / sum(counts.values())


# ------------------------------------------------------------------ STAGE 4: Rosenthal's potential
def potential(roads, routes, counts):
    """Sum over roads of (time for the 1st driver + 2nd driver + ... + last driver)."""
    loads = road_loads(routes, counts)
    return sum(sum(road_time(roads, r, i) for i in range(1, loads.get(r, 0) + 1)) for r in roads)


# ------------------------------------------------------------------ STAGE 5: one driver at a time
def one_better_move(roads, routes, counts):
    """Return new counts if ONE driver can switch to a strictly faster route, else None."""
    now = route_times(roads, routes, counts)
    for frm in routes:
        if counts[frm] == 0:
            continue
        for to in routes:
            if to == frm:
                continue
            trial = dict(counts)
            trial[frm] -= 1
            trial[to] += 1
            if route_times(roads, routes, trial)[to] < now[frm] - 1e-9:
                return trial, frm, to
    return None


def find_equilibrium(roads, routes, drivers, show=False):
    names = list(routes)
    counts = {}
    for i, r in enumerate(names):            # spread the drivers as evenly as possible
        counts[r] = drivers // len(names) + (1 if i < drivers % len(names) else 0)
    moves = 0
    while True:
        step = one_better_move(roads, routes, counts)
        if step is None:
            return counts, moves
        new, frm, to = step
        before, after = potential(roads, routes, counts), potential(roads, routes, new)
        assert after < before, "the potential must fall at every move"
        moves += 1
        if show:
            print(f"   move {moves:2d}: one driver {frm} -> {to}"
                  f"   potential {before:g} -> {after:g}")
        counts = new


def settle(roads, drivers):
    """Average travel time after the drivers have settled."""
    routes = all_routes(roads)
    counts, _ = find_equilibrium(roads, routes, drivers)
    return average_time(roads, routes, counts)


def spring_formula(c, full, fixed, no_shortcut):
    """Tent formula: L0 = 0, W/k = full, b = fixed, link length a = c (all in minutes)."""
    if c <= fixed - full:                       # case (i): everybody uses the shortcut
        return no_shortcut + 1.5 * full + c - fixed
    if c <= fixed - full / 2:                   # case (ii): some drivers use it
        return no_shortcut + fixed - full / 2 - c
    return no_shortcut                          # case (iii): nobody uses it


def report(title, roads, drivers, show=False):
    routes = all_routes(roads)
    counts, moves = find_equilibrium(roads, routes, drivers, show)
    times = route_times(roads, routes, counts)
    print(f"{title}: {moves} moves")
    for r in routes:
        print(f"   {r:8s} {counts[r]:5d} drivers   {times[r]:6.2f} min")
    avg = average_time(roads, routes, counts)
    print(f"   average {avg:.2f} min")
    return avg


# ------------------------------------------------------------------ STAGE 6: experiments
if __name__ == "__main__":
    print("1. CLASSROOM GAME: 20 drivers, 1 min per driver, fixed roads 25 min")
    game = report(" without shortcut", make_roads(1, 25), 20)
    shortcut = {"P-Q": ("fixed", 0)}
    report(" with free shortcut P-Q", make_roads(1, 25, shortcut), 20, show=True)

    print("\n2. TEXTBOOK CHECK: 4,000 cars, T/100 min, fixed roads 45 min")
    report(" without shortcut", make_roads(0.01, 45), 4000)
    report(" with free shortcut P-Q", make_roads(0.01, 45, {"P-Q": ("fixed", 0)}), 4000)

    print("\n3. TEST EACH POSSIBLE NEW ROAD (classroom game)")
    for link in ("P-Q", "Q-P"):
        new_avg = settle(make_roads(1, 25, {link: ("fixed", 0)}), 20)
        if new_avg > game + 1e-9:
            verdict = "HURTS"
        elif new_avg < game - 1e-9:
            verdict = "HELPS"
        else:
            verdict = "no change"
        print(f"   add {link} (0 min): average {game:.2f} -> {new_avg:.2f} min  {verdict}")

    print("\n4. A SHORTCUT THAT TAKES c MINUTES, compared with the spring formula")
    print("   (2,000 drivers at 0.01 min each: same totals as the game, smoother changes)")
    print("    c   20 drivers   2,000 drivers   spring formula")
    sweep = []
    for c in range(0, 21):
        small = settle(make_roads(1, 25, {"P-Q": ("fixed", c)}), 20)
        big = settle(make_roads(0.01, 25, {"P-Q": ("fixed", c)}), 2000)
        formula = spring_formula(c, full=20, fixed=25, no_shortcut=35)
        sweep.append((c, small, big, formula))
        print(f"   {c:2d}     {small:6.2f}       {big:6.2f}          {formula:6.2f}")
    try:
        import matplotlib.pyplot as plt
        cs, sm, bg, fm = zip(*sweep)
        plt.figure(figsize=(7, 4))
        plt.plot(cs, fm, "-", color="#1F3A68", label="spring formula")
        plt.plot(cs, bg, "o", ms=5, color="#1F3A68", label="program, 2,000 drivers")
        plt.plot(cs, sm, "x", ms=6, color="#B03A2E", label="program, 20 drivers")
        plt.axhline(35, ls=":", color="grey", label="no shortcut (35 min)")
        plt.xlabel("time on the shortcut P-Q, c (min)")
        plt.ylabel("average travel time (min)")
        plt.legend(fontsize=8)
        plt.title("When does a shortcut make everyone slower?")
        plt.tight_layout()
        plt.savefig("shortcut_sweep.png", dpi=150)
        print("\n   graph saved as shortcut_sweep.png")
    except ImportError:
        print("\n   (install matplotlib to draw the graph: pip install matplotlib)")
