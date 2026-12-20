"""Abundance with unbounded exponents and bounded number of prime axes."""
from fractions import Fraction

from math import isqrt
from bisect import bisect_right

from abundant_marks import PANEL
from clock_bit import app, T, F
from sk_engine import reduce_both


def sieve(limit):
    ok = bytearray([1])*(limit+1)
    ok[0:2] = bytes(2)
    for x in range(2, isqrt(limit)+1):
        if ok[x]:
            ok[x*x::x] = bytes((limit-x*x)//x+1)
    return [x for x, b in enumerate(ok) if b]


def bases(p, primes):
    used = {p}
    for power in range(p.bit_length()-1, 0, -1):
        d = 2**(power+1)-1
        if d == p:
            j = bisect_right(primes, d*(d+2))
            if j+2 <= len(primes):
                for r in primes[j:j+2]:
                    yield power, r
                return
            continue
        if d > p:
            continue
        j = bisect_right(primes, d*(p+1)//(p-d))
        for i in range(j, min(j+32, len(primes))):
            r = primes[i]
            if r in used:
                continue
            u, v = d*(r+1), r-d
            k = bisect_right(primes, u*(p+2)//(v*(p+1)-u))
            for l in range(k, min(k+5, len(primes))):
                s = primes[l]
                if s in used or s == r:
                    continue
                if u*(s+1) <= p*(v*s-u):
                    break
                yield power, r, s
                used.update((r,s))
                break
            if len(used)==5:
                return


def windows(p, q):
    # A mixed answer requires a second odd prime inside this interval.
    d = 3
    while d < p:
        low = max(d+2, (d*(q+1)+(q-d)-1)//(q-d))
        high = ((d+1)*(p-1)-1)//(p-d-1)
        yield d, low, high
        d = 2*d+1


def index(base):
    a, *partners = base
    value = Fraction(2**(a+1)-1, 2**a)
    for r in partners:
        value *= Fraction(r+1, r)
    return value


def check():
    primes = sieve(2_000_000)
    for d, lo, hi in windows(857, 859):
        print(d, lo, hi)
        assert hi < primes[-1] and primes[bisect_right(primes, lo-1)] > hi

    # Direct divisor sums for a common base.
    first = index((5, 73, 1021))
    assert 858 < first/(2-first) < 859
    assert first*(1+Fraction(1,859)+Fraction(1,859**2)) > 2
    base = (6, 151, 12889)
    m = 2**6*151*12889
    assert all(x in primes for x in (151, 12889, 857, 859))
    divisors = {x for i in range(1, isqrt(m)+1) if m%i == 0 for x in (i, m//i)}
    assert index(base) == Fraction(sum(divisors), m)
    t = index(base)/(2-index(base))
    print("cutoff", t)
    assert 857 < t <= 858
    marks = []
    for exponent in (1, 2, 3):
        for p in (857, 859):
            value = index(base)*sum(Fraction(1, p**i) for i in range(exponent+1))
            marks.append(T if value > 2 else F)
    assert marks == [T,F]*3
    for flip in range(-1, 6):
        bits = marks.copy()
        if flip >= 0:
            bits[flip] = F if bits[flip] == T else T
        assert reduce_both(app(PANEL, *bits), 5000)[0] == T

    count = 0
    for p in primes[1:]:
        if p > 100_000:
            break
        pair = list(bases(p, primes))
        assert len(pair) == 2 and set(pair[0][1:]).isdisjoint(pair[1][1:])
        for base in pair:
            assert p not in base[1:] and len(set(base[1:])) == len(base)-1
            v = index(base)
            assert v < 2 and p < v/(2-v) <= p+1, (p, base)
        count += 1
    print("odd primes with two certificates", count)
    assert count == 9591


if __name__ == "__main__":
    check()
