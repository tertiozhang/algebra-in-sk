"""Audit the origin of every contraction in the splice cost proof.

Nonnegative integers tag the S and K leaves introduced by a given binder.
Erasing the tags before execution must give clock_bit.abstract exactly.
The two project reducers independently replay the untagged computation.
"""
import argparse
from collections import Counter
from functools import cache
from itertools import product
from math import comb
from random import Random

from book_replay import K, R, S, app, cell
from clock_bit import abstract, leaves
from sk_engine import reduce_both
from splice_compiler import BACK, SPLICE, route_cost, routed


def contains(term, x):
    if isinstance(term, tuple):
        return contains(term[0], x) or contains(term[1], x)
    return term == x


def bind(term, x, slot):
    s, k = 2*slot, 2*slot + 1
    if term == x:
        return app(s, k, k)
    if not contains(term, x):
        return k, term
    left, right = term
    if right == x and not contains(left, x):
        return left
    return app(s, bind(left, x, slot), bind(right, x, slot))


def erase(term, counts):
    if isinstance(term, tuple):
        return erase(term[0], counts), erase(term[1], counts)
    if isinstance(term, int):
        counts[term//2] += 1
        return K if term % 2 else S
    return term


def trace(tree):
    """Leftmost outermost traversal. Count the origin of each contracted head."""
    charges = Counter()
    tasks, values = [tree], []
    join = object()
    while tasks:
        t = tasks.pop()
        if t is join:
            b = values.pop()
            values[-1] = values[-1], b
            continue
        args = []
        while True:
            while isinstance(t, tuple):
                t, arg = t
                args.append(arg)
            if isinstance(t, int):
                symbol = K if t % 2 else S
                origin = t//2
            else:
                symbol, origin = t, "base"
            if symbol == K and len(args) >= 2:
                t = args.pop()
                args.pop()
            elif symbol == S and len(args) >= 3:
                t, y, z = args.pop(), args.pop(), args.pop()
                args.extend(((y, z), z))
            else:
                values.append(symbol)
                for arg in args:
                    tasks.extend((join, arg))
                break
            charges[origin] += 1
    assert len(values) == 1
    return values[0], charges


def clean_rights(t, x, last):
    """Follow the first or last occurrence of x and count right turns with x-free left sibling."""
    good = 0
    while isinstance(t, tuple):
        a, b = t
        if (last and contains(b, x)) or (not last and not contains(a, x)):
            good += not contains(a, x)
            t = b
        else:
            t = a
    assert t == x
    return good


def reach(tree, last):
    depth = 0
    while isinstance(tree, tuple):
        depth += 1
        tree = tree[int(last)]
    return tree, depth


def raw(tree, names):
    if isinstance(tree, tuple):
        return app(SPLICE, raw(tree[0], names), raw(tree[1], names))
    return names[tree]


def audit(n, tree):
    i, left = reach(tree, False)
    j, right = reach(tree, True)
    names = tuple(f"x{k}" for k in range(n))
    source = raw(tree, names)
    term = source
    used = [k for k in range(n) if contains(source, names[k])]
    lower = Counter()
    for k in reversed(range(n)):
        if left and k in (i, j):
            turns = clean_rights(term, names[k], k != i)
            later = n - 1 - k
            assert turns >= later
            # One original right turn survives on the path to the last variable.
            if k == j and i != j:
                lower[k] = max(0, right + 2*later - 2)
            else:
                lower[k] = max(0, 2*turns - 2)
        elif left:
            # A top-level eta removal can occur only at an endpoint.
            assert not (term[1] == names[k] and not contains(term[0], names[k]))
            lower[k] = 1
        term = bind(term, names[k], k)

    introduced = Counter()
    old = erase(term, introduced)
    assert old == abstract(names, source)
    data = tuple(cell(f"r{k}", f"c{k}") for k in range(n))
    goal = cell(f"r{i}", f"c{j}")
    out, charged = trace(app(term, *data))
    before = sum(charged.values())
    assert out == goal and reduce_both(app(old, *data)) == (goal, before)
    if left:
        assert charged["base"] == 37 + 23*(left-1) + 25*(right-1)
        assert introduced >= lower and charged >= lower, (tree, introduced, charged, lower)
    else:
        assert charged["base"] == 0

    new = routed(n, i, j)
    size, steps = route_cost(n, i, j)
    assert leaves(new) == size and reduce_both(app(new, *data)) == (goal, steps)
    savings = leaves(old)-size, before-steps
    if not left or (left == right == 1 and i < j):
        assert old == new and savings == (0, 0)
        return "tie", savings
    if left == right == 1:
        if i != j:
            assert savings == (6, 6)
        else:
            assert min(savings) > 0
        return "pair", savings
    if left + right == 3:
        if left == 1 or isinstance(tree[0][1], tuple):
            if i != j:
                assert lower[i] >= 2*(n-1-i)
        if len(used) < n:
            ignored_slots(n, old, tree, used)
    assert savings[0] >= 37 and savings[1] >= 24, (n, tree, savings)
    return "long", savings


def three_leaves():
    """Finite boundary of the sharp bound after removing unused parameters."""
    for n, minimum in [(1, (74, 64)), (2, (42, 26)), (3, (37, 24))]:
        rows = [audit(n, t)[1] for x, y, z in product(range(n), repeat=3)
                if len({x, y, z}) == n for t in (((x, y), z), (x, (y, z)))]
        assert (len(rows), tuple(map(min, zip(*rows)))) == ((2, 12, 12)[n-1], minimum)
    assert audit(3, ((0, 1), 2))[1] == (37, 24)


def ignored_slots(n, original, node, used):
    """Fully factor the extra root wrappers, including interleaved unused inputs."""
    compact = {k: f"a{i}" for i, k in enumerate(used)}
    head = abstract(tuple(compact.values()), raw(node, compact))
    extra = 0
    for k in reversed(range(n)):
        if k in compact:
            continue
        earlier = sum(a < k for a in used)
        wrapper = K
        for _ in range(earlier):
            wrapper = S, (K, wrapper)
        extra += 1 + 2*earlier
        head = wrapper, head
    assert head == original
    return extra


def rules():
    x, y = cell("a", "b"), cell("u", "v")
    for t, left, right, full in ((SPLICE, 23, 25, 37), (BACK, 19, 23, 35)):
        a, b = ("x", "y") if t == SPLICE else ("y", "x")
        assert reduce_both(app(t, "x", "y", K)) == ((a, K), left)
        assert reduce_both(app(t, "x", "y", R)) == ((b, R), right)
        assert reduce_both(app(t, x, y))[1] == full
    assert reduce_both((x, K)) == ("a", 6)
    assert reduce_both((x, R)) == ("b", 7)


@cache
def trees(n, m):
    if m == 1:
        return tuple(range(n))
    return tuple((a, b) for k in range(1, m)
                 for a, b in product(trees(n, k), trees(n, m-k)))


def cases(full):
    for n, maximum in (((1, 8), (2, 7), (3, 6), (4, 5), (5, 4)) if full
                       else ((1, 4), (2, 4), (3, 4))):
        for size in range(1, maximum + 1):
            shapes = trees(n, size)
            assert len(shapes) == comb(2*size-2, size-1) // size * n**size
            for tree in shapes:
                yield n, tree

    random = Random(20261227)
    for n in ((4, 8, 17, 32) if full else (5, 9)):
        # Long ignored regions and a large erased middle.
        for i, j in product((0, 1, n-1), repeat=2):
            middle = 0
            for k in range(1, n):
                middle = middle, k
            yield n, ((i, middle), j)
            yield n, (i, (middle, j))
        for _ in range(64 if full else 4):
            forest = [random.randrange(n) for _ in range(random.randint(2, n+4))]
            while len(forest) > 1:
                i = random.randrange(len(forest)-1)
                forest[i:i+2] = [(forest[i], forest[i+1])]
            yield n, forest[0]


def verify(full=False):
    rules()
    three_leaves()
    counts = Counter()
    least = None
    for n, tree in cases(full):
        kind, savings = audit(n, tree)
        counts[kind] += 1
        if kind == "long":
            least = savings if least is None else tuple(map(min, least, savings))
    assert least == (37, 24)
    print("cases", sum(counts.values()), counts, "minima for at least three variable occurrences", least)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    verify(args.all)
