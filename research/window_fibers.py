"""Recover natural-valued labelled circles from one or more cyclic window reports."""
from collections import defaultdict
from itertools import combinations, product
from math import comb, gcd

from analyze import fmt
from balance_weights import HEAD, TAIL
from circle_order import LE
from clock_bit import abstract
from divisor_levels import SUB
from factorial_marks import vector
from forward_steps import AT
from natural_numbers import K, PLUS, TIMES, app, numeral
from number_choice import V6, choose
from number_division import DIV
from number_steps import ZERO
from partitions import FOLD, number, reduce_both
from pascal import PASCAL

FIELD = abstract("ir", (HEAD, app("i", TAIL, "r")))
HOP = abstract("uvh", app(SUB, app(PLUS, "h", "v"), "u"))
EDGE = abstract("ijfr", app(HOP, ("i", "r"), ("j", "r"), ("f", "r")))
START = K, ZERO
FREE = abstract("qyb", app(DIV, app(SUB, "y", "b"), "q", K))
WAYS = abstract("mh", app(AT, "h", (PASCAL, app(PLUS, "m", "h"))))
LOW = abstract("bmq", app(PLUS, "b", app(TIMES, "q", "m")))

SUM = app(FOLD, PLUS, ZERO)
FITS = abstract("ybl", choose(V6, "y", app(PLUS, "b", "l"), ZERO, K, ZERO))
part = app(TIMES, app(WAYS, "z", "u"), app(WAYS, app(SUB, "m", "z"), "v"))
SLICE = abstract("muvz", app(LE, "z", "m", part, ZERO))
REFINE = abstract("muvlx", app(LE, "l", "x", app(SLICE, "m", "u", "v", app(SUB, "x", "l")), ZERO))


def layout(n, widths):
    """One closed walk from 0 visiting its whole component; depends only on the geometry."""
    if not widths or n < 1 or any(k < 1 or k > n for k in widths):
        raise ValueError("Expected at least one width between one and the circle size")
    d = gcd(n, *widths)
    # A single step size often already reaches the whole component.
    for r, k in enumerate(widths):
        if gcd(n, k) == d:
            steps = 0 if d == n else n//d
            tour = [(r, i*k % n, (i*k+1) % n) for i in range(steps)]
            return d, tour
    # Connect smaller cycles without trying possible assignments of values.
    tour = []
    seen = {0}
    stack = [(0, 0, None)]
    while stack:
        i, r, back = stack.pop()
        if r == len(widths):
            if back is not None:
                tour.append(back)
            continue
        stack.append((i, r+1, back))
        j = (i + widths[r]) % n
        if j not in seen:
            seen.add(j)
            edge = (r, i, (i+1) % n)
            tour.append(edge)
            stack.append((j, 0, (r, edge[2], i)))
    assert len(seen) == n//d
    return d, tour


def floor_term(n, tour, i):
    action = START
    for r, u, v in tour:
        before = FIELD, numeral(r*n + (i+u) % n)
        after = FIELD, numeral(r*n + (i+v) % n)
        action = app(EDGE, before, after, action)
    return action


def window(row, k, i):
    return sum(row[(i+j) % len(row)] for j in range(k))


def reports(row, widths):
    return tuple(tuple(window(row, k, i) for i in range(len(row))) for k in widths)


def compositions(m, d):
    if d == 1:
        yield (m,)
        return
    for t in range(m+1):
        for rest in compositions(m-t, d-1):
            yield (t,) + rest


