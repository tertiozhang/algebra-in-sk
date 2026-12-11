"""Fixed divisors from value probes, or from coefficients in a falling-factorial basis."""
from itertools import combinations, product
from math import factorial, gcd, prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_steps import P, ZERO
from partitions import CONS, FOLD, NIL, number, reduce_both
from quadratic_actions import ADD, O, PAIR, point
from signed_quadratics import TRIM, Z_MUL
from strong_divisibility import EQUAL, GCD

# Integers are differences of two naturals. Read their magnitude after cancellation.
MAG = abstract("v", app(TRIM, "v", PLUS))
up = abstract("ab", app("b", (K, app(PAIR, "a", (P, "b"))), app(PAIR, (NEXT, "a"), "b")))
down = abstract("ab", app("a", (K, app(PAIR, (P, "a"), "b")), app(PAIR, "a", (NEXT, "b"))))
UP = abstract("v", ("v", up))
DOWN = abstract("v", ("v", down))
# Horner nesting in the falling-factorial basis: c + x * rest(x-1).
product_tail = app(ADD, "c", app(Z_MUL, "x", ("f", (DOWN, "x"))))
NEST = abstract("cfx", ("x", abstract("ab", app(EQUAL, "a", "b", "c", product_tail))))
VALUE = abstract("l", app(FOLD, NEST, (K, O), "l"))

# Once the accumulator is 1, the remaining calls need no evaluation.
STOP = abstract("xg", "g")
take = app("h", (UP, "x"), app(GCD, "g", (MAG, ("f", "x"))))
PROBE = abstract("fhxg", app(EQUAL, "g", I, I, take))
SCAN = abstract("nfxg", app("n", (PROBE, "f"), STOP, "x", "g"))
ALL = abstract("dfx", app(SCAN, (NEXT, "d"), "f", "x", ZERO))
factor_step = abstract("hbw", app("h", (NEXT, "b"), app(B, "b", "w")))
FACTORIAL = abstract("d", app("d", factor_step, (K, I), I, I))
MONIC = abstract("dfx", app(SCAN, "d", "f", "x", (FACTORIAL, "d")))

# A fold over coefficients only. At index k the weight is k! and the next multiplier is k+1.
END = abstract("bwg", "g")
WEIGH = abstract("chbwg", app(EQUAL, "g", I, I,
    app("h", (NEXT, "b"), app(B, "b", "w"), app(GCD, "g", app(B, "w", (MAG, "c"))))))
WEIGHTS = abstract("l", app(FOLD, WEIGH, END, "l", I, I, ZERO))


def integer(x, padding=0):
    return point(max(x, 0) + padding, max(-x, 0) + padding)


def coefficients(values):
    out = NIL
    for value in reversed(values):
        out = app(CONS, integer(value), out)
    return out


def eval_falling(coeffs, x):
    value = 0
    for k in reversed(range(len(coeffs))):
        value = coeffs[k] + (x - k) * value
    return value


def divisor_by_weights(coeffs):
    return gcd(*(factorial(k) * a for k, a in enumerate(coeffs)))


def observe(term):
    value, steps = reduce_both(app(term, "f", "x"))
    return number(value), steps

# Coefficients are in the order 1, x, x(x-1), ... . The list includes repeats
# of a degree with a different constant, and one nonmonic polynomial.
EXAMPLES = (
    ("x(x − 1)", (0, 0, 1), 0),
    ("x(x − 1)(x − 2)", (0, 0, 0, 1), 0),
    ("x(x − 1)(x − 2) + 2", (2, 0, 0, 1), 0),
    ("x(x − 1)(x − 2)(x − 3)", (0, 0, 0, 0, 1), 0),
    ("x² − 2", (-2, 1, 1), -1),
    ("2x + 2", (2, 2), -1),
    ("x + 3", (3, 1), 1),
    ("Zero polynomial", (0,), 0),
)


def eval_powers(coeffs, x):
    return sum(a * x**k for k, a in enumerate(coeffs))


def residues_oracle(coeffs):
    """Any nonzero value provides a modulus independently of the factorial bound."""
    if not any(coeffs):
        return 0
    probes = [abs(eval_powers(coeffs, x)) for x in range(-len(coeffs), len(coeffs) + 1)]
    modulus = min(v for v in probes if v)
    values = [eval_powers(coeffs, x) for x in range(modulus)]
    fixed = gcd(modulus, *values)
    # For this particular polynomial two suitably chosen values realize the gcd.
    assert any(gcd(modulus, y) == fixed for y in values)
    return fixed


