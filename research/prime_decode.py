"""Three reports per prime. Recover n from the pooled factors of n and n+d."""
from math import gcd, isqrt, prod

from prime_readings import factors


def color(e):
    return 0 if not e else 2 - e % 2


def packet(n, gap):
    """Pool the exponents before reporting. Coordinates with zero are implicit."""
    if n < 1 or gap < 1:
        raise ValueError("use positive integers")
    a, b = dict(factors(n)), dict(factors(n + gap))
    return tuple((p, color(a.get(p, 0) + b.get(p, 0))) for p in sorted(a.keys() | b.keys()))


def value(record):
    return prod(p**e for p, e in record)


def unit(d):
    """First positive solution of x^2 - d y^2 = 1 by continued fractions."""
    a0 = isqrt(d)
    if a0*a0 == d:
        raise ValueError("a square has no positive solution")
    m, q, a = 0, 1, a0
    xx, x, yy, y = 0, 1, 1, 0
    while True:
        xx, x = x, a*x + xx
        yy, y = y, a*y + yy
        if x*x - d*y*y == 1:
            return x, y
        m = q*a - m
        q = (d - m*m) // q
        a = (a0 + m) // q


def first(c, gap):
    if gap not in (1, 2) or c < 1:
        raise ValueError("the inverse requires a positive code and gap 1 or 2")
    scale = 2 // gap
    x, y = unit(scale*scale*c)
    n = (x-1) // scale
    assert n * (n+gap) == c*y*y
    return n, y


def decode(record, gap):
    """On the promised carrier. Verify the returned record before accepting it."""
    n, _ = first(value(record), gap)
    if packet(n, gap) != record:
        raise ValueError("not a canonical report for this gap")
    return n


def collision(gap):
    if gap < 3:
        raise ValueError("the two injective gaps have no collision")
    if gap % 4 == 0:
        return gap//2, 3*gap
    scale = gcd(gap, 2)
    d = gap // scale
    return scale*((3*d-1)*(d-1)//8), scale*((3*d+1)*(d-1)//4)


def audit():
    for gap in (1, 2):
        for n in range(1, 5001):
            rec = packet(n, gap)
            c = value(rec)
            assert decode(rec, gap) == n
            _, y = first(c, gap)
            assert all(c % p == 0 for p, _ in factors(y))
            if n <= 100:
                assert rec == tuple((p, color(e)) for p, e in factors(n*(n+gap)))
                assert all(isqrt(1 + (2//gap)**2*c*b*b)**2 != 1 + (2//gap)**2*c*b*b
                           for b in range(1, y))
    for gap in range(3, 2003):
        a, b = collision(gap)
        assert 0 < a < b
        assert b*(b+gap) == (16 if gap%4==0 else 4)*a*(a+gap)
        assert packet(a, gap) == packet(b, gap)
    # The two other reachable three-state unary counters confuse these inputs.
    for report, p, m in ((lambda e: e % 3, 5, 15), (lambda e: min(2, e), 11, 32)):
        def signature(n):
            return [(q, report(e)) for q, e in factors(n*(n+1)) if report(e)]
        assert signature(p) == signature(m)
    assert decode(((2, 1), (3, 1), (5, 1), (13, 1)), 1) == 39
    for rec in (((2, 2),), ((3, 1),)):
        try:
            decode(rec, 1)
        except ValueError:
            continue
        raise AssertionError("invalid record accepted")
    print("10000 decodes, 2000 gap collisions")
    for n in (2, 3, 8, 24, 109, 1089):
        rec = packet(n, 1)
        print(n, rec, value(rec), first(value(rec), 1))


if __name__ == "__main__":
    audit()
