"""Parking functions: a street as a queue action and a reversible circular code."""
from collections import Counter
from itertools import product
from math import comb

from analyze import fmt
from chip_path import VACANT
from circle_order import LE
from clock_bit import abstract
from consecutive_runs import PAIR
from divisor_levels import SUB
from factorial_marks import vector
from natural_numbers import I, K, NEXT, PLUS, app, numeral
from number_division import RIGHT
from number_steps import P, ZERO
from partitions import CONS, FOLD, NIL, convert, number, reduce_both
from prufer_trees import COUNT, DEGREE


# h is the number of cars preferring this slot; q arrive from the left.
GATE = abstract("hq", (P, app(PLUS, "h", "q")))
PASS = abstract("hfq", ("f", app(GATE, "h", "q")))
FLOW = app(FOLD, PASS, I)
RECORD = abstract("nf", app(PAIR, app(SUB, app(PLUS, "n", ("f", ZERO)), ("f", "n")), ("f", ZERO)))
ACTION = abstract("pq", ("p", abstract("ab", app(PLUS, "b", app(SUB, "q", "a")))))
joined = app(PAIR, app(PLUS, "a", app(SUB, "c", "b")), app(PLUS, "d", app(SUB, "b", "c")))
JOIN = abstract("uv", ("u", abstract("ab", ("v", abstract("cd", joined)))))


# Scan from left to right, retaining the index of the last still-empty slot.
AVAIL = abstract("fjtu", app("f", (NEXT, "j"), app("u", (K, "t"), "j"), (P, "u")))
TRACK = abstract("hfjtq", app(AVAIL, "f", "j", "t", app(PLUS, "q", "h")))
FINISH = abstract("jtq", "t")
HOLE = abstract("v", app(FOLD, TRACK, FINISH, "v", ZERO, ZERO, ZERO))

MAP = abstract("fv", app(FOLD, abstract("xt", app(CONS, ("f", "x"), "t")), NIL, "v"))
HIST = abstract("pv", app(MAP, abstract("j", app(COUNT, "j", "p")), "v"))
DIFF = abstract("mxy", app(LE, "y", "x", app(SUB, "x", "y"), app(PLUS, "x", app(SUB, "m", "y"))))
SHIFT = abstract("my", (MAP, abstract("x", app(DIFF, "m", "x", "y"))))
CODE = abstract("mp", app("p", abstract("xt", app(SHIFT, "m", "x", "t")), NIL))
# On a circle of size n+1 label zero is the extra space.
SITES = abstract("n", app(CONS, ZERO, (VACANT, "n")))
RESTORE = abstract("nvp", app(SHIFT, (NEXT, "n"), (HOLE, app(HIST, "p", "v")), "p"))
DECODE = abstract("nu", app(RESTORE, "n", (SITES, "n"), app(CONS, ZERO, "u")))


def linear(n, prefs):
    """Literal arrival-order simulation. Return occupied slots and rejected cars."""
    occupied = set()
    lost = 0
    for x in prefs:
        while x <= n and x in occupied:
            x += 1
        if x <= n:
            occupied.add(x)
        else:
            lost += 1
    return occupied, lost


def scan(counts, incoming=0):
    """Return zero-based vacancy indices and the queue leaving the segment."""
    holes = []
    for j, h in enumerate(counts):
        incoming += h
        if incoming:
            incoming -= 1
        else:
            holes.append(j)
    return holes, incoming


def summary(counts):
    prefix = low = 0
    for h in counts:
        prefix += h - 1
        low = min(low, prefix)
    return -low, prefix - low


def join(first, second):
    a, b = first
    c, d = second
    return a + max(0, c - b), d + max(0, b - c)


def circle_hole(m, prefs):
    """Park m - 1 cars on m circle sites and read the one unused site."""
    used = set()
    for j in prefs:
        while j in used:
            j = (j + 1) % m
        used.add(j)
    hole, = set(range(m)) - used
    return hole


def decode(n, digits):
    base = (0, *digits)
    hist = [base.count(j) for j in range(n + 1)]
    holes, _ = scan(hist)
    return tuple((x - holes[-1]) % (n + 1) for x in base)


def code(prefs):
    m = len(prefs) + 1
    return tuple((x - prefs[0]) % m for x in prefs[1:])


