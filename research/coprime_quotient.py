"""Smallest multiplication-compatible refinement of coprimality on [1,n]."""
from collections import Counter, defaultdict
from math import gcd

from clock_bit import abstract
from divisibility_product import YES, NO
from natural_numbers import B, I, K, app, layers, numeral
from number_division import DIV
from prime_readings import factors
from sk_engine import reduce_both


def support(x):
    return frozenset(p for p,_ in factors(x))


def classes(n):
    groups = defaultdict(list)
    for x in range(1,n+1):
        groups[support(x), n//x].append(x)
    return {tuple(group) for group in groups.values()}


def refine(n):
    """Independent oracle. Refine the raw observations by every multiplication."""
    def ids(rows):
        names = {}
        return [names.setdefault(row, len(names)) for row in rows]

    xs = range(n+1)
    # 0 denotes overflow and must be distinct before any products are taken.
    labels = ids([None] + [tuple(gcd(x,y)==1 for y in range(1,n+1))
                            for x in range(1,n+1)])
    rounds = 0
    while True:
        rows = [(labels[x], tuple(labels[x*y] if x*y <= n else labels[0]
                                  for y in xs)) for x in xs]
        after = ids(rows)
        if after == labels:
            break
        labels = after
        rounds += 1
    assert rounds <= 1
    return {tuple(i for i in xs if labels[i] == c) for c in set(labels[1:])}


def growth(limit):
    """Only divisors of the new limit can move. Count nonempty finite classes."""
    divisors = [[] for _ in range(limit+1)]
    for d in range(1,limit+1):
        for n in range(d,limit+1,d):
            divisors[n].append(d)
    types = [None] + [support(d) for d in range(1,limit+1)]
    cells = Counter()
    counts = [0]
    for n in range(1,limit+1):
        for d in divisors[n]:
            s, q = types[d], n//d
            if d != n:
                cells[s,q-1] -= 1
                assert cells[s,q-1] >= 0
                if not cells[s,q-1]:
                    del cells[s,q-1]
            cells[s,q] += 1
        counts.append(len(cells))
    return counts


def audit():
    counts = growth(300*307)
    for n in range(1,301):
        groups = classes(n)
        assert counts[n] == len(groups)
        if n <= 64 or n in (299,300):
            assert refine(n) == groups
    assert next(n for n in range(1,301) if counts[n] < n) == 18
    assert next(n for n in range(1,301) if counts[n] < counts[n-1]) == 300
    assert counts[299:301] == [283,282]
    before, after = classes(299), classes(300)
    assert before-after == {(80,), (100,), (120,), (150,180,240,270)}
    assert after-before == {(80,100), (120,150), (180,240,270,300)}
    for n in (300,2268,300*307):
        print("at", n, "finite classes", counts[n-1], "to", counts[n])
    assert counts[2267:2269] == [2116,2114]
    for p in (2,3,5,7,11,31,61,127,307):
        for m in range(1,min(p,301)):
            assert counts[m*p]-counts[m*p-1] == counts[m]-counts[m-1]


def divide_by(x):
    return abstract("t", app(DIV, "t", numeral(x), K))


def prime_filter(x, p):
    # A prime dividing any input permanently turns the answer off.
    return I if x % p else (K, NO)


def replay(n, pairs):
    domain = {n//k for k in range(1,n+1)} | {0}
    primes = sorted(set().union(*(support(x) for x in range(1,n+1))))
    actions = {x: divide_by(x) for x in range(1,n+1)}
    steps = []

    def read(term, goal):
        value, cost = reduce_both(term, 500000)
        assert value == goal
        steps.append(cost)

    for x,y in pairs:
        action = app(B, actions[x], actions[y])
        for t in domain:
            q = t//(x*y)
            assert q in domain
            read(app(action, numeral(t), "f", "x"), layers(q))
        # The overflow class ignores the prime observations.
        if x*y <= n:
            for p in primes:
                op = app(B, prime_filter(x,p), prime_filter(y,p))
                read(app(op, YES, "pass", "stop"), "pass" if gcd(x*y,p)==1 else "stop")
                read(app(op, NO, "pass", "stop"), "stop")
    print("n", n, "pairs", len(pairs), "inputs", len(domain), "readings", len(steps),
          "peak", max(steps))


if __name__ == "__main__":
    audit()
    replay(18, [(x,y) for x in range(1,19) for y in range(1,19)])
    replay(48, [(x,y) for x in (18,24) for y in (1,2,3)])
    for limit in (299,300):
        replay(limit, [(x,y) for x in (80,100) for y in (1,2,3,4)] + [(1,1),(2,1)])
