"""Query a Pascal row's LCM by prime and unrank all positions attaining each exponent."""
from itertools import product
from math import comb, isqrt, lcm, prod

from analyze import fmt
from circle_order import LE
from clock_bit import abstract
from degree_lists import IS_ZERO
from divisor_levels import SUB
from factorial_marks import PRIME
from kummer_blocks import order
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_division import DIV
from number_steps import ZERO
from partitions import CONS, NIL, convert, number, reduce_both

# The low digits of n+1 supply lower bounds. The leading digit supplies
# a strict upper bound. Hand each digit to the caller's operations.
descend = app("l", "d", app("g", "g", "p", "q", "t", "l"))
split = abstract("qd", app(IS_ZERO, "q", ("t", "d"), descend))
WALK = abstract("gpmtl", app(DIV, "m", "p", split))
BOX = abstract("pn", app(WALK, WALK, "p", (NEXT, "n")))

# b records whether any lower digit of n+1 has been nonzero.
active = app("d", (K, K), "b")
ADVANCE = abstract("dfb", app(active, (NEXT, ("f", K)), ("f", ZERO)))
ROW = abstract("np", app(BOX, "p", "n", (K, (K, ZERO)), ADVANCE, ZERO))
# Each occurrence of a prime applies the caller's action once.
later = "f", (NEXT, "d")
factor_step = abstract("fd", app(PRIME, "d", app("h", "d", ("y", "d"), later), later))
FOLD_PRIMES = abstract("nhyz", app("n", factor_step, (K, "z"), numeral(2)))
FACTORS = abstract("n", app(FOLD_PRIMES, "n", (ROW, "n"), CONS, NIL))
SCALE = abstract("dt", app(B, "t", "d"))
VALUE = abstract("n", app(FOLD_PRIMES, "n", (ROW, "n"), SCALE, I))

WIDTH = abstract("pdt", app(B, app(SUB, "p", "d"), "t"))
COUNT = abstract("pn", app(BOX, "p", "n", I, (WIDTH, "p")))

# Read a zero-based rank. Success passes the index to y, exhaustion selects z.
TOP = abstract("djyz", app(LE, (NEXT, "j"), "d", ("y", "j"), "z"))
attach = abstract("u", ("y", app(PLUS, app(B, "p", "u"), app(PLUS, "d", "r"))))
unrank = abstract("qr", app("h", "q", attach, "z"))
LOW = abstract("pdhjyz", app(DIV, "j", app(SUB, "p", "d"), unrank))
PICK = abstract("pn", app(BOX, "p", "n", TOP, (LOW, "p")))


def read(term):
    out, steps = reduce_both(app(term, "f", "x"))
    return number(out), steps


def selected(p, n, j):
    emit = abstract("u", ("index", app("u", "f", "x")))
    out, steps = reduce_both(app(PICK, numeral(p), numeral(n), numeral(j), emit, "end"))
    if out == "end":
        return None, steps
    tag, value = out
    assert tag == "index"
    return number(value), steps


def bounds(n, p):
    """Digit intervals, lowest first; each range has an exclusive upper bound."""
    m = n + 1
    limits = []
    while m >= p:
        m, d = divmod(m, p)
        limits.append((d, p))
    limits.append((0, m))
    return limits


def indices(limits, p):
    # Most significant choices change slowest, giving increasing indices.
    for digits in product(*(range(a, b) for a, b in reversed(limits))):
        value = 0
        for digit in digits:
            value = p * value + digit
        yield value


def primes(limit):
    return [p for p in range(2, limit + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def build():
    return {name: fmt(term).upper() for name, term in
            (("row", ROW), ("count", COUNT), ("pick", PICK), ("factors", FACTORS))}


def audit():
    entries = profiles = 0
    test_primes = primes(128)
    for n in range(128):
        row = [comb(n, k) for k in range(n + 1)]
        common = lcm(*row)
        assert common * (n + 1) == lcm(*range(1, n + 2))
        reconstructed = 1
        for p in test_primes:
            limits = bounds(n, p)
            exponent = len(limits) - 1 - order(n + 1, p)
            peak = tuple(indices(limits, p))
            values = [order(c, p) for c in row]
            assert max(values) == exponent
            assert peak == tuple(k for k, v in enumerate(values) if v == exponent)
            assert len(peak) == prod(b - a for a, b in limits)
            place = p ** (len(limits) - 1)
            span, r = divmod(n + 1, place)
            column = tuple(k for k in range(span * place) if comb(k, r) % p)
            assert peak == column
            reconstructed *= p ** exponent
            profiles += 1
            entries += len(row)
        assert reconstructed == common
    costs = []
    queries = 0
    for n, p in ((0, 2), (1, 2), (2, 5), (4, 2), (5, 2), (7, 2),
                 (8, 2), (8, 3), (8, 5), (8, 7), (11, 3), (14, 3)):
        limits = bounds(n, p)
        peaks = tuple(indices(limits, p))
        for term, expected in ((app(ROW, numeral(n), numeral(p)), len(limits) - 1 - order(n + 1, p)),
                               (app(COUNT, numeral(p), numeral(n)), len(peaks))):
            value, steps = read(term)
            assert value == expected
            costs.append(steps)
        for j, expected in enumerate((*peaks, None)):
            actual, steps = selected(p, n, j)
            assert actual == expected
            costs.append(steps)
            queries += 1
    factor_costs = []
    for n in (*range(10), 11, 14, 17, 20):
        factors, steps = convert((FACTORS, numeral(n)))
        assert tuple(sorted(factors)) == factors and all(p in test_primes for p in factors)
        assert prod(factors) == lcm(*range(1, n + 2)) // (n + 1)
        factor_costs.append(steps)
    numeric_costs = []
    for n in range(10):
        value, steps = read((VALUE, numeral(n)))
        assert value == lcm(*(comb(n, k) for k in range(n + 1)))
        numeric_costs.append(steps)
    print("SK factorizations and peak steps:", len(factor_costs), max(factor_costs))
    print("SK full numerals and peak steps:", len(numeric_costs), max(numeric_costs))
    print("Host prime profiles and coefficient valuations:", profiles, entries)
    print("SK observations, including ranked selections, and maximum steps:", len(costs), queries, max(costs))


if __name__ == "__main__":
    audit()
