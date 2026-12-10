"""Positive fractions as programs for two actions, via the Calkin-Wilf tree."""
from itertools import product
from math import gcd

from analyze import fmt
from clock_bit import abstract, leaves
from clock_meet import READ
from natural_numbers import B, I, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import P, ZERO
from partitions import number, reduce_both

PAIR = abstract("abh", app("h", "a", "b"))
ONE = app(PAIR, I, I)
LEFT = abstract("x", ("x", abstract("ab", app(PAIR, "a", app(PLUS, "a", "b")))))
RIGHT = abstract("x", ("x", abstract("ab", app(PAIR, app(PLUS, "a", "b"), "b"))))
# The last step is determined by the comparison. Perform it after the parent path.
parent = app("g", "g", "l", "r")
BACK = abstract("glrab", choose(V6, "a", "b",
                app(B, "l", app(parent, "a", app("a", P, "b"))), I,
                app(B, "r", app(parent, app("b", P, "a"), "b"))))
PATH = abstract("xlr", ("x", app(BACK, BACK, "l", "r")))
RUN = abstract("x", app(PATH, "x", LEFT, RIGHT))
JOIN = abstract("xy", app(B, (RUN, "y"), (RUN, "x"), ONE))


def pair(a, b):
    assert a > 0 and b > 0
    return app(PAIR, numeral(a), numeral(b))


def fraction(t):
    ((tag, a), b), _ = reduce_both((t, app(READ, "pair", "f", "x")))
    assert tag == "pair"
    return number(a), number(b)


def word(t):
    out, _ = reduce_both(app(PATH, t, "L", "R", "end"))
    letters = []
    while out != "end":
        letter, out = out
        assert letter in ("L", "R")
        letters.append(letter)
    return "".join(reversed(letters))


def build():
    return {name: fmt(term).upper() for name, term in
            dict(pair=PAIR, left=LEFT, right=RIGHT, path=PATH, run=RUN, join=JOIN).items()}


def follow(letters):
    a = b = 1
    for letter in letters:
        a, b = (a, a+b) if letter == "L" else (a+b, b)
    return a, b


def audit():
    assert tuple(map(leaves, (PAIR, LEFT, RIGHT, PATH, RUN, JOIN))) == (19, 44, 49, 894, 991, 2025)
    for a, b in product(range(1, 7), repeat=2):
        x = pair(a, b)
        d = gcd(a, b)
        target = (a//d, b//d)
        letters = word(x)
        assert follow(letters) == target == fraction(app(RUN, x, ONE))
        assert fraction(app(PATH, x, RIGHT, LEFT, ONE)) == target[::-1]
        depth, _ = reduce_both(app(PATH, x, NEXT, NEXT, ZERO, "f", "x"))
        assert number(depth) == len(letters)

    seen = set()
    for length in range(5):
        for letters in product("LR", repeat=length):
            t = ONE
            for letter in letters:
                t = (LEFT if letter == "L" else RIGHT, t)
            value = fraction(t)
            assert value == follow(letters) and value not in seen
            seen.add(value)
            assert word(pair(*value)) == "".join(letters)

    # Feed the resulting SK pair straight into Path, without rebuilding its components.
    samples = (ONE, pair(1, 2), pair(2, 1))
    for x, y in product(samples, repeat=2):
        joined = app(JOIN, x, y)
        assert word(joined) == word(x) + word(y)
    for x, y, z in product(samples, repeat=3):
        expected = follow(word(x) + word(y) + word(z))
        assert fraction(app(JOIN, app(JOIN, x, y), z)) == expected
        assert fraction(app(JOIN, x, app(JOIN, y, z))) == expected
    assert fraction(app(JOIN, pair(4, 6), pair(3, 2))) == (7, 5)
    assert fraction(app(JOIN, pair(3, 2), pair(2, 3))) == (5, 7)
    print("36 input pairs, 31 paths, 9 concatenations, 27 triples and two ordered products")


if __name__ == "__main__":
    audit()
