"""A three-tile code and distinguishable balances for legal index sums."""
from fractions import Fraction as F
from itertools import combinations

from gap_obstructions import candidate, exact_bounds, irreducible
from natural_numbers import PLUS, app, numeral
from partitions import reduce_both


def margin():
    """First trailing-zero count certified by these sufficient bounds."""
    lo, hi = F(1163119, 10**6), F(1163120, 10**6)
    cap = 1/(1-lo**-11)
    r = F(107, 100)
    for L in range(12, 41):
        total = 1+lo**-11+lo**-22+cap*lo**(-23-L)
        if total-lo < hi**-18 and (1+r**(7-L))/(1-r**-11) < F(7, 2):
            assert total < lo**2
            return L
    raise ValueError("no certificate in this range")


def legal(p):
    return all(j-i == 11 or j-i >= 13 for i, j in combinations(p, 2))


def high_sums(b, cut, n):
    """Generate only possible next picks, leaving a buffer of 12 zeros."""
    def visit(p, total, start):
        yield total, p
        for i in range(start, n+1):
            if not p or i-p[-1] != 12:
                yield from visit(p+(i,), total+b[i], i+11)
    return dict(visit((), 0, cut+13))


def greedy(b, value):
    assert 0 <= value < b[-1]
    p = []
    for j in range(len(b)-1, 0, -1):
        if b[j] <= value:
            p.append(j)
            value -= b[j]
    assert value == 0
    return tuple(reversed(p))


def family(b, cut, n):
    words = high_sums(b, cut, n)
    values = sorted(words)
    left = 0
    best = (0, 0)
    for right, y in enumerate(values):
        while y-values[left] >= b[cut+1]:
            left += 1
        if right+1-left > best[1]-best[0]:
            best = (left, right+1)
    window = values[slice(*best)]
    target = window[-1]
    return target, [(words[x], greedy(b, target-x)) for x in window]


def replay(b, target, pairs):
    costs = []
    for i, (high, _) in enumerate(pairs):
        for j, (_, low) in enumerate(pairs):
            p = low+high
            assert legal(p)
            terms = [numeral(b[k]) for k in p]
            t = terms.pop()
            for other in reversed(terms):
                t = app(PLUS, other, t)
            got, steps = reduce_both(app(t, "f", "x"), 60000)
            count = 0
            while isinstance(got, tuple) and got[0] == "f":
                count += 1
                got = got[1]
            assert got == "x" and count == sum(b[k] for k in p)
            assert (count == target) == (i == j)
            costs.append(steps)
    print("SK crossings", len(costs), max(costs))


def check_tiles(b, size):
    """Compare coded selections with the independent length recurrence."""
    counts = [1]
    for j in range(1, size+1):
        counts.append(sum(counts[j-d] for d in (1, 13, 41) if d <= j))

    def read(n, p):
        if not n:
            assert legal(p)
            yield sum(b[100+i] for i in p)
            return
        yield from read(n-1, p)
        if n >= 13:
            yield from read(n-13, (n,)+p)
        if n >= 41:
            yield from read(n-41, (n-23, n-12, n-1)+p)

    sums = set(read(size, ()))
    assert len(sums) == counts[-1]
    print("distinct padded sums", size, len(sums))


def main():
    exact_bounds()
    irreducible()
    assert margin() == 17
    b = candidate(12, 1, 182)
    check_tiles(b, 82)
    for n, count in ((76, 4), (86, 5)):
        y, rows = family(b, 8, n)
        assert len(rows) == count
        assert all(legal(low+high) and sum(b[i] for i in low+high) == y
                   for high, low in rows)
        print("window", n, y, count)
    target, pairs = family(b, 8, 56)
    print(target, pairs)
    assert target == 9885 and len(pairs) == 3
    assert greedy(b, target) == (8, 33, 56)
    replay(b, target, pairs)


if __name__ == "__main__":
    main()
