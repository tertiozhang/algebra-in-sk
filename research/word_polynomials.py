"""Compile j = P(i+j) by letting a word supply letters to its own next run."""
from itertools import product

from analyze import fmt
from associativity_probe import JUDGE, YES, NO, measure
from clock_bit import I, abstract, app, leaves
from free_products import classify
from infinite_grid import point, power
from quadratic_words import LETTERS, decode, reduce_free as nf, word


def prepend(k, op):
    # Prefix a fixed B-power to a unary word action.
    if not k:
        return op
    body = "h" if op == I else (op, "h")
    for c in power(k):
        body = c, body
    return abstract("h", body)


def program(coeffs):
    """Coefficients go from highest degree to constant, as in Horner's rule."""
    pos, neg = prepend(coeffs[0], I), prepend(-coeffs[0], I)
    for k in coeffs[1:]:
        # Erase A,a. Feed the previous actions to B,b in opposite orders.
        pos, neg = (prepend(k, app("x", I, pos, I, neg)),
                    prepend(-k, app("x", I, neg, I, pos)))
    body = app("x", *LETTERS, (neg, ("a", "z")))
    rule = abstract("xABabz", body)
    return rule, abstract("x", (JUDGE, (rule, "x")))


def run(pair, x, target, j):
    rule, judge = pair
    value = nf(decode((rule, word(x))))
    assert value == nf(x + power(-target) + "a")
    assert classify(value) == (target == j)
    cost = measure((judge, word(x)), YES if target == j else NO)
    return dict(target=target, reduced=value, yes=target == j, steps=cost)


def build():
    fixed, nested = program((2, 0)), program((1, 0, 0))
    samples = []
    for j, t in product(range(4, -5, -1), range(-2, 3)):
        i = t-j
        x = point(i, j)
        cases = [run(fixed, x, 2*t, j), run(nested, x, t*t, j)]
        samples.append(dict(i=i, j=j, t=t, x=x, cases=cases))
    ops = [fixed[1], nested[1]]
    return dict(samples=samples, leaves=list(map(leaves, ops)),
                terms=[fmt(op).upper() for op in ops])


def audit():
    # Include inverse pairs that cross the marker and shifts of either sign.
    polys = [(0,), (-1,), (1, -1), (-1, 2, 1), (1, 0, 0, 0)]
    for coeffs in polys:
        pair = program(coeffs)
        answers = set()
        for i, j in product(range(-1, 2), repeat=2):
            t = i+j
            target = sum(k*t**n for n, k in enumerate(reversed(coeffs)))
            x = power(i) + "AaABb" + power(j)
            answers.add(run(pair, x, target, j)["yes"])
        assert answers == {False, True}
    print("Non-reduced inputs checked:", len(polys)*9)


if __name__ == "__main__":
    data = build()
    for k in range(2):
        rows = [s["cases"][k] for s in data["samples"]]
        print(data["leaves"][k], sum(r["yes"] for r in rows),
              sum(r["steps"] for r in rows), max(r["steps"] for r in rows))
    audit()
