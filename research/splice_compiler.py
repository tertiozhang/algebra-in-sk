"""Compile a promised splice operation by applying it to diagonal points.

COMPILE takes a positive Church arity and a curried SK program. Its normal
form is again a curried SK program. No host decoding takes place in between.
See splice_compiler.md for the promise, proof and a negative control.
"""
import argparse
import re
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path

from analyze import next_sk
from book_replay import I, K, R, S, app, cell, parse
from clock_bit import abstract, leaves
from closure_presentations import marker, selector as choose_slot
from natural_numbers import NEXT, numeral
from number_choice import V6, choose
from number_steps import P, ZERO
from sk_engine import reduce_both
from strong_divisibility import EQUAL


@cache
def label(i):
    # One exact encoding throughout, including 1 = NEXT ZERO.
    if i < 0:
        raise ValueError("negative coordinate")
    return ZERO if i == 0 else (NEXT, label(i - 1))


@cache
def point(i, j, side=0):
    return cell(cell(label(i), marker(2*i, side)),
                cell(label(j), marker(2*j + 1, side)))


# Same terms for all grid sizes. R selects the right entry when passed to a pair.
SPLICE = abstract("xy", cell(("x", K), ("y", R)))


def choose_component(side):
    return app(EQUAL, app("x", side, K), app("y", side, K), ("x", side), ("z", side))


TEST = abstract("xyz", cell(choose_component(K), choose_component(R)))
DOUBLE = abstract("u", (K, (K, "u")))
base = app("i", DOUBLE, S)
DIAG = abstract("i", cell(cell("i", (R, (K, base))), cell("i", (R, (K, (K, base))))))
SCAN = abstract("p", cell((NEXT, ("p", K)), app("p", R, (DIAG, ("p", K)))))
READ = abstract("p", cell(app("p", K, K), app("p", R, K)))
EXTRACT = abstract("nh", (READ, app("n", SCAN, cell(ZERO, "h"), R)))

# PROJ n i selects the zero-based i-th of n arguments. P is predecessor.
UP = S, (K, K)
PROJ = abstract("ni", app("i", K, app(app("i", P, (P, "n")), UP, I)))
LIFT = abstract("tfgx", app("t", ("f", "x"), ("g", "x")))
combine = abstract("ij", app("n", LIFT, SPLICE, app(PROJ, "n", "i"), app(PROJ, "n", "j")))
BUILD = abstract("np", ("p", combine))
COMPILE = abstract("nh", app(BUILD, "n", app(EXTRACT, "n", "h")))


# An alternative compiler. Keep just the first relevant input, the second,
# and the counts of ignored arguments before, between and after them.
BACK = abstract("xy", cell(("y", K), ("x", R)))
AFTER = S, (K, UP)


def gap(i, j):
    """Number of positions strictly between i and j, for i < j."""
    return app(i, P, (P, j))


ROUTE = abstract("nfij", app("i", K, app(gap("i", "j"), UP,
                                     app(gap("j", "n"), AFTER, "f"))))
# FIRST t returns the first of t+1 arguments. When t>0 start from K.
FIRST = abstract("t", app("t", (K, app((P, "t"), UP, K)), I))
PICK = abstract("ni", app("i", K, (FIRST, gap("i", "n"))))
SWITCH = abstract("nij", choose(V6, "i", "j",
                                app(ROUTE, "n", SPLICE, "i", "j"),
                                app(PICK, "n", "i"),
                                app(ROUTE, "n", BACK, "j", "i")))
DIRECT = abstract("nh", app(EXTRACT, "n", "h", (SWITCH, "n")))


@cache
def routed(n, i, j):
    if i == j:
        return choose_slot(n, i)
    first, last = sorted((i, j))
    result = SPLICE if i < j else BACK
    for _ in range(n - 1 - last):
        result = AFTER, result
    for _ in range(last - first - 1):
        result = UP, result
    for _ in range(first):
        result = K, result
    return result


def route_cost(n, i, j):
    """S/K leaves and contractions on fully normalized point arguments."""
    if i == j:
        t = n - i - 1
        return (i + 3*t - 2, i + 3*t - 2) if t else (i + 3, i + 2)
    a, b = sorted((i, j))
    size = (36 if i < j else 34) + a + 3*(b-a-1) + 5*(n-b-1)
    return size, size+1


def selector(n, i):
    if not 0 <= i < n:
        raise ValueError("invalid selector")
    t = I
    for _ in range(n - 1 - i):
        t = UP, t
    for _ in range(i):
        t = K, t
    return t


