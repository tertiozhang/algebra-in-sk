"""Required and optional boxes. Read a power by differences or grow a row."""
from itertools import product
from math import comb

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_steps import P, ZERO
from permutation_sign import read
from signed_quadratics import ADD, NEG, PAIR, TRIM, read_pair


# Signed forward difference of a function. Church application n x means x^n.
POWER = abstract("nx", app(PAIR, ("n", "x"), ZERO))
DELTA = abstract("fx", app(ADD, ("f", (NEXT, "x")), (NEG, ("f", "x"))))
DIFF = abstract("njr", app("j", DELTA, (POWER, "n"), "r"))

# f k counts the old row. At k=0 the multiplier kills the predecessor branch.
BASE = abstract("j", app("j", (K, ZERO), I))
stay = app(B, app(PLUS, "r", "j"), ("f", "j"))
open_box = app(B, "j", ("f", (P, "j")))
GROW = abstract("rfj", app(PLUS, stay, open_box))
FILL = abstract("njr", app("n", (GROW, "r"), BASE, "j"))

# Inverse binomial transforms on signed sequences starting at zero.
JOIN = abstract("fx", app(ADD, ("f", "x"), ("f", (NEXT, "x"))))
ENCODE = abstract("fj", app("j", DELTA, "f", ZERO))
DECODE = abstract("fj", app("j", JOIN, "f", ZERO))


def build():
    terms = dict(power=POWER, delta=DELTA, diff=DIFF, base=BASE, grow=GROW, fill=FILL)
    return {name: fmt(t).upper() for name, t in terms.items()}


def signed_counts(n, k, r):
    terms = [comb(k, i) * (r+k-i)**n for i in range(k+1)]
    return sum(terms[::2]), sum(terms[1::2])


def audit():
    # Truncating a negative intermediate difference destroys the next one.
    pulse = abstract("x", app(PAIR, (BASE, "x"), ZERO))
    cut = abstract("fx", app(("f", "x"), P, ("f", (NEXT, "x"))))
    assert read_pair(app(DELTA, (DELTA, pulse), ZERO)) == (1, 0)
    assert read(app(cut, (cut, BASE), ZERO)) == 0

    # Compare by difference, since the pair need not be canonical.
    for seq in [pulse, (POWER, numeral(2)), (DELTA, pulse)]:
        for i in range(4):
            x = numeral(i)
            a, b = read_pair((seq, x))
            for f, g in [(ENCODE, DECODE), (DECODE, ENCODE)]:
                u, v = read_pair(app(f, (g, seq), x))
                assert u+b == v+a
    print("24 signed round trips")

    cases = list(product(range(5), range(4), range(2))) + [(4, 4, 0)]
    for n, k, r in cases:
        args = list(map(numeral, (n, k, r)))
        signed = app(DIFF, *args)
        plus, minus = read_pair(signed)
        assert (plus, minus) == signed_counts(n, k, r)
        expected = sum(all(i in word for i in range(k))
                       for word in product(range(k+r), repeat=n))
        assert read(app(FILL, *args)) == plus-minus == expected
        if (n, k, r) in [(0, 0, 0), (2, 3, 0), (3, 2, 1), (3, 3, 0), (4, 3, 0)]:
            assert read_pair((TRIM, signed)) == (expected, 0)
            print((n, k, r), plus, "-", minus, "=", expected)

    # Independent integer check, including reconstruction by the occupied subset.
    for r in range(6):
        row = [1] + [0]*20
        for n in range(21):
            for k, x in enumerate(row):
                plus, minus = signed_counts(n, k, r)
                assert plus-minus == x
                assert sum(comb(k, j)*row[j] for j in range(k+1)) == (k+r)**n
            row = [(k+r)*x + (k*row[k-1] if k else 0) for k, x in enumerate(row)]
    print(len(cases), "SK comparisons, 5 SK cancellations, 2646 integer checks")
    print("S/K leaves:", [leaves(t) for t in (POWER, DELTA, DIFF, BASE, GROW, FILL)])


if __name__ == "__main__":
    audit()
