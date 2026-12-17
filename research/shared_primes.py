"""Two adaptive divisor counts reveal how many distinct primes two inputs share."""
from functools import cache
from math import gcd, prod

from analyze import fmt
from clock_bit import abstract, leaves
from divisor_levels import SUB
from natural_numbers import B, I, K, NEXT, PLUS, TWO, app, numeral
from number_division import DIV, RIGHT
from number_steps import ZERO, P
from partitions import CONS, FOLD, NIL, number
from prime_readings import factors
from sk_engine import reduce_both

# Width in base b, with zero assigned length 0.
shorter = app("g", "g", "b", app(DIV, "n", "b", K))
WIDTH_STEP = abstract("gbn", app("n", (K, (NEXT, shorter)), ZERO))
WIDTH = WIDTH_STEP, WIDTH_STEP
# The most significant base-c block.
branch = abstract("qr", app("q", (K, app("g", "g", "c", "q")), "r"))
TOP_STEP = abstract("gcn", app(DIV, "n", "c", branch))
TOP = TOP_STEP, TOP_STEP
low = app(WIDTH, "b", app(DIV, "n", "c", RIGHT))
high = app(WIDTH, "b", app(TOP, "c", "n"))
DECODE = abstract("bcn", app(SUB, low, high))
ASK = abstract("dbc", app(DECODE, "b", "c", app("d", "b", "c")))
# A Church exponent l applied to b represents b^l.
second = app(ASK, "d", "b", app(WIDTH, TWO, "b", "b"))
START = abstract("db", app((P, "b"), (K, second), ZERO))
SHARED = abstract("d", app(START, "d", app("d", I, I)))


def read(term, budget=500000):
    nf, steps = reduce_both(app(term, "f", "x"), budget)
    return number(nf), steps


# Same answer integer, now supplied as least-significant block first.
# Each block is a Scott list of base-b Church digits, units first.
HEAD = abstract("r", app("r", K, NIL))
END = abstract("gdt", app("t", ("g", "g"), "d"))
LAST = abstract("r", app("r", (END, END), NIL))
RUN_STEP = abstract("da", app("d", (K, (NEXT, "a")), ZERO))
RUN = app(FOLD, RUN_STEP, ZERO)
PACKED = abstract("r", app(SUB, (RUN, (HEAD, "r")), (RUN, (LAST, "r"))))


def build():
    return {name: fmt(t).upper() for name, t in
            dict(run=RUN, head=HEAD, last=LAST, packed=PACKED, shared=SHARED).items()}


def blocks(b, q):
    assert b >= 2 and q > 0
    rows = []
    while q:
        row = []
        for _ in range(b.bit_length()):
            q, digit = divmod(q, b)
            row.append(digit)
        rows.append(row)
    return rows


def scott(items):
    out = NIL
    for item in reversed(list(items)):
        out = app(CONS, item, out)
    return out


def encode(rows):
    return scott(scott(map(numeral, row)) for row in rows)


def oracle(powers):
    """Host constructs D(i,j) as a closed SK term, with no factoring in the solver."""
    value = I
    for a, b in powers:
        height = app(PLUS, app(B, numeral(a), "i"), app(B, numeral(b), "j"))
        value = app(B, value, (NEXT, height))
    return abstract("ij", value)


def query(powers):
    """Simulate the two query answers without materializing the powers of x and y."""
    def count(i, j):
        return prod(1 + i*a + j*b for a, b in powers)

    base = count(1, 1)
    if base == 1:
        return base, None
    return base, count(base, base**base.bit_length())


def audit():
    for powers in [(), ((1, 0),), ((0, 1),), ((1, 1),), ((2, 1),)]:
        value, steps = read((SHARED, oracle(powers)), 1500000)
        assert value == sum(a*b > 0 for a, b in powers)
        print("Church", powers, value, steps)

    @cache
    def check(base, answer):
        rows = blocks(base, answer)
        for row in rows:
            assert row[0] and all(a or not b for a, b in zip(row, row[1:]))
        return read((PACKED, encode(rows)))

    limit = 100
    tables = {n: dict(factors(n)) for n in range(1, limit + 1)}
    # Independent counts by a sieve for the first query and trial division for the target.
    counts = [0] * (limit**2 + 1)
    for d in range(1, len(counts)):
        for n in range(d, len(counts), d):
            counts[n] += 1
    examples = {}
    for y, right in tables.items():
        for x, left in tables.items():
            powers = [(left.get(p, 0), right.get(p, 0)) for p in sorted(left.keys() | right.keys())]
            base, answer = query(powers)
            assert base == counts[x*y]
            if answer is None:
                assert x == y == 1
                continue
            value, steps = check(base, answer)
            g = gcd(x, y)
            assert value == sum(g % p == 0 and counts[p] == 2 for p in range(2, g+1))
            key = (counts[x], counts[y], base)
            if (x, y) in [(6, 12), (8, 12)]:
                examples[x] = key, answer, value
                print((x, y), key, answer, blocks(base, answer), value, steps)
    assert examples == {6: ((4, 6, 12), 860772265, 2), 8: ((4, 6, 12), 860772133, 1)}
    print(limit**2, "ordered pairs,", check.cache_info().misses, "distinct packed inputs")
    print("SHARED and PACKED leaves:", leaves(SHARED), leaves(PACKED))


if __name__ == "__main__":
    audit()
