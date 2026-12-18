"""Recover an action index from two tables and a distinguished point."""
from functools import cache
from itertools import permutations
from random import Random

from clock_bit import abstract, leaves
from missing_step import analyze, observe, table
from natural_numbers import I, K, NEXT, TIMES, app, numeral
from number_steps import ZERO
from partitions import reduce_both
from step_counts import count


def family(k, fork=True):
    """Return a base row and the (Y, X) pairs. Labels are arbitrary."""
    base = [0, 0]
    branches = []
    for j in range(k):
        y = len(base)
        base.extend([0, y])
        v = y+1
        x = len(base)
        base.append(v)
        branches.append((y, x))
        # The fork is j+4 arrows above Y. Both arms must reach image(A).
        p = v
        for _ in range(j+3):
            base.append(p)
            p = len(base)-1
        for length in ((3, 4) if fork else (4,)):
            q = p
            for _ in range(length):
                base.append(q)
                q = len(base)-1
    return tuple(base), branches


def rows(k, fork=True):
    base, branches = family(k, fork)
    yield base
    for y, x in branches:
        row = list(base)
        row[1] = y
        yield tuple(row)
        row[x] = 1
        yield tuple(row)


def rename(f, labels):
    row = [None]*len(f)
    for i, t in enumerate(f):
        row[labels[i]] = labels[t]
    return tuple(row)


def identify(a, b, ask, t, order):
    """The order enumerates opaque names without repetitions. No end test."""
    z = a[t]
    y = ask(t)
    if y == z:
        return 0
    for v in order:
        for u in order:
            if u == v:
                break
            if b[u] != b[v] or a[u] == a[v]:
                continue
            r = b[u]
            p, q = a[r], b[r]
            i = 0
            while a[p] != z:
                if a[p] == y:
                    x = next(x for x in order if x != p and a[x] == y)
                    return 2*i+1+int(ask(x) == t)
                i += 1
                p, q = q, a[p]
    raise ValueError("no certificate")


def loop(names, body):
    """Bind a self parameter first. Calls in body have the form g g args."""
    op = abstract("g"+names, body)
    return op, op


def eq(u, v, yes, no):
    return app("e", u, v, yes, no)


def reader(*, eager=True):
    # e compares opaque names, a and b are the tables, f is the hidden move.
    # t is the distinguished point, o and n enumerate the states.
    # The only questions about f are f t and, after finding x, f x.
    def next_name(x, k):
        return app("n", x, k) if eager else (k, ("n", x))
    again = next_name("x", ("g", "g"))
    odd = NEXT, app(TIMES, numeral(2), "i")
    found = eq(("f", "x"), "t", NEXT, I), odd
    point = loop("x", eq("x", "p", again, eq(("a", "x"), "y", found, again)))
    finish = abstract("ip", (point, "o"))

    go = (next_name("u", abstract("w", app("g", "g", "w", "v"))) if eager
          else app("g", "g", ("n", "u"), "v"))
    ap = "a", "p"
    advance = app("g", "g", (NEXT, "i"), "q", ap)
    walk = loop("ipq", eq(ap, "z", "d", eq(ap, "y", app(finish, "i", "p"), advance)))
    try_root = abstract("rd", app(walk, ZERO, ("a", "r"), ("b", "r")))
    attempt = abstract("uvd", eq(("b", "u"), ("b", "v"),
                  eq(("a", "u"), ("a", "v"), "d", app(try_root, ("b", "u"), "d")), "d"))
    scan = loop("uv", eq("u", "v", next_name("v", app("g", "g", "o")), app(attempt, "u", "v", go)))
    positive = abstract("zy", eq("y", "z", ZERO, app(scan, "o", "o")))
    return abstract("eabfton", app(positive, ("a", "t"), ("f", "t")))


@cache
def adapters(n):
    names = tuple(f"name{i}" for i in range(n))
    pts = tuple(abstract(names, x) for x in names)
    test = table([table([K if x == y else ZERO for y in names]) for x in names])
    return pts, test


READ = reader()
LAZY = reader(eager=False)
PASS = abstract('uw', ('w', 'u'))



def streamed():
    """Church-style membership over the prefix of a stream of input facts."""
    odd = NEXT, app(TIMES, numeral(2), "i")
    found = app("f", "x", abstract("w", (eq("w", "t", NEXT, I), odd)))
    point_test = abstract("xdlv", eq("d", "y", eq("x", "p", app("g", "g", "v"), found), app("g", "g", "v")))
    point = loop("u", ("u", point_test))
    finish = abstract("ip", (point, "o"))

    # Advance both distances together and pass each resolved label onward.
    advance = app("g", "g", (NEXT, "i"), "q", "w")
    decision = abstract("w", eq("w", "z", "d", eq("w", "y", app(finish, "i", "p"), advance)))
    walk = loop("ipq", app("a", "p", decision))
    start = abstract("rd", app("a", "r", abstract("p", app("b", "r", app(walk, ZERO, "p")))))

    # m r d holds if an earlier input had this B value but a different A.
    grow = abstract("ldmru", eq("l", "r", eq("d", "u", app("m", "r", "u"), K), app("m", "r", "u")))
    later = app("g", "g", "v", app(grow, "l", "d", "m"))
    test = abstract("w", app("m", "l", "d", app(start, "l", "w"), "w"))
    body = abstract("xdlv", eq("l", "z", app("g", "g", "v", "m"), (test, later)))
    head = loop("um", ("u", body))
    search = app(head, "o", (K, (K, ZERO)))
    entry = abstract("z", app("f", "t", abstract("y", eq("y", "z", ZERO, search))))
    return abstract("eabfto", app("a", "t", entry))


