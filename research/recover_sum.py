"""Recover 2 + 3 using multiplication and the operation t(x) = x + 1."""
from itertools import product

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, PLUS, TWO, app, numeral
from number_steps import ZERO
from factorial_zeros import factors
from prime_addition import labels, multiply, polynomial
from partitions import number
from sk_engine import reduce_both
from strong_divisibility import EQUAL

# A partial oracle receives a label and a continuation. Keep missing distinct from a sum of zero.
FOUND = abstract("ahv", ("h", "a"))
MISS = K, (K, ZERO)
ENTRY = abstract("ijrxh", app(EQUAL, "x", "i", ("h", "j"), app("r", "x", "h")))
THREE, FOUR = map(numeral, (3, 4))

# w = t(xy). Success returns the positive candidate, failure tries the next one.
decide = abstract("c", app(EQUAL, app(B, "a", "b"), "c", (FOUND, "z"), "r"))
right = abstract("b", app("t", app(B, app(B, "z", "z"), "w"), decide))
left = abstract("a", app("t", app(B, "y", "z"), right))
TEST = abstract("txywzr", app("t", app(B, "x", "z"), left))
again = app("g", "g", "t", "x", "y", "w", app(PLUS, "z", "i"), "j", "i")
LOOP = abstract("gtxywzij", app(TEST, "t", "x", "y", "w", "z", again))
begin = abstract("w", app(LOOP, LOOP, "t", "x", "y", "w", I, "i", "j"))
SEEK = abstract("txyij", app(EQUAL, "x", "y", (FOUND, ZERO), app("t", app(B, "x", "y"), begin)))
SUM = abstract("txy", app(SEEK, "t", "x", "y", I, I))
PAIR = abstract("t", app(SEEK, "t", TWO, THREE, FOUR, TWO))


def oracle(rows):
    out = MISS
    for key, value in reversed(rows):
        out = app(ENTRY, numeral(key), numeral(value), out)
    return out


def read(term):
    value, steps = reduce_both(app(term, abstract("n", app("n", "f", "x")), "unknown"))
    return (None if value == "unknown" else number(value)), steps


def dictionary(answer):
    """Partial prime-to-irreducible bijection. Swap the names of X+Y and X+Y+1."""
    assert answer in (5, 7)
    x, y, one = (frozenset({m}) for m in [(1, 0), (0, 1), (0, 0)])
    p = x ^ y
    r = p ^ one
    u = multiply(x, y) ^ one
    return {2: x, 3: y, answer: p, 12-answer: r, 11: x ^ one, 13: y ^ one, 17: u,
            19: multiply(x, p) ^ one, 23: multiply(y, p) ^ one,
            29: multiply(x, r) ^ one, 31: multiply(y, r) ^ one,
            37: multiply(multiply(r, r), u) ^ one, 41: multiply(x, x) ^ x ^ one}


def rows(answer):
    tags = dictionary(answer)
    # Every answer in this demonstration has at most two prime factors.
    inverse = {polynomial(i*j, tags): i*j for i, j in product((0, 1, *tags), repeat=2)}
    one = polynomial(1, tags)
    pairs = []
    # Include the common prefix, the three trials and a test with sum 1.
    for k in [*range(12), 14, 15, 17, 21, 22, 41, 425, 833]:
        pairs.append((k, inverse[polynomial(k, tags) ^ one]))
    return pairs


def build():
    return dict(terms={name: fmt(t).upper() for name, t in
                       [("miss", MISS), ("entry", ENTRY), ("pair", PAIR), ("sum", SUM)]},
                tables=[rows(5), rows(7)])


def audit():
    names = labels(2, 4)
    assert rows(5)[:10] == rows(7)[:10] and rows(5)[10] != rows(7)[10]
    for answer in (5, 7):
        tags = dictionary(answer)
        assert len(set(tags.values())) == len(tags)
        for p, poly in tags.items():
            assert factors(p) == [(p, 1)]
            assert factors(names[poly]) == [(names[poly], 1)]
        assert tags[2] ^ tags[3] == tags[answer]
        table = rows(answer)
        t = dict(table)
        for i, j in table:
            assert polynomial(i, tags) ^ polynomial(1, tags) == polynomial(j, tags)
        for z in (0, 1, 5, 7):
            assert (t[2*z]*t[3*z] == t[t[6]*z*z]) == (z in (0, answer))
        lookup = oracle(table)
        result, steps = read((PAIR, lookup))
        assert result == answer
        assert read((PAIR, oracle(table[:10])))[0] is None
        required = {6, 2, 3, 17, 10, 15, 425}
        if answer == 7:
            required.update((14, 21, 833))
        for k, _ in table:
            partial = oracle([(i, j) for i, j in table if i != k])
            assert read((PAIR, partial))[0] == (None if k in required else answer)
        for x, y in [(0, 0), (2, 2), (0, 3), (3, 0), (2, 11), (11, 2)]:
            v, _ = read(app(SUM, lookup, numeral(x), numeral(y)))
            assert v is not None and polynomial(v, tags) == polynomial(x, tags) ^ polynomial(y, tags)
        print("2 plus 3:", result, "steps:", steps, "distinct queries:", len(required))
    assert read(app(SUM, MISS, TWO, TWO))[0] == 0
    assert read(app(SUM, MISS, TWO, THREE))[0] is None
    print("SUM and PAIR leaf counts:", leaves(SUM), leaves(PAIR))


if __name__ == "__main__":
    audit()
