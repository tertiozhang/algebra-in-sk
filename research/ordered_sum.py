"""Identify an ordered homogeneous monoid on N from one diagonal query."""

from itertools import product

from analyze import fmt
from clock_bit import abstract, leaves
from factorial_zeros import MAXIMUM, MINIMUM
from natural_numbers import B, I, K, PLUS, TWO, app, numeral
from partitions import number
from sk_engine import reduce_both

# Hand-built. Sound only under the promises in ordered_sum.md.
DECODE = abstract("t", app("t", I, I, K, K, K, I))
REBUILD = abstract("t", app(DECODE, "t", PLUS, MAXIMUM))
# A rejected control. Matches addition on the entire diagonal.
LOOKALIKE = abstract("xy", app(MAXIMUM, app(MAXIMUM, "x", "y"),
                               app(B, TWO, app(MINIMUM, "x", "y"))))


def build():
    return {name: fmt(term).upper() for name, term in
            dict(add=PLUS, max=MAXIMUM, mock=LOOKALIKE, decode=DECODE, rebuild=REBUILD).items()}


def read(term):
    return number(reduce_both(app(term, "f", "x"))[0])


def audit():
    assert reduce_both(app(I, K, K, K, I, "p", "q"))[0] == "q"
    assert reduce_both(app(TWO, K, K, K, I, "p", "q"))[0] == "p"
    inputs = range(9)
    reverse = abstract("xy", app(MAXIMUM, "y", "x"))
    for name, op, expected, tag in [
        ("add", PLUS, int.__add__, "p"),
        ("max", MAXIMUM, max, "q"),
        ("reversed max", reverse, max, "q"),
        ("rejected", LOOKALIKE, lambda a, b: max(a, b, 2 * min(a, b)), "p"),
    ]:
        choice, steps = reduce_both(app(DECODE, op, "p", "q"))
        assert choice == tag
        differences = 0
        for x, y in product(inputs, repeat=2):
            args = numeral(x), numeral(y)
            raw = read(app(op, *args))
            rebuilt = read(app(REBUILD, op, *args))
            assert raw == expected(x, y)
            assert rebuilt == (x + y if tag == "p" else max(x, y))
            differences += raw != rebuilt
        assert differences == (56 if op == LOOKALIKE else 0)
        print(name, "selector:", choice, "steps:", steps, "different pairs:", differences)
    h = LOOKALIKE
    assert read(app(h, app(h, I, I), TWO)) == 4
    assert read(app(h, I, app(h, I, TWO))) == 2
    print("DECODE and REBUILD leaves:", leaves(DECODE), leaves(REBUILD))


if __name__ == "__main__":
    audit()
