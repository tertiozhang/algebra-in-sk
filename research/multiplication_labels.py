"""Exact finite multiplication by adding prime weights. See multiplication_labels.md."""
from itertools import count, permutations

from book_replay import cell
from factorial_marks import TOTAL, vector
from forward_steps import AT, ZEROS
from natural_numbers import PLUS, app, layers, numeral
from prime_readings import factors
from sk_engine import reduce_both


def rows(n, cap, cutoff=False):
    """All solutions up to permutation of primes above n/2, in prime-weight order."""
    groups = {}
    for x in range(2, n+1):
        p = max(p for p, _ in factors(x))
        groups.setdefault(p, []).append((x, x//p))
    primes = sorted(groups)

    def visit(j, w, forbidden):
        if j == len(primes):
            yield tuple(w[i] for i in range(2, n+1))
            return
        p = primes[j]
        # These primes do not occur in any true equation. Sort only this block.
        isolated = p > n//2
        lo = w[primes[j-1]]+1 if j and primes[j-1] > n//2 else 1
        hi = cap - (len(primes)-j-1 if isolated else 0)
        for value in range(lo, hi+1):
            if value in forbidden:
                continue
            ext = w.copy()
            blocked = forbidden.copy()
            for x, q in groups[p]:
                label = value + ext[q]
                if label > cap or label in blocked:
                    break
                ext[x] = label
                # Any sum for an out-of-range product must miss every label,
                # including those not yet assigned. Include the diagonal x*x.
                holes = {label+b for y, b in ext.items() if x*y > n and label+b <= cap}
                if (cutoff and holes) or not holes.isdisjoint(ext.values()):
                    break
                blocked.add(label)
                blocked.update(holes)
            else:
                yield from visit(j+1, ext, blocked)

    yield from visit(0, {1: 0}, set())


def optimum(n, cutoff):
    for cap in count(n-1):
        row = next(rows(n, cap, cutoff), None)
        if row is not None:
            return row


def check(row):
    """Independent inverse lookup on every ordered pair, returning in-table misses."""
    n = len(row)+1
    inverse = {v: i for i, v in enumerate(row, 2)}
    assert len(inverse) == n-1 and min(row) >= 1
    gaps = set()
    for a, u in enumerate(row, 2):
        for b, v in enumerate(row, 2):
            assert inverse.get(u+v) == (a*b if a*b <= n else None)
            if a*b > n and u+v <= max(row):
                gaps.add(u+v)
    return gaps


def direct(n, cap, cutoff):
    """Small oracle without factorizations or pruning. Break only the same symmetry."""
    isolated = [p-2 for p in range(n//2+1, n+1)
                if p >= 2 and all(p % d for d in range(2, p))]
    for row in permutations(range(1, cap+1), n-1):
        if any(row[i] > row[j] for i, j in zip(isolated, isolated[1:])):
            continue

        def valid(a, b):
            s = row[a-2]+row[b-2]
            if a*b <= n:
                return s == row[a*b-2]
            return s > cap if cutoff else s not in row

        if all(valid(a, b) for a in range(2, n+1) for b in range(a, n+1)):
            yield row


def rounded(n):
    """One constructive upper bound. Floor B log2(p) exactly, before summing."""
    scale = 2*(n+1)*(n.bit_length()-1)
    return tuple(sum(e*((p**scale).bit_length()-1) for p, e in factors(x))
                 for x in range(2, n+1))


def audit():
    for n in range(2, 7):
        for cutoff in (False, True):
            assert set(rows(n, 8, cutoff)) == set(direct(n, 8, cutoff))
    sizes = []
    for n in range(2, 22):
        free, strict = (optimum(n, mode) for mode in (False, True))
        gaps = check(free)
        assert free[0]+len(gaps) >= (n+1)//2
        assert not check(strict)
        sizes.append((max(free), max(strict)))
        assert max(strict) >= (n.bit_length()-1)*((n+1)//2)
        assert not check(rounded(n))
    assert [m for m, _ in sizes] == [1, 3, 4, 6, 7, 9, 12, 15, 16, 18,
                                     20, 23, 24, 27, 32, 36, 36, 40, 41, 44]
    assert [n for n, (a, b) in enumerate(sizes, 2) if a != b] == [21]
    assert sizes[-1] == (44, 45)
    print("n=2..21 (ordinary, cutoff)", sizes)
    best = list(rows(21, 44))
    assert len(best) == 4 and len(set(best)) == 4
    assert all(r[5-2] == 21 and 42 in check(r) for r in best)
    assert sum(check(r) == {42} for r in best) == 3
    for r in best:
        print("optimum", r, "in-table misses", sorted(check(r)))
    assert tuple(best[0][p-2] for p in (2, 3, 5, 7, 11, 13, 17, 19)) == (
        11, 14, 21, 26, 31, 34, 38, 41)
    print("cutoff", strict)
    return best[0]


def replay(row):
    """Read inverse[Total(factors(a)) + Total(factors(b))] as one closed SK calculation."""
    n = len(row)+1
    inverse = {v: i for i, v in enumerate(row, 2)}
    stream = (ZEROS, ZEROS)
    for i in range(max(row), -1, -1):
        stream = cell(numeral(inverse.get(i, 0)), stream)
    labels, costs = {}, []

    def read(term, expected):
        nf, steps = reduce_both(app(term, "f", "x"), 500000)
        assert nf == layers(expected)
        costs.append(steps)

    for i, weight in enumerate(row, 2):
        parts = [numeral(row[p-2]) for p, e in factors(i) for _ in range(e)]
        labels[i] = (TOTAL, vector(parts))
        read(labels[i], weight)
    for a, u in labels.items():
        for b, v in labels.items():
            read(app(AT, app(PLUS, u, v), stream), a*b if a*b <= n else 0)
    print("SK readings", len(costs), "max steps", max(costs))


if __name__ == "__main__":
    replay(audit())
