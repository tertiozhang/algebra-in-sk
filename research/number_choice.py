"""One traversal of two Church numerals can select any of three terms."""
from itertools import product

from analyze import fmt
from check_synthesis import upper
from cube_certificate import grammar, raw_count, verify as certify
from joint_groups import lower
from natural_numbers import I, K, S, LIMIT, NEXT, app, check, layers, numeral
from number_order import read
from number_steps import D, P, T, ZERO, Z
from require_idempotence import demand, refine
from transfer.terms import show, size, step


R = S, K
V6 = app(S, (S, S), (K, R))
V7 = app(S, I, (K, R))
PROBES = {"V6": V6, "V7": V7}
TESTS = [((upper(D), "u"), upper(I)), (((upper(T), "b"), "u"), "u")]


def search():
    stalled = []
    settled_by_other = 0

    def complete(v):
        nonlocal settled_by_other
        pending = []
        for args, goal in TESTS:
            t = app(v, *args)
            verdict = demand(t, goal, [80], {})
            if verdict is False:
                settled_by_other += bool(pending)
                return False
            if verdict is None:
                pending.append((t, goal))
        if pending:
            stalled.append(pending[0])
            return False
        return True

    found, stats = refine(TESTS, 7, complete, fuel=80, normal=False)
    # Unknowns are only excluded after an independent closure check.
    for call, goal in stalled:
        certify(call, goal, grammar(call))
    assert (settled_by_other, len(stalled)) == (6, 2)
    assert [size(v) for v in found] == [6, 7, 7, 7, 7]
    assert found[0] == upper(V6) and upper(V7) in found
    return [lower(v) for v in found], stats


def zero_search():
    """Three necessary examples suffice to bound every universal zero test."""
    tests = [((upper(numeral(i)), "f", "x"), layers(int(i == 0))) for i in range(3)]

    def verdict(v, i):
        args, goal = tests[i]
        return demand(app(v, *args), goal, [80], {})

    pilot, _ = refine(tests[:2], 5, lambda v: all(verdict(v, i) is True
                                                 for i in (0, 1)), normal=False, fuel=80)
    assert len(pilot) == 3 and all(verdict(v, 2) is False for v in pilot)
    stalled = []

    def full(v):
        results = [verdict(v, i) for i in range(3)]
        if False in results:
            return False
        if None in results:
            stalled.append((v, results))
            return False
        return True

    found, stats = refine(tests, 6, full, normal=False, fuel=80)
    assert len(stalled) == 3
    for v, results in stalled:
        # A single certified counterexample excludes the whole candidate.
        witness = 1 if results[0] is True else 2
        assert results[witness] is None
        args, goal = tests[witness]
        call = app(v, *args)
        certify(call, goal, grammar(call))
    assert found == [upper(V6)]
    print("zero test", stats, "certificates", len(stalled), "pilot", [show(v) for v in pilot])


def audit():
    # Enumerate raw trees independently of hole refinement through six leaves.
    levels = [[], ["S", "K"]]
    for k in range(2, 7):
        levels.append([p for i in range(1, k) for p in product(levels[i], levels[k-i])])
    assert sum(map(len, levels)) == raw_count(6)
    answers = []
    for level in levels:
        for v in level:
            for args, goal in TESTS:
                t = app(v, *args)
                for _ in range(81):
                    after = step(t)
                    if after is None:
                        break
                    t = after
                else:
                    raise RuntimeError("Unresolved six-leaf audit")
                if t != goal:
                    break
            else:
                answers.append(v)
    assert answers == [upper(V6)]


def endpoint(v, u):
    return app(S, v, (K, u))


def compare(v, m, n, u):
    return app(m, T, endpoint(v, u), app(n, T, D))


def choose(v, m, n, less, equal, greater):
    return app(compare(v, m, n, (K, (K, less))), (K, equal), greater)


def selected_inputs():
    action = choose(V6, numeral(2), numeral(3), NEXT, I, P)
    assert read((action, numeral(4)), 5) == 83
    delta = app(S, I, I)
    omega = (delta, delta)
    for index, (m, n, steps) in enumerate(((2, 3, 61), (2, 2, 50), (3, 2, 52))):
        arms = [omega] * 3
        arms[index] = "y"
        assert check(choose(V6, numeral(m), numeral(n), *arms), "y") == steps


def verify(v):
    costs = [check(app(v, D, "u"), I), check(app(v, (T, "b"), "u"), "u")]
    check(app(endpoint(v, "u"), (T, "b")), "u")
    check(app(endpoint(v, "u"), D), I)
    check(app(T, "a", D), ZERO)
    # One unknown suffix and three independent output variables.
    a, b = ZERO, "q"
    for _ in range(21):
        for m, n, target in ((a, (NEXT, b), "l"), (a, a, "e"), ((NEXT, b), a, "g")):
            check(choose(v, m, n, "l", "e", "g"), target)
        a, b = (NEXT, a), (NEXT, b)
    return costs


def build():
    rows = {}
    for name, v in PROBES.items():
        cases = []
        for i, j in product(range(LIMIT + 1), repeat=2):
            m, n = numeral(i), numeral(j)
            target = "l" if i < j else "g" if i > j else "e"
            cases.append(dict(
                order=read(compare(v, m, n, numeral(2)), 1 + (i < j) - (i > j)),
                equal=read(compare(v, m, n, ZERO), int(i == j)),
                pick=check(choose(v, m, n, "l", "e", "g"), target),
                min=read(choose(v, m, n, m, m, n), min(i, j)),
                max=read(choose(v, m, n, n, n, m), max(i, j))))
        rows[name] = dict(term=fmt(v).upper(), cases=cases)
    return rows


if __name__ == "__main__":
    hits, stats = search()
    zero_search()
    selected_inputs()
    audit()
    print(raw_count(7), "raw trees", stats)
    for v in hits + [Z]:
        print(size(v), show(upper(v)), verify(v))
    for v in PROBES.values():
        print("open equation", check(app(v, "r", "u"), app("r", R, "u")))
        for i in range(17):
            read((v, numeral(i)), int(not i))
    for key, row in build().items():
        print(key, {op: sum(c[op] for c in row["cases"]) for op in row["cases"][0]})
