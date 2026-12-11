"""Exact choices from a supplied stream of independent fair tosses."""
from collections import Counter
from fractions import Fraction
from itertools import product

from analyze import fmt
from clock_bit import abstract
from natural_numbers import I, K, app, numeral
from partitions import CONS, FOLD, NIL, number, reduce_both
from rational_paths import PAIR


# An H or T selector calls a handler with the unused suffix.
HEADS = CONS, K
TAILS = CONS, (K, I)
BRANCH = abstract("pqwu", app("u", abstract("it", app("i", "p", "q", "t")), "w"))
repeat = app("g", "g", "a", "b", "c", "w")
ROUND = abstract("gabcw", app(BRANCH, app(BRANCH, "a", "b", "w"),
                              app(BRANCH, "c", repeat, "w"), "w"))
DRAW = ROUND, ROUND
ONE = abstract("hw", app(DRAW, ("h", numeral(0)), ("h", numeral(1)),
                         ("h", numeral(2)), "w"))
save_pair = abstract("y", ("h", app(PAIR, "x", "y")))
second = abstract("x", app(ONE, save_pair, "w"))
TWICE = abstract("hw", app(ONE, second, "w"))


def nine_tree():
    """Compile one six-level period of the nine-way decision tree."""
    live = [""]
    leaves = {}
    for _ in range(6):
        live = [prefix + toss for prefix in live for toss in "HT"]
        if len(live) >= 9:
            for i, prefix in enumerate(live[:9]):
                x, y = divmod(i, 3)
                leaves[prefix] = "h", app(PAIR, numeral(x), numeral(y))
            live = live[9:]
    assert live == ["TTTTTT"]
    leaves[live[0]] = app("g", "g", "h", "w")

    def compile_node(prefix):
        if prefix in leaves:
            return leaves[prefix]
        return app(BRANCH, compile_node(prefix + "H"), compile_node(prefix + "T"), "w")

    body = abstract("ghw", compile_node(""))
    return body, body


JOINT = nine_tree()
# The same observer is used by the Python and JavaScript reducers.
bits = abstract("bt", app("b", "l", "r", "t"))
suffix = app(FOLD, bits, "e", "t")
digit = abstract("xt", app("m", app("x", "f", "z"), suffix))
pair_digits = abstract("xy", app("j", app("x", "f", "z"), app("y", "f", "z")))
pair = abstract("pt", app("m", ("p", pair_digits), suffix))
# Bind the observer's free constructors explicitly for export as closed SK terms.
DIGIT_READER = abstract("mlrefz", digit)
PAIR_READER = abstract("mjlrefz", pair)


def stream(record, tail=NIL):
    for toss in reversed(record):
        assert toss in ("H", "T")
        tail = (HEADS if toss == "H" else TAILS), tail
    return tail


def inspect(machine, record):
    read = (app(DIGIT_READER, "mark", "head", "tail", "end", "f", "x") if machine is ONE
            else app(PAIR_READER, "mark", "join", "head", "tail", "end", "f", "x"))
    out, steps = reduce_both(app(machine, read, "wait", stream(record)))
    if out == "wait":
        return None, steps
    (mark, item), rest = out
    assert mark == "mark"
    if machine is ONE:
        result = number(item)
    else:
        (join, x), y = item
        assert join == "join"
        result = number(x), number(y)
    chars = []
    while rest != "end":
        toss, rest = rest
        assert toss in ("head", "tail")
        chars.append("H" if toss == "head" else "T")
    return (result, "".join(chars)), steps


def reference(record, n):
    """Independent range-and-value sampler (the Fast Dice Roller with H = 0)."""
    span, value = 1, 0
    for i, toss in enumerate(record):
        span *= 2
        value = 2 * value + (toss == "T")
        if span >= n:
            if value < n:
                return value, record[i + 1:]
            span -= n
            value -= n
    return None


def audit():
    steps = []
    for machine, n in ((ONE, 3), (JOINT, 9), (TWICE, 3)):
        for length in range(7):
            counts = Counter()
            for path in product("HT", repeat=length):
                record = "".join(path)
                expected = reference(record, n)
                if expected and machine is JOINT:
                    index, rest = expected
                    expected = divmod(index, 3), rest
                if expected and machine is TWICE:
                    x, rest = expected
                    more = reference(rest, 3)
                    expected = ((x, more[0]), more[1]) if more else None
                got, cost = inspect(machine, record)
                assert got == expected, (record, got, expected)
                counts[None if got is None else got[0]] += 1
                steps.append(cost)
            if machine is not TWICE:
                assert counts[None] == 2**length % n
                outcomes = range(3) if n == 3 else product(range(3), repeat=2)
                assert all(counts[item] == 2**length // n for item in outcomes)
    # A complete rejected period recurs on an arbitrary stream, including a new retry.
    for machine, prefix, unit in ((ONE, "TT", 2), (JOINT, "TTTTTT", 4)):
        for extra in ("H"*unit, "HTHTTT", "TTTTTTHHHHT"):
            first, cost = inspect(machine, prefix + extra)
            second_read, other_cost = inspect(machine, extra)
            assert first == second_read
            steps.extend((cost, other_cost))
    for prefix, outcome in (("HH", "a"), ("HT", "b"), ("TH", "c"), ("TTTTHH", "a")):
        out, cost = reduce_both(app(DRAW, "a", "b", "c", "wait", stream(prefix, "u")))
        assert out == (outcome, "u")
        steps.append(cost)
    loop = abstract("g", (TAILS, ("g", "g")))
    constant_tails = loop, loop
    out, cost = reduce_both(app(ONE, K, "wait", stream("HT", constant_tails), "f", "x"))
    assert number(out) == 1
    steps.append(cost)

    def mean(n, period):
        partial = sum(Fraction(2**k % n, 2**k) for k in range(period))
        return partial / (1 - Fraction(1, 2**period))

    assert mean(3, 2) == Fraction(8, 3)
    assert mean(9, 6) == Fraction(14, 3)
    assert 2 * mean(3, 2) - mean(9, 6) == Fraction(2, 3)
    print("two-reducer observations and peak steps:", len(steps), max(steps))
    print("optimal mean tosses: one 8/3, two separate 16/3, joint pair 14/3")


def build():
    terms = dict(one=ONE, twice=TWICE, joint=JOINT, digitReader=DIGIT_READER, pairReader=PAIR_READER)
    return {key: fmt(term).upper() for key, term in terms.items()}


if __name__ == "__main__":
    audit()
