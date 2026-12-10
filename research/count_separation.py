"""Distinguish iteration counts with one deterministic map and one start."""
from itertools import combinations, product
from math import lcm, prod

from analyze import fmt, next_sk
from book_replay import bind
from check_synthesis import upper
from clock_bit import app, leaves
from transfer.terms import step


def optimum(counts):
    """Return (states, tail, period) for a nonempty set of natural numbers."""
    times = sorted(set(counts), reverse=True)
    assert times and times[-1] >= 0
    best = (times[0] + 1, 0, times[0] + 1)
    period = 1
    while period <= best[0]:
        seen = set()
        tail = 0
        for t in times:
            if t % period in seen:
                tail = t + 1  # Largest earlier member of a colliding pair.
                break
            seen.add(t % period)
        best = min(best, (tail + period, tail, period))
        period += 1
    return best


def powers(k):
    """Largest power of each prime at most k, in descending order."""
    result = []
    for p in range(2, k + 1):
        if any(p % prime == 0 for _, prime in result):
            continue
        q = p
        while q * p <= k:
            q *= p
        result.append((q, p))
    return sorted(result, reverse=True)


def worst(k, r):
    """Sharp bound for at most r readings, each pair separable in k states."""
    assert k >= 2 and r >= 2
    qs = powers(k)
    options = []
    for prefix in (False, True):
        chosen = qs[:r - 1 - int(prefix)]
        size = (k - 1 if prefix else 0) + prod(q for q, _ in chosen)
        options.append((size, prefix, chosen))
    return max(options)


def forcing_set(k, r):
    """Construct a small certificate of sharpness. Times can be very large."""
    size, prefix, chosen = worst(k, r)
    common = lcm(*range(1, size + 1))
    base = k - 2 + common
    times = [base]
    if prefix:
        times.append(k - 2)
    for q, p in chosen:
        gap = common
        while gap % q == 0:
            gap //= p
        times.append(base + gap)
    return sorted(times)


def pair_budget(times):
    return max(optimum(pair)[0] for pair in combinations(times, 2))


def audit_bound():
    for k in range(2, 9):
        row = []
        for r in range(2, len(powers(k)) + 3):
            times = forcing_set(k, r)
            size = worst(k, r)[0]
            assert len(set(times)) == len(times) <= r
            assert pair_budget(times) <= k
            assert optimum(times)[0] == size
            row.append(size)
        assert row[-1] == k - 1 + lcm(*range(1, k + 1))
        print("pair budget", k, "worst for 2, 3, ... readings", row)


def audit_small():
    """Independent oracle: walk the states, with no modular collision test."""
    horizon = 12
    paths = {}
    for size in range(1, horizon + 1):
        for back in range(size):
            path = list(range(size))
            while len(path) < horizon:
                path.append(back if path[-1] == size - 1 else path[-1] + 1)
            paths[tuple(path)] = size
        if size <= 6:
            actual = set()
            # Relabel the starting point as 0. Name each state by first visit.
            for mapping in product(range(size), repeat=size):
                names = {}
                state = 0
                trace = []
                for _ in range(horizon):
                    trace.append(names.setdefault(state, len(names)))
                    state = mapping[state]
                actual.add(tuple(trace))
            assert actual == set(paths)

    checked = 0
    triples = []
    for r in range(1, horizon + 1):
        for times in combinations(range(horizon), r):
            expected = min(size for trace, size in paths.items()
                           if len({trace[t] for t in times}) == r)
            size, tail, period = optimum(times)
            trace = next(t for t, n in paths.items() if n == size and
                         (size == horizon or t[size] == tail))
            assert size == expected and tail + period == size
            assert len({trace[t] for t in times}) == r
            if r > 1:
                k = pair_budget(times)
                assert size <= worst(k, r)[0]
                if r == 3 and k == 3 and size == 6:
                    triples.append(times)
            checked += 1
    example = min(triples, key=lambda t: (t[-1], t))
    assert example == (2, 7, 11)
    print("Nonempty subsets checked", checked, "first extremal triple", example)
    return example


def replay(source, goal, limit=3000):
    term, other = source, upper(source)
    for steps in range(limit + 1):
        if term == goal:
            return steps
        if steps == limit:
            break
        term, other = next(next_sk(term), None), step(other)
        assert term is not None and upper(term) == other
    raise RuntimeError(f"Unknown after {limit} reductions")


def cycle_case(times):
    """Build the optimal cycle with selectors and apply closed Church numerals."""
    size, tail, period = optimum(times)
    assert tail == 0 and 2 <= size <= 6
    names = "abcdef"[:size]
    states = [bind(names, x) for x in names]
    following = states[1:] + states[:1]
    move = bind("p", app("p", *following))
    for s, target, name in zip(states, following, names):
        replay(app(s, *names), name)
        replay((move, s), target)
    readings = []
    for n in times:
        body = "x"
        for _ in range(n):
            body = ("f", body)
        numeral = bind("fx", body)
        source = app(numeral, move, states[0])
        leaves(source)  # Reject any free variable.
        steps = replay(source, states[n % period])
        readings.append(dict(count=n, state=n % period, steps=steps))
    assert len({r["state"] for r in readings}) == len(times)
    return dict(size=size, term=fmt(move), leaves=leaves(move), readings=readings)


def examples():
    times = (2, 7, 11)
    return [cycle_case(t) for t in (times, *combinations(times, 2))]


if __name__ == "__main__":
    audit_bound()
    assert audit_small() == (2, 7, 11)
    for case in examples():
        print(case["size"], "states,", case["leaves"], "leaves", case["readings"])
