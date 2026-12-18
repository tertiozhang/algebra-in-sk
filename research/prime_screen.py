"""Replay the second neighbor census with an optional C rejection test."""
import argparse
import ctypes
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path

from prime_crosscheck import factors, partners, sieve, start


def modulus(primes, limit=2**64-1):
    """Allocate spare factors to the lowest prime-power caps first."""
    m = prod(primes)
    if m > limit:
        return None
    powers = list(primes)
    while True:
        i = min(range(len(powers)), key=powers.__getitem__)
        if m * primes[i] > limit:
            return m
        powers[i] *= primes[i]
        m *= primes[i]


@cache
def native():
    lib = ctypes.CDLL(str(Path(__file__).resolve().parents[1] / "build/libprime_screen.so"))
    fn = lib.outside
    fn.argtypes = [ctypes.c_uint64]*4
    fn.restype = ctypes.c_int
    return fn


def screened(primes, *, check=False):
    r = prod(primes)
    m = modulus(primes)
    if m is None or r >= 2**62:
        return sorted(partners(primes))
    outside = native()

    def reject(d):
        result = outside(d, isqrt(d), r, m)
        if check and result:
            assert start(d, primes) is None
        return result

    return sorted(partners(primes, reject=reject))


def scan(lo, hi, check):
    count = 0
    for p in sieve(hi):
        if p < lo or p == 2:
            continue
        primes = (*factors(p+1), p)
        choices = screened(primes, check=check)
        assert choices.count(p) == 1 and len(set(choices)) == len(choices)
        count += 1
        if len(choices)>1:
            print(p, choices, flush=True)
        if count % 2000 == 0:
            print("through", p, count, flush=True)
    print("completed", lo, hi, count, flush=True)


def exact_denominator(d):
    """Test oracle for modest nonsquares, retaining the unbounded integer."""
    a0 = isqrt(d)
    assert a0*a0 < d
    u, v, a = 0, 1, a0
    last, cur = 1, 0
    while True:
        last, cur = cur, a*cur + last
        u = a*v - u
        v = (d-u*u)//v
        if v == 1:
            return cur
        a = (a0+u)//v


def audit(use_c=False):
    from itertools import combinations
    from prime_crosscheck import strip
    tests = rejections = 0
    for primes in ((2, 3, 5), (2, 3, 5, 7, 11, 13, 17), (2, 3, 7, 127, 337)):
        r = prod(primes)
        for length in range(1, len(primes)+1):
            for sel in combinations(primes, length):
                d = prod(sel)
                y = exact_denominator(d)
                for cap in (r, r*2, 2**32-1, 2**64-1):
                    m = modulus(primes, cap)
                    assert r <= m <= cap and m % r == 0 and strip(m, primes)
                    reject = not strip(y, primes) if y < m else gcd(m//gcd(m, y), r) == r
                    if use_c:
                        assert native()(d, isqrt(d), r, m) == reject
                    if reject:
                        assert not strip(y, primes) and start(d, primes) is None
                    tests += 1
                    rejections += reject
        if use_c:
            assert screened(primes, check=True) == sorted(partners(primes))
    assert modulus((2, 3, 5), 29) is None
    print("Exact denominator checks", tests, "safe exclusions", rejections, "C", use_c)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-prime", type=int, default=3)
    parser.add_argument("--through", type=int)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.through is None:
        audit(use_c=args.check)
    else:
        scan(args.from_prime, args.through, args.check)
