"""Construct a simple undirected graph from a list of vertex degrees."""
from itertools import combinations, combinations_with_replacement

from analyze import fmt
from circle_order import LE
from clock_bit import abstract
from factorial_marks import vector
from natural_numbers import I, K, NEXT, app, numeral
from number_steps import P, ZERO
from partitions import CONS, FOLD, NIL, number, reduce_both
from rational_paths import PAIR

# Tag the input in order, starting at label 1. Each card holds (degree, label).
tag = abstract("dft", app(CONS, app(PAIR, "d", "t"), ("f", (NEXT, "t"))))
TAGS = abstract("w", app(FOLD, tag, (K, NIL), "w", I))
LOWER = abstract("a", app(PAIR, (P, ("a", K)), ("a", ZERO)))

# Insertion preserves descending order. Ties keep their previous relative order.
front = app(CONS, "x", "l")
later = app(CONS, "y", app("g", "g", "x", "t"))
put = abstract("yt", app(LE, ("y", K), ("x", K), front, later))
PLACE = abstract("gxl", app("l", put, front))
INSERT = PLACE, PLACE
SORT = app(FOLD, INSERT, NIL)

IS_ZERO = abstract("n", app("n", (K, ZERO), K))
SOME = abstract("xch", ("c", "x"))
# Pay d t c calls c with the sorted residual row and its chosen neighbors.
DONE = abstract("lc", app("c", "l", NIL))
restore = abstract("rq", app("c", app(INSERT, (LOWER, "a"), "r"), app(CONS, ("a", ZERO), "q")))
spend = abstract("at", app(IS_ZERO, ("a", K), ZERO, app("f", "t", restore)))
DEBIT = abstract("flc", app("l", spend, ZERO))
PAY = abstract("n", app("n", DEBIT, DONE))

# A graph folds an edge rule. ZERO is the empty graph in this role.
add_edge = abstract("jt", app("f", "v", "j", "t"))
STAR = abstract("vqhfz", app(FOLD, add_edge, app("h", "f", "z"), "q"))
attach = abstract("h", (SOME, app(STAR, ("d", ZERO), "q", "h")))
resume = abstract("rq", app("g", "g", "r", attach, ZERO))
visit = abstract("dt", app(IS_ZERO, ("d", K), (SOME, ZERO), app(PAY, ("d", K), "t", resume)))
ROUND = abstract("gl", app("l", visit, (SOME, ZERO)))
NET = abstract("w", app(ROUND, ROUND, (SORT, (TAGS, "w"))))
SCAN = abstract("wfzh", app(NET, "w", abstract("g", app("g", "f", "z")), "h"))
EMIT = abstract("mfxijt", app("m", app("i", "f", "x"), app("j", "f", "x"), "t"))


def sk_edges(row):
    term = app(SCAN, vector(list(map(numeral, row))), app(EMIT, "edge", "f", "x"), "end", "no")
    result, steps = reduce_both(term)
    if result == "no":
        return None, steps
    edges = []
    while result != "end":
        ((tag, left), right), result = result
        assert tag == "edge"
        edges.append((number(left), number(right)))
    return edges, steps


def realize(degrees):
    """Return labelled edges and the successive rows, including any failed row."""
    cards = list(enumerate(degrees, start=1))
    edges = []
    rows = []
    while cards:
        cards.sort(key=lambda card: -card[1])
        rows.append(tuple(d for _, d in cards))
        (vertex, demand), *others = cards
        if demand == 0:
            break
        if demand > len(others) or others[demand-1][1] == 0:
            return None, rows
        chosen = others[:demand]
        edges.extend((vertex, label) for label, _ in chosen)
        cards = [(label, degree-1) for label, degree in chosen] + others[demand:]
    return edges, rows


def degrees_of(edges, size):
    degree = [0] * size
    seen = set()
    for a, b in edges:
        pair = min(a,b), max(a,b)
        assert 1 <= pair[0] < pair[1] <= size and pair not in seen
        seen.add(pair)
        degree[a-1] += 1
        degree[b-1] += 1
    return tuple(degree)


def graph_classes(n):
    """Independent reference: group every labelled simple graph by its degree vector."""
    possible = tuple(combinations(range(1, n+1), 2))
    classes = {}
    for mask in range(1 << len(possible)):
        graph = frozenset(e for i, e in enumerate(possible) if mask >> i & 1)
        classes.setdefault(degrees_of(graph, n), set()).add(graph)
    return classes


def switches(graph):
    for (a,b), (c,d) in combinations(graph, 2):
        if len({a,b,c,d}) < 4:
            continue
        for x, y in ((c,d), (d,c)):
            new = {tuple(sorted((a,x))), tuple(sorted((b,y)))}
            if new.isdisjoint(graph):
                yield (graph - {(a,b), (c,d)}) | new


EXAMPLES = ((2,2,1,1), (3,3,1,1), (2,2,2,2,2,2), (1,2,1), (0,0,0), (1,), (2,2,2,1))


def build():
    return dict(scan=fmt(SCAN).upper(), emit=fmt(EMIT).upper(),
                examples=[dict(degrees=row, rows=realize(row)[1]) for row in EXAMPLES])


def audit():
    profiles = labels = graphs = fibers = 0
    sk_samples = set(EXAMPLES)
    for n in range(7):
        classes = graph_classes(n)
        graphs += 1 << (n*(n-1)//2)
        for inc in combinations_with_replacement(range(n), n):
            row = inc[::-1]
            witness, _ = realize(row)
            assert (witness is not None) == (row in classes)
            if witness is not None:
                assert degrees_of(witness,n) == row
            profiles += 1
            if n <= 4:
                sk_samples.add(row)
        if n <= 5:
            for row, family in classes.items():
                witness, _ = realize(row)
                start = frozenset(tuple(sorted(e)) for e in witness)
                assert start in family
                stack = [start]
                visited = {start}
                while stack:
                    for neighbor in switches(stack.pop()):
                        if neighbor not in visited:
                            visited.add(neighbor)
                            stack.append(neighbor)
                assert visited == family
                fibers += 1
                labels += len(family)
        if n == 6:
            # In a simple 2-regular graph every component is a cycle of length at least 3.
            six = classes[(2,)*6]
            triples = [set(combinations(t, 2)) for t in combinations(range(1,7), 3)]
            two_triangles = sum(any(t.issubset(graph) for t in triples) for graph in six)
            assert (two_triangles, len(six)-two_triangles) == (10,60)
            print("Six people of degree two: triangle pairs and single rings:", two_triangles, len(six)-two_triangles)
    peak = 0
    for row in sorted(sk_samples):
        edges, steps = sk_edges(row)
        expected, _ = realize(row)
        assert edges == expected
        if edges is not None:
            assert degrees_of(edges, len(row)) == row
        peak = max(steps,peak)
    triangles, _ = realize((2,)*6)
    old = frozenset(tuple(sorted(e)) for e in triangles)
    cycle = (old - {(2,3),(5,6)}) | {(2,5),(3,6)}
    assert old == {(1,2),(1,3),(2,3),(4,5),(4,6),(5,6)}
    assert cycle in switches(old) and degrees_of(cycle,6) == (2,)*6
    print("Graphs enumerated and sorted degree profiles through six vertices:", graphs, profiles)
    print("Switch-connected labelled degree classes and their graphs through five vertices:", fibers, labels)
    print("Two-reducer SK witnesses or rejections and peak steps:", len(sk_samples), peak)
    for row in EXAMPLES:
        edges, trace = realize(row)
        print(row, trace, edges)


if __name__ == "__main__":
    audit()
