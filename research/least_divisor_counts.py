"""Least integers with a prescribed divisor count, and an SK stream for prime-power counts."""
from collections import deque
from itertools import product
from math import isqrt, prod

from analyze import fmt
from circle_order import LE
from clock_bit import abstract
from consecutive_runs import PAIR
from degree_lists import IS_ZERO
from factorial_marks import SCAN
from forward_steps import RIGHT
from natural_numbers import B, I, K, NEXT, TWO, app, numeral
from number_division import DIV
from number_steps import P
from partitions import CONS, NIL, convert, partitions
from pascal_lcm import read

# The two ordered inputs are the remaining primes and the p-th powers of
# the stream already being produced. Its initial head 2 breaks the cycle.
price = "p", ("t", K)
fresh = app(PAIR, "v", app("g", "g", "p", (NEXT, "v"), "t"))
upgrade = app(PAIR, price, app("g", "g", "p", "v", ("t", RIGHT)))
choose = abstract("v", app(LE, "v", price, fresh, upgrade))
MERGE = abstract("gpqt", app(SCAN, SCAN, choose, "q"))
SEED = abstract("gp", app(PAIR, TWO, app(MERGE, MERGE, "p", numeral(3), app("g", "g", "p"))))
OFFERS = SEED, SEED

# The caller chooses how to consume the same prefix, including the empty one.
TAKE_STEP = abstract("hgt", ("t", abstract("xu", app("h", "x", ("g", "u")))))
USE = abstract("pnhz", app("n", (TAKE_STEP, "h"), (K, "z"), (OFFERS, "p")))
PREFIX = abstract("pn", app(USE, "p", "n", CONS, NIL))
MINIMUM = abstract("pn", ((P, "p"), app(USE, "p", "n", B, I)))


# Fold all multiplicative partitions. A width j on prime q uses exponent j-1.
# Descending widths visit one representative of every exponent ordering.
SMALLER = abstract("xy", app(LE, "x", "y", "x", "y"))
rest = "t", (NEXT, "j")
cost = (P, "j"), "q"
next_q = app(SCAN, SCAN, I, (NEXT, "q"))
extend = app("g", "g", "u", "j", app(B, "v", cost), next_q, "h", rest)
on_division = abstract("ub", app(IS_ZERO, "b", extend, rest))
TRY = abstract("grvqhtj", app(DIV, "r", "j", on_division))
width = app(SMALLER, "r", "c")
scan_widths = app((P, width), app(TRY, "g", "r", "v", "q", "h"), (K, "z"), TWO)
SEARCH = abstract("grcvqhz", app(IS_ZERO, (P, "r"), app("h", "v", "z"), scan_widths))
EACH = abstract("dhz", app(SEARCH, SEARCH, "d", "d", I, TWO, "h", "z"))
# For d=1, Church zero applied to TWO still behaves as the numeral one.
LEAST = abstract("d", app(EACH, "d", SMALLER, ((P, "d"), TWO)))


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def next_prime(p):
    q = p + 1
    while not prime(q):
        q += 1
    return q


def factor_shapes(d, lower=2):
    """All nonincreasing multiplicative partitions, with 1 encoded by the empty tuple."""
    if d == 1:
        yield ()
        return
    if d >= lower:
        yield (d,)
    for small in range(lower, isqrt(d) + 1):
        if d % small:
            continue
        # Take the smallest factor last, by growing the suffix towards the left.
        for head in factor_shapes(d // small, small):
            yield head + (small,)


def canonical(shape):
    value, q = 1, 2
    for width in shape:
        value *= q ** (width - 1)
        q = next_prime(q)
    return value


def least(d):
    if d < 1:
        raise ValueError("the divisor count must be positive")
    return min((canonical(s), s) for s in factor_shapes(d))


def offers(p, k):
    """Merge disjoint prime-power chains with only their first unused entries."""
    if not prime(p) or k < 0:
        raise ValueError("expected a prime and a nonnegative prefix length")
    q, pending, selected = 2, deque(), []
    for _ in range(k):
        if pending and pending[0] < q:
            x = pending.popleft()
        else:
            x = q
            q = next_prime(q)
        selected.append(x)
        pending.append(x ** p)
    return selected


def build():
    return {name: fmt(term).upper() for name, term in
            (("prefix", PREFIX), ("minimum", MINIMUM), ("each", EACH), ("least", LEAST))}


def audit():
    limit = 720720
    counts = [0] * (limit + 1)
    for step in range(1, limit + 1):
        for n in range(step, limit + 1, step):
            counts[n] += 1
    first = {}
    for n in range(1, limit + 1):
        first.setdefault(counts[n], n)
    minima = {}
    for d in range(1, 241):
        value, shape = least(d)
        minima[d] = value
        assert prod(shape) == d and tuple(sorted(shape, reverse=True)) == shape
        assert (value if value <= limit else None) == first.get(d)
    assert least(8) == (24, (4, 2))
    assert least(12) == (60, (3, 2, 2))
    # A general divisibility claim would require each smaller optimum to divide
    # the next. Check every one-prime enlargement up to this output count.
    failures = [(d // p, p, d) for d in minima for p in range(2, d + 1)
                if prime(p) and d % p == 0 and minima[d] % minima[d // p]]
    assert failures == [(80, 3, 240)]
    assert first[80] == 15120 and first[240] == 720720
    for p in (2, 3, 5, 7):
        for k in range(9):
            # Multiplicative partitions of p^k correspond to additive partitions of k.
            reference = min(canonical(tuple(p ** j for j in reversed(parts))) for parts in partitions(k))
            assert prod(offers(p, k)) ** (p - 1) == reference
    certificates = 0
    for p in (2, 3):
        for heights in product(range(4), repeat=4):
            # A height of zero leaves that prime unused; the next outside prime is 11.
            qs = (2, 3, 5, 7)
            used = [q ** (p ** (h - 1)) for q, h in zip(qs, heights) if h]
            missing = min(11, *(q ** (p ** h) for q, h in zip(qs, heights)))
            value = prod(q ** (p ** h - 1) for q, h in zip(qs, heights))
            assert (max(used, default=1) < missing) == (value == prod(offers(p, sum(heights))) ** (p - 1))
            certificates += 1
    general_steps = []
    for d in range(1, 10):
        n = numeral(d)
        values, steps = convert(app(EACH, n, CONS, NIL))
        assert sorted(values) == sorted(canonical(s) for s in factor_shapes(d))
        general_steps.append(steps)
        smallest, steps = read((LEAST, n))
        assert smallest == minima[d]
        general_steps.append(steps)
    prefix_steps, numeral_steps = [], []
    for p, stop in ((2, 6), (3, 5), (5, 3)):
        for k in range(stop + 1):
            selected, steps = convert(app(PREFIX, numeral(p), numeral(k)))
            assert list(selected) == offers(p, k)
            prefix_steps.append(steps)
            expected = prod(selected) ** (p - 1)
            if expected <= 120:
                value, steps = read(app(MINIMUM, numeral(p), numeral(k)))
                assert value == expected
                numeral_steps.append(steps)
    print("Direct divisor sieve through", limit, "compared with 240 exact minima")
    print("First mixed failure:", failures, "; local exchange certificates:", certificates)
    print("SK general observations and maximum steps:", len(general_steps), max(general_steps))
    print("36 prime-power minima compared with all exponent partitions")
    print("SK stream prefixes and maximum steps:", len(prefix_steps), max(prefix_steps))
    print("SK whole numerals and maximum steps:", len(numeral_steps), max(numeral_steps))


if __name__ == "__main__":
    audit()
