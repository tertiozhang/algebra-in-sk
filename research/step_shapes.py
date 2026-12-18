"""Generate square/cube pairs up to joint relabeling."""
from collections import Counter
from functools import cache
from math import comb, factorial, prod

from missing_step import analyze
from step_counts import count
from step_probes import cost


def bags(total, start=1):
    if not total:
        yield ()
    for size in range(start, total+1):
        for first in trees(size):
            for rest in bags(total-size,size):
                if not rest or rest[0][0] != size or first <= rest[0]:
                    yield (first,)+rest


@cache
def trees(n, cycle=False):
    """Vertex and m outsiders, then an unordered forest of incoming trees."""
    result = []
    for size in range(n):
        m = n-1-size
        for children in bags(size):
            r = sum(not ys for _, _, ys in children)
            if m >= r and (m or children or cycle):
                result.append((n, m, children))
    return tuple(result)


def words(n, start=0):
    if not n:
        yield ()
    for size in range(start or 1, n+1):
        for first in trees(size, True):
            for rest in words(n-size, start or size):
                yield (first,)+rest


def components(n):
    for w in words(n):
        if all(w <= w[i:]+w[:i] for i in range(1,len(w))):
            yield w


def pair(word):
    h, slots = [], []

    def visit(tree, target):
        _, m, children = tree
        index = len(h)
        h.append(target)
        slots.extend([index]*m)
        for child in children:
            visit(child, index)
        return index
    cycle = [visit(tree, None) for tree in word]
    for i, z in enumerate(cycle):
        h[z] = cycle[(i+1)%len(cycle)]
    a = tuple(h[y] for y in h)+tuple(slots)
    b = tuple(h[y] for y in a)
    return a, b


@cache
def symmetry(tree):
    _, m, children = tree
    return (factorial(m) * prod(map(symmetry, children))
            * prod(map(factorial, Counter(children).values())))


def orbit(w):
    n = sum(tree[0] for tree in w)
    turns = sum(w == w[i:]+w[:i] for i in range(len(w)))
    size, remainder = divmod(factorial(n), turns * prod(map(symmetry, w)))
    assert not remainder
    return size


def connected(n):
    shapes = pairs = unique = moves = equal = equal_mass = 0
    for w in components(n):
        shapes += 1
        a, b = pair(w)
        plan = analyze(a, b)
        assert plan
        v = count(plan)
        fixed, adaptive = cost(plan)
        assert fixed >= adaptive and (adaptive == 0) == (v == 1)
        size = orbit(w)
        pairs += size
        moves += size*v
        unique += size*(v == 1)
        equal += size*(fixed == adaptive)
        equal_mass += size*v*(fixed == adaptive)
    return shapes, (pairs, unique, moves, equal, equal_mass)


def audit(limit):
    parts = {}
    totals = {0: (1,1,1,1,1)}
    print("n connected-shapes all-pairs unique moves saving-pairs saving-moves", flush=True)
    for n in range(1, limit+1):
        shapes, parts[n] = connected(n)
        totals[n] = tuple(sum(comb(n-1, j-1)*parts[j][i]*totals[n-j][i]
                              for j in range(1, n+1)) for i in range(5))
        pairs, unique, moves, equal, eq_mass = totals[n]
        assert moves == n**n
        print(n, shapes, pairs, unique, moves, pairs-equal, moves-eq_mass, flush=True)
    return totals


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=11)
    audit(parser.parse_args().limit)