def finish(widths, rows, base, d, slack):
    # This replay is necessary for raw reports, including fractional or conflicting readings.
    n = len(base)
    if any(min(base[a::d]) != 0 for a in range(d)):
        return None
    if any(rows[r][i] != window(base, k, i) + (k//d)*slack
           for r, k in enumerate(widths) for i in range(n)):
        return None
    return tuple(base), d, slack


def solve(n, widths, rows):
    d, tour = layout(n, widths)
    if len(rows) != len(widths) or any(len(row) != n for row in rows):
        raise ValueError("One report per width and one total per starting position required")
    if any(type(y) is not int or y < 0 for row in rows for y in row):
        raise ValueError("Reports are nonnegative integers")
    base = []
    for i in range(n):
        h = 0
        for r, u, v in tour:
            h = max(0, h + rows[r][(i+v) % n] - rows[r][(i+u) % n])
        base.append(h)
    k = widths[0]
    slack = max(0, rows[0][0] - sum(base[:k])) // (k//d)
    return finish(widths, rows, base, d, slack)


def read(term):
    out, steps = reduce_both(app(term, "f", "x"))
    return number(out), steps


def audit_sk():
    cases = [
        (3, (2,), ((1,1,1),)), (3, (2,), ((1,2,1),)),
        (4, (2,), ((1,2,3,2),)), (4, (2,), ((0,1,0,1),)),
        (4, (4,), ((2,2,2,2),)), (4, (2,), ((0,0,0,0),)),
        (6, (2,), ((3,)*6,)), (6, (3,), ((4,5,4,5,4,5),)),
        (6, (2,3), ((3,)*6,(4,5,4,5,4,5))),
        (6, (2,3), ((3,)*6,(4,5,4,4,4,5))),
    ]
    costs = []
    def observe(t):
        value, steps = read(t)
        costs.append(steps)
        return value
    for n, widths, rows in cases:
        packed = vector([numeral(y) for row in rows for y in row])
        d, tour = layout(n, widths)
        base = [observe((floor_term(n, tour, i), packed)) for i in range(n)]
        k = widths[0]
        base_sum = observe((SUM, vector([numeral(b) for b in base[:k]])))
        slack = observe(app(FREE, numeral(k//d), numeral(rows[0][0]), numeral(base_sum)))
        replay = True
        for width, row in zip(widths, rows):
            for i, y in enumerate(row):
                b = window(base, width, i)
                verdict, cost = reduce_both(app(FITS, numeral(y), numeral(b),
                                                 numeral((width//d)*slack), "yes", "no"))
                assert verdict in ("yes", "no")
                costs.append(cost)
                replay = replay and verdict == "yes"
        result = finish(widths, rows, base, d, slack)
        assert result == solve(n, widths, rows)
        assert (replay and all(min(base[a::d]) == 0 for a in range(d))) == (result is not None)
        if result is None:
            continue
        assert observe(app(WAYS, numeral(slack), numeral(d-1))) == comb(slack+d-1, d-1)
        for length in range(1, n+1):
            b = window(base, length, 0)
            assert observe(app(LOW, numeral(b), numeral(slack), numeral(length//d))) == b+(length//d)*slack
    for slack, d, s, low in ((3,2,1,3), (3,3,2,1), (2,4,2,1)):
        for x in range(low+slack+2):
            expected = sum(sum(t[:s])+low == x for t in compositions(slack,d))
            assert observe(app(REFINE, *(numeral(z) for z in (slack,s-1,d-s-1,low,x)))) == expected
    print("SK observations / peak steps:", len(costs), max(costs))


def audit():
    tested = 0
    for n in range(1, 7):
        width_sets = [(k,) for k in range(1, n+1)] + list(combinations(range(1, n+1), 2))
        # Each positive width determines the total, so this bound includes every preimage.
        circles = [row for total in range(5) for row in compositions(total, n)]
        for widths in width_sets:
            groups = defaultdict(set)
            for row in circles:
                groups[reports(row, widths)].add(row)
            for raw, expected in groups.items():
                base, d, m = solve(n, widths, raw)
                recovered = {tuple(b + t[i%d] for i,b in enumerate(base)) for t in compositions(m,d)}
                assert recovered == expected and len(recovered) == comb(m+d-1, d-1)
                for length in range(1, n+1):
                    q, s = divmod(length, d)
                    low = window(base, length, 0) + q*m
                    counts = defaultdict(int)
                    for row in recovered:
                        counts[window(row, length, 0)] += 1
                    if s:
                        assert counts == {low+z: comb(z+s-1,s-1)*comb(m-z+d-s-1,d-s-1)
                                          for z in range(m+1)}
                    else:
                        assert counts == {low: len(recovered)}
                tested += 1
    raw_tests = 0
    for n in range(1, 5):
        for k in range(1, n+1):
            # When totals are at most 3, every hidden entry is at most 3.
            images = {reports(row, (k,))[0] for row in product(range(4), repeat=n)}
            for raw in product(range(4), repeat=n):
                assert (solve(n, (k,), (raw,)) is not None) == (raw in images)
                raw_tests += 1
    joint = 0
    for n in (2, 3):
        for widths in combinations(range(1, n+1), 2):
            images = {reports(row, widths) for row in product(range(3), repeat=n)}
            for raw in product(product(range(3), repeat=n), repeat=2):
                assert (solve(n, widths, raw) is not None) == (raw in images)
                joint += 1
    # All three widths can be essential even when every individual reading is positive.
    ones = (1,)*30
    for widths, expected in [((6,10),3), ((6,15),10), ((10,15),126), ((6,10,15),1)]:
        base, d, m = solve(30, widths, reports(ones, widths))
        assert base == (0,)*30 and comb(m+d-1, d-1) == expected
    print("Complete fibers / arbitrary single and paired reports:", tested, raw_tests, joint)


def build():
    terms = dict(field=FIELD, edge=EDGE, start=START, free=FREE, ways=WAYS, low=LOW,
                 sum=SUM, fits=FITS, refine=REFINE)
    configs = []
    for n, widths in ((3,(2,)), (4,(2,)), (6,(2,)), (6,(3,)), (6,(2,3))):
        d, tour = layout(n, widths)
        configs.append(dict(n=n, widths=widths, classes=d, tour=tour))
    return dict(terms={key:fmt(t).upper() for key,t in terms.items()}, layouts=configs)


if __name__ == "__main__":
    audit()
    audit_sk()
