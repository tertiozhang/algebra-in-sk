"""Separate iteration counts by the combined readings of independent clocks."""
from functools import lru_cache
from itertools import combinations
from math import lcm, prod

from analyze import fmt
from book_replay import B, TWO
from count_separation import app, bind, leaves, powers, replay


def gaps(times):
    return frozenset(y - x for x, y in combinations(times, 2))


def plan(counts):
    """Minimize the sum of component sizes. A single fixed point costs one."""
    times = sorted(set(counts))
    assert times and times[0] >= 0
    if len(times) == 1:
        return 1, 0, (1,)

    # A cycle for each maximal prime power through k separates every pair.
    k = 2
    for d in gaps(times):
        while d % lcm(*range(1, k + 1)) == 0:
            k += 1
    initial = tuple(sorted(q for q, _ in powers(k)))
    best = sum(initial), 0, initial
    options = []
    for q, p in powers(best[0]):
        while q > 1:
            options.append(q)
            q //= p

    @lru_cache(None)
    def cover(todo):
        if not todo:
            return 0, ()
        # Every completion needs some power failing to divide this gap.
        d = max(todo, key=lambda t: sum(t % q == 0 for q in options))
        choices = []
        for q in options:
            if d % q:
                rest = frozenset(t for t in todo if t % q == 0)
                cost, parts = cover(rest)
                choices.append((cost + q, tuple(sorted((*parts, q)))))
        return min(choices)

    for i in range(len(times)):
        tail = 0 if i == 0 else times[i - 1] + 1
        if tail >= best[0]:
            break
        cost, parts = cover(gaps(times[i:]))
        best = min(best, (tail + (cost or 1), tail, parts or (1,)))
    cost, tail, parts = best
    assert lcm(*parts) == prod(parts)
    assert len({t if t < tail else tail + (t - tail) % prod(parts) for t in times}) == len(times)
    return best


def capacity(limit):
    """Return the largest reversible and unrestricted orbit for each budget."""
    reversible = [1] * (limit + 1)
    for _, prime in powers(limit):
        old = reversible.copy()
        q = prime
        while q <= limit:
            for budget in range(q, limit + 1):
                reversible[budget] = max(reversible[budget], q * old[budget - q])
            q *= prime
    general = [0]
    for n in range(1, limit + 1):
        general.append(max(reversible[n], 1 + general[-1]))
    return reversible, general


def brute_orbits(budget):
    """Walk the actual tuples for each unordered list of (size, first loop state)."""
    types = [(n, a) for n in range(1, budget + 1) for a in range(n)]

    def extend(parts, left, start):
        if parts:
            seen = {}
            point = (0,) * len(parts)
            while point not in seen:
                seen[point] = len(seen)
                point = tuple(i + 1 if i + 1 < n else a
                              for i, (n, a) in zip(point, parts))
            yield budget - left, seen[point], len(seen)
        for i in range(start, len(types)):
            if types[i][0] > left:
                break
            yield from extend(parts + [types[i]], left - types[i][0], i)

    yield from extend([], budget, 0)


def audit_small():
    limit = 13
    walks = list(brute_orbits(limit))
    rev, any_map = capacity(limit)
    for n in range(1, limit + 1):
        assert rev[n] == max(size for cost, a, size in walks if cost <= n and a == 0)
        assert any_map[n] == max(size for cost, a, size in walks if cost <= n)
    # Compare all small problems with explicit sequences of joint observations.
    cheapest = {}
    for cost, a, size in walks:
        path = list(range(size))
        while len(path) < 10:
            path.append(a if path[-1] == size - 1 else path[-1] + 1)
        key = tuple(path[:10])
        cheapest[key] = min(cheapest.get(key, cost), cost)
    checked = 0
    for r in range(1, 11):
        for times in combinations(range(10), r):
            optimum = min(c for path, c in cheapest.items()
                          if len({path[t] for t in times}) == r)
            assert plan(times)[0] == optimum
            checked += 1
    print(len(walks), "component lists,", checked, "time sets")
    assert plan([2, 7, 11]) == (5, 0, (2, 3))
    assert plan(range(60)) == (12, 0, (3, 4, 5))
    assert plan(range(61)) == (13, 1, (3, 4, 5))
    print("Capacity at 12 and 13:", rev[12:], any_map[12:])


def rotor(period, tail):
    names = "abcde"[:period + tail]
    assert len(names) == period + tail
    states = [bind(names, x) for x in names]
    targets = states[1:] + [states[tail]]
    move = bind("p", app("p", *targets))
    for s, name, t in zip(states, names, targets):
        replay(app(s, *names), name)
        replay((move, s), t)
    return move, states


def triple(x, y, z):
    return bind("q", app("q", x, y, z))


def repeat(n):
    body = "x"
    for _ in range(n):
        body = ("f", body)
    return body


def example(tail):
    """One operator advances three independent components by one move each."""
    assert tail in (0, 1)
    clocks = [rotor(3, tail), rotor(4, 0), rotor(5, 0)]
    update = bind("uvw", triple(*[(f, x) for (f, _), x in zip(clocks, "uvw")]))
    move = bind("p", ("p", update))
    selectors = [bind("uvw", x) for x in "uvw"]
    for selector, name in zip(selectors, "uvw"):
        replay((triple("u", "v", "w"), selector), name)

    def indices(n):
        first = 0 if n < tail else tail + (n - tail) % 3
        return [first, n % 4, n % 5]

    def state(n):
        return triple(*(c[1][i] for c, i in zip(clocks, indices(n))))

    size = 60 + tail
    assert len({tuple(indices(n)) for n in range(size)}) == size
    assert state(size) == state(tail)
    steps = [replay((move, state(n)), state(n + 1)) for n in range(size)]

    # First expand with inert f and x. Substitution preserves this reduction.
    four = (TWO, TWO)
    sixty = app(B, bind("fx", repeat(3)), app(B, four, bind("fx", repeat(5))))
    expand = replay(app(sixty, "f", "x"), repeat(60))
    assert leaves(sixty) < leaves(bind("fx", repeat(60)))
    assert (state(60) == state(0)) == (tail == 0)
    return dict(tail=tail, size=size, term=fmt(move).upper(), leaves=leaves(move),
                states=[indices(i) for i in range(size + 1)], steps=steps,
                expansion=expand, total=expand + sum(steps[:60]))


def examples():
    return [example(0), example(1)]


if __name__ == "__main__":
    audit_small()
    for row in examples():
        print("Tail", row["tail"], "states", row["size"], "move leaves", row["leaves"],
              "expansion", row["expansion"], "60 moves including expansion", row["total"])
