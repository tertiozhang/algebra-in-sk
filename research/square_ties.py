"""Contract equal-bound nodes and test what comparison counts miss in pure SK."""
from collections import Counter
from itertools import accumulate, product
from math import comb

from analyze import fmt
from clock_bit import abstract, leaves
from diophantine_squares import HIT, MISS, READ, SEARCH, observe, reference
from natural_numbers import I, S, app, check, layers, numeral
from square_brackets import CUT, D, first, trees
from square_grids import decode


def canonical(t, bounds):
    """Label splits in inorder, then replace each equal-label component by a right comb."""
    labels = iter(bounds[1:])

    def label(u):
        if isinstance(u, int):
            return u
        return label(u[0]), next(labels), label(u[1])

    def visit(u):
        if isinstance(u, int):
            return u, 1
        children = []

        def collect(v):
            if isinstance(v, tuple) and v[1] == u[1]:
                collect(v[0])
                collect(v[2])
            else:
                children.append(visit(v))

        collect(u)
        k = len(children)-1
        count = comb(2*k, k)//(k+1)
        out, sub = children.pop()
        count *= sub
        while children:
            left, sub = children.pop()
            out = left, out
            count *= sub
        return out, count

    return visit(label(t))


def signature(t, bounds):
    if isinstance(t, int):
        return ()
    l, r = t
    k = first(r)
    return (signature(l, bounds) + signature(r, bounds) +
            tuple((i, j, bounds[k]) for i in range(first(l), k)
                  for j in range(k, last(r)+1)))


def last(t):
    while isinstance(t, tuple):
        t = t[1]
    return t


def evaluate(t, bounds, keys):
    """Return key, visited leaves, count of bound tests, count of pair comparisons."""
    if isinstance(t, int):
        return keys[t], 1 << t, 0, 0
    l, r = t
    a, seen, tests, pairs = evaluate(l, bounds, keys)
    if a is not None:
        tests += 1
        if a <= bounds[first(r)]:
            return a, seen, tests, pairs
    b, used, more, joins = evaluate(r, bounds, keys)
    tests, pairs = tests+more, pairs+joins
    if a is not None and b is not None:
        return min(a, b), seen | used, tests, pairs+1
    return a if b is None else b, seen | used, tests, pairs


def audit_trees():
    shapes = cases = 0
    for size in range(2, 9):
        for jumps in product((0, 1), repeat=size-2):
            # Only b[1:] labels internal nodes. The first leaf can have a lower bound.
            bounds = (0, *accumulate(jumps, initial=1))
            normal, classes = {}, Counter()
            for t in trees(0, size):
                shapes += 1
                rep, count = canonical(t, bounds)
                key = tuple(sorted(signature(t, bounds)))
                assert normal.setdefault(key, (rep, count)) == (rep, count)
                classes[rep] += 1
                if size <= 5:
                    for keys in product(*[(None, b, b+1, size+1) for b in bounds]):
                        old = evaluate(t, bounds, keys)
                        new = evaluate(rep, bounds, keys)
                        assert old[:2] == new[:2] and old[3] == new[3] and new[2] <= old[2]
                        cases += 1
            assert len(classes) == len(normal)
            for rep, count in normal.values():
                assert classes[rep] == count and canonical(rep, bounds) == (rep, count)
    print("tree patterns and comparisons", shapes, cases)
    t = 0
    for i in range(1, 32):
        t = t, i
    r, count = canonical(t, [0]*32)
    print("32 equal bounds", count, [evaluate(u, [0]*32, [0]*32)[2] for u in (t, r)])


def library(limit):
    # Each entry certifies a fixed number of contractions to return any argument.
    by_size = [{} for _ in range(limit+1)]
    by_size[3][2] = I
    for n in range(4,limit+1):
        dest = by_size[n]
        for a in range(3,n-2):
            for p,f in by_size[a].items():
                for q,g in by_size[n-a].items():
                    dest.setdefault(p+q, (f,g))
                for b in range(3,n-a-3):
                    for q,g in by_size[b].items():
                        for r,h in by_size[n-1-a-b].items():
                            dest.setdefault(1+p+q+2*r,app(S,f,g,h))
    return by_size


