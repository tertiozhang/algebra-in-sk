"""Synthesize H x y = x (P y) (Q y) x by solving the rows in dependency order."""
from collections import Counter
from itertools import product

from carrier_change import witness
from check_synthesis import upper
from clock_bit import abstract, app
from first_last import normalize
from joint_groups import lower, reduce_sk
from require_idempotence import demand
from transfer.terms import show, size


def plug(t, name, value):
    if isinstance(t, str):
        return value if t == name else t
    return tuple(plug(u, name, value) for u in t)


def solve(limit, obligations, stats):
    """Each obligation is (value for y, trailing arguments, expected normal form)."""
    def visit(t, holes, leaves):
        needed = None
        for y, args, target in obligations:
            term = app(plug(t, "y", y), *args)
            # Open holes may use y, so compare residuals only within one environment.
            result = demand(term, target, [32], {})
            if result is False:
                stats["cut" if holes else "miss"] += 1
                return
            if isinstance(result, str) and needed is None:
                needed = result
        if not holes:
            # An inconclusive intermediate test must survive until full replay.
            yield t
            return
        h = needed or min(holes)
        for atom in ("S", "K", "y"):
            yield from visit(plug(t, h, atom), holes - {h}, leaves)
        if leaves < limit:
            children = h + "0", h + "1"
            yield from visit(plug(t, h, children), (holes - {h}).union(children), leaves + 1)

    yield from visit("?", {"?"}, 1)


def raw(limit):
    levels = [[], ["S", "K", "y"]]
    for n in range(2, limit + 1):
        levels.append([t for i in range(1, n) for t in product(levels[i], levels[n-i])])
    return [t for level in levels for t in level]


def compile_term(p, q):
    return upper(abstract("xy", lower(app("x", p, q, "x"))))


def search(audit=False):
    _, points, before, _ = witness()
    e, a, z = points
    target = before.copy()
    target[5] = 2  # Associativity forces a ⋆ z = z. Already z ⋆ a = z.
    stats = Counter()
    q_tests = [(z, (a,), z), (a, (a,), e), (e, (a,), a)]
    qs = list(solve(5, q_tests, stats))

    def check(tests, limit, answers):
        def possible(t):
            for y, args, goal in tests:
                end = reduce_sk(app(plug(t, "y", y), *args))[0]
                if end is None:
                    stats["unknown intermediate"] += 1
                    continue
                if end != goal:
                    return False
            return True
        assert set(answers) == {t for t in raw(limit) if possible(t)}

    if audit:
        check(q_tests, 5, qs)
    hits = []
    for q in qs:
        p_tests = [(y, (plug(q, "y", y), e), y) for y in points]
        ps = list(solve(3, p_tests, stats))
        if audit:
            check(p_tests, 3, ps)
        for p in ps:
            h = compile_term(p, q)
            stats["compiled"] += 1
            if audit:
                # A separate 500-step replay resolves timeouts in the initial budget.
                full = [upper(normalize(lower(app(h, x, y)))) for x, y in product(points, repeat=2)]
                assert [points.index(end) for end in full] == target
                stats["extended"] += 1
            runs = [reduce_sk(app(h, x, y), True) for x, y in product(points, repeat=2)]
            if any(end is None for end, _, _ in runs):
                stats["unknown compiled"] += 1
                continue
            assert [points.index(end) for end, _, _ in runs] == target
            hits.append((size(h), h, p, q, [r[1] for r in runs]))
    return sorted(hits, key=lambda r: r[0]), qs, stats


def repaired():
    hits, _, _ = search()
    _, h, p, q, steps = hits[0]
    assert reduce_sk((p, "X"), True)[0] == "X"
    assert reduce_sk((q, "X"), True)[0] == ((("y", "K"), "X"), "y")
    _, points, old, _ = witness()
    table = [points.index(reduce_sk(app(h, x, y), True)[0]) for x, y in product(points, repeat=2)]
    assert [i for i, pair in enumerate(zip(old, table)) if pair[0] != pair[1]] == [5]
    def mul(i, j):
        return table[3*i + j]
    assert all(mul(mul(i, j), k) == mul(i, mul(j, k)) for i, j, k in product(range(3), repeat=3))
    assert all(mul(i, 2) == mul(2, i) == 2 for i in range(3))
    return h, points, table, steps


if __name__ == "__main__":
    hits, qs, stats = search(audit=True)
    assert (len(qs), stats["compiled"], stats["extended"], len(hits)) == (6, 14, 14, 5)
    print("P and Q spaces", len(raw(3)), len(raw(5)), "Q survivors", len(qs), stats)
    for length, h, p, q, steps in hits:
        print(length, show(p), show(q), steps)
    print("selected", show(repaired()[0]))
