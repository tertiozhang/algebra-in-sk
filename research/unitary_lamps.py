"""Compare elements by lamp contexts on the unitary-divisor order."""
from functools import cache
from itertools import product
from math import gcd, isqrt, prod

from analyze import fmt
from clock_bit import abstract, app, leaves
from lamp_matching import ALL, YES, NO, listing, row
from observable_states import selector
from sk_engine import reduce_both
from successor_lamps import free

VALUES = (5, 41, 205, 13, 65, 25, 61)
TAGS = {2: (17, 7), 3: (19, 11, 31, 23, 7, 17)}
PAIRS = ((13, 65), (41, 205))
LIMIT = 100000
SAME = abstract("ab", app("a", "b", app("b", NO, YES)))
AGREE = abstract("lxy", app(ALL, "l", abstract("t", app(SAME, ("t", "x"), ("t", "y")))))
# Try the next pair if either comparison fails. Return the first proxy label.
TRY = abstract("lyzguv", app(AGREE, "l", "y", "u",
                            app(AGREE, "l", "z", "v", "u", "g"), "g"))
FIND = abstract("lyzhd", app("h", abstract("rg", ("r", app(TRY, "l", "y", "z", "g"))), "d"))


def prime(q):
    return q > 1 and all(q % i for i in range(2, isqrt(q)+1))


def label(n):
    return selector(len(VALUES), VALUES.index(n))


def pairs(items):
    assert all(gcd(5, u) == 1 and 5*u == v for u, v in items)
    return listing([abstract("f", app("f", label(u), label(v))) for u, v in items])


@cache
def context(p):
    tags = TAGS[p]
    q = p*p
    assert all(prime(r) for r in tags)
    assert len(tags) == len(set(tags)) == p*(p-1)
    assert {r % q for r in tags} == {r for r in range(q) if r % p}
    addresses = VALUES + tags
    outside = prod(addresses)
    assert outside % p and gcd(6, outside) == 1
    # The shared baseline works before we exclude p from the multiplier.
    assert all(free(6*a+1, 2) for a in addresses)
    results = []
    for r in tags:
        # For all rows except r to light, the input is forced into one column.
        start = (-pow(r, -1, q)) % q
        needed = [a for a in addresses if a % q != r % q]
        t = next((i for i in range(start, 201, q)
                  if gcd(i, outside) == 1 and all(free(i*a+1, 2) for a in needed)), None)
        assert t is not None, "witness unknown within 200"
        assert all(free(t*b+1, 2) == (b != r) for b in tags)
        bits = [int(not free(t*a+1, 2)) for a in VALUES]
        assert bits == [int(a % q == r % q) for a in VALUES]
        results.append(dict(p=p, tag=r, t=t, bits=bits))
    return results


def used(axes):
    # A full cover gives a one-hot code. All zeros names the omitted class.
    return [r for p in axes for r in context(p)[:-1]]


def probes(axes):
    return listing([row(tuple(rec["bits"])) for rec in used(axes)])


def terms():
    def sk(t):
        return fmt(t).upper()
    return dict(values=VALUES, pairs=PAIRS, choices=sk(pairs(PAIRS)), find=sk(FIND),
                labels=[sk(label(a)) for a in VALUES],
                modes=[dict(axes=axes, probes=sk(probes(axes)),
                            records=used(axes))
                       for axes in ((2,), (3,), (2, 3))])


def verify():
    for p, tags in TAGS.items():
        # Count distinguishable classes for every subfamily of one-row tests.
        for mask in product((False, True), repeat=len(tags)):
            signatures = {tuple(a == b for b, take in zip(tags, mask) if take) for a in tags}
            assert len(signatures) == min(len(tags), 1+sum(mask))
    total = peak = 0
    for axes in ((2,), (3,), (2, 3)):
        tests = probes(axes)
        modulus = prod(p*p for p in axes)
        print("axes", axes, "witnesses", [r["t"] for p in axes for r in context(p)])
        for a, b in product(VALUES, repeat=2):
            term = app(AGREE, tests, label(a), label(b), "yes", "no")
            got, steps = reduce_both(term, LIMIT)
            assert got == ("yes" if (a-b) % modulus == 0 else "no")
            total += 1
            peak = max(peak, steps)
        for items in ((), PAIRS[:1], PAIRS[1:], PAIRS, PAIRS[::-1]):
            for y, z in product(VALUES, repeat=2):
                term = app(FIND, tests, label(y), label(z), pairs(items),
                           abstract(["v"+str(i) for i in VALUES], "none"),
                           *(str(i) for i in VALUES))
                want = next((str(u) for u, v in items if (y-u) % modulus == (z-v) % modulus == 0), "none")
                got, steps = reduce_both(term, LIMIT)
                assert got == want
                total += 1
                peak = max(peak, steps)
    print("leaves", leaves(FIND), "SK checks", total, "peak", peak)


if __name__ == "__main__":
    verify()
