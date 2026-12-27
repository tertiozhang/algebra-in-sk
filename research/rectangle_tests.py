"""Recover rectangular-band terms with a single common SK test.

The candidate H is arbitrary subject to the two-presentation criterion.
For B to be an internal test, B too must meet that criterion. We also
require every term in the original operation to commute with B.
"""
import argparse
import re
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from itertools import islice, product
from pathlib import Path

from book_replay import I, R, S, app, cell, parse
from clock_bit import K, abstract, leaves
from closure_presentations import Presentation, generated
from first_last import grid, models
from sk_engine import reduce_both


@cache
def square():
    """Use the first mixed model of the laws inferred in first_last.py."""
    op = next(t for t in models(4) if grid(t) == (2, 2))
    rows = list(dict.fromkeys(op))
    cols = list(dict.fromkeys(zip(*op)))
    coords = tuple((rows.index(row), cols.index(col))
                   for row, col in zip(op, zip(*op)))
    p = Presentation(4, generated(range(4), op))
    assert set(coords) == set(product(range(2), repeat=2))
    assert len(p.closed) == 10 and len(p.cuts) == 4
    for s, reachable in p.closure.items():
        rect = {coords[op[x][y]] for x, y in product(s, repeat=2)}
        assert rect == {coords[x] for x in reachable}
    return op, coords, p


def coordinate_maps(op):
    """Derive homomorphisms before consulting the coordinate factorization."""
    labels = range(len(op))
    return [g for g in product(labels, repeat=len(op))
            if all(g[op[x][y]] == op[g[x]][g[y]] for x, y in product(labels, repeat=2))]


def check_binary():
    op, _, p = square()
    maps = coordinate_maps(op)
    autos = [g for g in maps if len(set(g)) == 4]
    assert len(maps) == 16 and len(autos) == 4
    expected = {tuple(pair[k] for pair in product(p.labels, repeat=2)) for k in (0, 1)}
    expected.update(tuple(t[a][b] for a, b in product(p.labels, repeat=2))
                    for t in (op, tuple(zip(*op))))
    counts = Counter()
    by_maps, by_laws = set(), set()
    for h in p.operations(2):
        counts["two presentations"] += 1
        if all(h[g[x], g[y]] == g[h[x, y]] for g in autos for x, y in h):
            counts["automorphisms"] += 1
            if all(h[g[x], g[y]] == g[h[x, y]] for g in maps for x, y in h):
                by_maps.add(tuple(h.values()))
        if all(h[h[x, y], z] == h[x, z] == h[x, h[y, z]]
               for x, y, z in product(p.labels, repeat=3)):
            by_laws.add(tuple(h.values()))
    print("binary filter", counts, len(by_maps), len(by_laws))
    assert by_maps == by_laws == expected
    assert counts == {"two presentations": 65536, "automorphisms": 16}
    assert [p.capacity(n) for n in range(4)] == [0, 1, 2**16, 2**96]
    return expected


def scalar_functions(m):
    """All idempotent operations on either two-element coordinate set."""
    rows = tuple(product(range(2), repeat=m))
    for body in product(range(2), repeat=len(rows) - 2):
        yield dict(zip(rows, (0, *body, 1), strict=True))


def code(f):
    return "".join(map(str, f.values()))


def commutes(f, h):
    """Test every matrix, stopping only at a witnessed violation."""
    m = len(next(iter(f)))
    for matrix in product(h, repeat=m):
        if f[tuple(map(h.__getitem__, matrix))] != h[tuple(map(f.__getitem__, zip(*matrix)))]:
            return False
    return True


def lift(coords, u, v):
    index = {xy: i for i, xy in enumerate(coords)}
    return {tuple(index[xy] for xy in zip(r, s, strict=True)): index[a, b]
            for r, a in u.items() for s, b in v.items()}


def compatible(op, f):
    """Check f against the original multiplication on all pairs of rows."""
    return all(f[tuple(op[i][j] for i, j in zip(a, b))] == op[x][y]
               for a, x in f.items() for b, y in f.items())


