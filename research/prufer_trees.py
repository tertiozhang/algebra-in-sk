"""Decode Prüfer words as SK edge actions and read degree-conditioned edge counts."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import factorial, prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from partitions import CONS, FOLD, NIL, convert, encode, number, reduce_both
from strong_divisibility import EQUAL


# A word is a Scott list. Count with one handler, or stop on its first match.
occurrence = abstract("at", app(EQUAL, "v", "a", (NEXT, "t"), "t"))
COUNT = abstract("v", app(FOLD, occurrence, ZERO))
DEGREE = abstract("vw", (NEXT, app(COUNT, "v", "w")))
EDGE_WEIGHT = abstract("ijw", app(PLUS, app(COUNT, "i", "w"), app(COUNT, "j", "w")))
contains = abstract("at", app(EQUAL, "v", "a", K, "t"))
HAS = abstract("v", app(FOLD, contains, ZERO))

# When skipping label a, put it back into the remaining sorted list.
restore = abstract("vr", app("c", "v", app(CONS, "a", "r")))
pick = abstract("at", app(HAS, "a", "w", app("g", "g", "w", "t", restore), app("c", "a", "t")))
SEEK = abstract("gwlc", app("l", pick, NIL))
TAKE = SEEK, SEEK

# The tree itself accepts an edge handler and an initial value.
attach = abstract("vr", app("e", "v", "u", app("g", "g", "r", "t", "e", "z")))
advance = abstract("ut", app(TAKE, "w", "l", attach))
last_edge = abstract("at", app("t", abstract("bj", app("e", "a", "b", "z")), "z"))
PEEL = abstract("glwez", app("w", advance, app("l", last_edge, "z")))
TREE = PEEL, PEEL
EDGE_READER = abstract("hfxab", app("h", app("a", "f", "x"), app("b", "f", "x")))


# Encoding starts from an unordered Scott list of undirected edges.
PAIR = abstract("abh", app("h", "a", "b"))
hit = abstract("ab", app(EQUAL, "v", "a", (NEXT, "t"), app(EQUAL, "v", "b", (NEXT, "t"), "t")))
INCIDENT = abstract("v", app(FOLD, abstract("pt", ("p", hit)), ZERO))
candidate = abstract("vt", app(EQUAL, app(INCIDENT, "v", "u"), I, "v", "t"))
LEAF = abstract("ul", app(FOLD, candidate, ZERO, "l"))

put_back = abstract("yr", app("c", "y", app(CONS, "p", "r")))
scan_tail = app("g", "g", "v", "t", put_back)
cut_ends = abstract("ab", app(EQUAL, "v", "a", app("c", "b", "t"),
                             app(EQUAL, "v", "b", app("c", "a", "t"), scan_tail)))
CUT_STEP = abstract("gvuc", app("u", abstract("pt", ("p", cut_ends)), NIL))
CUT = CUT_STEP, CUT_STEP
next_leaf = abstract("vr", app(CONS, "v", ("t", "r")))
STRIP = abstract("ltu", app(CUT, app(LEAF, "u", "l"), "u", next_leaf))
LENGTH = app(FOLD, (K, NEXT), ZERO)
# Inserting one more copy of v multiplies the family size by length / multiplicity.
QUOT = abstract("xy", app(DIV, "x", "y", K))
insertions = app(B, (NEXT, (LENGTH, "t")), app("g", "g", "t"))
grow = abstract("vt", app(QUOT, insertions, (NEXT, app(COUNT, "v", "t"))))
ARRANGE_STEP = abstract("gw", app("w", grow, I))
ARRANGE = ARRANGE_STEP, ARRANGE_STEP
numerator = app(B, (ARRANGE, "w"), app(EDGE_WEIGHT, "i", "j", "w"))
EDGE_COUNT = abstract("ijw", app("w", (K, (K, app(QUOT, numerator, (LENGTH, "w")))), I))
WRITE = abstract("lu", app((P, (LENGTH, "u")), (STRIP, "l"), (K, NIL), "u"))


def decode(n, word):
    live = set(range(1, n + 1))
    edges = []
    for i, parent in enumerate(word):
        leaf = min(live.difference(word[i:]))
        edges.append((leaf, parent))
        live.remove(leaf)
    return edges + [tuple(sorted(live))]


def encode_tree(n, edges):
    neighbors = {v: set() for v in range(1, n + 1)}
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    word = []
    while len(neighbors) > 2:
        leaves = [v for v, incident in neighbors.items() if len(incident) == 1]
        if not leaves:
            return None
        leaf = min(leaves)
        parent, = neighbors.pop(leaf)
        neighbors[parent].remove(leaf)
        word.append(parent)
    if any(len(adjacent) != 1 for adjacent in neighbors.values()):
        return None
    return tuple(word)


def sk_edges(n, word):
    term = app(TREE, encode(range(1, n + 1)), encode(word), app(EDGE_READER, "edge", "f", "x"), "end")
    out, steps = reduce_both(term)
    edges = []
    while out != "end":
        ((tag, a), b), out = out
        assert tag == "edge"
        edges.append((number(a), number(b)))
    return edges, steps


def sk_word(n, edges):
    packed = NIL
    for a, b in reversed(edges):
        packed = app(CONS, app(PAIR, numeral(a), numeral(b)), packed)
    term = app(WRITE, encode(range(1, n + 1)), packed)
    return convert(term)


def sk_number(term):
    out, steps = reduce_both(app(term, "f", "x"))
    return number(out), steps


def audit():
    edge_sets = words_tested = 0
    for n in range(2, 7):
        labels = range(1, n + 1)
        pairs = list(combinations(labels, 2))
        # Independent enumeration starts from all possible sets of n-1 edges.
        by_word = {}
        for edges in combinations(pairs, n - 1):
            edge_sets += 1
            word = encode_tree(n, edges)
            if word is not None:
                assert word not in by_word
                by_word[word] = set(edges)
        assert len(by_word) == n ** (n - 2)
        families = Counter()
        incidence = defaultdict(Counter)
        for word in product(labels, repeat=n - 2):
            edges = {tuple(sorted(edge)) for edge in decode(n, word)}
            assert by_word[word] == edges
            degrees = tuple(sum(v in edge for edge in edges) for v in labels)
            assert degrees == tuple(1 + word.count(v) for v in labels)
            families[degrees] += 1
            incidence[degrees].update(edges)
            words_tested += 1
        for degrees, size in families.items():
            assert size * prod(factorial(d - 1) for d in degrees) == factorial(n - 2)
            if n > 2:
                for a, b in pairs:
                    weight = degrees[a-1] + degrees[b-1] - 2
                    assert incidence[degrees][a, b] * (n - 2) == size * weight
    print("word round trips / candidate edge sets:", words_tested, edge_sets)

    costs = []
    samples = [(n, w) for n in range(2, 5)
               for w in product(range(1, n + 1), repeat=n - 2)]
    samples += [(5, (1, 1, 2)), (5, (2, 1, 1)), (6, (1, 2, 1, 3))]
    for n, word in samples:
        edges, steps = sk_edges(n, word)
        assert edges == decode(n, word)
        costs.append(steps)
        # Reverse both edge order and endpoint order before independent SK encoding.
        edges = [(b, a) for a, b in reversed(edges)]
        result, steps = sk_word(n, edges)
        assert result == word
        costs.append(steps)
        w = encode(word)
        for v in range(1, n+1):
            d, steps = sk_number(app(DEGREE, numeral(v), w))
            assert d == 1 + word.count(v)
            costs.append(steps)
        size = factorial(n-2) // prod(factorial(word.count(i)) for i in range(1, n+1))
        got, steps = sk_number((ARRANGE, w))
        assert got == size
        costs.append(steps)
        for a, b in dict.fromkeys(((1, 2), (n-1, n))):
            got, steps = sk_number(app(EDGE_COUNT, numeral(a), numeral(b), w))
            expected = size*(word.count(a)+word.count(b))//(n-2) if n>2 else 1
            assert got == expected
            costs.append(steps)
        if n >= 3:
            for a, b in ((1, 2), (n-1, n)):
                weight, steps = sk_number(app(EDGE_WEIGHT, numeral(a), numeral(b), w))
                assert weight == word.count(a) + word.count(b)
                costs.append(steps)
    # Feed a tree directly into the encoder, without decoding in the host.
    collect = abstract("ab", (CONS, app(PAIR, "a", "b")))
    for n, word in ((2, ()), (3, (3,)), (4, (2, 2))):
        labels = encode(range(1, n + 1))
        edges = app(TREE, labels, encode(word), collect, NIL)
        result, steps = convert(app(WRITE, labels, edges))
        assert result == word
        costs.append(steps)
    print("two-reducer observations / peak steps:", len(costs), max(costs))


def build():
    return {name: fmt(term).upper() for name, term in
            (("tree", TREE), ("edgeReader", EDGE_READER), ("pair", PAIR),
             ("write", WRITE), ("degree", DEGREE), ("arrange", ARRANGE), ("edgeCount", EDGE_COUNT))}


if __name__ == "__main__":
    audit()
