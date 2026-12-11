"""Factorial zero counts for integer bases >= 2, prime p and nonnegative indices."""
from collections import Counter
from math import factorial

from analyze import fmt
from circle_order import LE
from clock_bit import abstract
from consecutive_runs import PAIR
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_division import DIV, RIGHT
from number_steps import ZERO
from partitions import CONS, FOLD, NIL, convert, number, reduce_both
from prufer_trees import QUOT
from strong_divisibility import EQUAL


# The descending weights are the base-p repunits 1, p+1, p*(p+1)+1, ...
extend = app("g", "g", "p", "t", (NEXT, app(B, "p", "w")), app(CONS, "w", "l"))
CLIMB = abstract("gptwl", app(LE, "w", "t", extend, "l"))
PLACES = abstract("pt", app(CLIMB, CLIMB, "p", "t", I, NIL))

# Read each quotient as a base-p digit, including the exceptional digit p.
accept = abstract("qd", app("h", "q", ("f", "d")))
STEP = abstract("hwfr", app(DIV, "r", "w", accept))
READ = abstract("pthe", app(FOLD, (STEP, "h"), (K, "e"), app(PLACES, "p", "t"), "t"))
DIGITS = abstract("pt", app(READ, "p", "t", CONS, NIL))
HORNER = abstract("pdfm", ("f", app(PLUS, app(B, "p", "m"), "d")))
BLOCK = abstract("pt", app(READ, "p", "t", (HORNER, "p"), I, ZERO))
FIRST = abstract("pt", app(B, "p", app(BLOCK, "p", "t")))

AXIS = abstract("pat", app(FIRST, "p", app(B, "a", "t")))
MAXIMUM = abstract("xy", app(LE, "x", "y", "y", "x"))
MINIMUM = abstract("xy", app(LE, "x", "y", "x", "y"))
POINT = abstract("hfgt", app("h", ("f", "t"), ("g", "t")))
MERGE = POINT, MAXIMUM
BASE = app(FOLD, MERGE, (K, ZERO))
BAND = abstract("ft", app(PAIR, ("f", "t"), ("f", (NEXT, "t"))))

quotient = abstract("qr", app("q", (K, app(PLUS, "q", app("g", "g", "p", "q"))), ZERO))
VALUE_STEP = abstract("gpn", app(DIV, "n", "p", quotient))
VALUE = VALUE_STEP, VALUE_STEP
SUPPLY = abstract("pan", app(QUOT, app(VALUE, "p", "n"), "a"))
ZEROS = app(FOLD, (POINT, MINIMUM), I)
MATCH = abstract("pf", app(EQUAL, ("f", I), "p"))


def factors(base):
    parts = []
    d = 2
    while d * d <= base:
        a = 0
        while base % d == 0:
            base //= d
            a += 1
        if a:
            parts.append((d, a))
        d += 1
    if base > 1:
        parts.append((base, 1))
    return parts


def valuation(p, n):
    total = 0
    while n:
        n //= p
        total += n
    return total


def greedy(p, target):
    """Return (first factorial index, descending quotient digits)."""
    weight = 1
    weights = []
    while weight <= target:
        weights.append(weight)
        weight = p * weight + 1
    digits = []
    block = 0
    residual = target
    for weight in reversed(weights):
        digit, residual = divmod(residual, weight)
        digits.append(digit)
        block = p * block + digit
    return p * block, digits


def threshold(axes, target):
    return max(greedy(p, a * target)[0] for p, a in axes)


def literal_zeros(base, n):
    value = factorial(n)
    count = 0
    while value % base == 0:
        value //= base
        count += 1
    return count