def unique_test():
    """A ternary minor witnesses every nontrivial idempotent centralizer here."""
    op, coords, p = square()
    thirds = list(scalar_functions(3))
    projections = {tuple(r[i] for r in thirds[0]) for i in range(3)}
    assert len(projections) == 3
    for m, histogram in ((1, {64: 1}), (2, {7: 2, 64: 2}),
                         (3, {3: 52, 4: 1, 7: 8, 64: 3})):
        scalar = list(scalar_functions(m))
        sizes = Counter()
        good = []
        for f in scalar:
            centralizer = {tuple(h.values()) for h in thirds if commutes(f, h)}
            assert projections <= centralizer
            sizes[len(centralizer)] += 1
            # Independent self-commutation check using m by m matrices.
            assert (centralizer == projections) == (not commutes(f, f))
            if centralizer == projections:
                good.append(f)
        bad = 2 * (2**m - 1) + 2**(m - 1) - 2*m
        assert sizes == histogram and len(good) == 2**(2**m - 2) - bad
        symmetric = [f for f in good if all(f[r] == f[tuple(sorted(r))] for r in f)]
        print("test arity", m, "scalar centralizers", sizes,
              "complete grid tests", len(good)**2, "symmetric", list(map(code, symmetric)))
        if m < 3:
            assert not good
            continue
        winner, = symmetric
        chosen = lift(coords, winner, winner)
        assert compatible(op, chosen)
        assert all(chosen[row] == coords.index(tuple(sorted(col)[1]
                   for col in zip(*(coords[x] for x in row)))) for row in chosen)
        assert all(chosen[row] in p.closure[frozenset(row)] for row in chosen)
        return chosen
    raise AssertionError("missing ternary test")


def ternary_filter(test):
    """Endomorphism-compatible candidates need only 64 tables, not 2**96."""
    op, coords, p = square()
    maps = coordinate_maps(op)
    self_dual = [f for f in scalar_functions(3)
                 if all(f[tuple(1-i for i in row)] == 1-v for row, v in f.items())]
    assert len(self_dual) == 8
    seen, keep = set(), set()
    rows = tuple(product(p.labels, repeat=3))
    for u, v in product(self_dual, repeat=2):
        h = lift(coords, u, v)
        assert all(h[tuple(g[x] for x in row)] == g[y] for g in maps for row, y in h.items())
        key = tuple(map(h.__getitem__, rows))
        seen.add(key)
        if commutes(test, h):
            keep.add(key)
    terms = {tuple(op[r[i]][r[j]] for r in rows) for i, j in product(range(3), repeat=2)}
    assert len(seen) == 64 and len(terms) == 9 and keep == terms
    print("ternary endomorphisms, also commuting with test", len(seen), len(keep))


def select_program(table):
    """Minimize reader nodes among decision trees whose leaves return inputs."""
    rows = tuple(table)
    names = tuple(f"x{i}" for i in range(len(rows[0])))
    indices = tuple(range(len(names)))

    @cache
    def visit(choices, free):
        for i, x in enumerate(names):
            if all(row[i] == table[row] for row in choices):
                return 0, x
        if not free:
            raise ValueError("The requested output is absent from an input tuple")
        best = None
        for i in free:
            unused = tuple(v for v in free if v != i)
            branches = [visit(tuple(r for r in choices if r[i] == value), unused)
                        for value in range(4)]
            nodes = 1 + sum(k for k, _ in branches)
            if best is None or nodes < best[0]:
                best = nodes, app(names[i], K, *(b for _, b in branches))
        return best

    nodes, body = visit(rows, indices)
    return nodes, abstract(names, body), body


