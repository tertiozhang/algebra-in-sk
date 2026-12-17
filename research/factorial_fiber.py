"""Separating two numbers that first divide the same factorial."""
from itertools import combinations, product
from math import factorial, prod

from analyze import fmt
from clock_bit import abstract, leaves
from divisor_levels import SUB
from factorial_zeros import EQUAL, MAXIMUM, MINIMUM, VALUE, factors, threshold, valuation
from natural_numbers import I, K, NEXT, TWO, app, numeral
from partitions import number, reduce_both

# A local entry (p,u,v) gives the exponents in the two ORIGINAL numbers.
# The accumulator K has no witness. Some a z h returns h a.
SOME = abstract("azh", ("h", "a"))
ADD = abstract("at", app("t", (SOME, "a"), abstract("b", (SOME, app(MINIMUM, "a", "b")))))
EXP = abstract("mpuv", (NEXT, app(SUB, app(VALUE, "p", "m"), app(MAXIMUM, "u", "v"))))
STEP = abstract("mpuvt", app(EQUAL, "u", "v", "t",
                             app(ADD, (app(EXP, "m", "p", "u", "v"), "p"), "t")))
SEPARATE = abstract("mr", app("r", (STEP, "m"), K))

# Which prime power is needed last over the entire layer? Domain m >= 3.
PICK = abstract("m", app(EQUAL, (NEXT, app(VALUE, TWO, "m")), "m", numeral(3), TWO))
SEND = abstract("pmh", app("h", "p", app(VALUE, "p", "m")))
LAST = abstract("m", app(SEND, (PICK, "m"), "m"))
POWER = abstract("pe", ("e", "p"))
SHOW = abstract("pe", app("pair", app("p", "f", "x"), app("e", "f", "x")))


def record(a, b):
    x, y = dict(factors(a)), dict(factors(b))
    r = "z"
    for p in sorted(x.keys() | y.keys(), reverse=True):
        r = app("h", numeral(p), numeral(x.get(p, 0)), numeral(y.get(p, 0)), r)
    return abstract("hz", r)


def build():
    return {name: fmt(term).upper() for name, term in
            [("last", LAST), ("power", POWER), ("step", STEP), ("separate", SEPARATE)]}


def read(t):
    v, cost = reduce_both(app(t, "f", "x"))
    return number(v), cost

def axes(m):
    return {p: valuation(p, m) for p in range(2, m+1) if factors(p) == [(p, 1)]}


def probes(m):
    need = dict(factors(m))
    return sorted(p**j for p, e in axes(m).items()
                  for j in range(1, e+1) if not (len(need) == 1 and j >= need.get(p, e+1)))


def split(m, a, b):
    """Inputs have the same first index m. Zero signals equality."""
    x, y = dict(factors(a)), dict(factors(b))
    return min((p**(valuation(p, m)+1-max(x.get(p, 0), y.get(p, 0)))
                for p in x.keys() | y.keys() if x.get(p) != y.get(p)), default=0)


def last(m):
    assert m >= 3
    p = 3 if m & (m-1) == 0 else 2
    return p, valuation(p, m)


def classes(m, t):
    """Count distinguishable states using all multipliers up through t."""
    need = dict(factors(m))
    all_states = impossible = 1
    for p, e in axes(m).items():
        power = count = 1
        while count <= e and power*p <= t:
            power *= p
            count += 1
        all_states *= count
        impossible *= max(0, count-need.get(p, 0))
    return all_states-impossible


def layer(m):
    """Divisors of m! not dividing (m-1)!."""
    powers = [[p**j for j in range(e+1)] for p, e in axes(m).items()]
    prev = factorial(m-1)
    return sorted(a for a in map(prod, product(*powers)) if prev % a)


def literal(a):
    m = v = 1
    while v % a:
        m += 1
        v *= m
    return m


def audit():
    pairs = observations = 0
    for m in range(3, 11):
        row = layer(m)
        assert all(literal(a) == threshold(factors(a), 1) == m for a in row)
        tests = probes(m)
        signatures = {a: () for a in row}
        full = {a: () for a in row}
        for t in range(1, tests[-1]+1):
            before = len(set(signatures.values()))
            for a in row:
                k = literal(a*t)
                observations += 1
                signatures[a] += (k == m,)
                full[a] += (k,)
            count = len(set(signatures.values()))
            assert count == classes(m, t) == len(set(full.values()))
            assert (count > before) == (t in tests)
        for a, b in combinations(row, 2):
            first = next(i for i, (x, y) in enumerate(zip(full[a], full[b]), 1) if x != y)
            assert split(m, a, b) == first
            pairs += 1
        assert count == len(row)
    for m in range(3, 257):
        p, e = last(m)
        assert probes(m)[-1] == p**e
        for j in (e-1, e):
            assert factorial(m) % p**j == 0 and p**j % m
    print(pairs, "pairs,", observations, "direct index readings")

def audit_sk():
    costs = []
    for m in range(3, 7):
        row = layer(m)
        for a, b in [*combinations(row, 2), (row[0], row[0])]:
            term = app(SEPARATE, numeral(m), record(a, b), "none", I)
            out, cost = reduce_both(app(term, "f", "x"))
            if a == b:
                assert out == app("none", "f", "x")
            else:
                assert number(out) == split(m, a, b)
            costs.append(cost)
    for m in [*range(3, 18), 24, 31, 32, 33, 63, 64]:
        ((tag, p), e), cost = reduce_both(app(LAST, numeral(m), SHOW))
        assert tag == "pair" and (number(p), number(e)) == last(m)
        costs.append(cost)
        if m <= 8:
            value, cost = read(app(LAST, numeral(m), POWER))
            assert value == probes(m)[-1]
            costs.append(cost)
    print(len(costs), "SK observations, max", max(costs), "steps")
    print("STEP and LAST leaves:", leaves(STEP), leaves(LAST))


if __name__ == "__main__":
    audit()
    audit_sk()