def audit():
    endpoints = intervals = spectra = 0
    for p in (2, 3, 5, 7, 11, 13):
        for target in range(1501):
            n, digits = greedy(p, target)
            hit = valuation(p, n)
            assert hit >= target and (n == 0 or valuation(p, n - 1) < target)
            assert all(0 <= d <= p for d in digits)
            assert (p not in digits) == (hit == target)
            if p in digits:
                i = digits.index(p)
                assert all(d == 0 for d in digits[i + 1:])
                assert target - valuation(p, n - 1) == len(digits) - i
            endpoints += 1
        for depth in range(1, 5):
            block_count = p**depth
            counts = Counter(valuation(p, p * m) - valuation(p, p * (m - 1)) - 1
                             for m in range(1, block_count + 1))
            assert counts[depth] == 1
            for j in range(depth):
                assert counts[j] == (p - 1) * p**(depth - j - 1)
            assert sum(counts.values()) == block_count
            spectra += 1
    for base in range(2, 41):
        axes = factors(base)
        observed = [literal_zeros(base, n) for n in range(241)]
        assert observed == [min(valuation(p, n) // a for p, a in axes) for n in range(241)]
        for t in range(observed[-1]):
            left, right = threshold(axes, t), threshold(axes, t + 1)
            assert list(range(left, right)) == [n for n, count in enumerate(observed) if count == t]
            intervals += 1
        for h in range(1, 5):
            n = base**h
            before, after = [min(valuation(p, m) // a for p, a in axes) for m in (n - 1, n)]
            assert after - before == h
    classes = 0
    for p in (2, 3, 5, 7):
        cofactor = factorial(p - 1)
        predicted = {p * d for d in range(1, cofactor + 1) if cofactor % d == 0}
        actual = {b for b in range(2, factorial(p) + 1) if threshold(factors(b), 1) == p}
        assert actual == predicted
        for base in predicted:
            assert all(literal_zeros(base, n) == valuation(p, n) for n in range(101))
        classes += len(predicted)
    assert (literal_zeros(4, 6), literal_zeros(8, 6)) == (2, 1)
    print("Prime thresholds, complete base/target fibers, gap histograms:", endpoints, intervals, spectra)
    print("Prime-equivalent bases through p=7:", classes)


def audit_sk():
    costs = []

    def read(term, expected):
        result, cost = reduce_both(app(term, "f", "x"))
        assert number(result) == expected, expected
        costs.append(cost)

    for p in (2, 3, 5):
        prime = numeral(p)
        for t in range(16):
            n, digits = greedy(p, t)
            target = numeral(t)
            read(app(FIRST, prime, target), n)
            out, cost = convert(app(DIGITS, prime, target))
            assert out == tuple(digits)
            costs.append(cost)
        for n in (0, 1, p, 2 * p, p * p):
            read(app(VALUE, prime, numeral(n)), valuation(p, n))
    for base, t in [(2, 0), (4, 1), (6, 1), (10, 5), (12, 3), (120, 1)]:
        axes = factors(base)
        ops = supplies = NIL
        for p, a in reversed(axes):
            ops = app(CONS, app(AXIS, numeral(p), numeral(a)), ops)
            supplies = app(CONS, app(SUPPLY, numeral(p), numeral(a)), supplies)
        first = BASE, ops
        result = app(BAND, first, numeral(t))
        read(app(MATCH, numeral(5), first, I, ZERO), int(factorial(5) % base == 0 and factorial(4) % base != 0))
        for n in (0, 4, 5, 8, 9):
            read(app(ZEROS, supplies, numeral(n)), literal_zeros(base, n))
        for selector, target in [(K, t), (RIGHT, t + 1)]:
            read((result, selector), threshold(axes, target))
    for p, t, expected in [(2, 7, (7, 3, 1)), (5, 5, (1,)), (5, 6, (6, 1))]:
        weights, cost = convert(app(PLACES, numeral(p), numeral(t)))
        assert weights == expected
        costs.append(cost)
    print("Two-reducer readings and peak steps:", len(costs), max(costs))


def build():
    terms = dict(axis=AXIS, digits=DIGITS, supply=SUPPLY, maximum=MAXIMUM, minimum=MINIMUM)
    return {name: fmt(term).upper() for name, term in terms.items()}


if __name__ == "__main__":
    audit()
    audit_sk()
