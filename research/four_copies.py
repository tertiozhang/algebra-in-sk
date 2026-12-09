"""Exact question/occurrence tradeoffs on the 4 by 4 free-group grid."""
from functools import cache
from itertools import combinations

from analyze import fmt
from copy_grid import check, compile_test, masks, plug
from free_products import inverse
from quadratic_words import reduce_free as nf
from directional_words import shorter
from probe_grid import col, grid, row


POOL = grid(4, 4)


def expand(template, expr):
    return nf("".join(expr if c == "x" else inverse(expr) if c == "X" else c
                      for c in template))


def two_lines(axis, i, j):
    # Conjugating B by the input isolates one coordinate before the pair test.
    expr = "xBX" if axis == "r" else "XBx"
    u, v = [plug(expr, POOL[k*4 if axis == "r" else k]) for k in (i, j)]
    options = {expand(t, expr) for t in shorter(u, v)}
    return min(options, key=lambda s: (len(s), s))


def half_row(i):
    # Once row i is known, y = a b^i x is exactly B^j.
    return expand("AxaxbAXaB", "a" + "b"*i + "x")


def occurrences(s):
    return s.count("x") + s.count("X")


def questions():
    tests = {}
    for axis, func in (("r", row), ("c", col)):
        def coord(k):
            return k//4 if axis == "r" else k%4
        for i in range(3):
            p, q = func(i)
            tests[axis+str(i)] = check(p+"x"+q, [k for k in range(16) if coord(k) == i], POOL)
        for i, j in combinations(range(4), 2):
            s = two_lines(axis, i, j)
            assert occurrences(s) == 4
            tests[f"{axis}{i}{j}"] = check(s, [k for k in range(16) if coord(k) in (i, j)], POOL)
    for i in range(4):
        s = half_row(i)
        assert occurrences(s) == 3
        ids = [k for k, yes in enumerate(masks(s, POOL)) if yes]
        assert [k for k in ids if k//4 == i] == [4*i, 4*i+1]
        tests[f"h{i}"] = check(s, ids, POOL)
    return tests


def plans(tests):
    # The search receives only checked truth tables and their occurrence costs.
    full = (1 << len(POOL)) - 1
    mask = {name: sum(1 << i for i in test["yes"]) for name, test in tests.items()}
    cost = {name: occurrences(t["pattern"]) for name, t in tests.items()}

    def fixed(limit):
        best, chosen = 1000, None
        for names in combinations(tests, limit):
            weight = sum(cost[s] for s in names)
            if weight >= best:
                continue
            blocks = [full]
            for level, name in enumerate(names):
                parts = [g & flag for g in blocks for flag in (mask[name], full ^ mask[name])]
                blocks = [g for g in parts if g]
                if max(g.bit_count() for g in blocks) > 1 << (limit-level-1):
                    break
            if len(blocks) == len(POOL):
                best, chosen = weight, names
        assert chosen is not None
        return [chosen] * len(POOL)

    @cache
    def adaptive(ids, budget):
        if ids.bit_count() == 1:
            return 0, None
        if ids.bit_count() > 1 << budget:
            return 1000, None
        best, action = 1000, None
        for name, yes in mask.items():
            a = ids & yes
            b = ids ^ a
            if not a or not b or max(a.bit_count(), b.bit_count()) > 1 << (budget-1):
                continue
            score = cost[name] + max(adaptive(a, budget-1)[0], adaptive(b, budget-1)[0])
            if score < best:
                best, action = score, name
        return best, action

    def trace(i, limit):
        ids, path = full, []
        while ids.bit_count() > 1:
            _, name = adaptive(ids, limit-len(path))
            path.append(name)
            ids &= mask[name] if mask[name] & (1 << i) else full ^ mask[name]
        return path

    def result(paths):
        for i, path in enumerate(paths):
            ids = full
            for name in path:
                ids &= mask[name] if mask[name] & (1 << i) else full ^ mask[name]
            assert ids == 1 << i
        return dict(paths=paths, worst=max(sum(cost[t] for t in path) for path in paths),
                    steps=[sum(tests[t]["costs"][i] for t in p) for i, p in enumerate(paths)])

    out = {}
    for d in range(4, 7):
        out[str(d)] = dict(fixed=result(fixed(d)),
                           adaptive=result([trace(i, d) for i in range(len(POOL))]))
    assert [[v["fixed"]["worst"], v["adaptive"]["worst"]] for v in out.values()] == [
        [16, 9], [11, 7], [6, 6]]
    return out


def build():
    tests = questions()
    strategies = plans(tests)
    samples = {name: fmt(compile_test(tests[name]["pattern"])).upper()
               for name in ("r01", "c01", "h0")}
    return dict(tests=tests, plans=strategies, terms=samples)


if __name__ == "__main__":
    data = build()
    for limit, choices in data["plans"].items():
        for kind, rec in choices.items():
            print(limit, kind, rec["worst"], sum(rec["steps"]), rec["paths"][-1])
