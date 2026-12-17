"""Anonymous divisor decks can agree through k-1 factors and part at k."""
from functools import reduce
from itertools import chain, combinations_with_replacement, product
from math import prod

from analyze import fmt
from clock_bit import abstract
from corner_probes import span
from natural_numbers import B, I, K, S, app
from partitions import reduce_both
from step_balance import L, MERGE, SAME, cards, every, selectors, tips
from step_origins import decode, distances, ideals, lower


def cycle(d, direction=1):
    yield from product(range(2), repeat=d)
    for i in range(d):
        for rest in product(range(2), repeat=d-2):
            stream = iter(rest)
            yield tuple(2 if j == i else 0 if j == (i-direction) % d else next(stream)
                        for j in range(d))


def reverse(x):
    return tuple(int(v == 0)+int(x[(i+1) % len(x)] == 2) for i, v in enumerate(x))


def split(x):
    return tuple(int(v == j) for v in x for j in (1, 2))


def witness(k):
    """Both lists use the same cards in both worlds."""
    d = 2*k
    if k < 3:
        raise ValueError(k)

    def row(i):
        return tuple(2 if j == i else int((j-i) % d in (1, 3)) for j in range(d))

    return [row(i) for i in range(0, d, 2)], [row(i) for i in range(1, d, 2)]


def graph(vectors):
    lookup = {x: i for i, x in enumerate(vectors)}
    assert len(lookup) == len(vectors)
    g = [set() for _ in vectors]
    for i, x in enumerate(vectors):
        for y in lower(x):
            j = lookup[y]
            g[i].add(j)
            g[j].add(i)
    return g


def replay(g, xs, ys, origins, want):
    points = set(origins)
    for o in origins:
        points.update(tips(decode(g, o)))
    ds = [distances(g, i) for i in sorted(points)]
    terms = cards([[row[j] for row in ds] for j in xs+ys])

    def merge(sequence):
        return reduce(lambda a, b: app(MERGE, a, b), sequence)

    v = every(selectors(len(ds)))
    left, right = merge(terms[:len(xs)]), merge(terms[len(xs):])
    out, n = reduce_both(app(SAME, v, left, right, "yes", "no"))
    assert out == ("yes" if want else "no")
    print("SK probes, answer, steps:", len(ds), out, n)


def compare(rows, k):
    """No carries for up to k factors. Compare partitions of lists."""
    base = 2*k+1

    def pack(x):
        return sum(c*base**i for i, c in enumerate(x))

    a = [pack(x+reverse(x)) for x in rows]
    b = [pack(split(x)) for x in rows]
    seen, back = {}, {}
    collisions = set()
    for ids in combinations_with_replacement(range(len(rows)), k):
        u, v = sum(a[i] for i in ids), sum(b[i] for i in ids)
        assert back.setdefault(v, u) == u
        if seen.setdefault(u, v) != v:
            collisions.add(u)
    print(k, "factors, classes, classes split:", len(seen), len(collisions))
    return len(collisions)


def audit_cycle(k):
    d = 2*k
    rows = list(cycle(d))
    assert len(rows) == (4+d)*2**(d-2)
    changed = list(map(reverse, rows))
    assert set(changed) == set(cycle(d, -1))
    g, h = graph(rows), graph(list(map(split, rows)))
    assert graph(changed) == g and g != h
    roots = {rows.index((0,)*d), rows.index((1,)*d)}
    print("k, cards:", k, len(rows))
    if k <= 4:
        assert {i for i in range(len(g)) if decode(g, i) is not None} == roots
        others = [i for i in range(len(h)) if decode(h, i) is not None]
        assert others == [0]
    if k == 3:
        assert not compare(rows, 2)
        assert compare(rows, 3) == 1
    xs, ys = ([rows.index(x) for x in side] for side in witness(k))
    replay(g, xs, ys, roots, True)
    replay(h, xs, ys, [0], False)


SMALL = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]


def small_decks():
    assert set(SMALL) == set(cycle(2))
    for rows, roots in [(SMALL, {0, 4}), (list(map(split, SMALL)), {0})]:
        g = graph(rows)
        assert {i for i in range(6) if decode(g, i) is not None} == roots
        probes = sorted(roots.union(*(set(tips(decode(g, i))) for i in roots)))
        ds = [distances(g, i) for i in probes]
        yield g, probes, cards(zip(*ds)), every(selectors(len(ds)))


def build():
    return [dict(edges=[[i, j] for i in range(6) for j in sorted(g[i]) if i < j],
                 probes=probes, cards=[fmt(t).upper() for t in deck], every=fmt(v).upper())
            for g, probes, deck, v in small_decks()]


def audit_small():
    for j, (_, _, deck, v) in enumerate(small_decks()):
        models = [[1, 2, 3, 4, 6, 9], [6, 2, 3, 4, 1, 9]] if j == 0 else [[1, 2, 3, 5, 6, 7]]
        for k in (2, 3):
            terms = []
            hits = []
            for ids in combinations_with_replacement(range(6), k):
                z = reduce(lambda a, b: app(MERGE, a, b), (deck[i] for i in ids))
                values = tuple(prod(row[i] for i in ids) for row in models)
                for prev, w, expected in terms:
                    got, _ = reduce_both(app(SAME, v, w, z, "yes", "no"))
                    assert got == ("yes" if values == expected else "no")
                    if got == "yes":
                        hits.append((prev, ids))
                terms.append((ids, z, values))
            assert len(hits) == (1 if k == 2 else 7-j)
            if k == 2:
                assert hits == [((0, 4), (1, 2))]
            else:
                assert (((1, 1, 5), (2, 2, 3)) in hits) == (j == 0)
            print("Deck, factors, lists, distinct equal pairs:", j, k, len(terms), len(hits))


