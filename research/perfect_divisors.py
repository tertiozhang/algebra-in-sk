"""Even perfect numbers and the exact equalities among subsets of their proper divisors."""
from collections import Counter, defaultdict
from itertools import combinations
from math import isqrt

from analyze import fmt
from circle_order import DOUBLE, LE
from clock_bit import abstract
from factorial_marks import PRIME
from harmonic import HALF
from inverse_sigma import NONE, SOME
from natural_numbers import B, I, K, NEXT, TWO, app, numeral
from number_division import DIV, RIGHT
from number_steps import P, ZERO
from partitions import CONS, NIL, convert, number, reduce_both
from strong_divisibility import EQUAL


# Split positive n as h * u, h a power of two, u odd, and call c h u.
split_branch = abstract("vr", app("r", (K, app("c", "h", "n")),
                                     app("g", "g", "v", (DOUBLE, "h"), "c")))
SPLIT = abstract("gnhc", app(DIV, "n", TWO, split_branch))
OPEN = abstract("ncz", app("n", (K, app(SPLIT, SPLIT, "n", I, "c")), "z"))
MATE = abstract("h", (P, (DOUBLE, "h")))
checked = app(PRIME, "q", (SOME, "v"), NONE)
GATE = abstract("hqv", app(LE, TWO, "h", app(EQUAL, "q", (MATE, "h"), checked, NONE), NONE))
BACK = abstract("n", app(OPEN, "n", abstract("hq", app(GATE, "h", "q", "q")), NONE))
FROM_SCALE = abstract("qh", app(GATE, "h", "q", app(B, "h", "q")))
BUILD = abstract("q", app(OPEN, (NEXT, "q"), abstract("hu", app(FROM_SCALE, "q", (HALF, "h"))), NONE))

# A consumer f receives the sum a from the small row and the coefficient b
# from the q-row. It can count a witness or read its two coordinates.
EXTRA = abstract("qfzbr", app("r", (K, "z"), app("b", (K, app("f", "q", (P, "b"), "z")), "z")))
CHOOSE = abstract("hfbrz", app(LE, (NEXT, "b"), "h", app("f", "r", "b", "z"), "z"))
finish = abstract("br", app(LE, "b", "h", app(CHOOSE, "h", "f", "b", "r",
                         app(EXTRA, "q", "f", "z", "b", "r")), "z"))
ASK = abstract("hqxfz", app(DIV, "x", "q", finish))
TICK = abstract("abt", (NEXT, "t"))
WAYS = abstract("hqx", app(ASK, "h", "q", "x", TICK, ZERO))
LOW = abstract("abt", app(CONS, "a", "t"))
HIGH = abstract("abt", app(CONS, "b", "t"))

# The remainder in {0,1} either skips the current card or prepends it.
tail = app("g", "g", "u", (DOUBLE, "x"), "z")
mask_branch = abstract("ur", app("r", (CONS, "x"), tail))
MASK_STEP = abstract("gmxz", app("m", (K, app(DIV, "m", TWO, mask_branch)), "z"))
MASK = MASK_STEP, MASK_STEP
CARDS = abstract("qab", app(MASK, "a", I, app(MASK, "b", "q", NIL)))
EXCHANGE = abstract("quc", app("c", app(B, "q", "u"), app(CARDS, "q", "q", (P, "u"))))
RULE = abstract("qt", app(EXCHANGE, "q", app("t", DOUBLE, I)))


def prime(q):
    return q >= 2 and all(q % d for d in range(2, isqrt(q) + 1))


def decode(n):
    if n < 2 or n % 2:
        return None
    h = n & -n
    q = n // h
    return q if q == 2 * h - 1 and prime(q) else None


def build_number(q):
    h, rem = divmod(q + 1, 2)
    if rem or h < 2 or h & (h - 1) or not prime(q):
        return None
    return h * q


def solutions(h, q, target):
    b, r = divmod(target, q)
    result = [(r, b)] if b < h else []
    if not r and 1 <= b <= h:
        result.append((q, b - 1))
    return result


