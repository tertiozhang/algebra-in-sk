"""Minimal number of irreversible gates on an n by n rectangular band."""
from collections import Counter, deque
from itertools import product
from math import factorial

from clock_bit import F, T, abstract, app, leaves
from first_last import PAIR, normalize
from folds import search, separated
from square import compose, rectangle


def gates(n):
    assert n >= 2
    points = list(product(range(n), repeat=2))
    transposition = [1, 0, *range(2, n)]
    start = 1 - n % 2
    cycle = [*range(start), *range(start + 1, n), start]
    swap = tuple(b*n + a for a, b in points)
    twist = tuple(transposition[a]*n + cycle[b] for a, b in points)
    merge = tuple((a or 1)*n + b for a, b in points)
    erase = tuple(b for a, b in points)
    return swap, twist, merge, erase


def distances(reversible, irreversible):
    """0-1 BFS on actual maps. Each use of the lossy generator costs one."""
    start = tuple(range(len(irreversible)))
    distance = {start: 0}
    queue = deque([start])
    edges = [(g, 0) for g in reversible] + [(irreversible, 1)]
    while queue:
        f = queue.popleft()
        for g, cost in edges:
            h = compose(g, f)
            new = distance[f] + cost
            if h not in distance or new < distance[h]:
                distance[h] = new
                if cost:
                    queue.append(h)
                else:
                    queue.appendleft(h)
    return distance


def check(n):
    s, t, e, z = gates(n)
    erase = distances((s, t), z)
    merge = distances((s, t), e)
    if n <= 3:
        assert merge.keys() == set(search(rectangle(n, n)))
    else:
        assert merge.keys() == set(separated(n, n, False)) | set(separated(n, n, True))
    assert len(merge) == 2*n**(2*n) - n*n
    assert len(erase) == 2*(factorial(n) + n)**2 - n*n
    assert sum(d == 0 for d in merge.values()) == 2*factorial(n)**2
    for f, cost in merge.items():
        r = len({v // n for v in f})
        c = len({v % n for v in f})
        assert cost == 2*n - r - c
        assert (f in erase) == (r in (1, n) and c in (1, n))
    print(n, "erase vs merge:", len(erase), len(merge),
          "by merge cost:", sorted(Counter(merge.values()).items()))
    if n == 3:
        winners = {h for h in merge if distances((s, t), h).keys() == merge.keys()}
        assert winners == {h for h in merge if len(set(h)) == 6}
        print("universal third gates:", len(winners))


def check_sk():
    # Church selectors over three opaque alternatives, no integer arithmetic.
    x, y, z = [abstract("xyz", name) for name in "xyz"]
    points = [normalize(app(PAIR, u, v)) for u, v in product((x, y, z), repeat=2)]
    assert len(set(points)) == 9
    a, b = ("p", T), ("p", F)
    forms = [(b, a), (app(a, y, x, z), app(b, y, z, x)),
             (app(a, y, y, z), b), (x, b)]
    for (left, right), action in zip(forms, gates(3)):
        program = abstract("p", app(PAIR, left, right))
        assert leaves(program) > 0
        for point, target in zip(points, action):
            assert normalize(app(program, point)) == points[target]
    print("pure SK, four gates on nine points: OK")


if __name__ == "__main__":
    for size in (2, 3, 4):
        check(size)
    check_sk()
