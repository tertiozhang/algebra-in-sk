"""Read a Markov solution as a route; run the route on numbers or on column actions."""
from itertools import combinations_with_replacement
from math import gcd, isqrt

from analyze import fmt
from circle_order import LE
from clock_bit import abstract
from divisor_levels import SUB
from idempotent_splits import QUOT
from midpoints import TRIPLE
from natural_numbers import B, I, K, NEXT, PLUS, TWO, app, numeral
from number_division import RIGHT
from number_steps import ZERO
from partitions import number, reduce_both
from rational_paths import PAIR
from strong_divisibility import EQUAL


THREE = numeral(3)
OTHER = abstract("xyz", app(SUB, app(B, THREE, app(B, "x", "y")), "z"))
LEFT = abstract("t", ("t", abstract("xyz", app(TRIPLE, "x", "z", app(OTHER, "x", "z", "y")))))
RIGHT_CHILD = abstract("t", ("t", abstract("xyz", app(TRIPLE, "y", "z", app(OTHER, "y", "z", "x")))))

# On equal retained entries, assign the single edge to left.
parent = app(LE, "x", "u", ("l", app(TRIPLE, "x", "u", "y")), ("r", app(TRIPLE, "u", "x", "y")))
RETURN = abstract("xylrmu", app("u", (K, app(LE, (NEXT, "u"), "y", parent, "m")), "m"))
TIP = abstract("zabm", app(EQUAL, "z", I, "a", app(EQUAL, "z", TWO, "b", "m")))
branch = app(EQUAL, "y", I, app(TIP, "z", "a", "b", "m"),
             app(RETURN, "x", "y", "l", "r", "m", app(OTHER, "x", "y", "z")))
CASE = abstract("ablrmxyz", app(LE, I, "x", app(LE, "x", "y", app(LE, "y", "z", branch, "m"), "m"), "m"))
STEP = abstract("tablrm", ("t", app(CASE, "a", "b", "l", "r", "m")))
loop = app("g", "g", "a", "b", "l", "r")
FOLD = abstract("gablrhmt", app(STEP, "t", ("h", "a"), ("h", "b"),
                 app(loop, app(B, "h", "l"), "m"), app(loop, app(B, "h", "r"), "m"), "m"))
ROUTE = abstract("tablrm", app(FOLD, FOLD, "a", "b", "l", "r", I, "m", "t"))

# Columns are pairs. The product of two matrix actions is just B (composition).
UPPER = abstract("p", ("p", abstract("xy", app(PAIR, app(PLUS, "x", "y"), "y"))))
LOWER = abstract("p", ("p", abstract("xy", app(PAIR, "x", app(PLUS, "x", "y")))))
MATRIX_SEED = app(PAIR, app(B, UPPER, LOWER), app(B, LOWER, UPPER))
KEEP = abstract("p", ("p", abstract("xy", app(PAIR, "x", app(B, "x", "y")))))
SWAP = abstract("p", ("p", abstract("xy", app(PAIR, "y", app(B, "x", "y")))))
E1, E2 = app(PAIR, I, ZERO), app(PAIR, ZERO, I)
TRACE = abstract("f", app(PLUS, app("f", E1, K), app("f", E2, RIGHT)))
LABEL = abstract("f", app(QUOT, (TRACE, "f"), THREE))
DECODE = abstract("p", ("p", abstract("xy", app(TRIPLE, (LABEL, "x"), (LABEL, "y"), (LABEL, app(B, "x", "y"))))))


def triple(values):
    return app(TRIPLE, *(numeral(x) for x in values))


def is_solution(t):
    x, y, z = t
    return 1 <= x <= y <= z and x*x + y*y + z*z == 3*x*y*z


def children(t):
    x, y, z = t
    yield (x, z, 3*x*z-y)
    if x != y:
        yield (y, z, 3*y*z-x)


def route(t):
    moves = []
    while True:
        x, y, z = t
        if not 1 <= x <= y <= z:
            return None
        if y == 1:
            if z in (1, 2):
                return z, "".join(reversed(moves))
            return None
        u = 3*x*y-z
        if not 0 < u < y:
            return None
        moves.append("L" if x <= u else "R")
        t = (min(x, u), max(x, u), y)


