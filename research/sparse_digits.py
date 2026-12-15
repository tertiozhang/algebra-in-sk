"""Three decimal ones. Join local exponent constraints, then replay small machines."""
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm, prod

from prime_readings import factors
from suffix_tests import action, app, least, machine, reduce_both, terms


def domain(orbit, m):
    logs = {v: i for i, v in enumerate(orbit)}
    return {(i, logs[(-1-v) % m]) for i, v in enumerate(orbit) if (-1-v) % m in logs}


@lru_cache(None)
def local(m):
    assert m > 1 and gcd(m, 10) == 1
    orbit = [1]
    while (v := 10*orbit[-1] % m) != 1:
        orbit.append(v)
    return len(orbit), domain(orbit, m)


def compatible(previous, d, x):
    return all((x-y) % gcd(d, e) == 0 for e, y in previous)


def join(moduli):
    # Retain both coordinates of each local choice throughout the search.
    rows = sorted((local(q) for q in moduli), key=lambda row: len(row[1]))

    def visit(i, left, right):
        if i == len(rows):
            return True
        d, pairs = rows[i]
        for x, y in sorted(pairs):
            if compatible(left, d, x) and compatible(right, d, y):
                if visit(i+1, left+[(d, x)], right+[(d, y)]):
                    return True
        return False
    return visit(0, [], [])


def search(limit):
    checked = 0
    for n in range(3, limit+1, 2):
        if n % 5 == 0:
            continue
        qs = [p**e for p, e in factors(n)]
        if len(qs) != 3:
            continue
        checked += 1
        pairs = list(combinations(qs, 2))
        possible = all(join(pair) for pair in pairs)
        assert possible == all(bool(local(prod(pair))[1]) for pair in pairs)
        if possible:
            ok = join(qs)
            assert ok == bool(local(n)[1])
            if not ok:
                return qs, checked
    raise AssertionError("no example in range")


def digits(exps):
    return "".join("1" if i in exps else "0" for i in range(max(exps), -1, -1))


def main():
    qs, checked = search(8729)
    assert qs == [7, 29, 43]
    n = prod(qs)
    print("triples checked", checked, qs)
    witnesses = {}
    for a, b in combinations(qs, 2):
        d, pairs = local(a*b)
        j, i = min((j, i) for i, j in pairs if 0 < i < j)
        witnesses[a, b] = digits((0, i, j))
        print(a*b, d, len(pairs), (i, j))
        assert (1+10**i+10**j) % (a*b) == 0
    assert local(301) == (42, {(14, 28), (28, 14)})
    assert all((1+10**i+10**j) % 29 for i in (14, 56) for j in (28, 70))
    period = lcm(*(local(q)[0] for q in qs))
    assert period == 84 and all((1+10**i) % n for i in range(period))
    best = least(n)
    assert int(best) % n == 0
    four = next((0, i, j, k) for k in range(3, period+1)
                for i, j in combinations(range(1, k), 2) if (1+10**i+10**j+10**k) % n == 0)
    print("least", best, "ones", best.count("1"), "first four", four)
    assert four == (0, 19, 22, 27)

    costs = []
    tables = []
    for q in qs:
        states, steps, _ = terms(machine(q, 0), 0)
        labels = [f"v{i}" for i in range(q)]

        def read(word):
            term = app(action(word, steps), states[0], *labels)
            tag, cost = reduce_both(term, 500000)
            costs.append(cost)
            return labels.index(tag)

        d, pairs = local(q)
        orbit = [read("1"+"0"*i) for i in range(d+1)]
        assert orbit[-1] == 1 and len(set(orbit[:-1])) == d
        assert domain(orbit[:-1], q) == pairs
        tables.append(orbit[:-1])
        assert read(best) == read(digits(four)) == 0
        for pair, word in witnesses.items():
            assert (read(word) == 0) == (q in pair)
    # Independent check of all positions using only the SK-read powers.
    assert not any(all((1+t[i % len(t)]+t[j % len(t)]) % q == 0
                       for q, t in zip(qs, tables))
                   for i in range(period) for j in range(period))
    print("SK reads", len(costs), "peak", max(costs))


if __name__ == "__main__":
    main()
