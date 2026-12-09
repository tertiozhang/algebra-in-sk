"""Which binary terms admit both a group and a semilattice with the same identity?"""
from collections import Counter
from itertools import product

from joint_groups import examples, forms, reduce_sk, show
from transfer.terms import K, S


def spine(t):
    args = []
    while isinstance(t, tuple):
        t, arg = t
        args.append(arg)
    return t, args


def contains(t, atom):
    return t == atom if isinstance(t, str) else any(contains(u, atom) for u in t)


def embedded(t):
    """A bare input below rigid constructors survives as a literal subtree."""
    head, args = spine(t)
    if head in ("X", "Y"):
        return not args
    return any(embedded(u) for u in args)


def screen(f):
    end, _, _ = reduce_sk(((f, "X"), "Y"))
    if end is None:
        return "unknown"
    if not all(contains(end, name) for name in ("X", "Y")):
        return "erasure"
    head, args = spine(end)
    if head in ("X", "Y"):
        return "open"
    if embedded(end):
        return "embedding"
    return head, len(args)


def shape(t):
    head, args = spine(t)
    return head, len(args)


def search(prune=True):
    domain = forms(4)
    stats, groups, both = Counter(), set(), set()
    for f in forms(8):
        kind = screen(f) if prune else "open"
        stats[kind] += 1
        if kind in ("erasure", "embedding"):
            continue
        allowed = [x for x in domain if shape(x) == kind] if isinstance(kind, tuple) else domain

        def mul(x, y):
            stats["calls"] += 1
            end = reduce_sk(((f, x), y))[0]
            stats["unknown cells"] += end is None
            return end

        # The diagonal determines where the identity must be for a group partner.
        diag = {x: mul(x, x) for x in allowed}
        fixed = [x for x in allowed if diag[x] == x]
        for a, e in diag.items():
            if e == a or e not in fixed:
                continue
            if mul(e, a) != a or mul(a, e) != a:
                continue
            groups.add((f, e, a))
            for z in fixed:
                if z != e and mul(e, z) == z and mul(z, e) == z:
                    both.add((f, e, a, z))
    return groups, both, stats


def action(f, points):
    runs = [reduce_sk(((f, x), y), True) for x, y in product(points, repeat=2)]
    return [r[0] for r in runs], [r[1] for r in runs]


def witness():
    # Reuse the previous group's third representation, including its multiplication.
    (e, a), f, _ = list(examples())[2]
    z = (K, (S, K))
    points = (e, a, z)
    assert reduce_sk(((f, "X"), "Y"), True)[0] == ((("X", K), "Y"), "X")
    cells, counts = action(f, points)
    table = [points.index(x) for x in cells]
    assert table == [0, 1, 2, 1, 0, 1, 2, 2, 2]
    def associative(xs):
        def mul(i, j):
            return table[3*i + j]
        return all(mul(mul(i, j), k) == mul(i, mul(j, k)) for i, j, k in product(xs, repeat=3))
    assert associative([0, 1]) and associative([0, 2]) and not associative([0, 1, 2])
    return f, points, table, counts


if __name__ == "__main__":
    groups, both, stats = search()
    print(stats)
    assert len(groups) == 31 and len({f for f, _, _ in groups}) == 14
    assert len(both) == 30 and len({f for f, *_ in both}) == 3
    closed = []
    for f, e, a, z in sorted(both, key=str):
        points = (e, a, z)
        cells, _ = action(f, points)
        assert cells[:5] == [e, a, z, a, e] and cells[6] == cells[8] == z
        if set(cells) <= set(points):
            closed.append((f, points))
            assert cells[5] == a and cells[7] == z
    f, points, table, counts = witness()
    assert len(closed) == 2 and (f, points) in closed
    print("shared", len(both), "closed unions", len(closed), show(f), list(map(show, points)), table, counts)
    # Independent of all open-term tests. Retain the diagonal consequence of the laws.
    raw_groups, raw_both, raw_stats = search(prune=False)
    assert (groups, both) == (raw_groups, raw_both)
    print("unscreened calls", raw_stats["calls"])
