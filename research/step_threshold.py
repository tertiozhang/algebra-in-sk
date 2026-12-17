"""How many factors suffice to determine all guaranteed product equations?"""
from itertools import chain, product
from math import prod

from corner_probes import span
from step_origins import decode, ideals
from step_relations import gap, graph, replay


def structure(rows, roots):
    """Edges i->j remember how far j can grow while i stays positive."""
    heights = tuple(map(max, zip(*rows)))
    arrows = {}
    for i in range(len(heights)):
        if not any(r[i] for r in roots):
            continue
        # Two blocked directions would have to be the same new axis.
        ceilings = tuple(map(max, zip(*(x for x in rows if x[i]))))
        blocked = [j for j, h in enumerate(heights) if ceilings[j] < h]
        assert len(blocked) <= 1
        if blocked:
            j, = blocked
            assert all(r[j] == ceilings[j] for r in roots if r[i])
            if ceilings[j]:
                arrows[i] = j, ceilings[j]

    # Keep each directed cycle once, starting at its smallest index.
    rings = []
    for start in arrows:
        path = []
        i = start
        while i in arrows and i not in path:
            path.append(i)
            i = arrows[i][0]
        if i == start == min(path):
            ring = [(v, arrows[path[j-1]][1]) for j, v in enumerate(path)]
            assert all(all(r[v] == h for v, h in ring) or all(r[v] == 0 for v, h in ring)
                       for r in roots)
            rings.append(ring)
    return heights, rings


def bound(d):
    return 2**d+d*2**(d-2)


def coverage(rows, ring):
    """All base cards and all single extensions forced by one active ring."""
    def vertex(values):
        x = [0]*len(rows[0])
        for (i, _), a in zip(ring, values):
            x[i] = a
        return tuple(x)

    sizes = [h+1 for _, h in ring]
    seen = set(rows)
    for t in product(*(range(n) for n in sizes)):
        assert vertex(t) in seen
    total = prod(sizes)
    for j in range(len(sizes)):
        arms = [range(n) for n in sizes]
        arms[j] = [sizes[j]]
        arms[j-1] = [0]
        for t in product(*arms):
            assert vertex(t) in seen
        total += prod(map(len, arms))
    assert len(rows) >= total >= bound(len(ring))


def alternating(rows, ring):
    """A relation with one unit of alternating excess on this even cycle."""
    d = len(ring)
    assert d % 2 == 0
    k = max(3, d//2)
    index = {v: i for i, v in enumerate(rows)}

    def side(parity):
        out = [[0]*len(rows[0]) for _ in range(k)]
        for j, (i, h) in enumerate(ring):
            if j % 2 == parity:
                out[j//2][i] = h+1
            else:
                # A high entry at the successor forces this entry to zero.
                blocked = ((j+1) % d)//2
                a, b = [t for t in range(k) if t != blocked][:2]
                out[a][i], out[b][i] = h, 1
        return [index[tuple(x)] for x in out]

    return side(0), side(1)


def models(rows):
    g = graph(rows)
    return {i: labels for i in range(len(g)) if (labels := decode(g, i)) is not None}

def generators(rows, heights, roots, rings):
    """Relations as two lists of card indices. Only pair or cycle laws."""
    zero = (0,)*len(heights)
    index = {x: i for i, x in enumerate(rows)}

    def pure(j, t):
        return index[zero[:j]+(t,)+zero[j+1:]]

    for i, x in enumerate(rows):
        if sum(a > 0 for a in x) >= 2:
            j = next(j for j, a in enumerate(x) if a)
            rest = x[:j]+(0,)+x[j+1:]
            yield [i, index[zero]], [pure(j, x[j]), index[rest]]
    for j, h in enumerate(heights):
        for t in range(1, h):
            if all(r[j] != t for r in roots):
                yield [pure(j, t-1), pure(j, t+1)], [pure(j, t)]*2
    for ring in rings:
        if len(ring) % 2 == 0:
            yield alternating(rows, ring)


def exponent_sum(labels, indices):
    return tuple(map(sum, zip(*(labels[j] for j in indices))))


def audit(rows, *, direct=False):
    m = models(rows)
    roots = [rows[i] for i in m]
    heights, rings = structure(rows, roots)
    for ring in rings:
        coverage(rows, ring)
    pairs = 0
    relations = []
    for left, right in generators(rows, heights, roots, rings):
        assert len(left) == len(right)
        for labels in m.values():
            assert exponent_sum(labels, left) == exponent_sum(labels, right)
        if len(left) == 2:
            pairs += 1
        relations.append((left, right))
    columns = [(1, *chain.from_iterable(x)) for x in zip(*m.values())]
    assert len(list(span(columns)))+len(relations) == len(rows)
    if direct:
        diff = [[a.count(i)-b.count(i) for i in range(len(rows))] for a, b in relations]
        assert len(list(span(diff))) == len(diff)
        assert gap(rows) == len(diff)-pairs
    return m, rings


def arms(heights):
    yield from product(*(range(h+1) for h in heights))
    for i, h in enumerate(heights):
        ranges = [range(x+1) for x in heights]
        ranges[i] = [h+1]
        ranges[i-1] = [0]
        yield from product(*ranges)


def run():
    total = exceptions = 0
    for n in range(1, 10):
        for ideal in ideals(n):
            _, rings = audit(sorted(ideal), direct=True)
            total += 1
            exceptions += bool(rings)
    assert (total, exceptions) == (2137, 16)
    print("Ideals through nine cards, with a cycle:", total, exceptions)
    for h in [(2, 3), (1, 1, 1), (1, 1, 2, 2), (1,)*5, (1, 2, 1, 1, 1, 1), (1,)*8]:
        rows = list(arms(h))
        m, rings = audit(rows, direct=len(rows) <= 72)
        assert len(m) == 2 and rings == [list(enumerate(h))]
        if len(h) % 2 == 0:
            left, right = alternating(rows, rings[0])
            replay(graph(rows), left, right, m, True)
            bad = right[:-1]+[0]
            assert exponent_sum(rows, left) != exponent_sum(rows, bad)
            replay(graph(rows), left, bad, m, False)
        print("Side heights, cards:", h, len(rows))
    two = list(arms((1, 1)))
    rows = [x+y for x, y in product(two, repeat=2)]
    m, rings = audit(rows, direct=True)
    assert len(m) == 4 and len(rings) == 2
    print("Independent cycles:", rings)
    print("Minimum deck sizes at orders 3..7:", [bound(2)]+[bound(2*k) for k in range(4, 8)])


if __name__ == "__main__":
    run()
