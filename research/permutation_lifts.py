"""Which integer polynomials permute the residues at every power of a prime?"""
from itertools import permutations, product
from math import factorial

from analyze import fmt
from clock_bit import NOT, abstract
from difference_clocks import SUB, SUM
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_remainder import REM
from number_steps import ZERO
from partitions import number, reduce_both
from root_lifts import LOOK, PAIR
from strong_divisibility import EQUAL


# Predicates select their first argument for true and their second for false.
EVERY_STEP = abstract("qha", app(("q", "a"), ("h", (NEXT, "a")), ZERO))
EVERY = abstract("nq", app("n", (EVERY_STEP, "q"), (K, K), ZERO))
# r(a) and u(a) are the remainders modulo p² at a and a+p.
MOD_VALUE = abstract("pfa", app(REM, ("f", "a"), app(B, "p", "p")))
FRESH = abstract("lab", (NOT, app(EQUAL, ("l", "a"), ("l", "b"))))
ROW_OK = abstract("lrua", app(EQUAL, ("r", "a"), ("u", "a"), ZERO,
                              app(EVERY, "a", app(FRESH, "l", "a"))))
low = abstract("a", app(REM, ("r", "a"), "p"))
CHECK = abstract("pru", app(EVERY, "p", app(ROW_OK, low, "r", "u")))
TEST = abstract("pf", app(CHECK, "p", app(MOD_VALUE, "p", "f"),
                          abstract("a", app(MOD_VALUE, "p", "f", app(PLUS, "a", "p")))))
# Interpolate the square-modulus row through the values at digits 0 and 1.
AFFINE = abstract("mrut", app(SUM, "m", "r", app(B, "t", app(SUB, "m", "r", "u"))))
CUBE = abstract("x", app(B, "x", app(B, "x", "x")))
SQUARE = abstract("x", app(B, "x", "x"))
SHIFT = abstract("x", app(PLUS, "x", app(B, numeral(3), (SQUARE, "x"))))
FLAT = abstract("x", app(PLUS, "x", app(B, numeral(2), (CUBE, "x"))))
EXAMPLES = (
    ("identity", "x", I, (0, 1)),
    ("cube", "x³", CUBE, (0, 0, 0, 1)),
    ("shift", "x + 3x²", SHIFT, (0, 1, 3)),
    ("flat", "x + 2x³", FLAT, (0, 1, 0, 2)),
)


def polynomial(coefficients, x):
    value = 0
    for c in reversed(coefficients):
        value = value * x + c
    return value


def signature(p, f):
    rows = []
    for a in range(p):
        r = f(a) % (p*p)
        s = f(a+p) % (p*p)
        rows.append((r % p, r // p, ((s-r) // p) % p))
    return tuple(rows)


def apply_rows(p, rows, x):
    low, offset, slope = rows[x % p]
    return low + p * ((offset + slope * (x // p)) % p)


def permutes(p, rows):
    return len({low for low, _, _ in rows}) == p and all(s for _, _, s in rows)


def realize(p, rows, x):
    """Integer polynomial with the prescribed affine action on each residue class."""
    # Modular exponentiation evaluates the same polynomial modulo p².
    modulus = p*p
    return sum((1 - pow(x-a, p*(p-1), modulus)) * (b + p*c + v*(x-a))
               for a, (b, c, v) in enumerate(rows)) % modulus


def audit_tables():
    for p in (2, 3):
        m = p*p
        distinct = set()
        permutations = 0
        for rows in product(product(range(p), repeat=3), repeat=p):
            table = tuple(realize(p, rows, x) for x in range(m))
            assert table == tuple(apply_rows(p, rows, x) for x in range(m))
            assert signature(p, table.__getitem__) == rows
            assert permutes(p, rows) == (len(set(table)) == m)
            distinct.add(table)
            permutations += permutes(p, rows)
        assert len(distinct) == p**(3*p)
        assert permutations == factorial(p) * (p*(p-1))**p
        print("Prime / distinct polynomial tables / permutations:", p, len(distinct), permutations)


def audit_powers():
    checked = 0
    for coefficients in product(range(-2, 3), repeat=4):
        def f(x):
            return polynomial(coefficients, x)
        for p in (2, 3, 5):
            rows = signature(p, f)
            closed = permutes(p, rows)
            for a, (_, _, v) in enumerate(rows):
                assert v == sum(k*c*a**(k-1) for k,c in enumerate(coefficients) if k) % p
            for m in (p*p, p**3, p**4):
                assert closed == (len({f(x) % m for x in range(m)}) == m)
                checked += 1
    print("Direct permutation checks on prime powers:", checked)


def audit_ambiguity():
    witnesses = 0
    for p in (2, 3, 5, 7):
        for a, t in product(range(p), repeat=2):
            # Preserve the identity everywhere outside one fiber and at one query inside.
            rows = [(b, 0, 1) for b in range(p)]
            rows[a] = (a, t, 0)
            table = tuple(realize(p, rows, x) for x in range(p*p))
            assert {x for x, y in enumerate(table) if x != y} == {
                a + p*j for j in range(p) if j != t}
            assert len(set(table)) == p*p-p+1
            witnesses += 1
    for p in (2, 3, 5):
        affine = sum(all((order[0] + (order[1]-order[0])*t) % p == y
                         for t, y in enumerate(order)) for order in permutations(range(p)))
        assert affine == p*(p-1)
        print("Prime / affine digit permutations / all digit permutations:", p, affine, factorial(p))
    swap = list(range(25))
    swap[0], swap[5] = swap[5], swap[0]
    assert all(y % 5 == x % 5 for x, y in enumerate(swap))
    inferred = signature(5, swap.__getitem__)
    assert apply_rows(5, inferred, 10) == 20 and swap[10] == 10
    print("One-probe indistinguishable alternatives:", witnesses)


def lookup(values):
    table = I
    for n in reversed(values):
        table = app(PAIR, numeral(n), table)
    return LOOK, table


def read(t):
    out, steps = reduce_both(app(t, "f", "x"))
    return number(out), steps


def audit_sk():
    costs = []
    for p in (2, 3):
        m = p*p
        for name, _, f, coefficients in EXAMPLES:
            table = [polynomial(coefficients, x) % m for x in range(m)]
            want = int(len(set(table)) == m)
            for x, target in enumerate(table[:2*p]):
                got, steps = read(app(MOD_VALUE, numeral(p), f, numeral(x)))
                assert got == target
                costs.append(steps)
            for x, target in enumerate(table):
                t, a = divmod(x, p)
                term = app(AFFINE, *(numeral(n) for n in (m, table[a], table[a+p], t)))
                got, steps = read(term)
                assert got == target
                costs.append(steps)
            decision = app(CHECK, numeral(p), lookup(table[:p]), lookup(table[p:2*p]))
            for t in (decision, app(TEST, numeral(p), f)):
                got, steps = read(app(t, I, ZERO))
                assert got == want, (p, name, got)
                costs.append(steps)
    print("Two-reducer observations and maximum steps:", len(costs), max(costs))


def build():
    ops = dict(test=TEST, value=MOD_VALUE, affine=AFFINE)
    ops.update((name, op) for name, _, op, _ in EXAMPLES)
    return dict(terms={k: fmt(v).upper() for k, v in ops.items()},
                examples=[dict(key=name, label=label) for name, label, _, _ in EXAMPLES])


if __name__ == "__main__":
    audit_tables()
    audit_powers()
    audit_ambiguity()
    audit_sk()
