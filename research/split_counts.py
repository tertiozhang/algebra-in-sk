"""Exact counts for coprime split sums. Compare a pure SK fold with a linear host scan."""
from functools import cache
from itertools import combinations
from math import gcd, prod

from analyze import fmt
from clock_bit import I, abstract, app, leaves
from lamp_matching import YES, NO
from natural_numbers import PLUS, numeral
from observable_states import selector
from sk_engine import reduce_both
from split_sums import sums

ZERO = numeral(0)
BRANCH = abstract("abgxt", app(PLUS, app("g", ("a", "x"), "t"),
                              app("g", ("b", "x"), YES)))
CASES = ((5, (2, 3, 11)), (5, (2, 7, 11)), (5, (2, 3, 7, 13)),
         (7, (2, 23, 37, 79, 13)), (8, (3, 5, 17)), (7, (2, 3, 5)))
LIMIT = 200000


@cache
def units(m):
    assert m >= 2
    return tuple(a for a in range(1, m) if gcd(a, m) == 1)


def orbit(m, a):
    return min(a, pow(a, -1, m))


@cache
def reps(m):
    return tuple(a for a in units(m) if orbit(m, a) == a)


def count(m, blocks):
    """Inclusive and proper. The last block will be on the right."""
    assert len(blocks) >= 2
    if any(gcd(a, m) != 1 for a in blocks):
        return 0, 0
    v = {x: int(x == 1) for x in reps(m)}
    n = 1
    for a in blocks[:-1]:
        b = pow(a, -1, m)
        v = {x: v[orbit(m, x*a % m)] + v[orbit(m, x*b % m)] for x in reps(m)}
        n = n*a % m
    z = blocks[-1]
    total = v[orbit(m, -z % m)]
    return total, total - int((n*z+1) % m == 0)


def residue(m, x):
    return selector(len(units(m)), units(m).index(x % m))


@cache
def times(m, a):
    return abstract("i", app("i", *(residue(m, x*a) for x in units(m))))


def term(m, blocks):
    assert len(blocks) >= 2
    if any(gcd(a, m) != 1 for a in blocks):
        raise ValueError("the SK ratio representation needs units")
    test = app("x", *(I if i == m-1 else ZERO for i in units(m)))
    g = abstract("xt", app("t", test, ZERO))
    for a in reversed(blocks[:-1]):
        g = app(BRANCH, times(m, a % m), times(m, pow(a, -1, m)), g)
    return g, residue(m, blocks[-1])


def read(t, flag):
    out, steps = reduce_both(app(t, flag, "f", "x"), LIMIT)
    n = 0
    while isinstance(out, tuple) and out[0] == "f":
        n += 1
        out = out[1]
    assert out == "x"
    return n, steps


def terms():
    def sk(t):
        return fmt(t).upper()
    return dict(yes=sk(YES), no=sk(NO), cases=[
        dict(m=m, blocks=blocks, program=sk(term(m, blocks)), width=len(reps(m)),
             properWidth=len(reps(m))+len(units(m))) for m, blocks in CASES])


def rank(rows):
    # Exact integer row operations over Q, with content removed.
    pending = [list(row) for row in rows]
    r = 0
    for i in range(len(rows[0])):
        pivot = next((row for row in pending if row[i]), None)
        if pivot is None:
            continue
        pending.remove(pivot)
        for j, row in enumerate(pending):
            if row[i]:
                v = [pivot[i]*x - row[i]*y for x, y in zip(row, pivot)]
                d = gcd(*v) or 1
                pending[j] = [x//d for x in v]
        r += 1
    return r


def verify():
    checks = peak = tables = 0
    for m in range(2, 21):
        # Residue words here represent distinct primes in the named classes.
        words = [(a, 1) + (1,)*i for a in units(m) for i in (0, 1)]
        rows = [[count(m, u+v) for v in words] for u in words]
        dims = [rank([[cell[j] for cell in row] for row in rows]) for j in (0, 1)]
        assert dims == [len(reps(m)), len(reps(m))+len(units(m))]
    print("ranks verified for moduli 2..20")
    for r in range(2, 7):
        for blocks in combinations((2, 3, 4, 5, 7, 9, 11, 13, 17, 19), r):
            if any(gcd(a, b) != 1 for a, b in combinations(blocks, 2)):
                continue
            values = [v for _, v in sums(blocks)]
            for m in range(2, 16):
                hits = sum(v % m == 0 for v in values)
                both = count(m, blocks)
                assert both == (hits + int((prod(blocks)+1) % m == 0), hits)
                d = 2**(r-1)
                assert 8*both[0] <= 3*d or 2*both[0] == d or both[0] == d
                tables += 1
                if r <= 4 and m in (3, 5, 7, 8) and gcd(prod(blocks), m) == 1:
                    t = term(m, blocks)
                    for flag, goal in zip((YES, NO), both):
                        result, steps = read(t, flag)
                        assert result == goal
                        peak = max(peak, steps)
                        checks += 1
    print("host comparisons", tables, "SK checks", checks, "peak", peak, "leaves", leaves(BRANCH))
    for m, blocks in CASES:
        results = [read(term(m, blocks), flag) for flag in (YES, NO)]
        assert tuple(x for x, _ in results) == count(m, blocks)
        print(m, blocks, results)
    # Distinct prime blocks, all congruent to 2 mod 5.
    large = []
    for a in range(2, 5000, 5):
        if all(a % i for i in range(2, a)):
            large.append(a)
        if len(large) == 100:
            break
    assert len(large) == 100 and count(5, large) == (2**98, 2**98)
    print("100 blocks, proper hits", count(5, large)[1])


if __name__ == "__main__":
    verify()
