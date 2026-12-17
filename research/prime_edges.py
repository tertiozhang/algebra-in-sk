"""Optimize the distinct primes realizing a non-coprimality graph."""
from functools import cache
from itertools import combinations
from math import gcd

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, app
from number_steps import ZERO
from partitions import CONS, FOLD, NIL, encode
from shared_primes import read

# A plan gives a structural recursion over empty, include, and choose.
EMPTY = abstract("amz", "z")
TAKE = abstract("xtamz", app("a", "x", app("t", "a", "m", "z")))
FORK = abstract("xyamz", app("m", app("x", "a", "m", "z"), app("y", "a", "m", "z")))

# Compare Scott lists by dropping one item from each. Ties return the left list.
both = abstract("bt", app("g", "g", "u", "t", "l", "r"))
left = abstract("au", app("y", both, "r"))
RACE = abstract("gxylr", app("x", left, "l"))
BEST = abstract("xy", app(RACE, RACE, "x", "y", "x", "y"))
SOLVE = abstract("d", app("d", CONS, BEST, NIL))
COUNT = abstract("d", app(FOLD, (K, NEXT), ZERO, (SOLVE, "d")))

# Each column c tests membership at v. Consume one fresh prime per chosen column.
use = abstract("pt", app("c", "v", (B, "p"), I, ("f", "t")))
STEP = abstract("vcfw", app("w", use, ZERO))
LABEL = abstract("dwv", app(FOLD, (STEP, "v"), (K, I), (SOLVE, "d"), "w"))

PRIMES = (2, 3, 5, 7, 11, 13)
SUPPLY = encode(PRIMES)


@cache
def column(n, mask):
    return abstract("v", app("v", *(K if mask & (1 << i) else ZERO for i in range(n))))


def selectors(n):
    names = "abcdef"[:n]
    return [abstract(names, v) for v in names]


@cache
def universe(n):
    edges = list(combinations(range(n), 2))
    blocks = []
    for mask in range(1 << n):
        pairs = sum(1 << k for k, (i, j) in enumerate(edges) if mask >> i & mask >> j & 1)
        if pairs:
            blocks.append((mask, pairs))
    return edges, blocks


def plan(n, graph, *, forced=True, merge=True):
    """Compile legal branches. Do not compute costs or select a winner."""
    assert 2 <= n <= 6
    edges, blocks = universe(n)
    legal = [(c, pairs) for c, pairs in blocks if not pairs & ~graph]
    maximal = [(c, pairs) for c, pairs in legal
               if not any(c != d and c & d == c for d, _ in legal)]
    options = [[(c, pairs) for c, pairs in maximal if pairs >> e & 1] for e in range(len(edges))]

    forks = 0

    @cache
    def visit(todo):
        nonlocal forks
        if not todo:
            return EMPTY
        available = (opts for e, opts in enumerate(options) if todo >> e & 1)
        choices = min(available, key=len) if forced else next(available)
        if merge and len(choices) > 1:
            # Equal residual problems have the same optimum. Keep the first witness.
            by_rest = {}
            for c, pairs in choices:
                by_rest.setdefault(todo & ~pairs, (c, pairs))
            choices = by_rest.values()
        forks += len(choices) > 1
        out = None
        for c, pairs in choices:
            pick = app(TAKE, column(n, c), visit(todo & ~pairs))
            out = pick if out is None else app(FORK, out, pick)
        return out
    return visit(graph), visit.cache_info().currsize, forks


def replay(graph, n=5, *, forced=True):
    d, _, _ = plan(n, graph, forced=forced)
    count, steps = read((COUNT, d))
    labels = []
    assert count <= len(PRIMES)
    for v in selectors(n):
        a, cost = read(app(LABEL, d, SUPPLY, v))
        labels.append(a)
        steps = max(steps, cost)
    return count, labels, steps


def build():
    terms = dict(empty=EMPTY, take=TAKE, fork=FORK, count=COUNT, label=LABEL, supply=SUPPLY)
    return dict(terms={k: fmt(v).upper() for k, v in terms.items()},
                columns=[fmt(column(5, m)).upper() for m in range(32)],
                selectors=[fmt(v).upper() for v in selectors(5)])


def all_costs(n):
    """Independent minimum by taking unions, with no maximality or pivot rule."""
    edges, blocks = universe(n)
    costs = [len(edges)+1] * (1 << len(edges))
    costs[0] = 0
    for g, cost in enumerate(costs):
        for _, pairs in blocks:
            union = g | pairs
            if costs[union] > cost+1:
                costs[union] = cost+1
    return costs


def verify_labels(n, graph, costs, forced=True):
    k, labels, peak = replay(graph, n, forced=forced)
    assert k == costs[graph] and all(labels)
    support = set()
    for x in labels:
        for p in PRIMES:
            if x % p == 0:
                support.add(p)
                x //= p
        assert x == 1
    assert len(support) == k
    edges, _ = universe(n)
    observed = sum(1 << e for e, (i, j) in enumerate(edges) if gcd(labels[i], labels[j]) > 1)
    assert observed == graph
    return peak


def audit():
    for n in (5, 6):
        costs = all_costs(n)
        edges, _ = universe(n)
        hard = []
        unmerged = 0
        changes = {}
        peak = 0
        for g, cost in enumerate(costs):
            unmerged += bool(plan(n, g, merge=False)[2])
            _, states, forks = plan(n, g)
            if forks:
                hard.append(g)
            else:
                assert states == cost+1
            if n == 5 or forks:
                peak = max(peak, verify_labels(n, g, costs))
            for e, (u, v) in enumerate(edges):
                if g >> e & 1:
                    continue
                saved = cost-costs[g | (1 << e)]
                changes[saved] = changes.get(saved, 0)+1
                if saved == n-2:
                    assert all(bool(g >> j & 1) == ((a in (u,v)) != (b in (u,v)))
                               for j, (a,b) in enumerate(edges))
        assert min(changes) == -1 and max(changes) == n-2 and changes[n-2] == len(edges)
        print(n, "graphs", len(costs), "savings", changes, "branching", unmerged, len(hard), "peak", peak)
        if n == 5:
            assert not hard
            print("before/after", replay(126), replay(127))
        else:
            assert unmerged == 195 and len(hard) == 15
            for g in hard:
                missing = [e for j, e in enumerate(edges) if not g >> j & 1]
                assert sorted(v for e in missing for v in e) == list(range(6))
            print("examples needing choices", hard[:4])
            # A triangle with a separate outer vertex on each side.
            for forced in (False, True):
                peak = verify_labels(n, 3319, costs, forced)
                print("sun", forced, plan(n, 3319, forced=forced)[1], peak)
    print("COUNT and LABEL leaves:", leaves(COUNT), leaves(LABEL))


if __name__ == "__main__":
    audit()
