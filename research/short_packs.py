"""Pack disjoint products congruent to 1 modulo 24, using at most three blocks each."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations
from math import prod

from analyze import fmt
from clock_bit import abstract, app, leaves
from lamp_matching import YES, NO
from observable_states import selector
from sk_engine import reduce_both

U = (1, 5, 7, 11, 13, 17, 19, 23)
POINTS = U[1:]
LINES = tuple(t for t in combinations(POINTS, 3) if prod(t) % 24 == 1)
CAPS = tuple(tuple(x for x in POINTS if x not in t) for t in LINES)
RES = {a: selector(8, i) for i, a in enumerate(U)}
MOVE = {a: abstract("i", app("i", *(RES[a*x % 24] for x in U))) for a in U}
FITS = abstract("pab", app(("p", ("a", ("b", RES[1]))), YES, *([NO]*7)))
LABELS = "pqabcd"


def route(order):
    head = "g" if order == LABELS else "h"
    return abstract(LABELS + "hg", app(head, *order))


KEEP = route(LABELS)
VIA = tuple(route(t) for t in ("pabqcd", "pacqbd", "padqbc"))
PICK = abstract("fbcd", app("f", "b", VIA[0], app("f", "c", VIA[1],
                                                  app("f", "d", VIA[2], KEEP))))
ROUTE = abstract("pa", (PICK, app(FITS, "p", "a")))
LIMIT = 20000


@cache
def deal(p, cap):
    # Return the two triples as a permutation of six distinct input positions.
    t = app(ROUTE, MOVE[p], *(MOVE[a] for a in cap))
    out, steps = reduce_both(app(t, *LABELS, "two", "one"), LIMIT)
    args = []
    while isinstance(out, tuple):
        out, last = out
        args.append(last)
    order = "".join(reversed(args))
    assert sorted(order) == sorted(LABELS)
    if out == "one":
        assert order == LABELS
        return None, steps
    assert out == "two"
    return tuple(LABELS.index(x) for x in order), steps


def terms():
    def sk(t):
        return fmt(t).upper()
    return dict(program=sk(ROUTE), actions=[sk(MOVE[x]) for x in POINTS],
                points=POINTS, caps=CAPS, partners=[29, 31, 59, 37, 41, 43, 47])


def pack(blocks, short=True):
    """Return disjoint tuples of original indices. Use SK for the only pair repair."""
    buckets = {x: [] for x in U}
    for i, a in enumerate(blocks):
        buckets[a % 24].append(i)
    groups = [(i,) for i in buckets[1]]
    pairs, left = [], {}
    for a in POINTS:
        row = buckets[a]
        if len(row) % 2:
            left[a] = row.pop()
        pairs.extend((a, tuple(row[i:i+2])) for i in range(0, len(row), 2))

    if len(left) == 7 and pairs:
        # Keep a line through the spare pair's point. Its complement can use the pair.
        line = next(t for t in LINES if pairs[0][0] in t)
    else:
        line = next((t for t in LINES if all(a in left for a in t)), None)
    if line:
        groups.append(tuple(left.pop(a) for a in line))
    cap = tuple(left)
    if cap in CAPS:
        if not short:
            groups.append(tuple(left.values()))
        else:
            # Only the residue of a pair matters. Try one pair of each kind.
            for p in dict.fromkeys(a for a, _ in pairs):
                order, _ = deal(p, cap)
                if order is not None:
                    idx = next(i for i, pair in enumerate(pairs) if pair[0] == p)
                    row = pairs.pop(idx)[1] + tuple(left.values())
                    groups.extend(tuple(row[i] for i in order[j:j+3]) for j in (0, 3))
                    break
    groups.extend(pair for _, pair in pairs)
    return groups


@cache
def oracle(row, limit):
    """Independent small check. Drop the first item or use it with any partners."""
    if not row:
        return 0
    best = oracle(row[1:], limit)
    for n in range(min(limit, len(row))):
        for rest in combinations(range(1, len(row)), n):
            if row[0]*prod(row[i] for i in rest) % 24 == 1:
                tail = tuple(row[i] for i in range(1, len(row)) if i not in rest)
                best = max(best, 1 + oracle(tail, limit))
    return best


def check(row, groups, limit):
    indices = [i for g in groups for i in g]
    assert len(set(indices)) == len(indices)
    assert all(0 <= i < len(row) for i in indices)
    for g in groups:
        assert 1 <= len(g) <= limit and prod(row[i] for i in g) % 24 == 1
    assert len(groups) == oracle(tuple(sorted(x % 24 for x in row)), limit)


def verify():
    assert len(LINES) == len(CAPS) == 7
    assert all(x*x % 24 == 1 for x in U)
    assert all(prod(c) % 24 == 1 for c in CAPS)
    assert all(p % 24 == a for p, a in zip(terms()["partners"], POINTS))
    routes = Counter()
    peak = 0
    for cap in CAPS:
        for order in permutations(cap):
            for p in POINTS:
                ans, steps = deal(p, order)
                peak = max(peak, steps)
                assert (ans is None) == (p in cap)
                if ans:
                    row = (p, p) + order
                    assert all(prod(row[i] for i in ans[j:j+3]) % 24 == 1 for j in (0, 3))
                routes[ans] += 1
    print("SK leaves", leaves(ROUTE), "checks", sum(routes.values()), "peak", peak, routes)

    total = gap = 0
    for n in range(11):
        minima = [n, n]
        for row in combinations_with_replacement(POINTS, n):
            sizes = []
            for i, limit in enumerate((3, 4)):
                groups = pack(row, short=limit == 3)
                check(row, groups, limit)
                sizes.append(len(groups))
                minima[i] = min(minima[i], len(groups))
            assert sizes[1]-sizes[0] in (0, 1)
            gap += sizes[1]-sizes[0]
            total += 1
        print("length", n, "minimum packs", minima)
    print("rows", total, "lost one", gap)
    for row in ((5, 29, 13, 17, 19, 23), (5, 29, 53) + POINTS[1:], (73,) + POINTS):
        groups = pack(row)
        check(row, groups, 3)
        print([tuple(row[i] for i in g) for g in groups])


if __name__ == "__main__":
    verify()
