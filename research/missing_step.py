"""Recover a single action from its labeled second and third iterates."""
from collections import defaultdict
from dataclasses import dataclass
from functools import cache
from itertools import product

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import I, K, app
from number_steps import ZERO
from partitions import reduce_both
from permutation_roots import labels
from rational_paths import PAIR


def then(f, g):
    """First f, then g. State names are 0 through n-1."""
    return tuple(g[y] for y in f)


def observe(f):
    a = then(f, f)
    return a, then(a, f)


@dataclass
class Plan:
    a: tuple
    b: tuple
    step: dict       # forced action on Y = image(A)
    parents: dict    # inside predecessors of each y under step
    outside: dict    # states outside Y grouped by A
    needed: dict     # leaves that must get an outside predecessor

    def spare(self, y):
        return len(self.outside[y]) - len(self.needed[y])

    def witness(self):
        """Match required targets first, then give remaining states a direct step."""
        f = self.step.copy()
        paired = {}
        default = {}
        for y, z in zip(self.a, self.b):
            default.setdefault(z, y)
        for z, group in self.outside.items():
            if not self.parents[z]:
                continue
            for i, x in enumerate(group):
                if i < len(self.needed[z]):
                    f[x] = self.needed[z][i]
                    paired[f[x]] = x
                else:
                    f[x] = default[z]
        for y in self.step:
            if not self.parents[y]:
                for x in self.outside[y]:
                    f[x] = paired[y]
        return tuple(f[i] for i in range(len(self.a)))

    def choices(self, x):
        """Exactly the values attainable at x, not independent choices across x."""
        if x in self.step:
            return {self.step[x]}
        y = self.a[x]
        z = self.step[y]
        if not self.parents[y]:
            return set(self.outside[z])
        if not self.spare(y):
            return set(self.needed[y])
        possible = set(self.parents[y])
        if self.spare(z) >= 1 + int(y == z):
            possible.update(t for t in self.outside[z] if t != x)
        return possible


def analyze(a, b):
    if not a or len(a) != len(b) or any(x not in range(len(a)) for x in (*a, *b)):
        raise ValueError("expected nonempty maps on the same numbered states")
    inside = list(dict.fromkeys(a))
    step = {}
    for y, z in zip(a, b):
        if step.setdefault(y, z) != z:
            return None
    if any(z not in step or step[z] != a[y] for y, z in step.items()):
        return None
    parents = {y: [] for y in inside}
    outside = {y: [] for y in inside}
    for y in range(len(a)):
        if y in step:
            parents[step[y]].append(y)
    for x, y in enumerate(a):
        if x not in step:
            outside[y].append(x)
    needed = {z: [y for y in parents[z] if not parents[y]] for z in inside}
    plan = Plan(a, b, step, parents, outside, needed)
    if any(plan.spare(z) < 0 for z in inside):
        return None
    return plan


YES, NO = K, ZERO
# Only a finite prefix of this infinite default stream is ever observed.
LOOP = abstract("gf", app(PAIR, "f", app("g", "g", "f")))
REPEAT = LOOP, LOOP
TAIL = abstract("p", ("p", NO))


@cache
def points(n):
    return tuple(abstract(labels(n), v) for v in labels(n))


def table(values):
    return abstract("x", app("x", *values))


def action(row):
    return table([points(len(row))[i] for i in row])


@cache
def operators(n):
    cells = points(n)
    eq = table([table([YES if i == j else NO for j in range(n)]) for i in range(n)])
    any_hit, first, all_hit = NO, cells[0], YES
    listing = REPEAT, "f"
    for c in reversed(cells):
        test = "p", c
        any_hit = app(test, YES, any_hit)
        first = app(test, c, first)
        all_hit = app(test, all_hit, NO)
        # Switch between two endomorphisms before supplying the tail.
        listing = app(test, (PAIR, c), I, listing)
    some = abstract("p", any_hit)
    pick = abstract("p", first)
    every = abstract("p", all_hit)
    stream = abstract("pf", listing)

    def rank_at(i):
        x = "v"
        for c in reversed(cells[:i]):
            x = app(("p", c), "g", I, x)
        return abstract("pgv", x)

    rank = table([rank_at(i) for i in range(n)])
    mate = abstract("pqxf", app(rank, "x", "p", TAIL, app(stream, "q", "f"), YES))
    fiber = abstract("ayu", app(eq, ("a", "u"), "y"))
    hit = abstract("ay", app(some, app(fiber, "a", "y")))
    pre = abstract("ay", app(pick, app(fiber, "a", "y")))
    # U_z consists of outsiders with A value z.
    outside = abstract("azy", app(hit, "a", "y", NO, app(eq, ("a", "y"), "z")))
    # L_z consists of targets y missing from image(B) with (y,z) in (A,B).
    both = abstract("u", app(eq, ("a", "u"), "y", app(eq, ("b", "u"), "z"), NO))
    demand = abstract("abzy", app(hit, "b", "y", NO, (some, both)))
    ax, bx = ("a", "x"), ("b", "x")
    forced = "b", app(pre, "a", "x")
    direct = app(mate, app(outside, "a", ax), app(demand, "a", "b", ax),
                 "x", ("a", app(pre, "b", ax)))
    indirect = app(mate, app(demand, "a", "b", bx), app(outside, "a", bx),
                   ax, cells[0])
    make = abstract("abx", app(hit, "a", "x", forced, app(hit, "b", ax, direct, indirect)))
    law = abstract("x", app(eq, ("f", ("f", "x")), ax,
                             app(eq, ("f", ax), bx), NO))
    check = abstract("abf", (every, law))
    solve = abstract("abhv", app(check, "a", "b", app(make, "a", "b"),
                                  ("h", app(make, "a", "b")), "v"))
    return make, check, solve


