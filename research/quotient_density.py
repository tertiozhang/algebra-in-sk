"""Certified bounds for the limiting size of the coprimality quotient."""

from fractions import Fraction
from itertools import product
from math import prod

from coprime_quotient import classes, divide_by, support
from natural_numbers import app, layers, numeral
from sk_engine import reduce_both
from strong_divisibility import EQUAL

SCALE = 10**14


def sieve(n):
    primes = [set() for _ in range(n+1)]
    for p in range(2, n+1):
        if not primes[p]:
            for j in range(p, n+1, p):
                primes[j].add(p)
    return primes


def width(t, u, harmonic):
    # k nonempty intervals. W = k/(k+1) - (u-t)/u * H_k.
    k = (t-1)//(u-t)
    w = SCALE*k//(k+1) - (u-t)*harmonic[k]//u
    return w-k-1, w+1


def candidates(t, primes):
    events = []
    for u in range(t+1, 2*t):
        need = primes[u]-primes[t]
        events.append((u, need))
        if not need:
            break
    return events


def bounds(t, events, harmonic, depth):
    # On failure of all earlier singletons, their primes are absent.
    singles = {}
    extra = 0
    for i, (u, need) in enumerate(events):
        if not need:
            lo, hi = width(t, u, harmonic)
            break
        if not need.isdisjoint(singles):
            continue
        if len(need) == 1:
            singles[next(iter(need))] = u
        elif depth:
            p = min(need)
            rest = [(v, req) for v, req in events[i:] if req.isdisjoint(singles)]
            a, b = bounds(t, [(v, req-{p}) for v, req in rest], harmonic, depth-1)
            c, d = bounds(t, [(v, req) for v, req in rest if p not in req], harmonic, depth-1)
            lo, hi = (a+p*c)//(p+1), (b+p*d+p)//(p+1)
            break
        else:
            # Union bound for omitted events, not assumed independent.
            denom = prod(p+1 for p in need)
            extra += (width(t, u, harmonic)[1]+denom-1)//denom
    else:
        lo = hi = 0
    for p, u in reversed(singles.items()):
        a, b = width(t, u, harmonic)
        lo, hi = (a+p*lo)//(p+1), (b+p*hi+p)//(p+1)
    return lo, min(SCALE, hi+extra)


def harmonics(limit):
    h = [0]
    for j in range(1, limit+1):
        h.append(h[-1]+SCALE//j)
    return h


def certify(limit, threshold):
    # A = 1/zeta(2). Round the denominator up, including the tail.
    m = 100000
    z = sum(SCALE//(j*j)+1 for j in range(1, m+1)) + SCALE//m
    density = SCALE*SCALE//z
    harmonic = harmonics(limit)
    primes = sieve(2*limit)
    kept = merged = mass = 0
    for t in range(1, limit+1):
        den = t*prod(p+1 for p in primes[t])
        if den > threshold:
            continue
        depth = 5 if den <= 100000 else (2 if den <= 500000 else 0)
        lo, hi = bounds(t, candidates(t, primes), harmonic, depth)
        kept += density*(SCALE-hi)//(den*SCALE)
        merged += density*lo//(den*SCALE)
        mass += density//den
    return kept, SCALE-merged, SCALE-mass


def exhaustive(t):
    """Independent small oracle. Enumerate prime patterns and sum intervals."""
    fixed = support(t)
    extra = sorted(set().union(*(support(u) for u in range(t+1, 2*t)))-fixed)
    result = Fraction()
    for bits in product((0, 1), repeat=len(extra)):
        present = fixed | {p for p, bit in zip(extra, bits) if bit}
        weight = prod(Fraction(1 if bit else p, p+1) for p, bit in zip(extra, bits))
        for u in range(t+1, 2*t):
            if support(u) <= present:
                for q in range(1, t):
                    result += weight*max(0, Fraction(t, q*u)-Fraction(1, q+1))
                break
    return result


def audit():
    primes = sieve(300)
    h = harmonics(150)
    assert exhaustive(2) == Fraction(1, 24)
    for t in range(1, 16):
        exact = SCALE*exhaustive(t)
        for depth in (0, 1, 2, 5, 15):
            a, b = bounds(t, candidates(t, primes), h, depth)
            assert 0 <= a <= exact <= b <= SCALE
            if depth == 15:
                assert b-a <= 100
    # Mark all but the last card in each class by its nearest successor.
    for n in range(1, 301):
        dropped = set()
        for x in range(1, n+1):
            r = prod(primes[x])
            t = x//r
            for u in range(t+1, 2*t):
                if primes[u] <= primes[x]:
                    if n//x == n//(r*u):
                        dropped.add(x)
                    break
        assert dropped == {x for group in classes(n) for x in group[:-1]}


def replay():
    steps = []
    for x, y in ((12, 18), (18, 24)):
        assert support(x) == support(y)
        # All possible matching limits, by interval endpoints.
        windows = {n for q in range(1, x+1) for n in range(q*y, (q+1)*x)}
        assert windows == (set(range(18, 24)) if x == 12 else
                           set(range(24, 36)) | set(range(48, 54)))
        for n in range(y-1, 61):
            left, right = (divide_by(x), numeral(n)), (divide_by(y), numeral(n))
            for term, goal in ((app(left, "f", "x"), layers(n//x)),
                               (app(right, "f", "x"), layers(n//y)),
                               (app(EQUAL, left, right, "yes", "no"),
                                "yes" if n in windows else "no")):
                out, cost = reduce_both(term, 500000)
                assert out == goal
                steps.append(cost)
    print("SK observations", len(steps), "max steps", max(steps))


if __name__ == "__main__":
    audit()
    replay()
    low, high, missing = certify(24000, 6000000)
    print("scale", SCALE, "kept fraction bounds", low, high, "unassigned mass <=", missing)
    assert 9275*SCALE < 10000*low <= 10000*high < 9285*SCALE
