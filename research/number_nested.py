"""Two threes ordered by every single power but reversed by a nested power."""
from collections import Counter
from itertools import permutations
from analyze import fmt
from natural_numbers import B, I, NEXT, PLUS, app, numeral
from number_profiles import combine, stream, weighted
from transfer.terms import size

TWO = numeral(2)
OPS = (PLUS, B, None)   # None is direct application, with exponent on the left.


def roots(length):
    for op in OPS:
        remaining = length - (size(op) if op else 0)
        for left in range(3, remaining-2):
            yield op, left, remaining-left


def value(op, m, n):
    return m+n if op == PLUS else m*n if op == B else n**m


def census(limit):
    """Five stands for every value >= 5. Keep the flag even after a reset to one."""
    counts = [Counter() for _ in range(limit+1)]
    counts[3][1, False] = 1
    for length in range(4, limit+1):
        row = counts[length]
        if length >= 8:
            for (m, seen), k in counts[length-5].items():
                row[min(5, m+1), seen or m >= 4] += k
        for op, i, j in roots(length):
            for (m, x), a in counts[i].items():
                for (n, y), b in counts[j].items():
                    t = value(op, m, n)
                    row[min(5, t), x or y or t >= 5] += a*b
    return counts


def small(limit):
    """One term per length and gap vector. Vector length is the value."""
    table = [{n: {} for n in range(1, 5)} for _ in range(limit+1)]
    table[3][1][(2,)] = I
    for length in range(4, limit+1):
        row = table[length]
        if length >= 8:
            for m in range(1, 4):
                for g, t in table[length-5][m].items():
                    row[m+1].setdefault((5,) + g, (NEXT, t))
        for op, i, j in roots(length):
            for m, left in table[i].items():
                for n, right in table[j].items():
                    out = value(op, m, n)
                    if out > 4:
                        continue
                    for g, x in left.items():
                        for h, y in right.items():
                            term = app(op, x, y) if op else (x, y)
                            row[out].setdefault(combine(op, g, h), term)
    return table


def positive(a, b, c):
    """Strict positivity at every positive integer, with no sampled cutoff."""
    if c <= 0:
        return c == 0 and b >= 0 and a+b > 0
    k = max(1, (-b)//(2*c))
    return all(a+b*i+c*i*i > 0 for i in (k, k+1))


def nested_weights(b, c):
    # The test is (z b) c, which reads as c^(b^3).
    u = sum(c**(b*b*j) for j in range(b))
    v = sum(c**(b*j) for j in range(b))
    return 1, u, u*v


def search():
    counts = census(34)
    assert next(i for i, r in enumerate(counts) if r[3, True]) == 34
    table = small(32)
    winners = []
    weights = nested_weights(2, 2)
    for length, row in enumerate(table):
        for g, t in row[3].items():
            assert size(t) == length and tuple(stream(t)) == g
        for g, h in permutations(row[3], 2):
            delta = tuple(y-x for x, y in zip(g, h))
            if sum(x*w for x, w in zip(delta, weights)) < 0 and positive(*delta):
                winners.append((length, g, h))
    assert winners == [
        (32, (5, 11, 10), (15, 5, 11)), (32, (5, 11, 10), (16, 5, 11))]
    raw = [r[3, False] for r in counts[:33]]
    kept = [len(row[3]) for row in table]
    print("trees and profiles", sum(raw), sum(kept))
    print("ordered pairs", *(sum(n*(n-1) for n in a) for a in (raw, kept)))
    _, g, h = winners[0]
    return table[32][3][g], table[32][3][h]


def build():
    one = I
    for _ in range(4):
        one = I, one
    x = NEXT, app(B, I, (NEXT, one))
    y = app(PLUS, I, (NEXT, (TWO, I)))
    rows = []
    for term in (x, y):
        g = tuple(stream(term))
        assert len(g) == 3 and size(term) == 32
        costs = []
        for args, count in [((), 3), ((TWO,), 8), ((numeral(3),), 27), ((TWO, TWO), 256)]:
            gaps = tuple(stream(app(term, *args)))
            assert len(gaps) == count
            costs.append(sum(gaps))
        rows.append(dict(term=fmt(term).upper(), gaps=g, costs=costs))
    assert [y-x for x, y in zip(rows[0]["costs"], rows[1]["costs"])] == [5, 2, 1, -7]
    return rows


def audit():
    x, y = search()
    rows = build()
    assert [fmt(t).upper() for t in (x, y)] == [r["term"] for r in rows]
    g, h = (r["gaps"] for r in rows)
    for b in range(1, 6):
        base = tuple(stream(numeral(b)))
        left, right = combine(None, g, base), combine(None, h, base)
        for c in range(1, 6):
            u, v, w = nested_weights(b, c)
            difference = weighted(right, c)-weighted(left, c)
            assert difference == 10*u-6*v+w
            assert (difference < 0) == (b == c == 2)
    print("full reads", [r["costs"] for r in rows])


if __name__ == "__main__":
    audit()
