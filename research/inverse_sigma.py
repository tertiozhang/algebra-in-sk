"""Inverse divisor sums and a complete restricted inverse as a closed SK term."""
from collections import defaultdict
from functools import lru_cache
from itertools import product

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, TWO, app, numeral
from number_steps import ZERO
from partitions import number, reduce_both
from prime_readings import VALUE, factors, record
from unit_fractions import divisors

# A factorization is a program. Change its reader to sum all positive divisors.
BLOCK = abstract("pe", app("e", abstract("t", (NEXT, app(B, "p", "t"))), I))

# Church multiplicities choose zero, one or many occurrences.
FIRST = abstract("abc", "a")
SHIFT = abstract("gabc", app("g", "b", "c", "c"))
CASE = abstract("e", app("e", SHIFT, FIRST))
SOME = abstract("uab", ("a", "u"))
NONE = abstract("ab", "b")
EMPTY = SOME, ZERO
skip = app("u", (K, NONE), EMPTY)
take = SOME, (NEXT, app(B, TWO, "u"))
STEP = abstract("et", app("t", abstract("u", app(CASE, "e", skip, take, NONE)), NONE))
tail = app("r", (K, NONE), EMPTY)
for digit in "edcba":
    tail = app(STEP, digit, tail)
INVERSE = abstract("abcder", tail)


def geometric(p, e):
    return (p**(e+1)-1)//(p-1)


def prime(p):
    return p >= 2 and next(factors(p)) == (p, 1)


def parity(d, e):
    if e % 2 == 0:
        return d % 2 == 1
    return d % 2 == 0 or d == 2**(e+1)-1  # Odd sum, even length forces p = 2.


def allowed(d, e):
    if not parity(d, e):
        return False
    # For each odd prime l dividing e+1, some q | d must be 1 modulo l.
    return all(l == 2 or any((q-1) % l == 0 for q, _ in factors(d))
               for l, _ in factors(e+1))


def base(d, e):
    if e == 1:
        return d-1
    lo, hi = 2, 1 << ((d.bit_length()+e-1)//e)
    while lo < hi:
        mid = (lo+hi)//2
        if geometric(mid, e) < d:
            lo = mid+1
        else:
            hi = mid
    return lo if geometric(lo, e) == d else None


def blocks(d, prune=True):
    for e in range(1, (d+1).bit_length()-1):
        if prune and not allowed(d, e):
            continue
        p = base(d, e)
        if p and prime(p):
            yield p, e


def inverse(m):
    """Select at most one block per prime, in increasing prime order."""
    assert m >= 1
    table = sorted((p,d,p**e) for d in divisors(m) for p,e in blocks(d))

    @lru_cache(None)
    def extend(rest, last):
        if rest == 1:
            return (1,)
        return tuple(power*n for p,d,power in table if p > last and rest % d == 0
                     for n in extend(rest//d, p))

    return sorted(extend(m, 1))


def exponent(counts):
    term = app(INVERSE, *map(numeral, counts))
    out, steps = reduce_both(app(term, abstract("u", ("yes", app("u","f","x"))), "no"))
    if out == "no":
        return None, steps
    assert out[0] == "yes"
    return number(out[1]), steps


def read(term, op):
    return number(reduce_both(app(term, op, "f", "x"))[0])


def build():
    examples = {}
    for m in (1, 3, 5, 7, 12, 15, 21, 24, 31, 42, 60, 72, 96):
        rows = []
        for n in inverse(m):
            fs = list(factors(n))
            rows.append(dict(n=n, factors=fs, term=fmt(record(fs)).upper()))
        examples[m] = rows
    terms = dict(block=BLOCK, value=VALUE, inverse=INVERSE,
                 reader=abstract("hfxu", ("h", app("u","f","x"))))
    return dict(examples=examples, terms={k:fmt(t).upper() for k,t in terms.items()})


def audit(limit=5000):
    # Independent sieve. sigma(n) >= n, so no larger n can be missing.
    sums = [0]*(limit+1)
    for d in range(1, limit+1):
        for j in range(d, limit+1, d):
            sums[j] += d
    direct = defaultdict(list)
    for n, m in enumerate(sums[1:], 1):
        direct[m].append(n)
    tested = by_parity = kept = 0
    for m in range(1, limit+1):
        assert inverse(m) == direct[m]
        assert list(blocks(m)) == list(blocks(m, False))
        for e in range(1, (m+1).bit_length()-1):
            tested += 1
            by_parity += parity(m, e)
            kept += allowed(m,e)
    print("Targets, image size, (d,e) before/parity/final:", limit,
          sum(bool(direct[m]) for m in range(1,limit+1)), tested, by_parity, kept)
    assert inverse(21) == [] and inverse(31) == [16,25]
    assert inverse(2**32-1) == [2**31]
    assert all(prime(2**(2**i)+1) for i in range(5))
    assert prime(641) and (2**32+1) % 641 == 0 and (641-1) % 5 == 0
    forward = 0
    for m, rows in build()["examples"].items():
        for row in rows:
            t = record(row["factors"])
            assert read(t, VALUE) == row["n"] and read(t, BLOCK) == m
            forward += 1
    print("SK factor records:", forward)
    for counts in ((3,0,0,0,0,0), (1,1,11,0,0,0), (1,1,1,1,1,4)):
        assert exponent(counts)[0] is None
    peak = 0
    for counts in product(range(3), repeat=6):
        k = sum(counts)
        want = 2**k-1 if k <= 5 and counts == (1,)*k+(0,)*(6-k) else None
        got, steps = exponent(counts)
        assert got == want, (counts, got, want)
        peak = max(peak, steps)
    print("SK multiplicities, peak steps, leaves (Block, Inverse):",
          3**6, peak, leaves(BLOCK), leaves(INVERSE))


if __name__ == "__main__":
    audit()