def one(p, q):
    return abstract("fz", (p, ("f", (q, "z"))))


def repack(p, q):
    change = abstract("xfz", (p, app("x", "f", (q, "z"))))
    emit = abstract("xy", app(HIT, (change, "x"), "y"))
    return abstract("r", app("r", emit, MISS))


def join(p, q):
    return app(CUT[0], numeral(0), p, q)


def read(t):
    pair, cost = observe(app(t, READ, "m"), 2000000)
    assert pair == (1, 18)
    return cost


def both(a, b, c):
    return read(join(join(a, b), c)), read(join(a, join(b, c)))


SOLUTIONS = reference(325)
LONG = D, (D, (D, (I, I)))


def score(t):
    a = app(HIT, t, numeral(18))
    b, c = [app(HIT, numeral(x), numeral(y)) for x, y in SOLUTIONS[1:]]
    return (leaves(t), check(app(t, "f", "x"), layers(1)), *both(a, b, c))


def find():
    lib = library(27)
    for level in lib:
        for k, term in level.items():
            assert check((term, "x"), "x") == k
    for total in range(6, 31):
        winners = []
        for n in range(3, total//2+1):
            for p, u in lib[n].items():
                for q, v in lib[total-n].items():
                    # Delay costs are complete signatures for this fixed consumer.
                    length, cost, left, right = score(one(u, v))
                    size, swapped, rev_l, rev_r = score(one(v, u))
                    assert length == size == total+10 and cost == swapped == p+q+10
                    assert (left, right) == (769+5*(p-2)+3*(q-2), 867+3*(p-2)+2*(q-2))
                    assert (rev_l, rev_r) == (769+5*(q-2)+3*(p-2), 867+3*(q-2)+2*(p-2))
                    if (left-right)*(rev_l-rev_r) < 0:
                        winners.append((min(abs(left-right), abs(rev_l-rev_r)), p, q, u, v))
        if winners:
            margin, p, q, u, v = max(winners)
            return total, margin, p, q, u, v
    raise AssertionError("No reversal in the grammar budget")


def build():
    return dict(terms=[fmt(one(p, q)).upper() for p, q in ((LONG, I), (I, LONG))],
                scores=[score(one(p, q)) for p, q in ((LONG, I), (I, LONG))],
                hit=fmt(HIT).upper(), cut=fmt(CUT[0]).upper(), pairs=SOLUTIONS)


def full(p, q):
    a, b, c, d, e = [app(SEARCH, decode((1, 0, 5, r), False), numeral(325))
                      for r in (2, 1, 0, 3, 4)]
    tag = repack(p, q)
    a = tag, a
    return leaves(tag), read(a), *both(a, b, join(c, join(d, e)))


def audit():
    audit_trees()
    assert SOLUTIONS == [(1, 18), (6, 17), (10, 15)]
    total, margin, p, q, u, v = find()
    print("minimum total identity leaves, margin and delays", total, margin, p, q)
    assert (total, margin, p, q) == (30, 32, 2, 67) and (u, v) == (I, LONG)
    for left in library(27):
        for k, term in left.items():
            assert score(one(term, I)) == (leaves(term)+13, k+12, 769+5*(k-2), 867+3*(k-2))
            assert score(one(I, term)) == (leaves(term)+13, k+12, 769+3*(k-2), 867+2*(k-2))
    print("same-size ones", build()["scores"])
    results = full(LONG, I), full(I, LONG)
    print("full search", results)
    assert results == ((89, 69719, 1323157, 1323127), (89, 69719, 1323027, 1323062))


if __name__ == "__main__":
    audit()
