"""How many factors can compressed corner readings distinguish?"""
import argparse
from itertools import combinations_with_replacement, product
from math import gcd, isqrt
from subprocess import check_output


def span(rows):
    """Independent rows, by elimination over the integers."""
    basis = {}
    for row in rows:
        a = list(row)
        for j in range(len(a)):
            if not a[j]:
                continue
            if j not in basis:
                basis[j] = a
                yield row
                break
            b = basis[j]
            a = [x*b[j]-y*a[j] for x, y in zip(a, b)]


def signs(a):
    """Last sign positive. Negative entries among the others sum to half."""
    if sum(a) % 2:
        return

    def walk(j, t, mask):
        if t == 0:
            yield tuple(-1 if mask >> i & 1 else 1 for i in range(len(a)))
            return
        for i in range(j, len(a)-1):
            if a[i] > t:
                break
            yield from walk(i+1, t-a[i], mask | (1 << i))

    yield from walk(0, sum(a)//2, 0)


def solve(s):
    bound = isqrt(s**s)//2**(s-1)
    for a in combinations_with_replacement(range(1, bound+1), s+1):
        if sum(a) % 2 or gcd(*a) != 1:
            continue
        # Evaluate the subset polynomial in base 2^s. No coefficient
        # carries: toggle the first positive weight to pair unequal sums.
        p = 1
        for x in a[:-1]:
            p += p << (x*s)
        if (p >> (s*(sum(a)//2))) % (1 << s) < s:
            continue
        if len(list(span(signs(a)))) == s:
            yield a


def read(*cmd):
    rows = [tuple(map(int, line.split())) for line in check_output(cmd).splitlines()]
    assert len(set(rows)) == len(rows)
    return set(rows)


def witness(a):
    assert tuple(sorted(a)) == a and min(a) > 0 and gcd(*a) == 1
    rows = list(span(signs(a)))
    assert len(rows) == len(a)-1
    # d(x,t) = |t| + row.x on the binary exponent cube.
    for row in rows:
        assert sum(x*y for x, y in zip(row, a)) == 0
        corner = [int(x < 0) for x in row]
        left = [[int(j < x) for x in a] for j in range(max(a))]
        assert sum(sum(i != t for i, t in zip(card, corner)) for card in left) == len(left)*sum(corner)
    return rows


def replay(a, rows):
    """Compare SK outputs on a collision and its two one-card deletions."""
    from functools import reduce
    from natural_numbers import app
    from partitions import number, reduce_both
    from step_balance import MERGE, cards, selectors

    def distances(x):
        return tuple(sum(b != (s < 0) for b, s in zip(x, row)) for row in rows)

    def read(terms):
        t = reduce(lambda x, y: app(MERGE, x, y), terms)
        return tuple(number(reduce_both(app(t, p, "f", "x"))[0]) for p in selectors(len(rows)))

    base = distances([0]*len(a))
    unit, *xs = cards([base]+[distances([j < w for w in a]) for j in range(max(a))])
    collision = read(xs)
    assert collision == read([unit]*len(xs)) == tuple(v*len(xs) for v in base)
    # At the last layer only the largest coordinate is still present.
    l, r = read(xs[:-1]), read([unit]*(len(xs)-1))
    assert all(abs(x-y) == 1 for x, y in zip(l, r))
    print("SK totals at the first collision", len(xs), collision)


def audit(full=None):
    peaks = []
    for s, (count, peak) in enumerate([(1, 1), (0, 0), (1, 1), (1, 2),
                                        (4, 3), (14, 5), (122, 9), (3287, 18)], 1):
        if s == 8 and not full:
            break
        if s <= 7:
            found = set(solve(s))
            if full and s >= 3:
                assert read(full[0], str(s)) == found
        else:
            found = read(full[0], "8")
            assert read(full[1]) == found
        assert len(found) == count and max((v[-1] for v in found), default=0) == peak
        for a in found:
            assert len(a) == s+1
            witness(a)
        peaks.append(peak)
        print("rank, circuits, peak, largest compressible arity:", s, count, peak, max(peaks)-1)
    for a in [(1, 1, 1, 1, 1, 3), (1, 2, 3, 4, 5, 6, 7, 10, 18),
              (2, 5, 6, 8, 9, 15, 16, 19, 22, 42), (3, 4, 16, 18, 25, 27, 44, 64, 65, 78, 120)]:
        rows = witness(a)
        replay(a, rows)
        print("Example", a, ["".join("+" if x > 0 else "-" for x in r) for r in rows])
        if len(a) == 6:
            # Independent of the circuit classification: all possible product totals.
            for k in (2, 3):
                sums = {tuple(sum(x*y for x, y in zip(row, v)) for row in rows)
                        for v in product(range(k+1), repeat=6)}
                assert len(sums) == (k+1)**6 - (0 if k == 2 else 3**5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", nargs=2, metavar=("FAST", "REFERENCE"))
    audit(parser.parse_args().full)
