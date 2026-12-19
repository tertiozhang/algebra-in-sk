"""Prime representatives that survive the deletion of any one prime."""
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import combinations
from math import isqrt

from analyze import fmt
from clock_bit import I, abstract, app, leaves
from factorial_zeros import factors
from lamp_matching import YES, NO
from natural_numbers import B
from sk_engine import reduce_both

WIDTH = 32
LIMIT = 10**12
CUT = 4000
PRIMES = tuple(n for n in range(2, WIDTH) if all(n%d for d in range(2,isqrt(n)+1)))


def smooth(limit=LIMIT, primes=PRIMES):
    """Generate each candidate once by choosing full powers in prime order."""
    def visit(i, x, depth):
        if depth >= 2:
            yield x
        for j in range(i, len(primes)):
            p = primes[j]
            y = x*p
            if y > limit:
                break
            while y <= limit:
                yield from visit(j+1, y, depth+1)
                y *= p
    yield from visit(0, 1, 0)


def forest(rows, width=4):
    """Choose a pair per row without closing a cycle, or exhaust the choices."""
    order = sorted(range(len(rows)), key=lambda i: len(rows[i]))
    pairs = [None]*len(rows)

    def take(j, components):
        if j and diameter([pairs[i] for i in order[:j]]) > width:
            return None
        if j == len(rows):
            return tuple(pairs)
        i = order[j]
        for a, b in combinations(rows[i], 2):
            x, y = components[a], components[b]
            if x == y:
                continue
            pairs[i] = (a,b)
            result = take(j+1, {p: (x if z == y else z) for p,z in components.items()})
            if result:
                return result
        return None

    return take(0, {p:p for row in rows for p in row})


def small_runs():
    row = []
    for x in range(2, CUT+WIDTH):
        if len(tuple(factors(x))) < 2:
            if row:
                yield tuple(row)
            row = []
        else:
            row.append(x)
    if row:
        yield tuple(row)


def close_windows(values):
    j = 0
    for i, n in enumerate(values):
        if n <= CUT or i+1 == len(values) or values[i+1]-n >= WIDTH:
            continue
        j = max(j, i+2)
        while j < len(values) and values[j]-n < WIDTH:
            j += 1
        if i and values[i-1] > CUT and values[j-1]-values[i-1] < WIDTH:
            continue
        yield values[i:j]


def rows(numbers, small):
    if small:
        return [tuple(p for p, _ in factors(x)) for x in numbers]
    return [tuple(p for p in PRIMES if x%p == 0) for x in numbers]


def diameter(edges):
    nodes = set().union(*edges)

    def height(x, prev):
        return max([1+height(a+b-x, x) for a,b in edges if x in (a,b) and a+b-x!=prev]+[0])
    return max(height(x,None) for x in nodes)


# Each label acts on a tail. A subtree returns a flag and a label builder.
EMPTY = abstract("ph", app("h", NO, I))
EITHER = abstract("ab", app("a", YES, "b"))
join = abstract("lxdvhp", app("h", app(EITHER, "l", "d"),
                               app(B, app("l", "p", "x"), "v")))
# l indicates this branch contains the unavailable label. d is for siblings.
finish = abstract("lxuphdv", app(join, "l", "x", "d", app(B, "u", "v"), "h", "p"))
merge = abstract("axrphbu", app("r", "p", app(finish, app(EITHER, "a", "b"),
                                                 "x", "u", "p", "h")))
NODE = abstract("axcrph", app("c", "x", app(merge, "a", "x", "r", "p", "h")))


def trees(edges):
    """Yield root plus (preorder parent index, actual label, original row index)."""
    graph = defaultdict(list)
    for i, (x, y) in enumerate(edges):
        graph[x].append((y, i))
        graph[y].append((x, i))
    seen = set()
    for start in sorted(graph):
        if start in seen:
            continue
        def walk(root):
            order = []
            def visit(x, parent, j):
                for y, i in sorted(graph[x]):
                    if y != parent:
                        order.append((j, y, i))
                        visit(y, x, len(order))
            visit(root, None, 0)
            return order

        labels = [start] + [x for _, x, _ in walk(start)]
        seen.update(labels)
        def score(root):
            depth = [0]
            for j, _, _ in walk(root):
                depth.append(depth[j]+1)
            return max(depth), root
        root = min(labels, key=score)
        yield root, walk(root)


def routed(parents, banned):
    answer = list(range(1, len(parents)+1))
    while banned:
        answer[banned-1] = parents[banned-1]
        banned = parents[banned-1]
    return tuple(answer)


