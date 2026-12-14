"""Count equal divisor partitions by halving a missing sum. See divisor_halves.md."""
from math import isqrt

from analyze import fmt
from clock_bit import NOT, abstract, leaves
from natural_numbers import B, K, NEXT, TWO, app, numeral
from number_division import DIV
from number_remainder import REM, ZERO
from partitions import number, reduce_both
from weird_numbers import TEST, decide, divisors, excess, omit, pairs, sieve, unpack


# Only use COUNT for a positive even gap t <= excess, M < p < q.
# The same Church numeral r iterates NOT, then selects a whole numeral.
GATE = abstract("rj", app("r", NOT, K, (NEXT, "j"), ZERO))
COUNT = abstract("pqt", app(GATE, app(REM, "t", "p"),
                            app(DIV, "t", app(B, TWO, "q"), K)))

# Include one abundant non-gap (3496) to check the precondition.
CASES = ((1, 5, 7), (4, 43, 107), (6, 191, 367),
         (6, 241, 257), (7, 383, 739), (3, 19, 23))


def build():
    return dict(count=fmt(COUNT).upper(), cases=CASES)


def half_count(p, q, t):
    """Precondition as for COUNT. Return the number of representations of t/2."""
    assert t > 0 and t % 2 == 0
    return 0 if (t % p) % 2 else 1 + t//(2*q)


def coefficients(m, p, q, target):
    for j in range(1 + target//q):
        b, c = divmod(target-j*q, p)
        if c <= m:
            assert b <= m and j <= m
            yield c, b, j


def subset_counts(parts, bound):
    """Count subsets, never using the same part twice."""
    ways = [1] + [0]*bound
    for a in parts:
        for v in range(bound, a-1, -1):
            ways[v] += ways[v-a]
    return ways


def depth(n):
    """Exponent of 2 dividing a positive integer."""
    return (n & -n).bit_length()-1


def audit_gaps():
    # Check all positive even gaps, including those of non-weird numbers.
    cases = gaps = reached = 0
    for k in range(1, 5):
        m = (2 << k)-1
        for p, q in pairs(m, sieve(m*(m+3)//2)):
            cases += 1
            delta = excess(m, p, q)
            ways = subset_counts(divisors(k, p, q), delta)
            for t in range(2, delta+1, 2):
                if ways[t]:
                    continue
                gaps += 1
                assert ways[t//2] == half_count(p, q, t)
                first = 1 + depth(p-t%p)
                actual = next((a for a in range(1, depth(t)+1) if ways[t >> a]), None)
                assert actual == (first if first <= depth(t) else None)
                if actual:
                    reached += 1
                    assert ways[t >> first] == 1 + (t >> first)//q
    print("Triples", cases, "even gaps", gaps, "first hit by halving", reached)


def audit_family():
    balanced = blocked = several = 0
    top = (2 << 10)-1
    prime = sieve(top*(top+3)//2)
    for k in range(1, 11):
        m = (2 << k)-1
        for p, q in pairs(m, prime):
            if omit(m, p, q) is not None:
                continue
            t = excess(m, p, q)
            assert not list(coefficients(m, p, q, t))
            count = half_count(p, q, t)
            assert count == len(list(coefficients(m, p, q, t//2)))
            balanced += count > 0
            blocked += count == 0
            several += count > 1
    assert (balanced, blocked, several) == (296, 154, 52)
    print("Weird with a split", balanced, "without", blocked, "multiple splits", several)


def audit_sk():
    peak = calls = 0
    for k, p, q in CASES:
        m, n = (2 << k)-1, (1 << k)*p*q
        # Independent trial division and subset counts. Label the side containing n.
        ds = {v for d in range(1, isqrt(n)+1) if n % d == 0 for v in (d, n//d)}
        assert ds == set(divisors(k, p, q)) | {n}
        t = sum(ds)-2*n
        assert t == excess(m, p, q) > 0 and t % 2 == 0 and p > m
        ways = subset_counts(ds-{n}, t)
        fits, cost = decide(TEST, (m, p, q, t))
        peak = max(peak, cost)
        calls += 1
        assert fits == bool(ways[t])
        parts = [unpack(c, p, q) for c in coefficients(m, p, q, t//2)]
        assert len(parts) == len({tuple(row) for row in parts}) == ways[t//2]
        for row in parts:
            side = {n, *row}
            assert len(side) == len(row)+1 and side <= ds and sum(side) == sum(ds-side)
        if fits:
            assert n == 3496 and len(parts) == 4 and 1 + t//(2*q) == 5
            print(n, "outside the gap rule, actual splits", len(parts))
            continue
        print(n, "splits", len(parts), "companions of n", parts)
        # Reapply the rule only until the first reachable sum or an odd gap.
        while not ways[t] and t % 2 == 0:
            for op, args in ((GATE, (t%p, t//(2*q))), (COUNT, (p, q, t))):
                out, steps = reduce_both(app(op, *map(numeral, args), "f", "x"), 500000)
                peak = max(peak, steps)
                calls += 1
                assert number(out) == half_count(p, q, t) == ways[t//2]
            t //= 2
    print("GATE, COUNT leaves", leaves(GATE), leaves(COUNT), "SK calls", calls, "peak", peak)


if __name__ == "__main__":
    audit_gaps()
    audit_family()
    audit_sk()