def check_definitions(p, test):
    book = Path(__file__).resolve().parents[1] / "book"
    texts = [(book / lang / "majority-test.md").read_text(encoding="utf-8")
             for lang in ("zh", "en")]
    sections = [re.findall(r"```text\n(.*?)\n```", doc, re.S) for doc in texts]
    assert sections[0] == sections[1]
    _, block, matrix = sections[0]
    assert matrix == "d d a\nd a d\na a a"
    rows = [s.split(" := ") for s in block.splitlines()]
    assert [h for h, _ in rows] == [
        "I", "R", "C[p,q]", "a v", "b v", "c v", "d v", "A", "B", "P", "Q", "M x y z"]
    i, r, pair, *bodies = [parse(s) for _, s in rows[:7]]
    assert (i, r, pair) == (I, R, cell("p", "q"))
    for body, values in zip(bodies, zip(*p.worlds), strict=True):
        for v, goal in zip((S, K), values, strict=True):
            assert reduce_both((abstract("v", body), v))[0] == goal
    expr = rows[-1][1]
    for name, body in rows[7:-1]:
        expr = expr.replace(name, "(" + body + ")")
    assert abstract("xyz", parse(expr)) == test


def test_example(table):
    _, coords, p = square()
    # Compare the general compiler with the smaller decision tree.
    full = p.check_table(3, table)
    nodes, program, _ = select_program(table)
    costs = [v for row, goal in table.items() for v in p.check_term(program, row, goal)]
    shorter = nodes, leaves(program), min(costs), max(costs)
    print("majority", full, "reader-only", shorter)
    assert full == (4676, 188, 224) and shorter == (13, 561, 96, 156)
    check_definitions(p, program)
    # Failure to commute with itself, checked as nested raw SK applications.
    for world in p.worlds:
        a, b = (world[coords.index(c)] for c in [(0, 0), (1, 1)])
        matrix = ((b, b, a), (b, a, b), (a, a, a))

        def compose(rows):
            return app(program, *(app(program, *r) for r in rows))

        row_first, col_first = (reduce_both(compose(mat), 10000)
                                for mat in (matrix, zip(*matrix)))
        assert row_first == (b, 390) and col_first == (a, 401)
        print("rows disagree with columns", row_first[1], col_first[1])
    return program


def replay_block(job):
    """Compile disjoint blocks of allowed products or compatible ternary tests."""
    n, start, stop = job
    op, coords, p = square()
    if n == 2:
        tables = p.operations(2)
    else:
        assert n == 3
        tables = (lift(coords, u, v) for u, v in product(scalar_functions(3), repeat=2))
    costs, sizes = Counter(), Counter()
    for table in islice(tables, start, stop):
        if n == 3:
            assert compatible(op, table)
        program = p.compile(n, table)
        sizes[leaves(program)] += 1
        for row, target in table.items():
            costs.update(p.check_term(program, row, target))
    assert sum(sizes.values()) == stop - start
    return costs, sizes


def replay_all(n, jobs):
    total = square()[2].capacity(2) if n == 2 else 64**2
    blocks = [(n, total*i//jobs, total*(i+1)//jobs) for i in range(jobs)]
    costs, sizes = Counter(), Counter()
    if jobs == 1:
        stats = [replay_block(blocks[0])]
    else:
        with ProcessPoolExecutor(jobs) as workers:
            stats = list(workers.map(replay_block, blocks))
    for c, s in stats:
        costs.update(c)
        sizes.update(s)
    apps, steps = sum(costs.values()), sum(k*v for k, v in costs.items())
    report = sum(sizes.values()), min(sizes), max(sizes), apps, steps, min(costs), max(costs)
    print("full replay", n, report)
    assert sum(sizes.values()) == total and apps == 2 * 4**n * total
    if n == 2:
        assert report == (65536, 997, 1100, 2097152, 254377984, 114, 130)
    else:
        assert report == (4096, 4198, 4834, 524288, 108283904, 185, 226)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="replay binary programs and ternary tests")
    parser.add_argument("--jobs", type=int, default=1, help="processes for the full replay")
    args = parser.parse_args()
    if not __debug__ or args.jobs < 1:
        parser.error("enable assertions and choose a positive process count")
    check_binary()
    candidate = unique_test()
    ternary_filter(candidate)
    test_example(candidate)
    if args.all:
        for arity in (2, 3):
            replay_all(arity, args.jobs)
