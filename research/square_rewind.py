"""Prescribe the final cells by running the same Pell step backwards modulo m."""
from itertools import product

from square_moduli import lift, tight
from square_orders import norm
from square_stars import cells, direct, expand, seed, stars, witness
from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import abstract, leaves
from natural_numbers import NEXT, TIMES, app, numeral
from number_remainder import REM
from square_moduli import FOUR, LIFT, READ, run
from transfer.terms import step

M = NEXT, "d"
ROW = abstract("dxypq", app(FOUR, "x", app(REM, app(TIMES, "d", "y"), M),
                           app(REM, "p", M), app(REM, "q", M)))
MIRROR = abstract("dt", app("t", (ROW, "d")))
REWIND = abstract("djt", app(MIRROR, "d", app("j", LIFT, app(MIRROR, "d", "t"))))


def replay(m, k, goal, expected, budget=250000):
    t = app(REWIND, numeral(m-1), numeral(k), app(FOUR, *map(numeral, goal)), READ)
    other = upper(t)
    answer = "mark"
    for x in expected:
        v = "a"
        for _ in range(x):
            v = "f", v
        answer = answer, v
    for cost in range(budget+1):
        u, v = next(next_sk(t), None), step(other)
        if u is None:
            assert v is None and t == answer and other == upper(answer)
            return cost
        assert v is not None
        t, other = u, v
    raise RuntimeError("Unknown: SK rewind budget exhausted")


def backward(m, z):
    x, y, p, q = z
    return x, (3*y-2*p-2*q) % m, (2*p+q-2*y) % m, (p+2*q-2*y) % m


def power(a, b):
    # (3 + 2 sqrt(2)) times (a + b sqrt(2)).
    return 3*a + 4*b, 2*a + 3*b


def advance(z, a, b):
    x, y, p, q = z
    s = p + q
    w = (a-1)//2 * s + b*y
    return x, a*y + b*s, p+w, q+w


def plan(m, left, right):
    """Least n over the fixed seed routine and all certified lift counts."""
    if m < 1 or any(not 0 <= i < m for i in left+right):
        raise ValueError("Expected canonical residues")
    if not direct(m, left, right):
        raise ValueError("Incompatible residue cells")
    h = 4096*m*m
    goal = left + right
    best = None
    a, b, k = 1, 0, 0
    while best is None or (a+b)**2 < best[0]:
        start = seed(m, goal[:2], goal[2:])
        assert start[1] <= h
        out = advance(start, a, b)
        if tight(out):
            option = norm(out[:2]), k, start
            if best is None or option < best:
                best = option
        elif a >= h:
            raise AssertionError("The height bound failed")
        goal = backward(m, goal)
        a, b = power(a, b)
        k += 1
    n, j, start = best
    assert n <= 442*h**4
    return start, j


EXAMPLES = ((4, (0, 1), (3, 0)), (4, (0, 3), (1, 0)),
            (6, (0, 5), (2, 3)), (4, (1, 3), (1, 3)))


def build():
    rows = []
    for m, left, right in EXAMPLES:
        start, k = plan(m, left, right)
        old = witness(m, left, right)
        rows.append(dict(m=m, goal=left+right, start=start, k=k, old=old))
    return dict(term=fmt(REWIND).upper(), rows=rows)


def audit():
    for m in range(1, 17):
        for z in product(range(m), repeat=4):
            prev = backward(m, z)
            assert tuple(i % m for i in lift(prev)) == z
            assert direct(m, prev[:2], prev[2:]) == direct(m, z[:2], z[2:])
    try:
        plan(25, (0, 0), (5, 0))
    except ValueError:
        pass
    else:
        raise AssertionError("A nonedge must remain impossible")
    # Compare the pruning rule with a deliberately long, unpruned prefix.
    for m in range(1, 9):
        for z in product(range(m), repeat=4):
            if not direct(m, z[:2], z[2:]):
                continue
            options = []
            goal = z
            for j in range(20):
                ini = seed(m, goal[:2], goal[2:])
                out = expand((ini, j))
                if tight(out):
                    options.append((norm(out[:2]), j, ini))
                goal = backward(m, goal)
            start, k = plan(m, z[:2], z[2:])
            assert min(options) == (norm(expand((start, k))[:2]), k, start)
    count = improved = 0
    for m in range(1, 65):
        seen, before, longest, smaller = set(), 0, 0, 0
        for left, right, old in stars(m):
            record = plan(m, left, right)
            z = expand(record)
            assert tight(z) and cells(m, z) == (left, right)
            n, previous = norm(z[:2]), norm(expand(old)[:2])
            assert n <= previous and n not in seen
            seen.add(n)
            before = max(before, previous)
            longest = max(longest, record[1])
            smaller += n < previous
        count += len(seen)
        improved += smaller
        if m in (4, 12, 25, 50, 64):
            print("modulus / tests / smaller / max k / old digits / new max",
                  m, len(seen), smaller, longest, len(str(before)), max(seen))
    assert count == 86832
    print("comparisons / strictly smaller", count, improved)
    # Three lifts already work here, but the fourth beats the first viable n.
    assert plan(12, (11, 5), (1, 1)) == ((11, 65, 25, 61), 4)
    print("Rewind leaves", leaves(REWIND))
    costs = []
    for row in build()["rows"]:
        m, k, goal, start = (row[x] for x in ("m", "k", "goal", "start"))
        reverse = replay(m, k, goal, tuple(i % m for i in start))
        out, forward = run(start, k)
        assert out == expand((start, k)) and cells(m, out) == (goal[:2], goal[2:])
        costs.append((reverse, forward))
        print(m, goal, "back to", start, "then", out, reverse, forward)
    assert costs == [(9204, 643), (9590, 787), (131881, 2907), (2537, 185)]


if __name__ == "__main__":
    audit()