def audit_polynomials():
    checked = 0
    for length in range(1, 6):
        for coeffs in product(range(-2, 3), repeat=length):
            if length > 1 and coeffs[-1] == 0:
                continue
            d = length - 1
            expected = residues_oracle(coeffs)
            for start in (-4, -1, 0, 2):
                values = [eval_powers(coeffs, start + j) for j in range(length)]
                assert gcd(*values) == expected
                assert gcd(factorial(d) * coeffs[-1], *values[:-1]) == expected
                differences = []
                while values:
                    differences.append(values[0])
                    values = [b - a for a, b in zip(values, values[1:])]
                falling = []
                for k, v in enumerate(differences):
                    b, rem = divmod(v, factorial(k))
                    assert rem == 0
                    falling.append(b)
                assert divisor_by_weights(falling) == expected
                for t in (-3, length + 1):
                    assert eval_falling(falling, t) == eval_powers(coeffs, start + t)
            checked += 1
    print("Integer polynomials checked by full residues, at four starts:", checked)


def audit_witnesses():
    possible = windows = adaptive = 0
    for d in range(1, 9):
        cap = factorial(d)
        for q in range(1, cap + 1):
            if cap % q == 0:
                b = (q,) + (0,) * (d - 1) + (1,)
                assert divisor_by_weights(b) == q
                possible += 1
    for d in range(1, 7):
        for nodes in combinations(range(-3, 7), d + 1):
            if nodes[-1] - nodes[0] == d:
                continue
            def witness(x):
                return prod(x - y for y in nodes[1:])
            bad = gcd(*(witness(x) for x in nodes))
            good = gcd(*(witness(x) for x in range(d + 1)))
            assert bad > factorial(d) and factorial(d) % good == 0
            windows += 1
        if d < 2:
            continue
        for probes in combinations(range(-3, 7), d - 1):
            def base(x):
                return prod(x - j for j in range(d))
            def changed(x):
                return base(x) + prod(x - a for a in probes)
            assert all(base(x) == changed(x) for x in probes)
            assert gcd(*(base(x) for x in range(d + 1))) == factorial(d)
            assert gcd(*(changed(x) for x in range(d + 1))) < factorial(d)
            adaptive += 1
    print("Realized divisors / gapped windows / indistinguishable query sets:", possible, windows, adaptive)


def audit_sk():
    costs = []
    for label, b, start in EXAMPLES:
        data = coefficients(b)
        oracle = VALUE, data
        d = numeral(len(b) - 1)
        terms = [(WEIGHTS, data), app(ALL, d, oracle, integer(start))]
        if b[-1] == 1:
            terms.append(app(MONIC, d, oracle, integer(start)))
        expected = divisor_by_weights(b)
        for term in terms:
            answer, steps = observe(term)
            assert answer == expected, (label, answer)
            costs.append(steps)
        for x in range(start, start + len(b)):
            term = (MAG, (oracle, integer(x)))
            answer, steps = observe(term)
            assert answer == abs(eval_falling(b, x))
            costs.append(steps)
    # The degree promise does real work. A lower declared degree can miss a value.
    falling_two = VALUE, coefficients((0, 0, 1))
    answer, steps = observe(app(ALL, I, falling_two, integer(0)))
    assert answer == 0
    costs.append(steps)
    # Once gcd = 1, the evaluator can discard an unfilled tail or value oracle.
    for term, expected in ((app(MONIC, I, "unused", integer(-2)), 1),
                           ((WEIGHTS, app(CONS, integer(1), app(CONS, "unused", NIL))), 1),
                           (app(ALL, ZERO, (K, integer(-4, padding=2)), integer(0)), 4)):
        answer, steps = observe(term)
        assert answer == expected
        costs.append(steps)
    print("Two-reducer readings and peak steps:", len(costs), max(costs))


def build():
    ops = dict(value=VALUE, magnitude=MAG, all=ALL, monic=MONIC, weights=WEIGHTS)
    return dict(terms={name: fmt(t).upper() for name, t in ops.items()},
                examples=[dict(label=label, coefficients=b, start=x) for label, b, x in EXAMPLES])


if __name__ == "__main__":
    audit_polynomials()
    audit_witnesses()
    audit_sk()
