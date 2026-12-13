"""When adding twos makes every equal-sum/product witness optimal."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import isqrt, prod

from analyze import fmt
from clock_bit import abstract, leaves
from factorial_marks import vector
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_steps import ZERO
from partitions import CONS, FOLD, NIL, convert
from rational_paths import PAIR


def measure(xs):
    p = prod(xs)
    return p, p - sum(x - 1 for x in xs)


def minima(limit):
    """All minimum witnesses without ones, sorted factors, for 2 <= k <= limit."""
    best = [2*limit+1] * (limit+1)
    winners = {}
    visits = 0

    def visit(xs, p, d, low):
        nonlocal visits
        visits += 1
        k = p-d
        if k >= 2:
            if p < best[k]:
                best[k] = p
                winners[k] = []
            if p == best[k]:
                winners[k].append(xs)
        # After adjoining x the length becomes (p-1)x - d + 1.
        cap = min(2*limit//p, (limit+d-1)//(p-1))
        for x in range(low, cap+1):
            visit(xs+(x,), p*x, d+x-1, x)

    for x in range(2, isqrt(2*limit)+1):
        visit((x,), x, x-1, x)
    assert len(winners) == limit-1
    return best, winners, visits


def split(n):
    assert n > 0
    t = (n & -n).bit_length()-1
    return n >> t, t


def profile(xs):
    p, k = measure(xs)
    u, t = split(p)
    return u, p-k-t, t


@lru_cache(None)
def rows(u, c, low=3):
    """List (number of twos required, factors >= 3) without a target length."""
    if c == 0:
        return ((0, ()),) if u == 1 else ()
    out = []
    for x in range(low, 3*c+2):
        odd, j = split(x)
        cost = x-1-j
        if cost <= c and u % odd == 0:
            for t, tail in rows(u//odd, c-cost, x):
                out.append((t+j, (x,)+tail))
    return tuple(sorted(out))


def expand(u, c, t):
    return sorted((2,)*(t-j)+xs for j, xs in rows(u, c) if t >= j)


def certified(p, k):
    """Sufficient lower-bound certificate for a feasible witness, k >= 2."""
    d = p-k
    return (1 << split(p)[1]) >= d and k*k > 3**(d-1)


def ray(r):
    p = 36 << r
    return p, p-10-r


def literal(k):
    """Try increasing sums and all sorted positive k-tuples of that sum."""
    def parts(total, n, low):
        if n == 1:
            yield (total,)
            return
        for x in range(low, total//n+1):
            for tail in parts(total-x, n-1, x):
                yield (x,)+tail
    for s in range(k, 2*k+1):
        found = [tuple(x for x in xs if x > 1)
                 for xs in parts(s, k, 1) if prod(xs) == s]
        if found:
            return s, sorted(found)
    raise AssertionError(k)


def prime_cost(n):
    """Least possible sum of factor-minus-one costs for a fixed product n."""
    total = 0
    x = 2
    while x*x <= n:
        while n % x == 0:
            n //= x
            total += x-1
        x += 1
    return total+n-1


def audit_host():
    best, winners, visits = minima(ray(9)[1])
    for k in range(2, 19):
        assert literal(k) == (best[k], winners[k])
    assert sum(set(best[2:12001])) == 7587457
    print("limit, visited factor prefixes, literal lengths", len(best)-1, visits, 17)
    print("first tie", next((k, best[k], winners[k]) for k in sorted(winners)
                            if len(winners[k]) > 1))
    assert (best[20], best[47]) == (28, 54)
    for r in range(11):
        p, k = ray(r)
        forms = expand(9, 8, r+2)
        assert all(measure(xs) == (p, k) for xs in forms)
        if r == 0:
            assert best[k] == 32
        elif r < 10:
            assert (best[k], winners[k]) == (p, forms)
        else:
            assert certified(p, k)
        print("added twos, length, value, forms, certificate", r, k, p, len(forms), certified(p, k))
    margins = []
    for r in range(1, 10):
        p, k = ray(r)
        margins.append(min(prime_cost(q)-(q-k) for q in range(k, p)))
    assert min(margins) > 0
    print("prime cost margins", margins)
    print("stable templates", rows(9, 8))
    return best, winners

# Factors are coded by their excess above one. The code of 2 is I.
TOP = abstract("w", app("w", K, NIL))
POP = abstract("w", app("w", ZERO, NIL))
PUSH = abstract("w", app(CONS, app(CONS, I, (TOP, "w")), "w"))
OPEN = abstract("tjl", (TOP, app("j", POP, app("t", PUSH, app(CONS, "l", NIL)))))
UNPACK = abstract("xt", app(CONS, (NEXT, "x"), "t"))
FACTORS = app(FOLD, UNPACK, NIL)

# State (p-1, k), seeded with the empty product at length one.
a = app(PLUS, "x", app(B, (NEXT, "x"), "a"))
b = app(PLUS, "n", app(B, "x", "a"))
PUT = abstract("xw", ("w", abstract("an", app(PAIR, a, b))))
STATE = app(FOLD, PUT, app(PAIR, ZERO, I))
REPORT = abstract("l", app(STATE, "l", abstract("an", vector([(NEXT, "a"), "n"]))))

TERMS = dict(top=TOP, pop=POP, push=PUSH, open=OPEN, factors=FACTORS, report=REPORT)


def build():
    return dict(terms={k: fmt(t).upper() for k, t in TERMS.items()}, rows=rows(9, 8))


def opened(t, j, xs):
    return app(OPEN, numeral(t), numeral(j), vector([numeral(x-1) for x in xs]))

def audit_templates(best):
    # Direct nondecreasing factorizations, grouping by (odd part, cost, twos).
    groups = defaultdict(list)

    def factor(xs, p, low):
        for x in range(low, 512//p+1):
            ys = xs+(x,)
            q = p*x
            _, k = measure(ys)
            u, c, t = profile(ys)
            if k >= 2 and c <= 16:
                groups[u, c, t].append(ys)
            factor(ys, q, x)

    factor((), 1, 2)
    hits = 0
    for (u, c, t), forms in groups.items():
        assert sorted(forms) == expand(u, c, t)
        p = u << t
        k = p-t-c
        if certified(p, k):
            assert best[k] == p
            hits += 1
    # Once both tests hold and all templates fit, the next level adds one 2.
    profiles = {(u, c) for u, c, t in groups}
    for u, c in profiles:
        t = max(4, 4*c)
        p = u << t
        assert certified(p, p-t-c)
        assert all(j <= 2*c for j, _ in rows(u, c))
        assert expand(u, c, t+1) == [(2,)+xs for xs in expand(u, c, t)]
    print("complete finite groups, certificates, stable profiles", len(groups), hits, len(profiles))


def audit_many(m):
    scales = range(m+1, 2*m+1)
    d = sum(13*a-3 for a in scales)
    r = 4*d
    p = prod(36*a**3 for a in scales) << r
    k = p-5*d
    assert certified(p, k) and k.bit_length() <= 115*m*m
    seen = set()
    for bits in product((0, 1), repeat=m):
        xs = tuple(sorted(a*x for bit, a in zip(bits, scales)
                          for x in ((1,6,6), (2,2,9))[bit]))
        assert measure((2,)*r + xs) == (p, k)
        assert len(xs)+r <= k
        seen.add(xs)
    assert len(seen) == 2**m
    print("blocks, distinct minimizers witnessed, length in bits", m, len(seen), k.bit_length())


def audit_sk(winners):
    steps = []
    reports = 0

    def check(term, target):
        got, n = convert(term)
        assert got == target, (got, target)
        steps.append(n)

    for t in range(2, 33):
        for j, xs in rows(9, 8):
            w = opened(t, j, xs)
            check((FACTORS, w), (2,)*(t-j)+xs if t >= j else ())
            if t <= 9 and t >= j:
                check((REPORT, w), ray(t-2))
                reports += 1
    for k in range(2, 81):
        for xs in winners[k]:
            u, c, t = profile(xs)
            twos = xs.count(2)
            w = opened(t, t-twos, xs[twos:])
            check((FACTORS, w), xs)
            check((REPORT, w), measure(xs))
            reports += 1
    print("SK leaves", {k: leaves(t) for k, t in TERMS.items()})
    print("dual reductions, reports, max steps", len(steps), reports, max(steps))


if __name__ == "__main__":
    best, winners = audit_host()
    audit_templates(best)
    audit_many(8)
    audit_sk(winners)