@cache
def expected(n, i, j):
    """Independent structural specification of the entire output normal form."""
    body = SPLICE
    for _ in range(n - 1):
        body = app(S, (K, S), (S, (K, body)))
    return app(S, app(S, (K, body), selector(n, i)), selector(n, j))


def slots(n, i, j):
    names = tuple(f"x{k}" for k in range(n))
    return abstract(names, app(SPLICE, names[i], names[j]))


def check_grid():
    for i in (*range(12), 31, 128):
        ni = label(i)
        assert reduce_both(app(ni, NEXT, ZERO))[0] == ni
        assert reduce_both((DIAG, ni))[0] == point(i, i)
        for side in (0, 1):
            for j in (0, 1, i, i+1):
                value = point(i, j, side)
                assert reduce_both(value, 0) == (value, 0)
                assert reduce_both((READ, value))[0] == cell(ni, label(j))
                assert reduce_both(app(EQUAL, ni, label(j), "a", "b"))[0] == (
                    "a" if i == j else "b")
    points = tuple(product(range(3), repeat=2))
    for side in (0, 1):
        for x, y in product(points, repeat=2):
            a, b = point(*x, side), point(*y, side)
            assert reduce_both(app(SPLICE, a, b))[0] == point(x[0], y[1], side)
            for z in points:
                c = point(*z, side)
                target = tuple(u if u == v else w for u, v, w in zip(x, y, z))
                assert reduce_both(app(TEST, a, b, c))[0] == point(*target, side)
    print("splice and test applications", 2 * len(points)**2, 2 * len(points)**3)


def check_compiler(n, i, j):
    h = slots(n, i, j)
    width = numeral(n)
    code, _ = reduce_both(app(EXTRACT, width, h))
    assert code == cell(label(i), label(j))
    size = 34 + 11*n - 2*(i+j)
    stats = []
    for compiler, nf, (length, steps) in (
            (COMPILE, expected(n, i, j), (size, size-1)),
            (DIRECT, routed(n, i, j), route_cost(n, i, j))):
        result, cost = reduce_both(app(compiler, width, h), 2000000)
        assert result == nf and leaves(result) == length
        # Recompilation is literal normal-form idempotence.
        assert reduce_both(app(compiler, width, result), 2000000)[0] == result
        for side in (0, 1):
            values = tuple(point(k+2, k+5, side) for k in range(n))
            target = point(i+2, j+5, side)
            assert reduce_both(app(h, *values))[0] == target
            assert reduce_both(app(result, *values)) == (target, steps)
        stats.append((cost, length))
    return stats


def negative_control():
    # Same diagonal observation as the last projection. The promise is essential.
    bad, _ = reduce_both(app(COMPILE, numeral(3), TEST))
    assert bad == expected(3, 2, 2)
    for side in (0, 1):
        a, b = (point(i, i, side) for i in (0, 1))
        assert reduce_both(app(TEST, a, a, b))[0] == a
        assert reduce_both(app(bad, a, a, b))[0] == b
        assert reduce_both(app(DIRECT, numeral(3), TEST, a, a, b))[0] == b
    print("unpromised test disagrees on (a,a,b)")


def textbook():
    book = Path(__file__).resolve().parents[1] / "book"
    sections = [re.findall(r"```text\n(.*?)\n```",
                           (book / lang / "compiling-a-splice.md").read_text(encoding="utf-8"), re.S)
                for lang in ("zh", "en")]
    assert sections[0] == sections[1]
    definitions, samples, steps, result = sections[0]
    rows = [line.split(" := ") for line in definitions.splitlines()]
    assert [name for name, _ in rows] == [
        "I", "R", "C[p,q]", "F x y", "G x y", "U", "H x y z", "J"]
    i, r, pair, f, g, u = [parse(expr) for _, expr in rows[:6]]
    assert (i, r, pair, abstract("xy", f), abstract("xy", g), u) == (
        I, R, cell("p", "q"), SPLICE, BACK, UP)
    assert rows[6][1] == "F (F x y) z" and rows[7][1] == "U F"
    h = abstract("xyz", app(SPLICE, app(SPLICE, "x", "y"), "z"))
    j = UP, SPLICE
    assert (leaves(h), leaves(j)) == (76, 39)
    assert samples.splitlines() == [f"{name} (7,3) (1,4) (9,2) →* (7,2)" for name in "HJ"]
    assert result.splitlines() == ["H (0,0) (1,1) (2,2) →* (0,2)",
                                   "EXTRACT 3 H →* C[0,2]", "DIRECT 3 H →* J"]
    path = [parse(expr.replace("F", "f").replace("U", "(S(KK))")) for expr in steps.split(" → ")]
    assert len(path) == 4 and path[0] == app(UP, "f", *"xyz") and path[-1] == app("f", "x", "z")
    assert all(next(next_sk(x)) == y for x, y in zip(path, path[1:]))
    for side in (0, 1):
        inputs = [point(i, k, side) for i, k in ((7, 3), (1, 4), (9, 2))]
        assert reduce_both(app(h, *inputs)) == (point(7, 2, side), 64)
        assert reduce_both(app(j, *inputs)) == (point(7, 2, side), 40)
        assert reduce_both(app(h, *(point(i, i, side) for i in range(3))))[0] == point(0, 2, side)
    assert reduce_both(app(EXTRACT, numeral(3), h))[0] == cell(label(0), label(2))
    assert reduce_both(app(DIRECT, numeral(3), h)) == (j, 1643)
    assert 1643 // (64 - 40) + 1 == 69


