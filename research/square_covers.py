"""Minimum progression grids for x^2 + (x+d)^2, and a host-side SK scheduler."""
from collections import Counter
from functools import lru_cache
from math import gcd, prod

from diophantine_squares import reference, solve
from square_grids import decode


def norm(x, d):
    return x*x + (x+d)**2


@lru_cache(None)
def factors(m):
    if m < 1:
        raise ValueError("Expected a positive modulus")
    p, out = 2, []
    while p*p <= m:
        while m % p == 0:
            out.append(p)
            m //= p
        p += 1
    return tuple(out + ([m] if m > 1 else []))


@lru_cache(None)
def base(m, second):
    # Smallest h with m dividing second*h*h.
    powers = Counter(factors(m // gcd(m, second)))
    return prod(p**((j+1)//2) for p, j in powers.items())


def stride(m, second, slope):
    h = base(m, second)
    delta = h*slope + (second//2)*h*h
    return h*(m // gcd(m, delta))


def through(m, x, d):
    a = stride(m, 4, 4*x+2*d)
    c = stride(m, 2, 2*(x+d))
    assert 2*a*c % m == 0 and m % a == m % c == 0
    return a, x % a, c, d % c


def cover(m, r):
    """Lift just the requested row. Count sampled child positions, before merging."""
    level, visits = 1, 0
    rows = {(1, 0, 1, 0)}
    for p in factors(m):
        level *= p
        children = set()
        for a, b, c, e in rows:
            # At two, a second difference may consume one more factor of two.
            nx = 4 if p == 2 and 4*a*a % level else p
            nd = 4 if p == 2 and 2*c*c % level else p
            assert p != 2 or nx*nd <= 8
            visits += nx*nd
            for x in range(b, b+nx*a, a):
                for d in range(e, e+nd*c, c):
                    if (norm(x, d)-r) % level == 0:
                        children.add(through(level, x, d))
        rows = children
        if not rows:
            break
    return sorted(rows), visits


def total(m):
    """Count all maximal grids by two independent one-dimensional sums."""
    sx = sum(stride(m, 4, 2*s) for s in range(m))
    sd = sum(stride(m, 2, 2*t) for t in range(m))
    q, rem = divmod(sx*sd, m*m)
    assert not rem
    return q


def check_all_products(m, owner):
    # Arbitrary progression strides project to divisor strides modulo m.
    divs = [k for k in range(1, m+1) if m % k == 0]
    checked = 0
    for a in divs:
        for c in divs:
            for b in range(a):
                for e in range(c):
                    points = [(x, d) for x in range(b, m, a) for d in range(e, m, c)]
                    if all((norm(x, d)-norm(b, e)) % m == 0 for x, d in points):
                        assert len({owner[z] for z in points}) == 1
                        checked += 1
    return checked


def schedule(n, rows, reverse):
    """Python lower bounds. Each launched local search uses the old SK operator."""
    def key(pair):
        x, y = pair
        return y-x if reverse else x

    best, launched = None, []
    for row in sorted(rows, key=lambda g: g[3 if reverse else 1]):
        _, b, _, e = row
        if best is not None and (e if reverse else b) >= key(best):
            break
        if norm(b, e) > n:
            continue
        pair, cost = solve(n, decode(row, reverse))
        launched.append((row, pair, cost))
        if pair is not None and (best is None or key(pair) < key(best)):
            best = pair
    return best, launched


def audit():
    legal = 0
    for m in range(1, 97):
        owner = {}
        for r in range(m):
            for row in cover(m, r)[0]:
                a, b, c, e = row
                assert 0 <= b < a and 0 <= e < c
                for x in range(b, m, a):
                    for d in range(e, m, c):
                        assert norm(x, d) % m == r and (x, d) not in owner
                        owner[x, d] = row
        assert len(owner) == m*m and len(set(owner.values())) == total(m)
        if m <= 32:
            legal += check_all_products(m, owner)
    print("all rows through 96, legal products through 32", legal)

    # A naive two-by-two lift from 4 to 8 loses one grid.
    rows, visits = cover(8, 1)
    assert rows == [(4, 0, 2, 1), (4, 1, 4, 3), (4, 3, 4, 1)] and visits == 16
    assert norm(1, 1) % 8 == 5 and norm(3, 1) % 8 == 1
    assert [total(2**k) for k in range(8)] == [1, 2, 3, 9, 33, 121, 473, 1849]
    assert cover(2**40, 0) == ([(2**20, 0, 2**20, 0)], 160)
    assert cover(2**40, 3) == ([], 8)
    print("mod 8 counts", [len(cover(8, r)[0]) for r in range(8)])
    print("mod 2^40, residue zero", cover(2**40, 0))

    available = started = steps = 0
    for n in range(66):
        pairs = reference(n)
        rows = cover(8, n)[0]
        for rev in (False, True):
            best, runs = schedule(n, rows, rev)
            assert best == min(pairs, key=lambda z: z[1]-z[0] if rev else z[0], default=None)
            available += len(rows)
            started += len(runs)
            steps += sum(cost for _, _, cost in runs)
            if n == 65:
                assert len(runs) == 2 and runs[0][1] == (4, 7)
                assert best == ((4, 7) if rev else (1, 8))
                print("65", "Gap" if rev else "XY", runs)
    print("available grids, SK launches, local contractions", available, started, steps)


if __name__ == "__main__":
    audit()