FEED = abstract("xdlvh", app("h", "x", "d", "l", "v"))
SCAN = streamed()


PRODUCE = abstract("abn", loop("x", app("a", "x", abstract("d", app("b", "x",
          abstract("l", app(FEED, "x", "d", "l", app("n", "x", ("g", "g")))))))))
LIVE = abstract("eabfton", app(SCAN, "e", "a", "b", "f", "t", app(PRODUCE, "a", "b", "n", "o")))


def replay(a, b, f, t, order, version=LIVE, budget=4_000_000):
    pts, test = adapters(len(f))

    def data(fn, direct):
        return table([pts[i] if direct else (PASS, pts[i]) for i in fn])

    nxt = dict(zip(order, order[1:]+order[:1]))
    successor = data([nxt[x] for x in range(len(f))], version is LAZY)
    aa, bb, ff = (data(row, version is not LIVE) for row in (a,b,f))
    term = app(version, test, aa, bb, ff, pts[t], pts[order[0]], successor)
    out, steps = reduce_both(app(term, "tick", "end"), budget)
    value = 0
    while out != "end":
        tag, out = out
        assert tag == "tick"
        value += 1
    return value, steps


def shuffle_case(k, rng):
    fs = list(rows(k))
    names = list(range(len(fs[0])))
    order = names.copy()
    rng.shuffle(names)
    rng.shuffle(order)
    fs = [rename(f, names) for f in fs]
    a, b = observe(fs[0])
    for index, f in enumerate(fs):
        path = []

        def ask(x):
            path.append(x)
            return f[x]

        assert observe(f) == (a, b)
        assert identify(a, b, ask, names[1], order) == index
        assert len(path) == (2 if index else 1)
        yield index, (a, b, f, names[1], order)


def positions():
    # Force the two incoming witnesses of the second fork to appear at
    # every ordered pair of distinct positions, independently of renaming.
    rng = Random(271828)
    f = list(rows(2))[-1]
    a, b = observe(f)
    n = len(f)
    roots = [r for r in set(b) if r and len({a[x] for x in range(n) if b[x] == r}) == 2]
    assert len(roots) == 2
    r, = (r for r in roots if a[a[r]] != 0 and a[a[a[r]]] == 0 and b[a[r]] != 0)
    u, v = [x for x in range(n) if b[x] == r]
    assert a[u] != a[v]
    peak = hits = 0
    for i, j in permutations(range(n), 2):
        rest = [x for x in range(n) if x not in (u, v)]
        rng.shuffle(rest)
        order = [u if x == i else v if x == j else rest.pop() for x in range(n)]
        names = list(range(n))
        rng.shuffle(names)
        g = rename(f, names)
        value, steps = replay(*observe(g), g, names[1], [names[x] for x in order])
        assert value == 4
        peak = max(peak, steps)
        hits += 1
    print("Positions, largest steps:", hits, peak)


def audit():
    rng = Random(314159)
    peak = cases = 0
    for k in range(1, 12):
        for marked in (True, False):
            fs = list(rows(k, marked))
            a, b = observe(fs[0])
            assert len(set(fs)) == count(analyze(a, b)) == 2*k+1
            assert all(observe(f) == (a, b) for f in fs)
        for _ in range(4):
            for i, query in shuffle_case(k, rng):
                if k <= 3:
                    value, steps = replay(*query)
                    assert value == i
                    peak = max(peak, steps)
                    cases += 1
    print("Shuffled SK replays, peak:", cases, peak)
    print("Lazy, pass, live SK leaves:", *(leaves(t) for t in (LAZY, READ, LIVE)))
    for k in range(1, 7):
        f = list(rows(k))[-1]
        a, b = observe(f)
        versions = (LAZY, READ, LIVE) if k <= 2 else (READ, LIVE) if k == 3 else (LIVE,)
        costs = []
        for version in versions:
            value, steps = replay(a, b, f, 1, list(range(len(f))), version)
            assert value == 2*k
            costs.append(steps)
        print("Branches, states, contractions:", k, len(f), costs)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--positions", action="store_true", help="also move both witnesses through all slots")
    args = parser.parse_args()
    audit()
    if args.positions:
        positions()
