"""Recover square symmetries from an unlabelled rectangular band."""
from itertools import permutations, product

from clock_bit import F, T, NOT, abstract, app, leaves
from first_last import PAIR, grid, models, normalize


def compose(f, g):
    return tuple(f[x] for x in g)


def symmetries(t):
    """Try every bijection. The choice of order is local to each input pair."""
    n = len(t)
    assert all(t[x][x] == x for x in range(n))
    same, reverse, either = set(), set(), set()
    triples = [(x, y, t[x][y]) for x, y in product(range(n), repeat=2) if x != y]
    for p in permutations(range(n)):
        direct = opposite = True
        for x, y, z in triples:
            u, v, w = p[x], p[y], p[z]
            a, b = t[u][v] == w, t[v][u] == w
            if not (a or b):
                break
            direct &= a
            opposite &= b
        else:
            either.add(p)
            if direct:
                same.add(p)
            if opposite:
                reverse.add(p)
    return same, reverse, either


def verify_group(group):
    e = tuple(range(4))
    assert all(compose(f, g) in group for f, g in product(group, repeat=2))
    for r, s in permutations(sorted(group), 2):
        r2 = compose(r, r)
        if r2 == e or compose(r2, r2) != e or compose(s, s) != e:
            continue
        if compose(s, compose(r, s)) != compose(r2, r):
            continue
        rotations = {e, r, r2, compose(r2, r)}
        if rotations | {compose(s, g) for g in rotations} == group:
            print("generators:", r, s, "rs:", compose(r, s), "sr:", compose(s, r))
            return
    raise AssertionError("no dihedral presentation")


def rectangle(m, n):
    points = list(product(range(m), range(n)))
    return tuple(tuple(points.index((a, d)) for c, d in points) for a, b in points)


def five_laws():
    """Require the five unary tests simultaneously on the four-point splice."""
    t = rectangle(2, 2)
    xs = range(4)
    ident = tuple(xs)
    # Idempotence and involution force f(x) = x. Reversing the splice then fails.
    x, y = next((i, j) for i, j in product(xs, repeat=2) if t[i][j] != t[j][i])
    assert (x, y, t[x][y], t[y][x]) == (0, 1, 1, 0)
    # Independent finite audit. Short-circuit on the first failed requirement.
    def accepts(f):
        return (compose(f, f) == f and compose(f, f) == ident and len(set(f)) == 4
                and all(f[t[i][j]] == t[f[i]][f[j]] == t[f[j]][f[i]]
                        for i, j in product(xs, repeat=2)))
    matches = [f for f in product(xs, repeat=4) if accepts(f)]
    assert not matches
    return dict(tested=4**4, matches=len(matches), witness=[x, y, t[x][y], t[y][x]])


def check_tables():
    hybrids = [t for t in models(4) if grid(t) == (2, 2)]
    assert len(hybrids) == 6
    for t in hybrids:
        same, reverse, either = symmetries(t)
        assert len(same) == 4 and len(either) == 8 and either == same | reverse
        assert all(compose(f, f) == tuple(range(4)) for f in same)
    print("all six labelings verified")
    for m, n in [(2, 2), (2, 3), (3, 3)]:
        same, reverse, either = symmetries(rectangle(m, n))
        print((m, n), "direct, reverse, either, mixed:",
              len(same), len(reverse), len(either), len(either - same - reverse))
        assert either == same | reverse
        if m == n == 2:
            verify_group(either)


def sk_actions():
    # Each output can copy or negate either coordinate. No rotation is preselected.
    points = [normalize(app(PAIR, a, b)) for a, b in product((F, T), repeat=2)]
    assert len(set(points)) == 4
    reads = [("p", T), ("p", F)]
    choices = reads + [(NOT, x) for x in reads]
    programs = {}
    for u, v in product(choices, repeat=2):
        f = abstract("p", app(PAIR, u, v))
        leaves(f)  # Checks that only S and K remain.
        action = tuple(points.index(normalize(app(f, x))) for x in points)
        if len(set(action)) == 4:
            programs[action] = f
    assert programs.keys() == symmetries(rectangle(2, 2))[2]
    return points, programs


def check_sk():
    points, programs = sk_actions()
    for (p, f), (q, g) in product(programs.items(), repeat=2):
        for x, y in zip(points, compose(p, q)):
            assert normalize(app(f, app(g, x))) == points[y]
    print("pure SK:", len(programs), "actions, 256 composition checks")


if __name__ == "__main__":
    print("five simultaneous laws", five_laws())
    check_tables()
    check_sk()
