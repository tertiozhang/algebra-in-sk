"""One low-first factorial word gives a number and two inverse argument orders."""
from itertools import chain, permutations, product
from math import factorial

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, PLUS, TWO, app, numeral
from number_division import DIV
from number_steps import ZERO
from partitions import CONS, NIL, convert, number
from permutation_sign import MOVE, ROW, SWAP
from sk_engine import reduce_both

# m digits, for m+1 objects. The last quotient is discarded (modulo (m+1)!).
emit = abstract("qd", app("h", "d", app("t", "q", (NEXT, "r"))))
STEP = abstract("htar", app(DIV, "a", "r", emit))
DIGITS = abstract("mahz", app("m", (STEP, "h"), (K, (K, "z")), "a", TWO))
LAYER = abstract("dtr", app(PLUS, "d", app(B, "r", ("t", (NEXT, "r")))))
VALUE = abstract("w", app("w", LAYER, (K, ZERO), TWO))

# Pull the item with d earlier items to the front. MOVE is its inverse.
LIFT = abstract("p", app(B, (B, "p"), SWAP))
DRAW = abstract("d", app("d", LIFT, I))
SELECT = abstract("dp", app(B, (DRAW, "d"), (B, "p")))
RESTORE = abstract("dp", app(B, (B, "p"), (MOVE, "d")))
BUILD = abstract("fw", app("w", abstract("dtp", ("t", app("f", "d", "p"))), I, I))
DEAL = BUILD, SELECT
UNDO = BUILD, RESTORE

# A separate, potentially infinite source with a finite observation.
LOOP = abstract("agu", app("u", "a", ("g", "g")))
REPEAT = abstract("a", ((LOOP, "a"), (LOOP, "a")))
take = abstract("tq", ("q", abstract("dr", app("h", "d", ("t", "r")))))
PREFIX = abstract("mlhz", app("m", take, (K, "z"), "l"))


# A word is represented here by its action on the rest of a stream.
CELL = abstract("dtu", app("u", "d", "t"))
step = abstract("td", app("f", "d", ("t", (NEXT, "d"))))
RANGE = abstract("bfz", app("b", step, (K, "z"), ZERO))
BASE = abstract("h", ("h", I))
extend = abstract("w", app(RANGE, "b", abstract("d", ("h", app(B, "w", (CELL, "d"))))))
EXTEND = abstract("bth", ("t", extend))
STAGES = abstract("gb", app("b", (EXTEND, "b"), BASE, I, app("g", "g", (NEXT, "b"))))
UNIVERSAL = app(STAGES, STAGES, I)
OPEN = abstract("m", (DEAL, app(PREFIX, "m", UNIVERSAL)))


def word(ds):
    t = "z"
    for d in reversed(ds):
        t = app("h", numeral(d), t)
    return abstract("hz", t)


def build():
    terms = dict(digits=DIGITS, value=VALUE, deal=DEAL, undo=UNDO,
                 repeat=REPEAT, prefix=PREFIX, universal=UNIVERSAL, open=OPEN)
    return {name: fmt(t).upper() for name, t in terms.items()}

def address(target, b):
    """A sufficient stop in stage b, not necessarily the first hit."""
    assert len(set(target)) == len(target) <= b and all(1 <= x <= b for x in target)
    skips = [x-1-sum(y < x for y in target[:i]) for i, x in enumerate(target)]
    index = sum(d * b**i for i, d in enumerate(skips))
    return sum(j**(j+1) for j in range(1, b)) + b*(index+1)


def deal(ds):
    pool = list(range(1, len(ds)+2))
    return tuple(pool.pop(d) for d in reversed(ds)) + tuple(pool)


def audit():
    # Compare to lexicographic enumeration without using the ranking formula.
    count = 0
    for n in range(1, 7):
        names = "abcdef"[:n]
        for rank, p in enumerate(permutations(range(1, n+1))):
            ds = [sum(y < x for y in p[i+1:]) for i, x in enumerate(p[:-1])][::-1]
            assert sum(d*factorial(i) for i, d in enumerate(ds, 1)) == rank
            assert deal(ds) == p
            w = word(ds)
            assert number(reduce_both(app(VALUE, w, "f", "x"))[0]) == rank
            draw, back = (DEAL, w), (UNDO, w)
            assert reduce_both(app(draw, "h", *names))[0] == app("h", *(names[i-1] for i in p))
            for u, v in [(draw, back), (back, draw)]:
                assert reduce_both(app(B, u, v, "h", *names))[0] == app("h", *names)
            if n <= 5:
                made = app(DIGITS, numeral(n-1), numeral(rank))
                assert convert(app(made, CONS, NIL))[0] == tuple(ds)
                assert convert(app(ROW, numeral(n), (DEAL, made)))[0] == p
            count += 1
    assert count == 873
    assert convert(app(DIGITS, numeral(3), numeral(41), CONS, NIL))[0] == (1, 2, 2)
    print(count, "rank, draw and two-sided inverse checks, 153 conversions from Church numbers")

    for n in range(1, 13):
        w = app(PREFIX, numeral(n-1), (REPEAT, I))
        assert convert(app(ROW, numeral(n), (DEAL, w)))[0] == (*range(2, n+1), 1)
        assert convert(app(ROW, numeral(n), (UNDO, w)))[0] == (n, *range(1, n))
    digits = tuple(chain.from_iterable(t for b in range(1, 5)
                                       for t in product(range(b), repeat=b)))
    assert convert(app(PREFIX, numeral(102), UNIVERSAL, CONS, NIL))[0] == digits[:102]
    for m in range(91):
        out, _ = convert(app(ROW, numeral(m+1), (OPEN, numeral(m))))
        assert out == deal(digits[:m])
    for r in range(1, 4):
        for target in permutations((1, 2, 3), r):
            m = address(target, 3)
            assert convert(app(ROW, numeral(m+1), (OPEN, numeral(m))))[0][:r] == target
    for b, expected in [(3, 18), (4, 102)]:
        m = address((3, 1, 2), b)
        assert m == expected
        assert convert(app(ROW, numeral(m+1), (OPEN, numeral(m))))[0][:3] == (3, 1, 2)
    print("All 91 stops through 90, 15 targets and the repeated header at 18 and 102")
    assert (leaves(DEAL), leaves(UNDO), leaves(UNIVERSAL), leaves(OPEN)) == (89, 85, 339, 508)
    print("Leaf counts for Deal, Undo, Universal and Open:", 89, 85, 339, 508)


if __name__ == "__main__":
    audit()
