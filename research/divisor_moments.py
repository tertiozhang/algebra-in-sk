"""Recover a hidden integer from two exact divisor observations."""
from math import prod

from analyze import fmt
from circle_order import LE
from clock_bit import abstract, leaves
from inverse_sigma import BLOCK, geometric
from natural_numbers import B, I, NEXT, TWO, app, numeral
from prime_readings import factors, record
from shared_primes import read

# v is the exponent. Change the base or the length of each geometric sum.
MOMENT = abstract("rv", ("r", abstract("pe", app(BLOCK, ("v", "p"), "e"))))
POWER = abstract("rv", ("r", abstract("pe", app(BLOCK, "p", app(B, "v", "e")))))
# For v>=3 the threshold is v*u with u=3*2^(v-1).
advance = app("g", "g", "b", (NEXT, "v"), app(B, TWO, "u"))
SEEK = abstract("gbvu", app(LE, "b", app(B, "v", "u"), "v", advance))
PICK = abstract("b", app(LE, "b", numeral(11), TWO,
                         app(SEEK, SEEK, "b", numeral(3), numeral(12))))
# Largest a with a^v <= q, for v,q positive.
more = app("g", "g", "v", "q", (NEXT, "a"))
WALK = abstract("gvqa", app(LE, ("v", (NEXT, "a")), "q", more, "a"))
ROOT = abstract("vq", app(WALK, WALK, "v", "q", I))
USE = abstract("dv", app(ROOT, "v", ("d", "v")))
SOLVE = abstract("cd", app(USE, "d", ("c", ("d", I))))

EXAMPLES = (6, 11, 7, 4, 1, 8, 10)


def build():
    terms = dict(moment=MOMENT, power=POWER, pick=PICK, root=ROOT, solve=SOLVE)
    return dict(terms={k: fmt(t).upper() for k, t in terms.items()},
                examples=[dict(n=n, term=fmt(record(factors(n))).upper()) for n in EXAMPLES])


def threshold(k):
    return 11 if k == 2 else 3*k*2**(k-1)


def pick(b):
    k = 2
    while threshold(k) < b:
        k += 1
    return k


def evaluate(blocks, k, moment=True):
    return prod(geometric(p**k, e) if moment else geometric(p, k*e) for p, e in blocks)


def check_sk():
    print("Leaves:", {k: leaves(t) for k, t in
                      dict(moment=MOMENT, power=POWER, pick=PICK, root=ROOT, solve=SOLVE).items()})
    for k in range(2, 10):
        b = threshold(k)
        for value in (b-1, b, b+1):
            assert read((PICK, numeral(value)))[0] == k + (value > b)
    for reader, selector, last in [(MOMENT, PICK, 15), (POWER, I, 5)]:
        for n in range(1, last+1):
            blocks = list(factors(n))
            oracle = reader, record(blocks)
            b = sum(d for d in range(1, n+1) if n % d == 0)
            assert read((oracle, I))[0] == b
            k = pick(b) if reader == MOMENT else b
            q = evaluate(blocks, k, reader == MOMENT)
            assert read((oracle, numeral(k)), 2500000)[0] == q
            result, steps = read(app(SOLVE, selector, oracle), 2500000)
            assert result == n and n**k <= q < (n+1)**k
            print("moment" if reader == MOMENT else "power", n, b, k, q, steps)


def sieve(limit, k):
    """Direct divisor additions, independent of the geometric product."""
    out = [0]*(limit+1)
    for d in range(1, limit+1):
        term = d**k
        for n in range(d, limit+1, d):
            out[n] += term
    return out


def audit():
    check_sk()
    limit = 75000
    first = sieve(limit, 1)
    assert first[6] == first[11] == 12
    blocks = [list(factors(n)) for n in range(1, limit+1)]
    for n, fs in enumerate(blocks, 1):
        b = first[n]
        assert evaluate(fs, 1) == b
        k = pick(b)
        q = evaluate(fs, k)
        assert n**k <= q < (n+1)**k
        # The second, much more expensive, oracle.
        if n <= 120:
            raw = evaluate(fs, b, False)
            assert n**b <= raw < (n+1)**b
    print("k, guaranteed through, least failing divisor sum, witness")
    for k in range(2, 13):
        sums = sieve(limit, k)
        if k == 2:
            assert sums[6] == sums[7] == 50
        # For a fixed first answer b, n <= b. Once a witness is in range
        # with b <= limit, this finite minimum also holds globally.
        b, witness = min((first[n], n) for n in range(1, limit+1)
                         if sums[n] >= (n+1)**k)
        assert threshold(k) < b <= limit
        assert evaluate(blocks[witness-1], k) == sums[witness]
        if k == 3:
            assert (b, witness) == (42, 26)
            assert sums[6] == 252 and sums[11] == 1332
        print(k, threshold(k), b, witness)


if __name__ == "__main__":
    audit()