def gap(rows):
    """Dimension of the rational relation space missed by two-card laws."""
    g = graph(rows)
    n = len(g)
    models = [r for i in range(n) if (r := decode(g, i)) is not None]
    columns = [(1, *chain.from_iterable(x)) for x in zip(*models)]
    diffs = []
    first = {}
    for i, j in combinations_with_replacement(range(n), 2):
        key = tuple(a+b for a, b in zip(columns[i], columns[j]))
        u, v = first.setdefault(key, (i, j))
        if (u, v) != (i, j):
            diffs.append([int(q == i)+int(q == j)-int(q == u)-int(q == v) for q in range(n)])
    return n-len(list(span(columns)))-len(list(span(diffs)))


def audit_minimum():
    for n, expected in enumerate((1, 1, 2, 5, 13, 39), 1):
        tested = list(ideals(n))
        assert len(tested) == expected
        exceptions = [(rows, gap(sorted(rows))) for rows in tested]
        missed = [(rows, d) for rows, d in exceptions if d]
        assert missed == ([(frozenset(SMALL), 1)] if n == 6 else [])
        print("Size, ideals, gaps:", n, len(tested), len(missed))

    # The only nontrivial pair law AE = BC avoids D and F entirely.
    # Swap those two letters inside the first deck, without a second deck.
    _, _, deck, v = next(small_decks())
    letters = selectors(6)
    order = (0, 1, 2, 5, 4, 3)
    flip = abstract("p", app("p", *(letters[i] for i in order)))
    for i, t in enumerate(letters):
        assert reduce_both((flip, t))[0] == letters[order[i]]
        assert reduce_both((flip, (flip, t)))[0] == t

    def triple(ids):
        return reduce(lambda a, b: app(MERGE, a, b), (app(letters[i], *deck) for i in ids))

    for want in ("yes", "no", "yes"):
        call = app(SAME, v, triple([1, 1, 5]), triple([2, 2, 3]), "yes", "no")
        assert reduce_both(call)[0] == want
        letters = [(flip, t) for t in letters]


PAIR = abstract("abg", app("g", "a", "b"))
SWAP = abstract("pg", ("p", abstract("ab", app("g", "b", "a"))))


def audit_swap():
    # Product of the two six-card decks. A card carries two letter selectors.
    assert SWAP == app(S, B, (K, app(S, (L, app(S, (K, K), S)), (K, K))))
    vertices = list(product(range(6), repeat=2))
    rows = [SMALL[i]+split(SMALL[j]) for i, j in vertices]
    g = graph(rows)
    roots = {i: r for i in range(36) if (r := decode(g, i)) is not None}
    assert set(roots) == {0, 24}
    vectors = [roots[0][i]+roots[24][i] for i in range(36)]
    perm = [vertices.index((j, i)) for i, j in vertices]

    def total(*ids):
        return tuple(map(sum, zip(*(vectors[i] for i in ids))))

    seen = {}
    for i, j in combinations_with_replacement(range(36), 2):
        before, after = total(i, j), total(perm[i], perm[j])
        assert seen.setdefault(before, after) == after
        assert seen.setdefault(after, before) == before

    letters = selectors(6)
    decks = list(small_decks())
    pairs = [app(PAIR, letters[i], letters[j]) for i, j in vertices]
    for i, p in enumerate(pairs):
        for t, expected in [((SWAP, p), perm[i]), ((SWAP, (SWAP, p)), i)]:
            j, k = vertices[expected]
            assert reduce_both((t, "show"))[0] == app("show", letters[j], letters[k])

    def test(xs, ys, want):
        def component(deck, side, ps):
            ts = [app(p, side, *deck) for p in ps]
            return reduce(lambda x, y: app(MERGE, x, y), ts)

        result = K
        for (_, _, deck, v), side in zip(decks, (K, (K, I)), strict=True):
            ok = app(SAME, v, component(deck, side, xs), component(deck, side, ys))
            result = app(ok, result, (K, I))
        got, _ = reduce_both(app(result, "yes", "no"))
        assert got == ("yes" if want else "no")

    # (B,A) (B,A) (F,A) versus (C,A) (C,A) (D,A).
    xs, ys = [6, 6, 30], [12, 12, 18]
    left, right = [pairs[i] for i in xs], [pairs[i] for i in ys]
    for want in [True, False, True]:
        assert (total(*xs) == total(*ys)) == want
        test(left, right, want)
        left, right = [(SWAP, p) for p in left], [(SWAP, p) for p in right]
        xs, ys = [perm[i] for i in xs], [perm[i] for i in ys]
    print("Swap on 36 cards, 666 pairs,", len(seen), "classes, triple yes/no/yes")


if __name__ == "__main__":
    audit_small()
    audit_minimum()
    audit_swap()
    for k in (3, 4, 5):
        audit_cycle(k)