def tree(bound):
    todo = [((1, 1, 1), None)]
    seen = set()
    visited = 0
    while todo:
        visited += 1
        t, address = todo.pop()
        if t[-1] > bound:
            continue
        assert t not in seen and is_solution(t)
        seen.add(t)
        if address is None:
            assert route(t) == (1, "")
            todo.append(((1, 1, 2), ""))
        else:
            assert route(t) == (2, address)
            todo.extend((child, address + letter) for letter, child in zip("LR", children(t)))
    if bound >= 2:
        assert visited == 2 * len(seen) - 1
    return seen


def multiply(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return (a*e + b*g, a*f + b*h, c*e + d*g, c*f + d*h)


def audit_matrices(depth=8):
    # Independent of both SK realizations: ordinary integer matrix multiplication.
    level = [((2,1,1,1), (1,1,1,2), (1,1,2), "")]
    count = 0
    for i in range(depth + 1):
        following = []
        for a, b, expected, path in level:
            ab = multiply(a, b)
            traces = tuple(m[0]+m[3] for m in (a,b,ab))
            assert traces == tuple(3*x for x in expected)
            assert route(expected) == (2, path)
            for x,y,z,w in (a,b,ab):
                assert x*w-y*z == 1
            if i < depth:
                for letter, kept, t in zip("LR", (a,b), children(expected)):
                    following.append((kept, ab, t, path+letter))
            count += 1
        level = following
    assert count == 2**depth
    print("Matrix states with determinant, exact traces and recovered route:", count)


def audit():
    small = list(combinations_with_replacement(range(1,65), 3))
    assert {t for t in small if is_solution(t)} == tree(64)
    for t in small:
        assert (route(t) is not None) == is_solution(t)
    bound = 100000
    roots = {(1,1,1)}
    checked = 0
    # For a nonroot sorted solution z is the larger quadratic root, so 3xy <= 2z.
    for x in range(1, isqrt(2*bound//3)+1):
        for y in range(x, 2*bound//(3*x)+1):
            checked += 1
            s = 3*x*y
            disc = s*s - 4*(x*x+y*y)
            if disc < 0:
                continue
            r = isqrt(disc)
            z = (s+r)//2
            if r*r == disc and (s+r)%2 == 0 and y <= z <= bound:
                roots.add((x,y,z))
    assert tree(bound) == roots
    assert all(gcd(x,y) == gcd(y,z) == gcd(x,z) == 1 for x,y,z in roots)
    print("Sorted triples through 64:", len(small))
    print("Height cap, discriminants, tree visits, solutions:", bound, checked, 2 * len(roots) - 1, len(roots))
    audit_matrices()


def audit_sk():
    costs = []
    def observe(t, expected):
        actual, steps = reduce_both(t)
        assert actual == expected
        costs.append(steps)

    def coordinates(t):
        result = []
        for key in "xyz":
            selector = abstract("xyz", key)
            value, steps = reduce_both(app(t, selector, "f", "x"))
            costs.append(steps)
            result.append(number(value))
        return tuple(result)

    for t in [(0,1,1),(2,1,5),(1,1,1),(1,1,2),(1,1,3),(1,2,4),(1,2,5),(1,5,13),(2,5,29)]:
        code = route(t)
        expected = "miss"
        if code is not None:
            root, path = code
            expected = "top" if root == 1 else "neck"
            for letter in path:
                expected = (letter, expected)
        observe(app(ROUTE, triple(t), "top", "neck", "L", "R", "miss"), expected)
    for path in ("","L","LL","LR","LLL"):
        t = triple((1,1,2))
        matrices = MATRIX_SEED
        expected = (1,1,2)
        for letter in path:
            t = ((LEFT if letter == "L" else RIGHT_CHILD), t)
            matrices = ((KEEP if letter == "L" else SWAP), matrices)
            expected = tuple(children(expected))[0 if letter == "L" else 1]
        assert coordinates(t) == coordinates((DECODE, matrices)) == expected
    for source in ((1,1,2), (1,2,5), (2,5,29)):
        # A decoded route directly constructs functional matrix actions.
        actions = app(ROUTE, triple(source), "top", MATRIX_SEED, KEEP, SWAP, "miss")
        assert coordinates((DECODE, actions)) == source
    print("Two-reducer readings and peak steps:", len(costs), max(costs))


def build():
    terms = dict(triple=TRIPLE, left=LEFT, right=RIGHT_CHILD, step=STEP, seed=MATRIX_SEED,
                 keep=KEEP, swap=SWAP, decode=DECODE)
    return {key: fmt(term).upper() for key, term in terms.items()}


if __name__ == "__main__":
    audit()
    audit_sk()