def audit():
    words = blocks = codes = 0
    for n in range(1, 7):
        for m in range(n + 1):
            success = 0
            for prefs in product(range(1, n + 1), repeat=m):
                hist = [prefs.count(j) for j in range(1, n + 1)]
                holes, b = scan(hist)
                filled, losses = linear(n, prefs)
                assert b == losses and set(holes) == {j - 1 for j in range(1, n + 1) if j not in filled}
                assert summary(hist) == (len(holes), b)
                assert b == max(sum(hist[j:]) - (n - j) for j in range(n + 1))
                ordered = sorted(prefs)
                assert (b == 0) == all(x <= n - m + i for i, x in enumerate(ordered, 1))
                success += (b == 0)
                words += 1
            expected = (n + 1 - m) * (n + 1)**(m - 1) if m else 1
            assert success == expected
    for n in range(7):
        for hist in product(range(4), repeat=n):
            a, b = summary(hist)
            for q in range(n + 3):
                assert scan(hist, q)[1] == b + max(0, q - a)
            for cut in range(n + 1):
                assert join(summary(hist[:cut]), summary(hist[cut:])) == (a, b)
            if sum(hist) == n:
                assert a == b
                prefix = [0]
                for h in hist:
                    prefix.append(prefix[-1] + h - 1)
                for j in range(n):
                    assert summary(hist[j:] + hist[:j])[1] == prefix[j] - min(prefix)
            blocks += 1
    for n in range(1, 7):
        valid = set()
        first_group = Counter()
        for digits in product(range(n + 1), repeat=n - 1):
            p = decode(n, digits)
            root = (0, *digits)
            assert code(p) == digits and linear(n, p)[1] == 0 and all(1 <= x <= n for x in p)
            assert (-p[0]) % (n + 1) == circle_hole(n + 1, root)
            first_group[p.count(p[0])] += 1
            valid.add(p)
            codes += 1
        assert len(valid) == (n + 1)**(n - 1)
        assert all(first_group[r] == comb(n - 1, r - 1) * n**(n - r) for r in range(1, n + 1))
    print("Arrival words / transfer profiles / reversible circular codes:", words, blocks, codes)


def sk_list(xs):
    return vector([numeral(x) for x in xs])


def audit_sk():
    costs = []

    def read(term, want):
        actual, steps = reduce_both(app(term, "f", "x"))
        assert number(actual) == want
        costs.append(steps)

    def unpack(term, want):
        actual, steps = convert(term)
        assert actual == tuple(want)
        costs.append(steps)

    for hist in [(), (0,), (3,), (0, 2), (2, 0), (0, 3, 0), (2, 0, 0), (0, 0, 3), (2, 0, 1, 0)]:
        n = len(hist)
        a, b = summary(hist)
        flow = FLOW, sk_list(hist)
        record = app(RECORD, numeral(n), flow)
        read((record, K), a)
        read((record, RIGHT), b)
        for q in range(n + 2):
            expected = b + max(0, q - a)
            read((flow, numeral(q)), expected)
            read(app(ACTION, app(PAIR, numeral(a), numeral(b)), numeral(q)), expected)
    for a, b, c, d in product(range(3), repeat=4):
        joined = app(JOIN, app(PAIR, numeral(a), numeral(b)), app(PAIR, numeral(c), numeral(d)))
        for side, v in zip((K, RIGHT), join((a, b), (c, d))):
            read((joined, side), v)
    for n in range(1, 4):
        for digits in product(range(n + 1), repeat=n - 1):
            p = decode(n, digits)
            root = (0, *digits)
            hist = [root.count(j) for j in range(n + 1)]
            unpack(app(HIST, sk_list(root), (SITES, numeral(n))), hist)
            vacancy = circle_hole(n + 1, root)
            read((HOLE, sk_list(hist)), vacancy)
            unpack(app(CODE, numeral(n + 1), sk_list(p)), digits)
            unpack(app(SHIFT, numeral(n + 1), numeral(vacancy), sk_list(root)), p)
            unpack(app(DECODE, numeral(n), sk_list(digits)), p)
            read(app(DEGREE, ZERO, app(CODE, numeral(n + 1), sk_list(p))), p.count(p[0]))
    print("Two-reducer observations / peak steps:", len(costs), max(costs))


def build():
    terms = dict(flow=FLOW, hist=HIST, code=CODE, decode=DECODE)
    return {key: fmt(term).upper() for key, term in terms.items()}


if __name__ == "__main__":
    audit()
    audit_sk()
