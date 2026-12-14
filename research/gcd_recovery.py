"""Inverse pairwise gcds with distinct labels. See gcd_recovery.md."""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd, isqrt, lcm

from distinct_representatives import display, extend


def table(xs):
    return tuple(gcd(a, b) for a, b in combinations(xs, 2))


def recover(n, edges):
    """Positive off-diagonal entries in lexicographic order of i < j."""
    if n < 1 or len(edges) != n*(n-1)//2 or any(x < 1 for x in edges):
        raise ValueError("Expected one positive gcd per pair")
    base = [1]*n
    for (i, j), x in zip(combinations(range(n), 2), edges):
        base[i] = lcm(base[i], x)
        base[j] = lcm(base[j], x)
    return tuple(base) if table(base) == tuple(edges) else None


def menu(base):
    common = lcm(*base)
    tasks = sorted((b for b, size in Counter(base).items()
                    for _ in range(size-1)), reverse=True)
    # All primes in the union of the first k allowed primes of each row.
    rows = [[] for _ in tasks]
    p = 1
    while any(len(row) < len(tasks) for row in rows):
        p += 1
        if any(p % i == 0 for i in range(2, isqrt(p)+1)):
            continue
        for b, row in zip(tasks, rows):
            if len(row) < len(tasks) and (common//b) % p:
                row.append(p)
    return tasks, rows


def minimum(base):
    tasks, rows = menu(base)
    if not tasks:
        return base
    levels = sorted({max(max(base), b*p) for b, row in zip(tasks, rows) for p in row})
    lo, hi = -1, len(levels)-1
    while hi-lo > 1:
        mid = (lo+hi)//2
        options = [[p for p in row if b*p <= levels[mid]] for b, row in zip(tasks, rows)]
        if extend(options)[0] is None:
            hi = mid
        else:
            lo = mid
    options = [[p for p in row if b*p <= levels[hi]] for b, row in zip(tasks, rows)]
    root, owners = extend(options)
    assert root is None
    result = list(base)
    for p, i in owners.items():
        b = tasks[i-1]
        result[result.index(b)] = b*p
    assert len(set(result)) == len(base) and table(result) == table(base)
    assert max(result) == levels[hi]
    return tuple(result)


def audit():
    assert recover(3, (2, 2, 3)) is None
    assert recover(3, (2, 3, 5)) == (6, 10, 15)
    assert minimum((9, 9, 7, 7)) == (27, 9, 14, 7)
    assert minimum((1,)) == (1,)
    # Independent optima by listing actual distinct labels, not menus.
    best = {}
    for xs in permutations(range(1, 13), 4):
        key = table(xs)
        best[key] = min(best.get(key, 13), max(xs))
    for edges, cap in best.items():
        base = recover(4, edges)
        assert base is not None and max(minimum(base)) == cap
    # Check all candidate edge tables against the local triangle criterion.
    assert recover(4, (2, 1, 1, 1, 1, 2)) is None
    admitted = local = 0
    for edges in product(range(1, 6), repeat=6):
        base = recover(4, edges)
        pairs = dict(zip(combinations(range(4), 2), edges))
        ok = all(pairs[tuple(sorted((j, k)))] %
                 gcd(pairs[tuple(sorted((i, j)))], pairs[tuple(sorted((i, k)))]) == 0
                 for i, j, k in permutations(range(4), 3))
        local += ok
        if base is not None:
            assert ok
            admitted += 1
            bound = max(minimum(base))
            assert (bound <= 12) == (edges in best)
    assert (len(best), local, admitted) == (432, 1540, 865)
    for edges in product((1, 2), repeat=10):
        pairs = dict(zip(combinations(range(5), 2), edges))
        local4 = all(recover(4, tuple(pairs[e] for e in combinations(sub, 2))) is not None
                     for sub in combinations(range(5), 4))
        assert local4 == (recover(5, edges) is not None)
    print("Four positions, optimal caps", len(best), "triangle passes", local, "realizable tables", admitted, "/", 5**6)


def replay():
    calls = peak = 0
    for base in ((9, 9, 7, 7), (1, 1, 1, 1), (6, 6, 6, 3, 3), (4, 4, 2, 2)):
        tasks, rows = menu(base)
        primes = sorted(set().union(*rows))
        cap = max(minimum(base))
        for limit in (cap-1, cap):
            # Positive indices name primes. Report lists the owner of each prime.
            opts = [[primes.index(p)+1 for p in row if p*b <= limit]
                    for b, row in zip(tasks, rows)]
            out, cost = display(opts, range(1, len(primes)+1))
            calls += 1
            peak = max(peak, cost)
            assert out[0] == int(limit == cap)
            if out[0]:
                assert sorted(x for x in out[1:] if x) == list(range(1, len(tasks)+1))
                assert all(not i or j in opts[i-1] for j, i in enumerate(out[1:], 1))
            else:
                group = set(out[1:])
                assert len(set().union(*(opts[i-1] for i in group))) < len(group)
            print(base, limit, opts, out)
    print("SK reports", calls, "peak steps", peak)


if __name__ == "__main__":
    audit()
    replay()
