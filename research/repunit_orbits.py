"""Repunits in two bases. See repunit_orbits.md for the search proof."""
from math import gcd, isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, NEXT, app, numeral
from number_remainder import REM, ZERO
from partitions import number
from sk_engine import _deep_reference, native, reduce_both


# APPEND b t f x ->* f (t (b f) x). The previous numeral t is used once.
APPEND = abstract("bt", (NEXT, app(B, "t", "b")))
TICK = abstract("bdt", app(REM, app(APPEND, "b", "t"), "d"))
RUN = abstract("hn", app("n", "h", ZERO))


def build():
    return {key: fmt(op).upper() for key, op in
            dict(append=APPEND, tick=TICK, run=RUN).items()}


def observe(op, length):
    run = reduce_both if native is not None else _deep_reference
    t, steps = run(app(RUN, op, numeral(length), "f", "x"), 500000)
    return number(t), steps


def ones(base, length):
    return (base**length-1)//(base-1)


def orbit(b, d):
    """Return the first recurring index and period modulo d > 0."""
    first = {}
    r = 0
    while r not in first:
        first[r] = len(first)
        r = (b*r+1) % d
    return first[r], len(first)-first[r]


def audit_terms():
    assert reduce_both(app(APPEND, "b", "t", "f", "x"))[0] == ("f", app("t", ("b", "f"), "x"))
    assert reduce_both(app(RUN, "h", "n"))[0] == app("n", "h", ZERO)
    peak = rows = 0
    for b in range(2, 91):
        for k in range(14):
            expected = ones(b, k)
            if expected > 8191:
                break
            out, steps = observe((APPEND, numeral(b)), k)
            assert out == expected
            rows += 1
            peak = max(peak, steps)
    print("SK leaves", [leaves(t) for t in (APPEND, TICK, RUN)])
    print("Full values", rows, "peak steps", peak)

    peak = rows = 0
    for b in range(2, 11):
        for d in [*range(1, 17), 88]:
            tick = app(TICK, numeral(b), numeral(d))
            for k in range(14):
                # No decoding of earlier residues to build this call.
                out, steps = observe(tick, k)
                assert out == ones(b, k) % d
                rows += 1
                peak = max(peak, steps)
    print("Modular observations", rows, "peak steps", peak)
    for b, c, m, n in [(2, 5, 5, 3), (2, 90, 13, 3), (2, 10, 7, 3)]:
        d = c-b
        x, y = (observe((APPEND, numeral(a)), k)[0] for a,k in ((b,m),(c,n)))
        left, right = (observe(app(TICK, numeral(a), numeral(d)), k)[0]
                       for a,k in ((b,m),(c,n)))
        assert left == right == x % d == y % d
        assert (x == y) == (c != 10)
        print("Bases", b, c, "entry and period", orbit(b,d), "residue", left, "values", x, y)


def length(b, value):
    """All digits must be 1. Return zero on the first wrong digit."""
    k = 0
    while value:
        value, r = divmod(value, b)
        if r != 1:
            return 0
        k += 1
    return k


def small_divisors(t, cap):
    # At length three t=d+1. Never factor a large repunit by trial to sqrt(t).
    for i in range(1, min(cap, isqrt(t))+1):
        q, r = divmod(t, i)
        if not r:
            yield i
            if i < q <= cap:
                yield q


