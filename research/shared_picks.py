"""Minimum number of position selectors when only the last EGZ input is hidden."""
from itertools import combinations, product
from math import comb, gcd

from analyze import fmt
from clock_bit import abstract
from integer_mean import TAIL, builder
from natural_numbers import I, K, PLUS, TIMES, app, numeral
from number_division import DIV, RIGHT
from partitions import NIL, convert
from rational_paths import PAIR


def edges(n):
    return [(a, b) for a, b in combinations(range(n), 2) if gcd(b-a, n) == 1]


def subsets(n):
    return [frozenset(s) for s in combinations(range(1, 2*n-1), n-1)]


def tight(n, a, b, A):
    return tuple(a if j in A else b for j in range(1, 2*n-1))


def partners(n, keys):
    """Perfect matching between two copies of the middle layer, at distance n/2."""
    h = n // 2
    neighbors = [[j for j, C in enumerate(keys) if len(A-C) == h] for A in keys]
    degree = comb(n-1, h)**2
    assert all(len(row) == degree for row in neighbors)
    right = {}

    def augment(i, seen):
        for j in neighbors[i]:
            if j not in right:
                right[j] = i
                return True
        for j in neighbors[i]:
            if j not in seen:
                seen.add(j)
                if augment(right[j], seen):
                    right[j] = i
                    return True
        return False

    for i in range(len(keys)):
        ok = augment(i, set())
        assert ok
    assert sorted(right.values()) == list(range(len(keys)))
    return [(keys[i], keys[j]) for j, i in sorted(right.items())]