# In these examples the solver receives only A and B, not the plan.
EXAMPLES = (
    ((0, 0, 0, 1), (0, 0, 0, 0)),
    ((0, 0, 0, 0, 1), (0, 0, 0, 0, 0)),
    ((0, 0, 0, 1, 2), (0, 0, 0, 0, 0)),
    ((0, 0, 0, 1, 2), (0, 0, 0, 0, 1)),
    ((0, 0, 0, 0, 0), (0, 0, 0, 0, 0)),
    ((2, 3, 4, 0, 1), (3, 4, 0, 1, 2)),
)


def build():
    """Export a closed five-state solver and input/output adapters, never the answers."""
    ns = labels(5)
    pack = abstract(ns + ("x",), app("x", *ns))
    read = abstract(("t",) + ns + ("h",), app("t", *(app("h", x, *ns) for x in points(5))))
    terms = dict(pack=pack, read=read, solve=operators(5)[2])
    terms.update({f"p{i}": c for i, c in enumerate(points(5))})
    return dict(terms={k: fmt(t).upper() for k, t in terms.items()},
                examples=EXAMPLES[1:], leaves=leaves(terms["solve"]))


def run(a, b):
    n = len(a)
    _, _, solve = operators(n)
    reader = abstract("h", app("emit", *(app("h", x, *labels(n)) for x in points(n))))
    out, steps = reduce_both(app(solve, action(a), action(b), reader, "none"), 2_000_000)
    if out == "none":
        return None, steps
    row = []
    for _ in range(n):
        out, name = out
        row.append(labels(n).index(name))
    assert out == "emit"
    return tuple(reversed(row)), steps


def audit_tables():
    for n in range(1, 7):
        roots = defaultdict(list)
        for f in product(range(n), repeat=n):
            roots[observe(f)].append(f)
        single = 0
        for (a, b), fs in roots.items():
            plan = analyze(a, b)
            assert plan and plan.witness() in fs
            choices = [plan.choices(x) for x in range(n)]
            assert choices == list(map(set, zip(*fs)))
            assert all(len(xs) == 1 for xs in choices) == (len(fs) == 1)
            single += len(fs) == 1
        print("States, feasible pairs, unique, largest fiber:", n, len(roots),
              single, max(map(len, roots.values())))

        if n <= 4:
            maps = list(product(range(n), repeat=n))
            for a, b in product(maps, repeat=2):
                assert bool(analyze(a, b)) == ((a, b) in roots)
        if n <= 5:
            # Even separate realizability plus all the forced inside equations
            # can leave too few outsiders. Count these strong false positives.
            bad = 0
            cubes = {b for _, b in roots}
            for a in {a for a, _ in roots}:
                for b in cubes:
                    if (a, b) in roots or not set(b) <= set(a):
                        continue
                    h = dict(zip(a, b))
                    if all(h[y] == z and h[z] == a[y] for y, z in zip(a, b)):
                        assert then(a, b) == then(b, a) and observe(a)[1] == then(b, b)
                        assert analyze(a, b) is None
                        bad += 1
            assert bad == (300 if n == 5 else 0)


def audit_sk(n, prefix=None):
    maps = list(product(range(n), repeat=n))
    roots = {observe(f) for f in maps}
    peak = accepted = 0
    rows = maps if prefix is None else [a for a in maps if a[0] == prefix]
    for a, b in product(rows, maps):
        result, steps = run(a, b)
        assert (result is not None) == ((a, b) in roots)
        if result is not None:
            assert observe(result) == (a, b) and result == analyze(a, b).witness()
            accepted += 1
        peak = max(peak, steps)
    print("SK states, pairs, accepted, peak steps:", n, len(rows)*len(maps), accepted, peak)


def audit_examples():
    for a, b in EXAMPLES:
        plan = analyze(a, b)
        result, steps = run(a, b)
        assert result == (plan.witness() if plan else None)
        if result:
            assert observe(result) == (a, b)
        print("Two, three, one, steps:", a, b, result, steps)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--four", action="store_true", help="also run SK on all 65,536 four-state pairs")
    parser.add_argument("--five", type=int, choices=range(5), metavar="i",
                        help="only audit five-state SK pairs with A(0)=i (one fifth of all pairs)")
    args = parser.parse_args()
    if args.five is not None:
        audit_sk(5, args.five)
        raise SystemExit
    audit_tables()
    audit_examples()
    for n in range(1, 5 if args.four else 4):
        audit_sk(n)