def candidates(bound):
    """Noncoprime bases. Generate gaps before bases. No input length cap."""
    g = 2
    while g**3+g <= bound:
        n, power = 3, g**3
        while power+g <= bound:
            for h in range(1, (bound-g)//power+1):
                if gcd(h,g) != 1:
                    continue
                d = power*h
                cap = (bound-d)//g
                t = ones(d,n-1)
                # b = g*u and u divides R_d(n-1). The latter is d+1 for n=3.
                for u in small_divisors(t,cap):
                    if gcd(u,d) == 1 and pow(u,n,g) == h % g:
                        yield g*u, g*u+d, n
            n, power = n+1, power*g
        g += 1


def possible_lengths(b,c,n):
    """A size bound followed by a finite modular return test."""
    j, power = 1, b
    while power < c:
        j, power = j+1, power*b
    d, r = c-b, 0
    for _ in range(n):
        r = (b*r+1) % d
    start = r
    for m in range(n+1,j*(n-1)+2):
        r = (b*r+1) % d
        if r == start:
            yield m


def shared_search(bound):
    checked = survivors = comparisons = 0
    found = []
    for b,c,n in candidates(bound):
        checked += 1
        lengths = list(possible_lengths(b,c,n))
        if lengths:
            survivors += 1
            target = ones(c,n)
            for m in lengths:
                comparisons += 1
                if ones(b,m) == target:
                    found.append((b,c,m,n))
    return checked, survivors, comparisons, sorted(found)


def audit_gaps(bound):
    """Control only. Scan pairs in the opposite order and test digits directly."""
    remaining = set(candidates(bound))
    shared = exact = congruent = 0
    for c in range(3, bound+1):
        for b in range(2, c):
            g = gcd(b, c)
            if g == 1:
                continue
            shared += 1
            h = c-b
            if h % (g**3):
                continue
            n = 0
            while h % g == 0:
                h, n = h//g, n+1
            if gcd(h, g) != 1:
                continue
            exact += 1
            if (h-(b//g)**n) % g:
                continue
            congruent += 1
            if ones(c, n) % b == 1:
                remaining.remove((b, c, n))
    assert not remaining
    print("Control, shared / exact gap / congruence", shared, exact, congruent)


def direct_candidates(bound):
    """Independent finite check using the actual orbit and the low digit."""
    for c in range(3,bound+1):
        for b in range(2,c):
            g, d = gcd(b,c), c-b
            if g == 1:
                continue
            n, period = orbit(b,d)
            if n < 3 or ones(c,n) % b != 1:
                continue
            h, rem = divmod(d,g**n)
            if rem or gcd(h,g) != 1 or (h-(b//g)**n) % g:
                continue
            assert (ones(b,n+period)-ones(b,n)) % d == 0
            yield b,c,n


def value_search(limit):
    """All bases. Length three is implicit, length four is streamed."""
    longer = {}
    hits = []
    for k in range((limit+1).bit_length()-1, 3, -1):
        b = 2
        while (v := ones(b,k)) <= limit:
            for a,j in longer.get(v, ()):
                hits.append((a,b,j,k))
            root = isqrt(4*v-3)
            if root*root == 4*v-3:
                c = (root-1)//2
                assert c > b and ones(c,3) == v
                hits.append((b,c,k,3))
            if k > 4:
                longer.setdefault(v,[]).append((b,k))
            b += 1
    return sorted(hits)


def brute_values(limit):
    """Digit lengths from direct appending, including length three."""
    seen = {}
    hits = []
    for b in range(2,isqrt(limit)+1):
        k, v = 3, b*b+b+1
        while v <= limit:
            for a,j in seen.get(v, ()):
                hits.append((a,b,j,k))
            seen.setdefault(v,[]).append((b,k))
            k, v = k+1, b*v+1
    return sorted(hits)


def audit():
    audit_terms()
    assert sorted(candidates(250)) == sorted(direct_candidates(250))
    assert value_search(10**7) == brute_values(10**7)
    assert orbit(2,88) == (3,10) and orbit(2,8) == (3,1)
    assert length(2,ones(10,3)) == 0
    bound = 10000
    count, survivors, comparisons, pairs = shared_search(bound)
    print("Noncoprime bases through", bound, "candidates", count,
          "with returns", survivors, "comparisons", comparisons, "solutions", pairs)
    assert (count, survivors, comparisons) == (7946,1598,7325)
    digit_check = []
    for b,c,n in candidates(bound):
        assert orbit(b,c-b)[0] == n
        m = length(b,ones(c,n))
        if m:
            digit_check.append((b,c,m,n))
    assert pairs == sorted(digit_check) == [(2,90,13,3)]
    audit_gaps(bound)
    limit = 10**18
    all_pairs = value_search(limit)
    print("All bases with value through", limit, all_pairs)
    assert all_pairs == [(2,5,5,3), (2,90,13,3)]


if __name__ == "__main__":
    audit()