def groups(n):
    """Cover all tight residue prefixes, counting a shared selector just once."""
    keys = subsets(n)
    if n == 2 or n % 2:
        for a, b in edges(n):
            for A in keys:
                yield a, b, A, None
        return
    matched = partners(n, keys)
    for a, b in edges(n):
        # Each unordered edge and its translate form one orbit of size two.
        if (a, b) < tuple(sorted(((a+n//2) % n, (b+n//2) % n))):
            for A, C in matched:
                yield a, b, A, C


def prefixes(n, a, b, A, C):
    yield tight(n, a, b, A)
    if C is not None:
        yield tight(n, (a+n//2) % n, (b+n//2) % n, C)


def counts(n):
    if n == 1:
        return 0, 1, 1
    early = comb(2*n-2, n)
    hard = len(edges(n)) * comb(2*n-2, n-1)
    return early, hard, early + (hard//2 if n > 2 and n%2 == 0 else hard)


def direct_compatibility(n):
    """Test every pair using all possible answers for each x, without the distance lemma."""
    answers = list(subsets(n))
    masks = []
    for a, b in edges(n):
        for A in answers:
            p = tight(n, a, b, A)
            rows = [0] * n
            for j, R in enumerate(answers):
                rows[-sum(p[i-1] for i in R) % n] |= 1 << j
            assert all(rows)
            masks.append(rows)
    pairs = sum(all(x & y for x, y in zip(left, right))
                for left, right in combinations(masks, 2))
    expected = len(masks)*comb(n-1,n//2)**2//2 if n>2 and n%2==0 else 0
    assert pairs == expected
    return pairs


def early(n, prefix):
    """Find an early answer by cardinality and residue, retaining one witness per state."""
    dp = [{} for _ in range(n+1)]
    dp[0][0] = ()
    for i, a in enumerate(prefix, 1):
        for k in range(min(i,n), 0, -1):
            for r, ids in dp[k-1].items():
                dp[k].setdefault((r+a) % n, ids+(i,))
    return dp[n].get(0)


# Each cell stores a list builder. Only the final call closes its tail.
AT = abstract("tj", app("j", TAIL, "t", K))
INDEX = abstract("nuvx", app(DIV, app(PLUS, "u", app(TIMES, "v", "x")), "n", RIGHT))
LOOK = abstract("ntx", app(AT, "t", app(DIV, "x", "n", RIGHT), NIL))
JOIN = abstract("wdeqr", app(AT, "d", "r", app(AT, "w", "q", "e")))
TWIN = abstract("nhuvwdex", app(DIV, app(INDEX, "n", "u", "v", "x"),
                                  "h", app(JOIN, "w", "d", "e")))


def bank(rows):
    t = I
    for row in reversed(rows):
        t = app(PAIR, builder(row), t)
    return t


def replace(old, new):
    """Move one position at a time. Omit the final, fully replaced set."""
    left, right = sorted(old), sorted(new)
    return [tuple(left[i:]+right[:i]) for i in range(len(left))]


def compile_pick(n, a, b, A, C):
    inv = pow(b-a, -1, n)
    u, v = a*inv % n, -inv % n
    outside = set(range(1, 2*n-1))-A
    if C is None:
        path = replace(A, outside) + [tuple(sorted(outside))]
        rows = [(*path[(u+v*x)%n], 2*n-1) for x in range(n)]
        return app(LOOK, numeral(n), bank(rows))
    h = n//2
    assert n == 2*h and len(A-C) == h
    chunks = [tuple(sorted(A-C)), tuple(sorted(C-A))]
    extra = replace(A & C, outside-C) + [tuple(sorted(outside-C))]
    tail = app(builder((2*n-1,)), NIL)
    return app(TWIN, numeral(n), numeral(h), numeral(u), numeral(v),
               bank(chunks), bank(extra), tail)


def example(n):
    h = n//2
    return 0, 1, frozenset(range(1,n)), frozenset((*range(1,h), *range(n,n+h)))


def build():
    demos = []
    for n in (4,6):
        group = example(n)
        demos.append(dict(n=n, prefixes=list(prefixes(n, *group)),
                          term=fmt(compile_pick(n, *group)).upper()))
    return demos

def constant(ids):
    return (K, app(builder(ids), NIL))


def catalogue(n):
    """Index hard prefixes only. A pair uses one program, constructed before x."""
    live = {}
    for group in groups(n):
        term = compile_pick(n, *group)
        for p in prefixes(n, *group):
            assert p not in live
            live[p] = term
    return live


def prepare(n, prefix, live):
    assert len(prefix) == 2*n-2
    p = tuple(x % n for x in prefix)
    fixed = early(n, p)
    return constant(fixed) if fixed else live[p]


def verify(n, full):
    fixed, hard, total = counts(n)
    live = catalogue(n)
    assert len(live) == hard
    assert len(set(map(id, live.values()))) == total-fixed
    if n <= 4:
        # All ordered residue prefixes, not just multiplicity patterns.
        early_answers = set()
        for p in product(range(n), repeat=2*n-2):
            t = prepare(n, p, live)
            possible = [ids for ids in combinations(range(1, 2*n-1), n)
                        if sum(p[i-1] for i in ids) % n == 0]
            assert bool(possible) == (p not in live)
            if possible:
                ids, _ = convert((t, numeral(0)))
                assert ids in possible
                early_answers.add(ids)
            else:
                assert t is live[p]
        assert len(early_answers) == fixed
    by_program = {}
    for p,t in live.items():
        by_program.setdefault(id(t), (t, []))[1].append(p)
    calls = peak = 0
    signatures = set()
    for ids in combinations(range(1,2*n-1), n):
        p = tuple(int(j in ids) for j in range(1,2*n-1))
        assert early(n, p) == ids
        by_program[ids] = constant(ids), [p]
    checked = set()
    for t, rows in by_program.values():
        # In the short run sample by the two residue labels on larger cases.
        key = tuple(sorted(set(rows[0]))), len(rows)
        if not full and n > 4 and key in checked:
            continue
        checked.add(key)
        signature = []
        for x in range(n):
            ids, steps = convert((t, numeral(x)))
            assert len(set(ids)) == len(ids) == n and 1 <= min(ids) <= max(ids) <= 2*n-1
            for row in rows:
                assert sum((row+(x,))[j-1] for j in ids) % n == 0
            signature.append(tuple(sorted(ids)))
            calls += 1
            peak = max(peak, steps)
        signatures.add(tuple(signature))
    if full or n <= 4:
        assert len(signatures) == total and calls == total*n
    print(n, "early / tight / minimum", fixed, hard, total,
          "compatible pairs", direct_compatibility(n), "SK calls", calls, "peak", peak)
    return calls, peak


if __name__ == "__main__":
    from argparse import ArgumentParser

    if not __debug__:
        raise RuntimeError("Enable assertions for the experiment")
    parser = ArgumentParser()
    parser.add_argument("--full", action="store_true", help="replay every state at n=5,6 too")
    args = parser.parse_args()
    results = [verify(n, args.full) for n in range(2,7)]
    print("selector calls", sum(c for c,_ in results), "peak", max(s for _,s in results))
    for n in (4,6,8):
        group = example(n)
        t = compile_pick(n, *group)
        for x in range(3*n):
            ids, _ = convert((t, numeral(x)))
            assert len(set(ids)) == len(ids) == n
            for row in prefixes(n, *group):
                assert sum((row+(x,))[j-1] for j in ids) % n == 0
            if n == 4 and x < n:
                print("last", x, "positions", ids)
