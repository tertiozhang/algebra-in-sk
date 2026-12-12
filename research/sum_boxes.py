"""Two boxes summing uniquely to an interval. Search and compose their projections."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import prod

from analyze import fmt
from clock_bit import abstract
from consecutive_runs import PAIR
from factorial_marks import vector
from forward_steps import RIGHT
from natural_numbers import B, I, K, NEXT, PLUS, TIMES, TWO, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from strong_divisibility import EQUAL
from partitions import CONS, FOLD, NIL, READ, convert, number, reduce_both


# One low digit goes left. Recurse on the quotient with the roles exchanged.
EMPTY = abstract("xh", app("h", ZERO, ZERO))
combine = abstract("ab", app("h", app(PLUS, "r", app(TIMES, "d", "b")),
                              app(TIMES, "d", "a")))
STEP = abstract("dfxh", app(DIV, "x", "d", abstract("qr", app("f", "q", combine))))
SPLIT = app(FOLD, STEP, EMPTY)
PROJECT = abstract("lcx", app(SPLIT, "l", "x", "c"))

# Build both sets without testing all inputs. Run d v t prepends [v,...,v+d-1].
RUN = abstract("dvt", app("d", abstract("fx", app(CONS, "x", ("f", (NEXT, "x")))),
                         (K, "t"), "v"))
block = abstract("xt", app(RUN, "d", app(TIMES, "d", "x"), "t"))
scale = abstract("xt", app(CONS, app(TIMES, "d", "x"), "t"))
make_pair = app(PAIR, app(FOLD, block, NIL, "b"), app(FOLD, scale, NIL, "a"))
GROW = abstract("dp", ("p", abstract("ab", make_pair)))
SINGLE = app(CONS, ZERO, NIL)
BOXES = app(FOLD, GROW, app(PAIR, SINGLE, SINGLE))

# Enumerate all ordered factor lists of n >= 2 as a fold. No table of divisors.
# The continuation h consumes a factor list and the rest of the answers.
FINISH = abstract("ndht", app("h", app(CONS, "n", NIL), "t"))
prefix = abstract("lu", app("h", app(CONS, "d", "l"), "u"))
more = app("g", "g", "q", prefix, "v")
DECIDE = abstract("gdhvqr", app("r", (K, "v"), more))
later = app("f", (NEXT, "d"), "h", "t")
TRY = abstract("gnfdht", app(DIV, "n", "d", app(DECIDE, "g", "d", "h", later)))
WALK = abstract("gn", app((P, (P, "n")), app(TRY, "g", "n"), (FINISH, "n"), TWO))
PATHS = WALK, WALK


# Zero delimits lists of factors, all of which are >= 2.
PACK = abstract("lt", app(FOLD, CONS, app(CONS, ZERO, "t"), "l"))
CODES = abstract("n", app(PATHS, "n", PACK, NIL))
# Probe both application orders. Seek returns the first disagreement, or n.
pq = app(B, "p", "q", "x")
qp = app(B, "q", "p", "x")
PROBE = abstract("pqx", vector([pq, qp]))
check = abstract("fx", app(EQUAL, pq, qp, ("f", (NEXT, "x")), "x"))
SEEK = abstract("pqn", app("n", check, (K, "n"), ZERO))


def build():
    ops = dict(boxes=BOXES, project=PROJECT, codes=CODES, probe=PROBE, seek=SEEK)
    return {name: fmt(term).upper() for name, term in ops.items()}


def encode(row):
    return vector([numeral(d) for d in row])


def read_paths(n):
    inner = app(FOLD, app(READ, "pair", "f", "x"), "end")
    get = abstract("lt", app("row", (inner, "l"), "t"))
    term, steps = reduce_both(app(PATHS, numeral(n), get, "end"))
    paths = []
    while term != "end":
        (tag, row), term = term
        assert tag == "row"
        path = []
        while row != "end":
            (tag, value), row = row
            assert tag == "pair"
            path.append(number(value))
        paths.append(tuple(path))
    return paths, steps


@cache
def paths(n):
    if n == 1:
        return ((),)
    return tuple((d, *rest) for d in range(2, n + 1) if n % d == 0 for rest in paths(n // d))


def boxes(path):
    left = right = (0,)
    for d in reversed(path):
        left, right = (tuple(b*d + r for b in right for r in range(d)),
                       tuple(a*d for a in left))
    return left, right


def tables(path):
    left, right = boxes(path)
    n = prod(path)
    pairs = sorted((a+b, a, b) for a in left for b in right)
    assert [x for x, _, _ in pairs] == list(range(n))
    return tuple(a for _, a, _ in pairs), tuple(b for _, _, b in pairs)


def run_number(t):
    val, steps = reduce_both(app(t, "f", "x"))
    return number(val), steps



def by_residual(target):
    """Independent inverse on any finite carrier containing 0. Put 1st positive left."""
    def visit(a, b, missing):
        if not missing:
            yield a, b
            return
        x = min(missing)
        # Both boxes contain zero. Every smaller summand has already been placed.
        left = {x + y for y in b}
        if left <= missing:
            yield from visit((*a, x), b, missing - left)
        right = {x + y for y in a}
        if len(a) > 1 and right <= missing:
            yield from visit(a, (*b, x), missing - right)
    yield from visit((0,), (0,), set(target) - {0})


def boundaries(path):
    x = 1
    cuts = []
    for d in path[:-1]:
        x *= d
        cuts.append(x)
    return cuts


def compatible(p, q):
    return all(a % b == 0 or b % a == 0 for a in boundaries(p) for b in boundaries(q))


def first(p, q):
    return next((x for x in range(len(p)) if p[q[x]] != q[p[x]]), len(p))


def check_intervals():
    counts, smallest, checked = Counter(), {}, 0
    for n in range(2, 121):
        actions = {l: tables(l) for l in paths(n)}
        if n <= 40:
            independent = set(by_residual(range(n)))
            assert len(independent) == len(actions)
            assert independent == {boxes(l) for l in actions}
        for p, q in combinations(actions, 2):
            hits = sum(first(a, b) == n for a, b in product(actions[p], actions[q]))
            counts[hits] += 1
            smallest.setdefault(hits, (n, p, q))
            assert (hits == 4) == compatible(p, q)
            checked += 1
    assert set(counts) == {0, 1, 4} and smallest[1][0] == 20
    print("interval pairs", checked, "by commuting cross-pairs", dict(counts))
    print("first of each kind", smallest)


def check_sparse():
    counts = Counter()
    for mask in range(1, 1 << 12):
        target = [0] + [j + 1 for j in range(12) if mask >> j & 1]
        actions = []
        for a, b in by_residual(target):
            sums = [(u+v, u, v) for u in a for v in b]
            assert sorted(x for x, _, _ in sums) == target
            actions.append(({x: u for x, u, _ in sums}, {x: v for x, _, v in sums}))
        for p, q in combinations(actions, 2):
            hits = sum(all(a[b[x]] == b[a[x]] for x in target) for a, b in product(p, q))
            counts[hits] += 1
            factors = [set(a.values()) & set(b.values()) for a, b in product(p, q)]
            assert (hits == 4) == (sorted(map(sum, product(*factors))) == target)
    assert set(counts) <= {0, 1, 4}
    print("finite carriers inside [0,12], by commuting cross-pairs", dict(counts))


EXAMPLES = (((2, 3), (3, 2)), ((2, 3, 2), (6, 2)), ((2, 2, 5), (5, 2, 2)))


def check_sk():
    costs = []

    def read(t):
        answer, cost = convert(t)
        costs.append(cost)
        return answer

    for n in range(2, 13):
        lists, cost = read_paths(n)
        costs.append(cost)
        assert tuple(lists) == paths(n)
    for n in (6, 12, 20, 24):
        assert read((CODES, numeral(n))) == tuple(x for l in paths(n) for x in (*l, 0))
        for path in paths(n):
            assert tuple(read(app(BOXES, encode(path), c)) for c in (K, RIGHT)) == boxes(path)
    for l, r in EXAMPLES:
        n = prod(l)
        operators = [tuple(app(PROJECT, encode(path), c) for c in (K, RIGHT)) for path in (l, r)]
        witnesses = []
        for (a, b), (p, q) in zip(product(*operators), product(tables(l), tables(r))):
            i, cost = run_number(app(SEEK, a, b, numeral(n)))
            costs.append(cost)
            assert i == first(p, q)
            witnesses.append(i)
            x = min(i, n - 1)
            assert read(app(PROBE, a, b, numeral(x))) == (p[q[x]], q[p[x]])
        print(l, r, "first differences (n means none)", witnesses)
    print("two reducers, largest observation", len(costs), max(costs))


if __name__ == "__main__":
    check_intervals()
    check_sparse()
    check_sk()
