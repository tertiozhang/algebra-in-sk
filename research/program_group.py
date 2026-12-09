"""Compose and invert the eight square programs with synthesized SK terms."""
from collections import Counter
from itertools import product

from analyze import fmt
from clock_bit import app, leaves
from first_last import normalize
from joint_groups import lower
from require_idempotence import demand, refine
from square import compose, sk_actions
from transfer.terms import forms, show, size, step


FUEL = 48
COMPOSE = ("fgx", ("f", ("g", "x")), 4)
CUBE = ("fx", ("f", ("f", ("f", "x"))), 11)


def incompatible(u, goal):
    """Read only the fixed outer structure of a residual, with no more steps."""
    def spine(t):
        args = []
        while isinstance(t, tuple):
            t, arg = t
            args.append(arg)
        return t, args

    h, args = spine(u)
    if (h == "S" and len(args) >= 3) or (h == "K" and len(args) >= 2):
        return False
    g, expected = spine(goal)
    return (h != g or len(args) != len(expected) or
            any(incompatible(a, b) for a, b in zip(args, expected)))


def candidates(spec, *, normal=True):
    args, goal, bound = spec
    unknown = set()

    def complete(t):
        answer = demand(app(t, *args), goal, [FUEL], {})
        if answer is None:
            unknown.add(t)
        return answer is True

    hits, stats = refine([(args, goal)], bound, complete, FUEL, normal=normal)
    for t in hits:
        assert normalize(app(lower(t), *args)) == goal
    return hits, stats, unknown


def synthesize(spec, audit=False):
    args, goal, bound = spec
    hits, stats, unknown = candidates(spec)
    if audit:
        # Independent full traversal without pruning, including unresolved terms.
        confirmed, unresolved = set(), set()
        rigid = 0
        universe = forms(bound)
        for t in universe:
            u = app(t, *args)
            for i in range(FUEL + 1):
                v = step(u)
                if v is None:
                    if u == goal:
                        confirmed.add(t)
                    break
                if i == FUEL:
                    if incompatible(u, goal):
                        rigid += 1
                    else:
                        unresolved.add(t)
                    break
                u = v
        assert len(hits) == len(confirmed) and set(hits) == confirmed
        assert unknown == unresolved
        print(args, "normal forms", len(universe), "fully built", stats["complete"],
              "solutions", len(hits), "rigid at limit", rigid,
              "unresolved by size", Counter(map(size, unknown)))
    return lower(min(hits, key=lambda t: (size(t), show(t))))


def build():
    points, programs = sk_actions()
    b, c = synthesize(COMPOSE), synthesize(CUBE)
    identity = tuple(range(4))
    r, s = (1, 3, 0, 2), (0, 2, 1, 3)
    powers = [identity]
    for _ in range(3):
        powers.append(compose(r, powers[-1]))
    actions = powers + [compose(s, p) for p in powers]
    assert len(set(actions)) == 8 and set(actions) == set(programs)

    def observe(term):
        # Keep the composed SK expression intact until the point is supplied.
        return tuple(points.index(normalize((term, x))) for x in points)

    table, inverse = [], []
    for f in actions:
        row = []
        for g in actions:
            result = observe(app(b, programs[f], programs[g]))
            assert result == compose(f, g)
            row.append(actions.index(result))
        table.append(row)
        inverse.append(actions.index(observe((c, programs[f]))))
    for x in range(8):
        assert table[0][x] == table[x][0] == x
        assert table[x][inverse[x]] == table[inverse[x]][x] == 0
    for x, y, z in product(range(8), repeat=3):
        assert table[table[x][y]][z] == table[x][table[y][z]]
    assert table[1][4] != table[4][1]
    return dict(actions=actions, table=table, inverse=inverse,
                programs=[fmt(programs[p]).upper() for p in actions],
                multiply=fmt(b).upper(), invert=fmt(c).upper())


if __name__ == "__main__":
    probe = app("f", "x", "y", "z")
    assert demand(probe, probe, [0], {}) is True
    assert demand(probe, "x", [0], {}) is False
    for spec in (COMPOSE, CUBE):
        term = synthesize(spec, audit=True)
        print(leaves(term), fmt(term).upper())
    group = build()
    print("64 products, 8 inverses, 512 associative triples", group["inverse"])
