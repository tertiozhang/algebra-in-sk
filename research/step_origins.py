"""Recognize the unit and reconstruct exponent vectors from anonymous prime steps."""
from collections import deque
from itertools import combinations, permutations, product
from math import gcd, prod
from random import Random

from prime_readings import factors


def steps(cards):
    """For making examples only. Vertices are positions, not integer values."""
    index = {x: i for i, x in enumerate(cards)}
    adj = [set() for _ in cards]
    for i, x in enumerate(cards):
        for p, _ in factors(x):
            j = index[x//p]
            adj[i].add(j)
            adj[j].add(i)
    return adj


def distances(adj, source):
    d = [-1]*len(adj)
    queue = deque([source])
    d[source] = 0
    while queue:
        i = queue.popleft()
        for j in adj[i]:
            if d[j] == -1:
                d[j] = d[i]+1
                queue.append(j)
    return d


def lower(x):
    for j, a in enumerate(x):
        if a:
            yield x[:j]+(a-1,)+x[j+1:]


def decode(adj, root):
    """Connected simple undirected graph. All immediate divisors must be present."""
    level = distances(adj, root)
    if -1 in level:
        return None
    axes = sorted(adj[root])
    labels = [None]*len(adj)
    labels[root] = (0,)*len(axes)
    used = {labels[root]}
    for i in sorted(range(len(adj)), key=level.__getitem__)[1:]:
        if any(level[j] == level[i] for j in adj[i]):
            return None
        parents = {labels[j] for j in adj[i] if level[j] < level[i]}
        if level[i] == 1:
            row = tuple(int(a == i) for a in axes)
        elif len(parents) == 1:
            parent, = parents
            if parent.count(0) != len(axes)-1:
                return None
            row = tuple(a+int(a > 0) for a in parent)
        else:
            row = tuple(map(max, zip(*parents)))
        if row in used or set(lower(row)) != parents:
            return None
        labels[i] = row
        used.add(row)
    return labels


def initial_roots(adj):
    """Promise: the original vertices are 1 through len(adj)."""
    n = len(adj)
    if n == 1:
        return {0}
    near = [0]*n
    for row in adj:
        if len(row) == 1:
            near[next(iter(row))] += 1
    most = max(near)
    return {v for v, score in enumerate(near)
            if score == most and max(distances(adj, v)) == n.bit_length()-1}


def box_roots(adj):
    """Promise: all divisors of one positive integer."""
    rank = min(map(len, adj))
    return {v for v, row in enumerate(adj) if len(row) == rank}


def tables(labels):
    """Partial multiplication, divisibility and coprimality, in card order."""
    locate = {x: i for i, x in enumerate(labels)}
    for x, y in product(labels, repeat=2):
        yield (locate.get(tuple(a+b for a, b in zip(x, y))),
               all(a <= b for a, b in zip(x, y)),
               all(not a or not b for a, b in zip(x, y)))


def initial_audit():
    rng = Random(78)
    cases = {2: {1, 2}, 4: {1, 2}, 6: {1, 2}}
    other = dict(cases)
    other[3] = {1, 2, 3}
    other[4] = {1, 2, 3, 4}
    for n in range(1, 101):
        cards = list(range(1, n+1))
        rng.shuffle(cards)
        adj = steps(cards)
        roots = initial_roots(adj)
        assert {cards[v] for v in roots} == cases.get(n, {1})
        found = {cards[v] for v in range(n) if decode(adj, v) is not None}
        assert found == other.get(n, {1})
        check_cards(cards, decode(adj, cards.index(1)))
    for n in [127, 128, 129, 255, 256, 257, 1000]:
        assert initial_roots(steps(list(range(1, n+1)))) == {0}
    print("Initial segments 1..100 and seven extra leaf tests")


def check_cards(cards, labels):
    index = {a: i for i, a in enumerate(cards)}
    for (a, b), row in zip(product(cards, repeat=2), tables(labels), strict=True):
        assert row == (index.get(a*b), b % a == 0, gcd(a, b) == 1)


def box_audit():
    rng = Random(19)
    count = 0
    for n in range(1, 201):
        cards = [i for i in range(1, n+1) if n % i == 0]
        rng.shuffle(cards)
        adj = steps(cards)
        corners = box_roots(adj)
        assert len(corners) == 2**len(list(factors(n)))
        assert corners == {i for i, x in enumerate(cards) if gcd(x, n//x) == 1}
        for i, x in enumerate(cards):
            rows = decode(adj, i)
            assert rows is not None
            # Independent model: split every path at x into two arms.
            fs = list(factors(n))
            def recode(v):
                return tuple(max(s*(v.get(p, 0)-u.get(p, 0)), 0)
                             for p, _ in fs for s in (-1, 1))
            u = dict(factors(x))
            model = [recode(dict(factors(a))) for a in cards]
            assert list(tables(rows)) == list(tables(model))
            if i in corners:
                # Reflect precisely the prime directions present in x.
                renamed = [x*a//gcd(x, a)**2 for a in cards]
                check_cards(renamed, rows)
            count += 1
    print("Divisor sets through 200, all split origins:", count)


def ideals(n):
    """All downward closed exponent sets of size n with named active axes."""
    if n == 1:
        yield frozenset([()])
        return
    for r in range(1, n):
        axes = [tuple(int(i == j) for i in range(r)) for j in range(r)]

        def advance(rows, prev):
            if len(rows) == n:
                yield rows
                return
            add = {tuple(a+b for a, b in zip(x, d)) for x in rows for d in axes}
            for v in add-rows:
                if (prev is None or v > prev) and set(lower(v)) <= rows:
                    yield from advance(rows | {v}, v)

        yield from advance(frozenset([(0,)*r, *axes]), None)


def graph_audit(n):
    """Hold the candidate unit at 0. Check every labeled simple graph."""
    edges = list(combinations(range(n), 2))
    expected = {}
    for ideal in ideals(n):
        root, *others = sorted(ideal)
        for order in permutations(others):
            rows = (root, *order)
            mask = sum(1 << i for i, (a, b) in enumerate(edges)
                       if sum(abs(x-y) for x, y in zip(rows[a], rows[b])) == 1)
            # Axis order in decode is the order of the neighbors of 0.
            axes = [row.index(1) for row in order if sum(row) == 1]
            canonical = [tuple(v[i] for i in axes) for v in rows]
            assert expected.setdefault(mask, canonical) == canonical
    valid = 0
    for mask in range(1 << len(edges)):
        adj = [set() for _ in range(n)]
        for i, (a, b) in enumerate(edges):
            if mask >> i & 1:
                adj[a].add(b)
                adj[b].add(a)
        got = decode(adj, 0)
        assert got == expected.get(mask)
        valid += got is not None
    print("Vertices, graphs, accepted at 0:", n, 1 << len(edges), valid)


def audit():
    for n in range(1, 7):
        graph_audit(n)
    initial_audit()
    box_audit()
    # Two valid origins in different components of the induced origin graph.
    cards = [1, 2, 3, 4, 6, 9]
    adj = steps(cards)
    roots = {i for i in range(len(cards)) if decode(adj, i) is not None}
    assert {cards[i] for i in roots} == {1, 6}
    assert not any(adj[i] & roots for i in roots)


if __name__ == "__main__":
    audit()