def sk_read(parents, banned):
    children = [EMPTY]*(len(parents)+1)
    for i in range(len(parents), 0, -1):
        j = parents[i-1]
        children[j] = app(NODE, YES if i == banned else NO, str(i), children[i], children[j])
    word, cost = reduce_both(app(children[0], "0", NO, "end"), 100000)
    result = []
    while word != "end":
        x, word = word
        result.append(int(x))
    return tuple(result), cost


EXAMPLES = ((320, 325), (182, 190), (3740, 3760))


def example(a, b):
    nums = tuple(range(a, b+1))
    edges = forest(rows(nums, True), 4)
    root, order = max(trees(edges), key=lambda tree: len(tree[1]))
    return dict(labels=[root]+[x for _, x, _ in order], parents=[j for j, _, _ in order],
                numbers=[nums[i] for _, _, i in order])


def terms():
    def sk(t):
        return fmt(t).upper()
    return dict(empty=sk(EMPTY), node=sk(NODE), yes=sk(YES), no=sk(NO),
                examples=[example(a, b) for a, b in EXAMPLES])


def verify():
    shapes = set()
    def check(numbers, edges, bound):
        assert len(numbers) == len(edges)
        # Independent cycle check: leaf removal must consume every edge.
        rest = list(edges)
        while rest:
            deg = Counter(x for e in rest for x in e)
            kept = [(a,b) for a,b in rest if deg[a] > 1 and deg[b] > 1]
            assert len(kept) < len(rest)
            rest = kept
        for x, (a,b) in zip(numbers, edges):
            assert a < b and x%a == x%b == 0
            assert all(all(t%d for d in range(2, isqrt(t)+1)) for t in (a,b))
        for root, order in trees(edges):
            parents = tuple(j for j, _, _ in order)
            shapes.add(parents)
            labels = [root]+[x for _, x, _ in order]
            for banned in range(len(labels)):
                used = routed(parents, banned)
                assert set(used) == set(range(len(labels)))-{banned}
                assert sum(i != x for i,x in enumerate(used,1)) <= bound
                for (_, _, i), label in zip(order, used):
                    assert labels[label] in edges[i]

    small = list(small_runs())
    for seq in small:
        check(seq, forest(rows(seq, True), 4), 2)
    print("small runs", len(small), "longest", max(map(len, small)))

    values = sorted(smooth())
    assert all(a < b for a,b in zip(values, values[1:]))
    assert [x for x in values if x<=CUT] == [
        x for x in range(2, CUT+1)
        if len(factors(x))>=2 and max(p for p,_ in factors(x))<WIDTH]
    cuts = Counter()
    sizes = Counter()
    def certify(seq):
        if len(seq)<2:
            return
        edges = forest(rows(seq, False), 2)
        if edges:
            sizes[len(seq)] += 1
            check(seq, edges, 1)
            return
        # Such a split must be certified. A failed search alone proves nothing here.
        q = next((n for n in range(seq[0]+1, seq[-1]) if len(factors(n)) == 1), None)
        assert q is not None, seq
        ((p, e),) = factors(q)
        assert p**e == q and all(p%d for d in range(2, isqrt(p)+1))
        cuts[q] += 1
        certify([x for x in seq if x < q])
        certify([x for x in seq if x > q])

    windows = 0
    ends = {}
    for seq in close_windows(values):
        assert seq[-1]-seq[0] < WIDTH and seq[0] > CUT
        ends[seq[0]] = seq[-1]
        windows += 1
        certify(seq)
    # Independently check that every close pair lies in a generated window.
    covered = 0
    for i, x in enumerate(values):
        if x <= CUT:
            continue
        covered = max(covered, ends.get(x, 0))
        if i+1 < len(values) and values[i+1]-x < WIDTH:
            assert covered >= values[i+1]
            assert covered >= values[bisect_left(values, x+WIDTH)-1]
    print("eligible smooth integers", len(values), "maximal windows", windows,
          "cuts", sum(cuts.values()), "distinct barriers", len(cuts), "max", max(cuts))
    print("star forests", sum(sizes.values()), sizes)
    for a,b in EXAMPLES:
        seq = tuple(range(a,b+1))
        check(seq, forest(rows(seq,True), 4), 2)
        print(example(a,b))
    calls = peak = 0
    for parents in sorted(shapes):
        for banned in range(len(parents)+1):
            actual, cost = sk_read(parents, banned)
            assert actual == routed(parents, banned)
            peak = max(peak, cost)
            calls += 1
    print("ordered rooted shapes", len(shapes), "SK calls", calls,
          "peak", peak, "leaves", leaves(NODE))


if __name__ == "__main__":
    verify()
