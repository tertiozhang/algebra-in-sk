"""Invert tree actions. Compile positive corrections or give a degree-two obstruction."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb

from analyze import fmt
from clock_bit import abstract
from consecutive_runs import PAIR
from forward_steps import AT, PAD, RIGHT, UNIT, ZEROS
from natural_numbers import K, app, numeral
from product_windows import ADD, TREE
from sum_boxes import run_number


def balance(rules):
    """Return balanced arities and D with Phi(z)-Phi0(z)=(z-1)^2 D(z)."""
    row = sorted(rules)
    if not row or row[0] < 0:
        raise ValueError("nonempty list of nonnegative arities required")
    spread = []
    while row[-1]-row[0] >= 2:
        spread.extend(range(row[0], row[-1]-1))
        row[0] += 1
        row[-1] -= 1
        row.sort()
    return tuple(row), tuple(spread)


def second(rules, d):
    a = len(rules)
    return d*a*(2*sum(rules)-(d+1)*a)//2


def plan(rules, d):
    """Pairs (i,j) with multiplicity stand for the operators Y^i Tree^j."""
    if d < 1:
        raise ValueError("positive layer count required")
    even, _ = balance(rules)
    if second(rules, d) < 0:
        raise ValueError("negative coefficient at degree two")
    powers = Counter(b-i for b in even for i in range(1, d+1))
    out = Counter()
    for j in range(1, d+1):
        count = powers[-j]
        if count:
            assert powers[j] >= count
            powers[j] -= count
            powers[0] += 2*count
            for a, b, u, v in product(even, even, range(j), range(j)):
                assert a+b >= j
                out[3, a+b-j+u+v] += count
    for j, count in powers.items():
        if j >= 0 and count:
            out[1, j] += count
    return out


def mul(a, b):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1)) for j in range(len(a)))


def plus(*rows):
    return tuple(map(sum, zip(*rows)))


def one(n):
    return (1,) + (0,)*(n-1)


def powers(row, last):
    result = [one(len(row))]
    for _ in range(last):
        result.append(mul(result[-1], row))
    return result


def shift(row, places=1):
    return ((0,)*places + row)[:len(row)]


def series(rules, n):
    t = one(n)
    for _ in range(n-1):
        p = powers(t, max(rules))
        t = (1,) + plus(*(p[i] for i in rules))[:-1]
    return t


def forced(row):
    # If C^d = 1 + H C^d, each next value of H is forced by earlier ones.
    assert row[0] == 1
    h = [0]
    for j in range(1, len(row)):
        h.append(row[j]-sum(h[i]*row[j-i] for i in range(1, j)))
    return tuple(h)


def evaluate(rules, d, tree):
    _, spread = balance(rules)
    pieces = plan(rules, d)
    p = powers(tree, max(max(rules), max(j for _, j in pieces)))
    unit = one(len(tree))
    y = shift(unit)
    if spread:
        block = mul(plus(*(p[i] for i in rules)), plus(*(p[i] for i in spread)))
        for _ in range(len(tree)//2):
            y = shift(plus(unit, shift(mul(block, y))))
    ys = powers(y, 3)
    terms = [tuple(c*a for a in mul(ys[i], p[j])) for (i, j), c in pieces.items()]
    return plus(*terms)


# Natural streams and their formal differences. Never normalize an entire stream.
EMPTY = ZEROS, ZEROS
CUT = abstract("t", (PAD, app(numeral(2), TREE, "t")))
LIFT = abstract("hab", app(PAIR, app(ADD, "a", ("h", "b")),
                             app(ADD, "b", ("h", "a"))))
BACK = abstract("hp", ("p", (LIFT, "h")))
UNDO = BACK, CUT


def add_streams(terms):
    terms = iter(terms)
    out = next(terms, EMPTY)
    for term in terms:
        out = app(ADD, out, term)
    return out


def repeat(count, action, t):
    if count == 0:
        return t
    if count == 1:
        return action, t
    return app(numeral(count), action, t)


def forest_sum(arities, op, t):
    return add_streams(repeat(i, op, t) for i in arities)


@cache
def tree_op(rules):
    tail = forest_sum(rules, ("g", "g"), "f")
    grow = abstract("gf", app(ADD, "f", (PAD, tail)))
    return grow, grow


@cache
def delay_op(rules):
    _, spread = balance(rules)
    if not spread:
        return PAD
    # Y f = X f + X^2 Phi(Tree) D(Tree) (Y f).
    spread_term = forest_sum(spread, "t", app("g", "g", "f"))
    tail = forest_sum(rules, "t", spread_term)
    body = abstract("tgf", (PAD, app(ADD, "f", (PAD, tail))))
    step = body, tree_op(rules)
    return step, step


@cache
def correction(rules, d):
    parts = plan(rules, d)
    terms = []
    for (delay, exponent), weight in sorted(parts.items()):
        term = repeat(delay, "y", repeat(exponent, "t", "f"))
        if weight > 1:
            term = app(numeral(weight), (ADD, term), EMPTY)
        terms.append(term)
    body = abstract("tyf", add_streams(terms))
    return app(body, tree_op(rules), delay_op(rules))


def split_seven():
    """Corrections for two equal stages Q and one stage R on rules (1,2,2)."""
    tree = tree_op((1, 2, 2))
    # E f = f + X T(E f), hence E = 1/(1-XC).
    grow = abstract("tgf", app(ADD, "f", (PAD, ("t", app("g", "g", "f")))))
    step = grow, tree
    e = step, step

    def stage(weights, extra):
        target = app(numeral(2), "e", "f") if extra else "f"
        tail = forest_sum((i for i, k in enumerate(weights) for _ in range(k)), "t", target)
        first = app(numeral(7), (ADD, (PAD, "f")), EMPTY)
        body = app(ADD, first, app(numeral(3), PAD, tail))
        return app(abstract("tef", body), tree, e)

    return stage((0, 2, 8, 8), False), stage((1, 9, 8, 2), True)


def audit_seven():
    n = 32
    unit = one(n)
    c = series((1, 2, 2), n)
    p = powers(c, 7)

    def scale(k, row):
        return tuple(k*x for x in row)

    def polynomial(weights):
        return plus(*(scale(k, p[i]) for i, k in enumerate(weights)))

    # Compute the geometric sum independently, then compare the entire product.
    e = plus(*(shift(ci, i) for i, ci in enumerate(powers(c, n-1))))
    head = scale(7, shift(unit))
    hq = plus(head, shift(polynomial((0, 2, 8, 8)), 3))
    hr = plus(head, shift(mul(mul(e, e), polynomial((1, 9, 8, 2))), 3))
    assert hq[:4] == (0, 7, 0, 18) and hr[:4] == (0, 7, 0, 20)
    state = p[7]
    for h in (hq, hq, hr):
        state = plus(state, scale(-1, mul(h, state)))
    assert state == unit
    print("Seven layers undone in three stages on", n, "coefficients")


def observe(t, i):
    return run_number(app(AT, numeral(i), t))


def build():
    ops = dict(tree=TREE, at=AT, unit=UNIT, empty=EMPTY, pair=PAIR, back=BACK, undo=UNDO)
    ops.update({f"h{d}": correction((3,), d) for d in range(1, 6)})
    return {k: fmt(t).upper() for k, t in ops.items()}


def audit_series():
    rows = cuts = accepted = 0
    n = 9
    for size in range(1, 5):
        for rules in combinations_with_replacement(range(7), size):
            rows += 1
            even, spread = balance(rules)
            assert max(even)-min(even) <= 1 and sum(even) == sum(rules)
            for z in range(8):
                assert (sum(z**i for i in rules) - sum(z**i for i in even)
                        == (z-1)**2 * sum(z**i for i in spread))
            tree = series(rules, n)
            base = powers(series(even, n), 12)
            for d, row in enumerate(powers(tree, 12)[1:], 1):
                h = forced(row)
                assert h[1] == size*d and h[2] == second(rules, d)
                if min(h) < 0:
                    assert h[2] < 0
                    try:
                        plan(rules, d)
                    except ValueError:
                        cuts += 1
                    else:
                        raise AssertionError("invalid positive plan")
                else:
                    assert h == evaluate(rules, d, tree)
                    simpler = forced(base[d])
                    assert all(a >= b for a, b in zip(h, simpler))
                    assert (h[3] > simpler[3]) == bool(spread)
                    accepted += 1
    print("rule lists, positive corrections, degree-two obstructions", rows, accepted, cuts)

    # Check a staged inverse on a longer prefix, even at larger depths.
    for m in range(1, 7):
        tree = series((m,), 20)
        rows = powers(tree, 40)
        width = 2*m-1
        for d in range(1, 41):
            state = rows[d]
            for start in range(0, d, width):
                h = evaluate((m,), min(width, d-start), tree)
                state = tuple(a-b for a, b in zip(state, mul(h, state)))
                assert state == rows[max(0, d-start-width)]
    print("240 staged inversions on 20 coefficients")


def audit_sk():
    count = peak = 0

    def check(t, expected):
        nonlocal count, peak
        for i, v in enumerate(expected):
            actual, steps = observe(t, i)
            assert actual == v, (i, actual, v)
            count += 1
            peak = max(peak, steps)

    q, r = split_seven()
    check((q, UNIT), (0, 7, 0, 18))
    check((r, UNIT), (0, 7, 0, 20))
    assert tree_op((3,)) == TREE
    for rules, d, n in [((3,), 1, 5), ((3,), 5, 5), ((0, 2), 1, 4),
                         ((2, 3), 4, 4), ((1, 5), 5, 3)]:
        t = series(rules, n)
        check((tree_op(rules), UNIT), t)
        check((correction(rules, d), UNIT), forced(powers(t, d)[-1]))

    for d in range(1, 7):
        image = repeat(d, TREE, UNIT)
        row = (1, d, 3*d+comb(d, 2))
        check(image, row)
        signed = app(PAIR, image, EMPTY)
        result = repeat(d, UNDO, signed)
        raw = (1, d, 3*d+2*comb(d, 2))
        check((result, K), raw)
        check((result, RIGHT), (0, *raw[1:]))
        if d <= 5:
            single = app(BACK, correction((3,), d), signed)
            check((single, K), row)
            check((single, RIGHT), (0, *row[1:]))
        # Inverting the unit itself exposes both signs of the reciprocal.
        inv = repeat(d, UNDO, app(PAIR, UNIT, EMPTY))
        check((inv, K), (1, 0, comb(d, 2)))
        check((inv, RIGHT), (0, d, 2*d))

    # One copy of Unit on both sides must leave the represented input unchanged.
    extra = app(PAIR, app(ADD, (TREE, UNIT), UNIT), UNIT)
    changed = UNDO, extra
    check((changed, K), (2, 2, 5))
    check((changed, RIGHT), (1, 2, 5))
    print("SK observations and peak steps", count, peak)


if __name__ == "__main__":
    audit_series()
    audit_seven()
    audit_sk()
