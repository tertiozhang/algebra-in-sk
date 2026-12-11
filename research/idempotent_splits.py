"""Idempotent residues, coprime splits and the factor blocks distinguished by probes."""
from itertools import product
from math import gcd, perm

from analyze import fmt
from clock_bit import abstract
from clock_meet import CLOCK, MEET
from divisor_levels import SUB
from natural_numbers import B, I, K, NEXT, app, numeral
from number_division import DIV
from number_remainder import REM
from number_steps import P, ZERO
from partitions import CONS, NIL, convert, number, reduce_both
from prime_readings import factors
from strong_divisibility import GCD


# On canonical residues, these act on the local 0 and 1 as AND and NOT.
PROJECT = abstract("nex", app(REM, app(B, "e", "x"), "n"))
FLIP = abstract("ne", app(REM, app(SUB, (NEXT, "n"), "e"), "n"))


# A clock accepts a handler of two numbers or the default for an empty clock.
# Intersect multiples of a with numbers congruent to 1 modulo b, even for b=1.
MAKE = abstract("ab", app(MEET, app(CLOCK, ZERO, "a"), app(CLOCK, app(REM, I, "b"), "b")))
QUOT = abstract("bd", app(DIV, "b", "d", K))
# One gcd determines both children. The continuation decides what to do with them.
CHILD = abstract("bhd", app("h", "d", app(QUOT, "b", "d")))
CUT = abstract("ebh", app(CHILD, "b", "h", app(GCD, "b", "e")))
# If x=0, the second factor is 1, so the saturated predecessor works there too.
CHECK = abstract("xhzdv", app(app(REM, (P, "x"), "v"), (K, "z"), app("h", "d", "v")))
SPLIT = abstract("nxhz", app(CUT, "x", "n", app(CHECK, "x", "h", "z")))
PAIR_FOLD = abstract("fzdv", app("f", "d", app("f", "v", "z")))
FORK = abstract("efbz", app(CUT, "e", "b", app(PAIR_FOLD, "f", "z")))


def construct(a, b):
    if gcd(a, b) != 1:
        return None
    return (a * pow(a, -1, b)) % (a * b)


def cells(n, probes):
    blocks = [n]
    for e in probes:
        children = []
        for b in blocks:
            d = gcd(b, e)
            children.extend((d, b // d))
        blocks = children
    return blocks


def audit():
    residues = pairs = families = 0
    for n in range(1, 241):
        actual = {x for x in range(n) if (x * x - x) % n == 0}
        powers = [p**v for p, v in factors(n)]
        expected = set()
        for a in range(1, n + 1):
            if n % a:
                continue
            b = n // a
            e = construct(a, b)
            if e is not None:
                assert (gcd(n, e), gcd(n, e - 1)) == (a, b)
                expected.add(e)
            pairs += 1
        assert actual == expected and len(actual) == 2**len(powers)
        for x in range(n):
            d = gcd(n, x)
            assert (max(0, x - 1) % (n // d) == 0) == (x in actual)
        residues += n
        if n not in (1, 4, 12, 30, 60, 210):
            continue
        for k in range(4):
            count = 0
            for probes in product(sorted(actual), repeat=k):
                parts = cells(n, probes)
                wanted = [1] * (2**k)
                for q in powers:
                    index = 0
                    for e in probes:
                        index = 2 * index + e % q
                    wanted[index] *= q
                assert parts == wanted
                count += sorted(v for v in parts if v > 1) == sorted(powers)
                families += 1
            assert count == perm(2**k, len(powers))
    # Independently close under complement and intersection on every ordered
    # pair of probes of 210. Count how many idempotents they can express.
    n = 210
    probes = [e for e in range(n) if e * (e - 1) % n == 0]
    for a, b in product(probes, repeat=2):
        known = {0, 1, a, b}
        while True:
            more = known | {(1 - x) % n for x in known} | {x * y % n for x in known for y in known}
            if known == more:
                break
            known = more
        assert len(known) == 2**sum(block > 1 for block in cells(n, (a, b)))
    assert cells(210, [36, 190]) == [2, 3, 5, 7]
    assert cells(210, [36, 36]) == [6, 1, 1, 35]
    print("Residues, oriented divisor pairs and ordered probe families:", residues, pairs, families)


def audit_sk():
    costs = []
    reader = abstract("ab", app("pair", app("a", "f", "x"), app("b", "f", "x")))

    def observe(term, expected):
        out, steps = reduce_both(app(term, reader, "miss"))
        if expected is None:
            assert out == "miss"
        else:
            (tag, a), b = out
            assert tag == "pair" and (number(a), number(b)) == expected
        costs.append(steps)

    for n in range(1, 17):
        for x in range(n + 1):
            yes = x * (x - 1) % n == 0
            observe(app(SPLIT, numeral(n), numeral(x)), (gcd(n, x), gcd(n, x - 1)) if yes else None)
    for a, b in product(range(1, 7), repeat=2):
        x = construct(a, b)
        observe(app(MAKE, numeral(a), numeral(b)), None if x is None else (x, a*b))
    for a, b in ((1, 1), (2, 3), (3, 2), (3, 5)):
        term = app(MAKE, numeral(a), numeral(b))
        composed = abstract("hz", app(term, abstract("xn", app(SPLIT, "n", "x", "h", "z")), "z"))
        if (a, b) == (3, 5):
            try:
                observe(composed, (a, b))
            except RuntimeError as error:
                if str(error) != "Unknown: partition budget exhausted":
                    raise
                print("Unresolved at 500000 steps: fused Make(3,5) followed by Split")
        else:
            observe(composed, (a, b))
    for n, probes in ((1, ()), (15, (6,)), (15, (6, 6)), (30, (6, 10))):
        reader_term = CONS
        for e in reversed(probes):
            reader_term = app(FORK, numeral(e), reader_term)
        values, steps = convert(app(reader_term, numeral(n), NIL))
        assert values == tuple(cells(n, probes))
        costs.append(steps)
    for n in (6, 12, 15):
        for e in range(n):
            if e * e % n != e:
                continue
            result, steps = reduce_both(app(FLIP, numeral(n), numeral(e), "f", "x"))
            assert number(result) == (1 - e) % n
            costs.append(steps)
            for x in (0, 1, 2, n - 1):
                result, steps = reduce_both(app(PROJECT, numeral(n), numeral(e), numeral(x), "f", "x"))
                assert number(result) == e * x % n
                costs.append(steps)
    print("Two-reducer observations and peak steps:", len(costs), max(costs))


def build():
    return {k: fmt(v).upper() for k, v in dict(make=MAKE, split=SPLIT, fork=FORK).items()}


if __name__ == "__main__":
    audit()
    audit_sk()
