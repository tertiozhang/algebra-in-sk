"""Recover the private prime supports from pair and triple yes/no answers."""

import argparse
from collections import Counter
from itertools import combinations, permutations, product

from clock_bit import abstract, leaves
from natural_numbers import B, I, K, app
from partitions import CONS, FOLD, reduce_both
from prime_edges import column, universe
from prime_uniqueness import expand, maximal_optima
from shared_primes import scott

YES, NO = K, (K, I)

# v universally quantifies over vertices. Rows are membership predicates.
INSIDE = abstract("vab", ("v", abstract("x", app("a", "x", ("b", "x"), YES))))
sub = app(INSIDE, "v", "b", "a")
super_ = app(INSIDE, "v", "a", "b")
# No strict subset in the whole list. No subset (including ties) later.
test = abstract("br", app(sub, app(super_, "r", NO), "r"))
later = abstract("br", app(sub, NO, "r"))
MINIMAL = abstract("vea", app(FOLD, test, YES, "e"))
FINAL = abstract("vta", app(FOLD, later, YES, "t"))
rest = app("g", "g", "v", "e", "h", "z", "t")
keep = app(MINIMAL, "v", "e", "a", ("h", "a"), I)
step = abstract("at", app(FINAL, "v", "t", "a", keep, I, rest))
WALK = abstract("gvehzl", app("l", step, "z"))
RECOVER = abstract("vehz", app(WALK, WALK, "v", "e", "h", "z", "e"))


def selectors(n):
    names = "abcdefghi"[:n]
    return [abstract(names, v) for v in names]


def forall(n):
    out = YES
    for x in reversed(selectors(n)):
        out = app("p", x, out, NO)
    return abstract("p", out)


def display(n):
    out = "nil"
    for x in reversed(selectors(n)):
        out = app("cell", app("u", x, "yes", "no"), out)
    return abstract("ur", app("emit", out, "r"))


def rows_from(n, supports):
    rows = []
    for i, j in combinations(range(n), 2):
        pair = (1 << i) | (1 << j)
        row = 0
        for c in supports:
            if c & pair == pair:
                row |= c
        if row:
            rows.append(row)
    return rows


def replay(n, rows, budget=500000):
    assert 2 <= n <= 9 and all(0 < row < 1 << n for row in rows)
    data = scott(column(n, row) for row in rows)
    out, steps = reduce_both(app(RECOVER, forall(n), data, display(n), "end"), budget)
    result = []
    while out != "end":
        (tag, digits), out = out
        assert tag == "emit"
        mask = 0
        for i in range(n):
            (cell, flag), digits = digits
            assert cell == "cell" and flag in ("yes", "no")
            mask |= (flag == "yes") << i
        assert digits == "nil"
        result.append(mask)
    return sorted(result), steps


def from_answers(n, pairs, triples):
    """Rows of the observation table. The two endpoints are present automatically."""
    return [sum(1 << i for i in range(n)
                if i in pair or tuple(sorted((*pair, i))) in triples) for pair in pairs]


def observations(n, supports):
    """Return all pairs and triples contained in at least one column."""
    groups = [[i for i in range(n) if mask >> i & 1] for mask in supports]
    return tuple(frozenset(t for group in groups for t in combinations(group, size))
                 for size in (2, 3))


def decode(n, pairs, triples):
    """A complete yes/no input. Reject unless the recovered family regenerates it."""
    if any(pair not in pairs for tri in triples for pair in combinations(tri, 2)):
        return None
    rows = from_answers(n, sorted(pairs), triples)
    got, _ = replay(n, rows)
    return tuple(got) if observations(n, got) == (pairs, triples) else None


def independent_families(n):
    """Keep only irredundant prefixes. A lost private edge cannot reappear."""
    _, blocks = universe(n)

    def visit(start, used, owners, support):
        yield support
        for j in range(start, len(blocks)):
            c, edges = blocks[j]
            if not edges & ~used or any(not u & ~edges for u in owners):
                continue
            reduced = [u & ~edges for u in owners] + [edges & ~used]
            yield from visit(j+1, used | edges, reduced, (*support, c))

    return visit(0, 0, [], ())


def table_audit(n):
    edges, blocks = universe(n)
    expected = {}
    for support in independent_families(n):
        key = observations(n, support)
        assert key not in expected
        expected[key] = support
    possible = rejected = 0
    for graph in range(1 << len(edges)):
        pairs = frozenset(ij for e, ij in enumerate(edges) if graph >> e & 1)
        triangles = [tuple(i for i in range(n) if c >> i & 1) for c, m in blocks
                     if c.bit_count() == 3 and m & graph == m]
        for chosen in range(1 << len(triangles)):
            triples = frozenset(t for j, t in enumerate(triangles) if chosen >> j & 1)
            output = decode(n, pairs, triples)
            assert output == expected.get((pairs, triples))
            possible += 1
            rejected += output is None
    assert possible == len(expected)+rejected
    print(n, "complete tables, irredundant, rejected:", possible, len(expected), rejected)


def axes(t):
    rows = [((1 << t)-1) << (t*i) for i in range(t)]
    columns = [sum(1 << (t*j+i) for j in range(t)) for i in range(t)]
    diagonal = sum(1 << (i*(t+1)) for i in range(t))
    return rows, columns, diagonal


def grid_witnesses():
    rows, cols, diagonal = axes(3)
    for shift in (1, 2):
        extra = sum(1 << (3*i + (i+shift) % 3) for i in range(3))
        yield [*rows, *cols, diagonal | extra, diagonal, diagonal]


def supports_of(points):
    return sorted(sum(1 << i for i, mask in enumerate(points) if mask >> j & 1)
                  for j in range(9))