def selected(q, a, b):
    return tuple(scale * (1 << i) for scale, mask in ((1, a), (q, b))
                 for i in range(mask.bit_length()) if mask & (1 << i))


def audit():
    limit = 100_000
    sums = [0] * (limit + 1)
    for d in range(1, limit // 2 + 1):
        for n in range(2 * d, limit + 1, d):
            sums[n] += d
    found = []
    for n in range(2, limit + 1, 2):
        q = decode(n)
        assert (q is not None) == (n == sums[n])
        if q is not None:
            assert build_number(q) == n
            found.append(n)
    for q in range(1, 2001):
        n = build_number(q)
        if n is not None:
            assert decode(n) == q
    assert found == [6, 28, 496, 8128]
    assert not prime(2**11 - 1) and 2**11 - 1 == 23 * 89

    targets = subsets = exchanges = 0
    for n in found:
        q = decode(n)
        h = n // q
        deck = tuple(d for d in range(1, n) if n % d == 0)
        by_sum = defaultdict(set)
        for k in range(len(deck) + 1):
            for subset in combinations(deck, k):
                by_sum[sum(subset)].add(subset)
                subsets += 1
        primitive = Counter()
        for x in range(n + 2):
            answers = solutions(h, q, x)
            assert {selected(q, a, b) for a, b in answers} == by_sum.get(x, set())
            if len(answers) == 2:
                first, second = [set(selected(q, a, b)) for a, b in answers]
                single, = first - second
                primitive[single, tuple(sorted(second - first))] += 1
            targets += 1
        assert len(primitive) == h.bit_length() - 1
        for t in range(h.bit_length() - 1):
            scale = 2**t
            assert primitive[q * scale, selected(q, q, scale - 1)] == h // (2 * scale)
            exchanges += 1
    print("Even inputs, perfect values, subsets, targets, exchange types:", limit // 2, found, subsets, targets, exchanges)


def audit_sk():
    costs = []

    def read(term, expected):
        out, cost = reduce_both(app(term, "f", "x"))
        assert number(out) == expected
        costs.append(cost)

    def optional(term, expected):
        handler = abstract("v", ("hit", app("v", "f", "x")))
        out, cost = reduce_both(app(term, handler, "none"))
        if expected is None:
            assert out == "none"
        else:
            assert out[0] == "hit" and number(out[1]) == expected
        costs.append(cost)

    for n in range(31):
        optional((BACK, numeral(n)), decode(n))
    for q in range(17):
        optional((BUILD, numeral(q)), build_number(q))
    optional((BUILD, numeral(31)), 496)
    optional((BACK, app(B, numeral(16), numeral(31))), 31)
    optional((BACK, numeral(120)), None)
    optional(app((BUILD, numeral(7)), BACK, NONE), 7)
    for n in (6, 28):
        q = decode(n)
        h = n // q
        for x in range(n + 2):
            coords = solutions(h, q, x)
            query = app(ASK, numeral(h), numeral(q), numeral(x))
            read(app(WAYS, numeral(h), numeral(q), numeral(x)), len(coords))
            for axis, handler in enumerate((LOW, HIGH)):
                out, cost = convert(app(query, handler, NIL))
                assert out == tuple(pair[axis] for pair in coords)
                costs.append(cost)
            for a, b in coords:
                out, cost = convert(app(CARDS, numeral(q), numeral(a), numeral(b)))
                assert out == selected(q, a, b)
                costs.append(cost)
    for q in (3, 7, 31):
        a = ((q + 1) // 2).bit_length() - 1
        for t in range(a):
            rule = app(RULE, numeral(q), numeral(t))
            read((rule, K), q * 2**t)
            out, cost = convert((rule, RIGHT))
            assert out == selected(q, q, 2**t - 1)
            costs.append(cost)
    print("Two-reducer observations and peak steps:", len(costs), max(costs))


def build():
    terms = dict(back=BACK, build=BUILD, ask=ASK, low=LOW, high=HIGH, cards=CARDS, rule=RULE)
    return {name: fmt(term).upper() for name, term in terms.items()}


if __name__ == "__main__":
    audit()
    audit_sk()
