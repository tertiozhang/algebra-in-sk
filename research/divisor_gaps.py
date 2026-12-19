"""Largest gap between divisor sums and simultaneous optimal repairs."""
from itertools import combinations_with_replacement

from analyze import fmt
from clock_bit import abstract, app, leaves
from lamp_matching import CONS, NO, listing
from natural_numbers import NEXT, PLUS, numeral
from number_choice import V6, choose
from partitions import number
from sk_engine import reduce_both
from unit_fractions import divisors

ZERO = numeral(0)
OLD = abstract("abxyf", app("f", "a", "b"))
NEW = abstract("abxyf", app("f", "x", "y"))
compare = choose(V6, app(PLUS, "d", "a"), app(PLUS, "u", "b"), OLD, OLD, NEW)
STEP = abstract("dguab", app(compare, "a", "b", "u", "d", ("g", app(PLUS, "u", "d"))))
DONE = abstract("uabh", app("h", "a", "b"))
GAP = abstract("l", app("l", STEP, DONE, ZERO, ZERO, ZERO))
READ = abstract("hfxab", app("h", app("a", "f", "x"), app("b", "f", "x")))
LIMIT = 500000


def deck(n):
    return [1] + divisors(n)


def sk_gap(row):
    t = app(GAP, listing([numeral(x) for x in row]), app(READ, "pair", "f", "x"))
    ((tag, a), b), steps = reduce_both(t, LIMIT)
    assert tag == "pair"
    return (number(a), number(b)), steps


CASES = (9, 15, 25, 66, 70, 105, 1734, 5530)


def widest(row):
    left = right = s = 0
    for d in row:
        if d-s > right-left:
            left, right = s, d
        s += d
    return left, right


def repair(row, span=1):
    """Free positive integer supplements, repetitions allowed. Sorted original row."""
    assert span >= 1
    a, b = widest(row)
    remaining = max(0, b-a-span)
    added = []
    s = 0
    for d in row:
        while d > s+span:
            p = min(s+span, remaining)
            assert p > 0
            added.append(p)
            s += p
            remaining -= p
        s += d
    assert remaining == 0
    return added


def exact(row):
    """Independent small oracle by constructing every reachable sum."""
    attainable = {0}
    for d in row:
        attainable |= {s+d for s in attainable}
    values = sorted(attainable)
    return max(zip(values, values[1:]), key=lambda pair: pair[1]-pair[0])


def terms():
    def sk(t):
        return fmt(t).upper()
    return dict(gap=sk(GAP), cons=sk(CONS), nil=sk(NO), one=sk(numeral(1)),
                succ=sk(NEXT), read=sk(READ),
                examples=[dict(n=n, row=deck(n)) for n in CASES])


def verify():
    peak = 0
    for n in (*range(1, 301), 1734, 5530):
        row = deck(n)
        hit, steps = sk_gap(row)
        assert hit == widest(row) == exact(row)
        peak = max(steps, peak)
        a, b = hit
        for span in {1, 2, b-a, max(1, (b-a)//2)}:
            extra = repair(row, span)
            x, y = exact(row + extra)
            assert y-x == min(span, b-a)
            assert sum(extra) == max(0, b-a-span)
        if n in CASES:
            print(n, hit, steps, repair(row), repair(row, 2))
    print("SK leaves", leaves(GAP), "302 checks, peak", peak)

    # Every strictly smaller count. A supplement above max(row) can be
    # dropped: all original cards already precede it in sorted order.
    rows = tests = attempts = 0
    for length in range(1, 5):
        for row in combinations_with_replacement(range(1, 10), length):
            rows += 1
            a, b = exact(row)
            assert widest(row) == (a, b)
            for span in range(1, b-a+1):
                tests += 1
                extra = repair(row, span)
                x, y = exact(row+tuple(extra))
                assert y-x == span and sum(extra) == b-a-span
                for k in range(len(extra)):
                    for alt in combinations_with_replacement(range(1, row[-1]+1), k):
                        attempts += 1
                        x, y = exact(row+alt)
                        assert y-x > span
    print("multisets", rows, "tolerances", tests, "smaller plans excluded", attempts)


if __name__ == "__main__":
    verify()