def verify():
    textbook()
    sizes = tuple(map(leaves, (SPLICE, TEST, DIAG, SCAN, READ, EXTRACT, PROJ, LIFT, BUILD, COMPILE)))
    print("sizes", sizes)
    assert sizes == (36, 316, 85, 130, 35, 203, 114, 9, 313, 523)
    assert leaves(DIRECT) == 1043
    check_grid()
    cases = 0
    for n in range(1, 13):
        for i in range(n):
            assert reduce_both(app(PROJ, numeral(n), label(i)))[0] == selector(n, i)
            for j in range(n):
                check_compiler(n, i, j)
                cases += 1
    print("all pairs through arity 12", cases)
    negative_control()


NAMES = "xyz"


@cache
def source_terms(size):
    """All binary expression trees, carrying first and last variable positions."""
    if size == 1:
        return tuple((x, i, i) for i, x in enumerate(NAMES))
    return tuple((app(SPLICE, left, right), i, j)
                 for width in range(1, size)
                 for left, i, _ in source_terms(width)
                 for right, _, j in source_terms(size - width))


def measure(limit, compiler, spec):
    """Equal weight for each source tree, before any simplification or deduplication."""
    inputs = [tuple(point(7+k, 10+k, w) for k in range(3)) for w in (0, 1)]
    width = numeral(3)
    totals = Counter()
    for size in range(1, limit + 1):
        counts = Counter()
        forms = set()
        for source, i, j in source_terms(size):
            h = abstract(NAMES, source)
            # One unbroken SK normalization. The host only checks the answer.
            result, charge = reduce_both(app(compiler, width, h))
            assert result == spec(3, i, j)
            forms.add(result)
            before, after = leaves(h), leaves(result)
            if compiler == DIRECT:
                assert (h == result) == (size == 1 or (size == 2 and i < j))
            costs = []
            for side, args in enumerate(inputs):
                val, old = reduce_both(app(h, *args))
                val2, new = reduce_both(app(result, *args))
                assert val == val2 == point(i+7, j+10, side)
                costs.append((old, new))
            assert costs[0] == costs[1]
            old, new = costs[0]
            if compiler == DIRECT:
                assert (after, new) == route_cost(3, i, j)
                assert h == result or (after < before and new < old)
            counts.update(dict(items=1, before=before, after=after, prep=charge,
                               old=old, new=new, smaller=int(after < before),
                               faster=int(new < old), both=int(new < old and after < before),
                               tied=int(new == old)))
            if new < old:
                calls = charge // (old - new) + 1
                assert charge + calls*new < calls*old
                assert charge + (calls-1)*new >= (calls-1)*old
                for bound in (10, 100, 1000):
                    counts[f"win{bound}"] += calls <= bound
        assert counts["items"] == (0, 3, 9, 54, 405, 3402, 30618)[size]
        assert len(forms) == (3 if size == 1 else 9)
        totals.update(counts)
        print("size, forms", size, len(forms), dict(counts))
    first = totals["prep"] // (totals["old"] - totals["new"]) + 1
    print("all trees", dict(totals), "first cheaper batch", first)
    if limit == 6:
        assert (totals["items"], totals["before"], totals["old"]) == (34491, 7391216, 4124275)
        record = tuple(totals[key] for key in ("after", "prep", "new", "both", "tied", "win100"))
        if compiler == DIRECT:
            assert record == (915859, 59207052, 935018, 34485, 6, 34482) and first == 19
        else:
            assert record == (2172933, 47493762, 2138442, 34479, 0, 33930) and first == 24
    return totals


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="compile through six leaves and try large arities")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    verify()
    for name, compiler, spec in (("generic", COMPILE, expected), ("direct", DIRECT, routed)):
        print(name)
        measure(6 if args.all else 3, compiler, spec)
    if args.all:
        for arity in (16, 32, 64, 128):
            print("wide", arity, check_compiler(arity, arity - 1, arity//2))
