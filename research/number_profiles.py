"""Shortest arithmetic expressions and the cost of each successive action."""
from itertools import product
from math import isqrt
from analyze import next_sk
from check_synthesis import upper
from natural_numbers import B, I, NEXT, PLUS, app, numeral
from number_divisibility import direct
from number_division import replay
from transfer.terms import size, step


def splits(n):
    # Inverse arithmetic. Skip identity products and powers.
    yield NEXT, n-1, 0
    for i in range(1, n):
        yield PLUS, i, n-i
    for base in range(2, isqrt(n)+1):
        if n % base == 0:
            yield B, base, n//base
            if base*base != n:
                yield B, n//base, base
        value, exponent = base*base, 2
        while value < n:
            value *= base
            exponent += 1
        if value == n:
            yield None, exponent, base


def combine(op, a, b):
    if op == NEXT:
        return (5,) + a
    if op == PLUS:
        return (13+a[0],) + a[1:] + b
    if op == B:
        return tuple(4*(i == j == 0) + y + (x if j == 0 else 0)
                     for i, x in enumerate(a) for j, y in enumerate(b))
    # a b = b^a. Each call to b repeats the remaining action.
    tail = (0,)
    for x in reversed(a):
        tail = tuple(cost + (y if j == 0 else 0)
                     for y in b for j, cost in enumerate(tail))
        tail = (tail[0]+x,) + tail[1:]
    return tail


def frontier(rows):
    distinct = {g: t for t, g in rows}
    return [(t, g) for g, t in distinct.items()
            if not any(h != g and all(x <= y for x, y in zip(h, g)) for h in distinct)]


def shortest(limit, prune=False):
    # Index zero is an absent right operand, never the number zero.
    best = {0: (0, [(None, ())]), 1: (size(I), [(I, (2,))])}
    for n in range(2, limit+1):
        choices = [(best[i][0]+best[j][0]+(size(op) if op else 0), op, i, j)
                   for op, i, j in splits(n)]
        length = min(c[0] for c in choices)
        rows = []
        for length0, op, i, j in choices:
            if length0 != length:
                continue
            for (u, a), (v, b) in product(best[i][1], best[j][1]):
                term = (NEXT, u) if not j else app(op, u, v) if op else (u, v)
                rows.append((term, combine(op, a, b)))
        best[n] = length, frontier(rows) if prune else rows
    del best[0]
    return best


def stream(t, fuel=10000):
    """Two tree reducers. Removing an inert outer f leaves the order unchanged."""
    t = app(t, "f", "x")
    u = upper(t)
    gap = 0
    while t != "x":
        if isinstance(t, tuple) and t[0] == "f":
            assert u[0] == "f"
            yield gap
            gap = 0
            t, u = t[1], u[1]
        else:
            if not fuel:
                raise RuntimeError("Unknown: read budget exhausted")
            t = next(next_sk(t))
            u = step(u)
            assert (t[0] == "f") == (u[0] == "f")
            gap += 1
            fuel -= 1
    assert u == "x" and gap == 0


def weighted(g, base):
    acc = 0
    for c in reversed(g):
        acc = base*acc+c
    return acc


def build():
    length, rows = shortest(6)[6]
    assert length == 25 and len(rows) == 2
    data = []
    for (m, n), (term, g) in zip([(2, 3), (3, 2)], rows):
        assert term == app(B, numeral(m), numeral(n)) and tuple(stream(term)) == g
        tests = [replay(direct(numeral(i), term, "a", "b"), "b") for i in range(1, 6)]
        assert tests == [21*i+7+sum(g[:i+1]) for i in range(1, 6)]
        data.append(dict(factors=[m, n], gaps=g, costs=[sum(g), *tests]))
    return data


def audit():
    # Addition need not occur in any shortest tree in the measured range.
    for m, n in product(range(1, 5), range(1, 4)):
        x, y = numeral(m), numeral(n)
        a, b = tuple(stream(x)), tuple(stream(y))
        for op in (PLUS, B, None):
            t = app(op, x, y) if op else (x, y)
            assert tuple(stream(t)) == combine(op, a, b)
    all_rows, slim = shortest(256), shortest(256, True)
    reversals = []
    for n, (length, rows) in all_rows.items():
        assert {g for _, g in frontier(rows)} == {g for _, g in slim[n][1]}
        for term, g in rows:
            assert size(term) == length and len(g) == n
            assert tuple(stream(term)) == g
        if any(sum(a) < sum(b) and weighted(a, 2) > weighted(b, 2)
               for (_, a), (_, b) in product(rows, repeat=2)):
            reversals.append(n)
    assert reversals[0] == 18
    assert all_rows[18][0] == 33
    assert all_rows[256][0] == 29
    print("shortest trees, undominated profiles:",
          *(sum(len(r) for _, r in table.values()) for table in (all_rows, slim)))
    assert len(all_rows[18][1]) == 2
    for term, g in all_rows[18][1]:
        assert size(term) == 33
        expected = weighted(g, 2) + 7*(2**18-1)
        gaps = stream((term, numeral(2)), 3_000_000)
        count = total = 0
        for c in gaps:
            count += 1
            total += c
        assert count == 2**18 and total == expected
        print("18, then 2^18:", sum(g), total)


if __name__ == "__main__":
    print("six:", build())
    audit()
