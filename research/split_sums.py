"""Which proper coprime split sums certify their common divisors?"""
from collections import Counter
from functools import cache
from itertools import combinations
from math import gcd, prod

from analyze import fmt
from clock_bit import abstract, app, leaves
from four_splits import det
from lamp_matching import CONS, NO, YES, listing
from observable_states import selector
from sk_engine import reduce_both

STEP = abstract("zeagr", app(("e", ("a", ("a", "z"))), ("g", ("a", "r")), NO))
TEST = abstract("zehl", app("l", app(STEP, "z", "e"), "h", "z"))
CASES = ((2, 3, 7, 13), (2, 5, 7, 11), (3, 5, 17), (2, 7, 13, 43), (2, 3, 5, 7, 11))
MODS = (2, 3, 5, 8)
LIMIT = 50000


def cuts(r):
    # Always put the last block on the right. Exclude the empty left side.
    return range(1, 1 << (r-1))


def basis(r):
    assert r >= 3
    return tuple(1 << i for i in range(r-1)) + (3,)


def plan_det(r, plan):
    return det(tuple((1,) + tuple(s >> i & 1 for i in range(r-1)) for s in plan))


def sums(blocks):
    n = prod(blocks)
    for mask in cuts(len(blocks)):
        left = prod(x for i, x in enumerate(blocks) if mask >> i & 1)
        yield mask, left+n//left


def common(blocks):
    assert len(blocks) >= 3
    return gcd(prod(blocks)+1, *(a*a-1 for a in blocks))


@cache
def action(m, a):
    # A block acts directly on a remainder selector.
    return abstract("i", app("i", *(selector(m, a*j % m) for j in range(m))))


@cache
def program(m):
    assert m >= 2

    def equals(index):
        return abstract("i", app("i", *(YES if j == index else NO for j in range(m))))

    return app(TEST, selector(m, 1), equals(1), equals(m-1))


def read(blocks, m):
    if len(blocks) < 3:
        raise ValueError('need three or more blocks')
    cards = listing([action(m, a % m) for a in blocks])
    out, steps = reduce_both(app(program(m), cards, "yes", "no"), LIMIT)
    assert out in ("yes", "no")
    return out == "yes", steps


def terms():
    def sk(t):
        return fmt(t).upper()
    return dict(cons=sk(CONS), empty=sk(NO), cases=CASES, basis=[basis(len(a)) for a in CASES],
                tests=[dict(m=m, test=sk(program(m)),
                            actions=[sk(action(m, a)) for a in range(m)]) for m in MODS])


def verify():
    for r in range(3, 6):
        sizes = Counter(abs(plan_det(r, plan)) for plan in combinations(cuts(r), r))
        assert abs(plan_det(r, basis(r))) == 1
        print("blocks", r, "determinants", sizes)
    values = dict(sums(CASES[0]))
    assert gcd(*(values[i] for i in (1, 2, 4, 7))) == 5
    assert gcd(*values.values()) == 1
    assert gcd(2+3, 2*3+1, 2*2-1) == 1 and dict(sums((2, 3))) == {1: 5}
    total = peak = 0
    pool = (2, 3, 4, 5, 7, 8, 9, 11, 13, 17, 19, 25)
    for r in range(3, 7):
        for blocks in combinations(pool, r):
            if any(gcd(a, b) != 1 for a, b in combinations(blocks, 2)):
                continue
            vals = dict(sums(blocks))
            g = gcd(*vals.values())
            assert g == common(blocks) == gcd(*(vals[i] for i in basis(r)))
            for m in MODS:
                good, steps = read(blocks, m)
                assert good == (g % m == 0)
                total += 1
                peak = max(peak, steps)
    for blocks in CASES:
        print(blocks, list(sums(blocks)), common(blocks))
        for m in MODS:
            assert read(blocks, m)[0] == (common(blocks) % m == 0)
    print("leaves", leaves(TEST), "SK checks", total, "peak", peak)
    # Force a complete scan on a very large family. All but one block act as 1.
    long = [2]
    for p in range(7, 2000, 3):
        if all(p % i for i in range(2, p)):
            long.append(p)
        if len(long) == 64:
            break
    assert len(long) == 64
    good, steps = read(long, 3)
    assert good and common(long) % 3 == 0
    print("64 blocks, proper splits", 2**63-1, "SK steps", steps)


if __name__ == "__main__":
    verify()
