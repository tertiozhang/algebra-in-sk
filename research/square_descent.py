"""Transport the first sum-of-squares solution through a change of target."""
from math import isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from diophantine_squares import GAP, HIT, MISS, READ, SEARCH, XY, observe, reference, solve
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_division import replay, value
from number_steps import P, ZERO


def linear_maps(c):
    """Find integer similarities on 0 <= x <= y. Coverage is checked separately."""
    assert c > 0
    for p in range(isqrt(c // 2) + 1):
        q = isqrt(c - p*p)
        if p*p + q*q != c:
            continue
        # The second column is the image of (0,1). Orthogonality and equal
        # lengths leave only two orientations for the first column.
        for r, s in ((q, -p), (-q, p)):
            if 0 <= p+r <= q+s:  # image of the other boundary ray (1,1)
                yield ((r, p), (s, q))


def transport(pair, matrix):
    x, y = pair
    return tuple(a*x + b*y for a, b in matrix)


def compile_row(row):
    # The scale-two search needs only unit coefficients. Subtraction is
    # truncated on naturals, and the domain guarantees x <= y.
    a, b = row
    if b != 1 or abs(a) != 1:
        raise ValueError("Expected two unit coefficients and a positive y")
    return app(PLUS, "x", "y") if a == 1 else app("x", P, "y")


(DOUBLE_NORM,) = linear_maps(2)
LIFT = abstract("xy", app(HIT, *map(compile_row, DOUBLE_NORM)))

# n STEP SEED e o passes the quotient to e for even n and to o for odd n.
STEP = abstract("teo", app("t", "o", app(B, "e", NEXT)))
SEED = abstract("eo", app("e", ZERO))
BASE = app(abstract("jab", app("j", "a")), SEARCH)
ODD = (K, app("j", "a", "b", "n"))


def smaller(q):
    return app("j", "b", "a", q, LIFT, MISS)


# FUSED forwards the quotient. SPLIT discards it and leaves a division
# expression inside the next search, where it can be copied many times.
FUSED = abstract("jabn", app("n", STEP, SEED, abstract("q", smaller("q")), ODD))
HALF = app("n", STEP, SEED, I, I)
SPLIT = abstract("jabn", app("n", STEP, SEED, (K, smaller(HALF)), ODD))
DEPTHS = (1, 2, 3, 4, 5, 6)
DISPLAY = (0, 7, 20, 40, 50, 64, 100)


def run(n, a, b, depth, transform=FUSED, limit=250000):
    return observe(app(numeral(depth), transform, BASE, a, b, numeral(n), READ, "m"), limit)


def compare(n):
    pairs = reference(n)
    results = []
    for a, b in ((XY, GAP), (GAP, XY)):
        expected = (pairs[0] if a == XY else pairs[-1]) if pairs else None
        runs = [solve(n, a), run(n, a, b, 1, SPLIT)]
        runs.extend(run(n, a, b, k) for k in DEPTHS)
        assert all(pair == expected for pair, _ in runs)
        results.append(dict(pair=expected, steps=[steps for _, steps in runs]))
    return results


def build():
    def sk(t):
        leaves(t)
        return fmt(t).upper()
    return dict(base=sk(BASE), split=sk(SPLIT), fused=sk(FUSED), lift=sk(LIFT),
                inputs=DISPLAY, depths=DEPTHS, samples={str(n): compare(n) for n in DISPLAY})


def audit():
    assert DOUBLE_NORM == ((-1, 1), (1, 1))
    assert list(linear_maps(5)) == []
    scale_five, = linear_maps(25)
    assert [transport(p, scale_five) for p in reference(1)] == [(0, 5)]
    assert reference(25) == [(0, 5), (3, 4)]  # cone preservation alone is insufficient
    for n in range(1025):
        assert [transport(p, DOUBLE_NORM) for p in reference(n)] == reference(2*n)[::-1]
    assert [leaves(t) for t in (FUSED, SPLIT, LIFT, STEP, SEED, BASE)] == [223, 303, 90, 23, 12, 2573]
    for n in range(17):
        # Read both the branch and the exact number of successor actions.
        state = app(numeral(n), STEP, SEED, "e", "o")
        replay(state, ("o" if n % 2 else "e", value(n // 2)))
    # Giving both slots the same decoder simulates forgetting to swap them.
    assert run(50, XY, XY, 1)[0] == (5, 5)
    assert run(50, GAP, GAP, 1)[0] == (1, 7)
    targets = sorted(set(range(21)) | set(DISPLAY) | {25, 32})
    rows = {n: compare(n) for n in targets}
    assert rows[50][0]["steps"][:3] == [14706, 15559, 8947]
    assert rows[64][1]["steps"] == [95194, 35583, 19958, 17100, 7710, 11504, 9120, 14331]
    for n in DISPLAY:
        print(n, rows[n])
    print(len(targets)*2*(2+len(DEPTHS)), "searches compared")
    for i in (0, 1):
        even = [r[i]["steps"] for n, r in rows.items() if n % 2 == 0]
        print("even targets, split / fused wins over original", len(even),
              [sum(s[j] < s[0] for s in even) for j in (1, 2)])


if __name__ == "__main__":
    audit()
