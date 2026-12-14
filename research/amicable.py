"""Amicable pairs by direct SK iteration and Euler's two-prime construction."""
from collections import Counter
from math import gcd, isqrt, prod

from analyze import fmt
from clock_bit import abstract, leaves
from inverse_sigma import CASE
from natural_numbers import I, K, NEXT, PLUS, TWO, app, numeral
from number_choice import V6, choose
from number_division import DIV
from number_steps import ZERO
from opposite_divisors import representatives, witness
from partitions import number, reduce_both
from prime_readings import factors
from sk_engine import _deep_reference, native


# With n = d*q + r, pair the small divisor d with q, stopping at the diagonal.
# d = q can be reached with r != 0. In that case there is no middle divisor.
tail = app("g", "g", "n", (NEXT, "d"))
more = app("r", (K, tail), app(PLUS, app(PLUS, "d", "q"), tail))
end = app("r", (K, ZERO), "d")
VISIT = abstract("gndqr", choose(V6, "d", "q", more, end, ZERO))
WALK = abstract("gnd", app(DIV, "n", "d", app(VISIT, "g", "n", "d")))
PROPER = abstract("n", app(CASE, "n", ZERO, ZERO, (NEXT, app(WALK, WALK, "n", TWO))))


def build():
    return fmt(PROPER).upper()


def read(n, twice=False):
    t = (PROPER, numeral(n))
    if twice:
        t = (PROPER, t)  # No intermediate readback or factorization.
    query = app(t, "f", "x")
    limit = 4000000 if twice else 500000
    # The pure Python iterative pair does not retain an arena of old nodes.
    reducer = reduce_both if native is not None else _deep_reference
    try:
        result, cost = reducer(query, limit)
    except MemoryError as err:
        if "SK workspace exhausted" not in str(err):
            raise
        print("Native workspace exhausted. Replaying both iterative references", n, twice)
        result, cost = _deep_reference(query, limit)
    return number(result), cost


def sigma(n):
    return prod((p**(e+1)-1)//(p-1) for p,e in factors(n))


def prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n)+1, 2))


def ratio(m):
    total = sigma(m)
    g = gcd(total, m)
    return (2*m-total)//g, m//g


def splits(a, b):
    """All strict splits a/b = 1/x + 1/y with x < y, in order."""
    if a <= 0:
        return
    ds = [1]
    for p, e in factors(b):
        ds += [d*p**j for d in ds for j in range(1, 2*e+1)]
    for d in sorted(ds):
        if d >= b:
            break
        x, rem = divmod(b+d, a)
        if rem:
            continue
        y, rem = divmod(b+b*b//d, a)
        assert not rem and a*x*y == b*(x+y)
        yield x, y


def classify(m, x, y):
    if x % 2 or y % 2:
        return "odd denominator"
    p, q, r = x-1, y-1, x*y-1
    if gcd(p*q*r, m) != 1:
        return "shared prime"
    if not prime(p) or not prime(q):
        return "bad first side"
    if not prime(r):
        return "one way"
    return "pair"


def construct(bound):
    counts = Counter()
    found = []
    for m in range(1, bound+1):
        a, b = ratio(m)
        if a <= 0:
            continue
        counts["deficient"] += 1
        for x, y in splits(a, b):
            status = classify(m, x, y)
            counts[status] += 1
            if status not in ("pair", "one way"):
                continue
            r = x*y-1
            u, v = m*(x-1)*(y-1), m*r
            assert u < v and gcd(u,v) == m
            assert sigma(u) == u+v
            error = sigma(v) - (u+v)
            assert error == sigma(m)*(sigma(r)-r-1)
            if status == "pair":
                assert error == 0
                found.append((u,v))
            else:
                assert error**2 > 4*sigma(m)**2*r and error > 0
    return counts, found


def sieve(limit):
    sums = [0]*(limit+1)
    for d in range(1, limit//2+1):
        for n in range(2*d, limit+1, d):
            sums[n] += d
    return sums


def regular(u,v):
    m = gcd(u,v)
    left, right = u//m, v//m
    ps = list(factors(left))
    return (gcd(left*right, m) == 1 and len(ps) == 2 and
            all(e == 1 for p,e in ps) and list(factors(right)) == [(right,1)])


def audit():
    bound = 100000
    counts, found = construct(bound)
    print("Common factors through", bound, counts)
    assert len(found) == 22 and len(set(found)) == 22
    assert found[0] == (220,284)
    assert counts["one way"] == 50 and sum(counts.values())-counts["deficient"] == 1074
    sums = sieve(bound)
    pairs = [(u,v) for u,v in enumerate(sums) if u < v <= bound and sums[v] == u]
    subset = [pair for pair in pairs if regular(*pair)]
    assert subset == sorted((u,v) for u,v in found if v <= bound)
    print("Both members through", bound, len(pairs), "pairs, regular (2,1)", subset)
    print("Largest member found", max(v for u,v in found))
    for m in range(1, bound+1):
        a, b = ratio(m)
        if a <= 0:
            continue
        direct = []
        for x in range(b//a+1, (2*b-1)//a+1):
            y, rem = divmod(b*x, a*x-b)
            if not rem:
                direct.append((x,y))
        assert direct == list(splits(a,b))
    assert sums[2024] == 2296 and sums[2296] == 2744
    for m in (5733,6710):
        a, b = ratio(m)
        rows = representatives(a,b)
        first = tuple(sorted(witness(a,b,rows)))
        good, bad = splits(a,b)
        assert first == bad and classify(m,*good) == "pair"
        assert classify(m,*bad) != "pair"
        print("Base", m, "fraction", a,b, "retained", rows, "first", first, "needed", good)
    atoms = {n:read(n) for n in range(301)}
    assert all(k == sums[n] for n,(k,_) in atoms.items())
    print("Leaves", leaves(PROPER), "first pass maximum", max(t for _,t in atoms.values()))
    starts = range(301)
    worst = 0
    for n in starts:
        value, steps = read(n, True)
        worst = max(worst, steps)
        assert value == sums[sums[n]]
        if n in (6, 28, 220, 284):
            print(n, atoms[n], (value, steps))
    print("Nested inputs", len(starts), "max steps", worst)


if __name__ == "__main__":
    audit()