def hidden_bits(t):
    """Conservative log2 lower bound after disclosing even all exact pair profiles."""
    return t*t*(t-1) - (3*t*t-t)*(t-1).bit_length()


def grid_audit():
    left, right = grid_witnesses()
    # Sizes and pair intersections determine every two-input squarefree profile.
    assert list(map(int.bit_count, left)) == list(map(int.bit_count, right))
    for i, j in combinations(range(9), 2):
        assert (left[i] & left[j]).bit_count() == (right[i] & right[j]).bit_count()
    assert left[0] & left[4] & left[6] and not right[0] & right[4] & right[6]
    for points in (left, right):
        supports = supports_of(points)
        rows = rows_from(9, supports)
        assert len(rows) == 30
        got, steps = replay(9, rows)
        assert got == supports
        print("nine vertices, recovered columns:", len(got), "steps:", steps)

    # Exhaust all labeled choices of three hubs, each containing the diagonal.
    rows, cols, diagonal = axes(3)
    pool = [a for a in range(512) if a & diagonal == diagonal]
    margins = {a: tuple((a & x).bit_count() for x in (*rows, *cols)) for a in pool}
    signatures = Counter((tuple(margins[h] for h in hubs),
                          tuple((a & b).bit_count() for a, b in combinations(hubs, 2)))
                         for hubs in product(pool, repeat=3))
    assert Counter(signatures.values()) == {1: 259496, 2: 1324}
    assert hidden_bits(32) == 16544
    print("3 by 3 grid:", sum(signatures.values()), "realizations,", len(signatures), "profiles")
    print("96 vertices, hidden bits at least:", hidden_bits(32))


# A different promise. One hub picks one cell per row and column.
# u prepends the skipped columns. h consumes a match and the remaining list.
hit = app("h", "x", ("u", "t"))
miss = app("g", "g", "p", "y", "z", app(B, "u", (CONS, "x")), "h", "a")
more = abstract("yz", app("a", "x", app("p", "x", hit, miss)))
FIND = abstract("gpxtuha", app("t", more, hit))  # infer a sole remaining choice
emit = abstract("jd", app("b", "j", app("f", "f", "r", "d", "a", "b", "z")))
start = abstract("xt", app(FIND, FIND, "p", "x", "t", I, emit, "a"))
loop = abstract("pr", app("c", start, "z"))
GO = abstract("flcabz", app("l", loop, "z"))
MATCH = GO, GO


def mark(tag, n):
    return abstract("xt", app(tag, app("x", *map(str, range(n))), "t"))


def matching_audit(n):
    cols = scott(selectors(n))
    ask, pick = mark("ask", n), mark("pick", n)
    worst = peak = 0
    for perm in permutations(range(n)):
        data = scott(column(n, 1 << j) for j in perm)
        out, steps = reduce_both(app(MATCH, data, cols, ask, pick, "done"), 50000)
        rest = list(range(n))
        count = 0
        masked = []
        trace = out
        for chosen in perm:
            cells = ["unread"] * n
            for j in rest[:-1]:
                event, trace = trace
                assert event == ("ask", str(j))
                cells[j] = YES if chosen == j else NO
                count += 1
                if chosen == j:
                    break
            event, trace = trace
            assert event == ("pick", str(chosen))
            rest.remove(chosen)
            masked.append(abstract("v", app("v", *cells)))
        assert trace == "done"
        # Erase all answers outside the trace, including inferred matches.
        check, _ = reduce_both(app(MATCH, scott(masked), cols, ask, pick, "done"), 50000)
        assert check == out
        worst, peak = max(worst, count), max(peak, steps)
    assert worst == n*(n-1)//2
    print("grid side, worst query count, peak steps:", n, worst, peak)


def audit(full=False):
    grid_audit()
    print("MATCH leaves:", leaves(MATCH))
    for n in range(2, 7):
        matching_audit(n)
    for n in range(3, 6 if full else 5):
        table_audit(n)
    # ABC is a redundant prime column but supplies a required triple.
    bad = observations(5, (7, 19, 13, 14))
    assert decode(5, *bad) is None
    assert decode(3, frozenset(), frozenset({(0, 1, 2)})) is None
    for n in (5, 6):
        calls = peak = 0
        graphs = range(1 << (n*(n-1)//2))
        if n == 6 and not full:
            graphs = (7166, 15870, 15871)
        edges, _ = universe(n)
        tests = [1 << i for i in range(n)] + [(1 << i) | (1 << j) for i, j in edges]
        hist = Counter()
        for g in graphs:
            profiles = Counter()
            for support in expand(n, maximal_optima(n, g)):
                key = tuple(sum((c & mask) == mask for c in support) for mask in tests)
                profiles[key] += 1
                rows = rows_from(n, support)
                result, steps = replay(n, rows)
                assert tuple(result) == support
                calls += 1
                peak = max(peak, steps)
            size = max(profiles.values())
            hist[size] += 1
            if n == 5 and size > 1:
                degrees = [sum((g >> e) & 1 for e, ij in enumerate(edges) if i in ij)
                           for i in range(n)]
                assert sorted(degrees) == [3, 3, 3, 3, 4]
        if n == 5 or full:
            expected = {1: 1009, 2: 15} if n == 5 else {1: 31388, 2: 1320, 3: 60}
            assert hist == expected
            print(n, "largest equal-profile class per graph:", sorted(hist.items()))
        print("vertices, graphs, replays, peak steps:", n, len(graphs), calls, peak)
    # Same yes/no table for a redundant cover and a single triangle.
    assert rows_from(3, (7, 3)) == rows_from(3, (7,))
    assert replay(3, rows_from(3, (7, 3)))[0] == [7]
    print("RECOVER leaves:", leaves(RECOVER))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="all five-vertex tables and six-vertex optima")
    audit(parser.parse_args().full)
