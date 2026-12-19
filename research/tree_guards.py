"""Filters that pass an exact signed tree state to the next graft."""
from collections import Counter
from functools import reduce
from itertools import combinations, product
from operator import and_

from analyze import fmt
from clock_bit import abstract
from natural_numbers import app
from sk_engine import reduce_both
from tree_pairs import ROWS, COLS, classify, compile_sk, synthesize
from tree_states import GRAFT, TAGS

ROOT = (GRAFT, TAGS[0])
UNDO = abstract("t", app(ROOT, (ROOT, "t")))
# Graft x (R^2 t) is coordinatewise multiplication. Square t to lose its sign.
PASS = abstract("xt", app(GRAFT, app(GRAFT, "x", (UNDO, "t")), (UNDO, "t")))
GUARD = abstract("hxy", app(PASS, "x", app("h", "x", "y")))


def candidates(lines):
    return {m for m in range(512) if classify(m) in ("allowed", "missing")
            and all(m & line != line for line in lines)}


def essential(m, masks):
    # Intersect *all* strict supersets. If they cannot produce m, no subfamily can.
    return reduce(and_, (n for n in masks if m != n and m & n == m), 511) != m


def chains(basis):
    plans = {}
    for size in (1, 2, 3):
        for stages in combinations(sorted(basis), size):
            plans.setdefault(reduce(and_, stages), stages)
    return plans


LEFT = candidates(ROWS)
BASIS = sorted(m for m in LEFT if essential(m, LEFT))
PLANS = chains(BASIS)


def terms():
    return dict(guard=fmt(GUARD).upper(), plans=PLANS,
                codes={m: synthesize(m, keep_left=True) for m in BASIS})


def verify():
    right = candidates(COLS)
    counts = len(LEFT & right), len(LEFT-right), len(right-LEFT), 427-len(LEFT | right)
    assert counts == (262, 78, 78, 9)
    assert set(PLANS) == LEFT
    assert Counter(m.bit_count() for m in BASIS) == {5: 18, 6: 24}
    maximal = [m for m in BASIS if m.bit_count() == 6]
    closure = {511}
    for m in maximal:
        closure |= {n & m for n in closure}
    assert len(closure-{511}) == 313 and 110 not in closure
    assert Counter(map(len, PLANS.values())) == {1: 42, 2: 252, 3: 46}
    codes = terms()["codes"]
    assert all(code and "x" in code and "y" in code for code in codes.values())
    programs = {m: (GUARD, compile_sk(code)) for m, code in codes.items()}
    calls = peak = 0
    for mask, plan in PLANS.items():
        for i, j in product(range(7), repeat=2):
            x, y = TAGS[i], TAGS[j]
            for m in plan:
                x, steps = reduce_both(app(programs[m], x, y), 50000)
                calls += 1
                peak = max(peak, steps)
            keep = i < 6 and j < 6 and mask >> (3*(i % 3)+j % 3) & 1
            assert x == TAGS[i if keep else 6], (mask, i, j)
    print("either, left only, right only, neither", counts)
    print("minimum stages", Counter(map(len, PLANS.values())))
    print("signed pairs", len(PLANS)*49, "SK stages", calls, "peak steps", peak)


if __name__ == "__main__":
    verify()
