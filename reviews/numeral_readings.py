"""Replay the 30 lines ending in a numeral in two chapters at 7c17858.

Each case uses the term before the first arrow, even on a multiline display.
One line has two cases. This checks endpoints, not all intermediate arrows.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))

from anonymous_powers import HEAD, TAIL, TALLY
from anonymous_windows import encode
from book_replay import bind
from clock_bit import abstract, leaves
from common_primes import TRIPLE, oracle
from decimal_tail import DISPLAY, MANY, ONE, PACK, UNITS, machine
from divisor_levels import SUB
from hook_layers import H, encode as beads
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral as n
from number_flip import H as flip
from number_steps import D, T, ZERO
from partitions import number
from pascal_gcd import WHOLE
from shared_primes import PACKED, encode as pack_rows
from sk_engine import reduce_both
from successor_tags import TAG
from window_repair import VOTE


def natural():
    yield "D g", (D, "g"), 0
    yield "0 b", (ZERO, "b"), 1
    yield "T a D", app(T, "a", D), 0
    yield "2 T 0 (3 T D)", app(n(2), T, ZERO, app(n(3), T, D)), 1
    yield "H (H 0)", (flip, (flip, ZERO)), 0
    for i, branch in enumerate(((K, (K, I)), (K, I), I)):
        yield f"selector {i}", app(branch, (K, (K, n(2))), (K, I), ZERO), i
    rows = [[1, 2, 1, 0], [3, 3, 0, 0], [2, 0, 0, 0]]
    yield "Packed R", (PACKED, pack_rows(rows)), 2
    # One problem statement gives only the answers of the two oracles.
    # Use their concrete encodings from common_primes.py for this test.
    left = oracle([(1, 1, 0), (1, 0, 1), (0, 1, 1)])
    right = oracle([(1, 1, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1)])
    yield "Da 1 1 2", app(left, I, I, n(2)), 48
    yield "Db 1 1 2", app(right, I, I, n(2)), 60
    yield "Triple Da", (TRIPLE, left), 0
    yield "Triple Db", (TRIPLE, right), 1
    eight = abstract("h", app("h", n(2), n(3)))
    yield "Whole Eight", (WHOLE, eight), 2
    # Supply canonical numerals as the five arbitrary display labels.
    read = app(DISPLAY, *map(n, (1, 6, 2, 8, 4)))
    yield "Show (E0 (E1 Start))", (machine(5), read), 2
    for d, answer in ((1, 4), (2, 2), (4, 0)):
        yield f"H {d} ..BB", app(H, n(d), beads("..BB")), answer


def primes():
    first = abstract("abcdef", "a")
    loop = abstract("habcdef", app("h", "b", app(PLUS, "a", app(B, (n(4), n(2)), "c")),
                                    app(PLUS, "c", "d"), app(PLUS, "d", "e"),
                                    app(PLUS, "e", "f"), "f"))
    run = abstract("nh", app("n", loop, "h", I, ZERO, ZERO, ZERO, ZERO, I))
    yield "Run6 1 First6", app(run, I, first), 0
    step = abstract("wab", app("w", (NEXT, "a"), app(PLUS, "b", "a")))
    pairs = abstract("n", app("n", step, abstract("ab", "b"), ZERO, ZERO))
    read4 = abstract("hr", app(SUB, "h", (pairs, "r")))
    yield "Pairs 2 (108)", (pairs, n(2)), 1
    yield "Read4 1 2", app(read4, I, n(2)), 0
    yield "Tag 7 3 2", app(TAG, n(7), n(3), n(2)), 63
    yield "Vote 0 1 1", app(VOTE, ZERO, I, I), 1
    yield "Vote 1 1 5", app(VOTE, I, I, n(5)), 1
    yield "Vote with Sub", app(VOTE, app(SUB, ZERO, ZERO), app(SUB, I, ZERO),
                               app(SUB, app(PLUS, I, ZERO), ZERO)), 1
    step = abstract("gi", app(PLUS, "i", ("g", (NEXT, "i"))))
    pairs = abstract("n", app("n", step, (K, ZERO), ZERO))
    for i in range(1, 4):
        yield f"Pairs {i} (125)", (pairs, n(i)), i*(i-1)//2
    a, b, c = printed_examples(abstract)
    yield "At w 2", a, 2
    yield "Tally w [3,3,6]", b, 1
    yield "Tally w [2,5,5]", c, 2


WEIGHTS = [0, 0, 2, 0, 1, 0, 1]
EXAMPLES = ([3, 3, 6], [2, 5, 5])


def printed_examples(bracket):
    """Section 126. Apply one abstraction convention to all names, including Cons."""
    nil = bracket("cz", "z")
    cons = bracket("arcz", app("c", "a", "r"))

    def serial(xs):
        out = nil
        for i in reversed(xs):
            out = app(cons, n(i), out)
        return out

    tail = bracket("l", app("l", (K, I), nil))
    at = bracket("we", app("e", tail, "w", K, ZERO))
    act = bracket("ar", app("h", "a", app("u", "u", "h", "z", "r")))
    u = bracket("uhzl", app("l", act, "z"))
    plus = bracket("en", app(PLUS, app(at, "w", "e"), "n"))
    tally = bracket("w", app((u, u), plus, ZERO))
    table = serial(WEIGHTS)
    return (app(at, table, n(2)), *(app(tally, table, serial(row)) for row in EXAMPLES))


def replay_costs():
    table = encode(WEIGHTS)
    inline = ((HEAD, app(n(2), TAIL, table)),
              *(app(TALLY, table, encode(row)) for row in EXAMPLES))
    for label, terms, costs in (
        ("source", inline, (107, 931, 936)),
        ("printed, clock_bit.abstract", printed_examples(abstract), (121, 934, 939)),
        ("printed, book_replay.bind", printed_examples(bind), (137, 1340, 1345)),
    ):
        for term, expected, cost in zip(terms, (2, 1, 2), costs, strict=True):
            value, steps = reduce_both(app(term, "f", "x"))
            assert number(value) == expected and steps == cost
        print(label, costs)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    total = mismatch = 0
    for label, term, expected in (*natural(), *primes()):
        raw, _ = reduce_both(term)
        goal, _ = reduce_both(n(expected))
        assert goal == n(expected)
        value, _ = reduce_both(app(term, "f", "x"))
        assert number(value) == expected, label
        total += 1
        mismatch += raw != goal
        print(f"{label:24} read {expected:2}   same normal form {str(raw == goal):5}"
              f"   leaves {leaves(raw):3} / {leaves(goal):3}")
    print("tested, correct readings, distinct normal forms", total, total, mismatch)
    assert (total, mismatch) == (31, 15)

    # The two selector records in the same lesson use a different interface.
    # Read all three selectors on fresh markers, including the hidden state.
    read = abstract("uvt", app("row", app("u", *"abcd"), app("v", *"abcd"),
                               app("t", *"efg")))
    for value, truth, i, j, tag in ((1, "abf", 1, 2, ONE), (5, "bbg", 2, 2, MANY)):
        left, right = machine(value), app(PACK, UNITS[i], UNITS[j], tag)
        assert reduce_both(left)[0] != reduce_both(right)[0]
        assert reduce_both((left, read))[0] == reduce_both((right, read))[0] == app("row", *truth)
        print("matching selector readings", value)
    assert reduce_both((NEXT, ZERO))[0] != I
    assert reduce_both((I, "f"))[0] == "f"
    assert reduce_both(app(NEXT, ZERO, "f"))[0] == app("s", (K, "f"), I)
    assert reduce_both(app(NEXT, ZERO, "f", "x"))[0] == ("f", "x")
    replay_costs()


if __name__ == "__main__":
    main()
