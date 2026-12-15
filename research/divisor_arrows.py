"""Recover divisibility and products from undirected comparability on [1,n]."""
from itertools import permutations
from random import Random

from divisibility_product import NO, YES, axes
from natural_numbers import PLUS, app, layers, numeral
from sk_engine import reduce_both
from strong_divisibility import EQUAL


def graph(cards):
    """Test fixture only. Position i-1 has the secret name i."""
    adj = {v: set() for v in cards}
    for i, a in enumerate(cards, 1):
        for b in cards[2*i-1::i]:
            adj[a].add(b)
            adj[b].add(a)
    return adj


def propagate(adj, known, pending):
    """One synchronous round. Return new arrows without changing the seeds."""
    out = {x: set() for x in adj}
    inc = {x: set() for x in adj}
    for x, y in known:
        out[x].add(y)
        inc[y].add(x)
    inferred = set()
    for a, b in pending:
        # If a -> w and w misses b, then b -> a would force b -> w.
        # The dual argument uses w -> b with w missing a.
        for x, y in ((a, b), (b, a)):
            if out[x]-adj[y] or inc[y]-adj[x]:
                inferred.add((x, y))
        assert not ((a, b) in inferred and (b, a) in inferred)
    return inferred


def recover(adj):
    """Assumes a shuffled initial segment. No names or arithmetic on vertices."""
    n = len(adj)
    if n == 1:
        return {frozenset()}
    if n == 2:
        return {frozenset([edge]) for edge in permutations(adj)}
    one, = [v for v in adj if len(adj[v]) == n-1]
    degree = max(len(adj[v]) for v in adj if v != one)
    edges = {frozenset((a,b)) for a in adj for b in adj[a]}
    solutions = set()
    for two in adj:
        if two == one or len(adj[two]) != degree:
            continue
        even = (adj[two] | {two}) - {one}
        known = {(one, y) for y in adj[one]}
        known.update((two, y) for y in even-{two})
        known.update((x, y) for y in even for x in adj[y]-even)
        pending = edges-set(map(frozenset, known))
        for _ in range(2):
            new = propagate(adj, known, pending)
            known.update(new)
            pending.difference_update(map(frozenset, new))
        assert len(pending) <= 1
        if pending:
            for edge in permutations(pending.pop()):
                solutions.add(frozenset(known | {edge}))
        else:
            solutions.add(frozenset(known))
    return solutions


def reversal(n):
    """Transpositions producing the second answer, when one exists."""
    if n == 2:
        return [(1, 2)]
    if n in (6, 7):
        return [(2, 6), (3, 4)]
    b = 1 << (n.bit_length()-1)
    return [(b//2, b)] if b >= 4 and 2*n < 3*b else []


def arrows(cards):
    return frozenset((x,y) for i,x in enumerate(cards, 1) for y in cards[2*i-1::i])


def oracle(adj):
    """Independent small check over all possible numberings."""
    return {arrows(row) for row in permutations(adj) if graph(row) == adj}


def coordinates(vertices, order):
    down = {v: {v} for v in vertices}
    for a, b in order:
        down[b].add(a)
    chains = axes(down)
    return {v: tuple(sum(p in down[v] for p in chain) for chain in chains)
            for v in vertices}


def table(coords):
    lookup = {e: x for x, e in coords.items()}
    assert len(lookup) == len(coords)
    return {(x,y): lookup.get(tuple(i+j for i,j in zip(a,b)))
            for x,a in coords.items() for y,b in coords.items()}


def replay(coords, expected):
    """Compile the finite list of candidate products to nested SK choices."""
    costs = []
    encoded = {x: tuple(map(numeral, exps)) for x,exps in coords.items()}
    for (x,y), answer in expected.items():
        sums = [app(PLUS, i, j) for i,j in zip(encoded[x], encoded[y])]
        read = numeral(0)
        for z, target in reversed(encoded.items()):
            hit = YES
            for s, k in zip(sums, target):
                hit = app(EQUAL, s, k, hit, NO)
            read = app(hit, numeral(z), read)
        nf, steps = reduce_both(app(read, "f", "x"), 500000)
        assert nf == layers(answer or 0)
        costs.append(steps)
    print("SK cards", len(coords), "ordered pairs", len(costs), "peak", max(costs))


def audit(n):
    rng = Random(n)
    cards = list(range(1,n+1))
    rng.shuffle(cards)
    original = graph(cards)
    # Hide the insertion order as well as the numbers.
    adj = {x: original[x] for x in sorted(cards)}
    orders = recover(adj)
    other = cards.copy()
    for x,y in reversal(n):
        other[x-1], other[y-1] = other[y-1], other[x-1]
    assert graph(other) == adj and orders == {arrows(cards), arrows(other)}
    assert len(orders) == 1+bool(reversal(n))
    if n <= 8:
        assert oracle(adj) == orders
    if n > 64:
        return
    tables = []
    for row in (cards, other) if len(orders) == 2 else (cards,):
        coords = coordinates(adj, arrows(row))
        result = table(coords)
        assert result == {(x,y): row[i*j-1] if i*j <= n else None
                          for i,x in enumerate(row,1) for j,y in enumerate(row,1)}
        tables.append(result)
        if n in (8,12):
            replay(coords, result)
    if n >= 8 and len(tables) == 2:
        a,b = tables
        count = sum(a[pair] != b[pair] for pair in a)
        assert count == 2*(n.bit_length()-1)-1
        if n in (8,16,32,64):
            print("n", n, "changed products", count)


if __name__ == "__main__":
    for size in [*range(1,129), 191, 192, 255, 256, 383, 384, 511, 512, 767, 768, 1024]:
        audit(size)
