"""Cost certificates for reset decision trees on an eight-position marked cycle."""
from functools import cache
from itertools import permutations

from clock_bit import I, K, S, abstract, app, leaves
from marked_cycle import READ, advance, build as profiles, compile_map, states
from observable_states import normalize, selector
from row_factor import encode
from uniform_recovery import builder


N = 8
INDEX = tuple(range(N))
PROBES = [abstract("x", (READ, advance("x", k))) for k in INDEX]
RETURNS = [abstract("x", advance("x", -i % N)) for i in INDEX]
WEIGHT = [2 + leaves(p) for p in PROBES]


def gate(k, yes, no):
    return app(S, app(S, PROBES[k], yes), no)


def safe_step(t):
    """Leftmost outermost. Stop if a hole could affect redex selection."""
    if isinstance(t, str):
        assert t not in ("yes", "no")
        return None
    a, b = t
    if isinstance(a, str):
        assert a in (S, K), a
    elif a[0] == K:
        return a[1]
    elif isinstance(a[0], tuple) and a[0][0] == S:
        return (a[0][1], b), (a[1], b)
    u = safe_step(a)
    if u is not None:
        return u, b
    v = safe_step(b)
    return None if v is None else (a, v)


def run(t, stop=None):
    for count in range(6000):
        if stop is not None and t == stop:
            return count, t
        u = safe_step(t)
        if u is None:
            assert stop is None
            return count, t
        t = u
    raise RuntimeError("unknown beyond reduction budget")


def certificate():
    # Eight independent mark holes. Each substitution is a normal K or K I.
    keys = [selector(N, i) for i in INDEX]
    w = builder(encode([str(i) for i in INDEX]), encode(keys[1:] + keys[:1]), (K, I))
    points = [run(app(w, w, q))[1] for q in keys]
    assert len(set(points)) == N
    base, tests = [], []
    for i, x in enumerate(points):
        count, out = run((RETURNS[i], x))
        assert out == points[0]
        base.append(count)
        row = []
        for k in INDEX:
            stop = app(str((i+k) % N), ("yes", x), ("no", x))
            row.append(run((gate(k, "yes", "no"), x), stop)[0])
        tests.append(row)
    return base, tests


def search(word, costs, order=INDEX):
    """Count all trees. Keep the first feasible order and the cheapest tree."""
    base, tests = costs

    @cache
    def visit(ids):
        if len(ids) == 1:
            i, = ids
            leaf = base[i], leaves(RETURNS[i]), i
            return 1, leaf, leaf
        count, first, best = 0, None, None
        for k in order:
            yes = tuple(i for i in ids if word[(i+k) % N] == "1")
            no = tuple(i for i in ids if i not in yes)
            if not yes or not no:
                continue
            m, left, a = visit(yes)
            n, right, b = visit(no)
            count += m*n
            # Once the mark is exposed, K selects in one step and K I in three.
            overhead = sum(tests[i][k] for i in ids) + len(yes) + 3*len(no)

            def join(u, v):
                return u[0]+v[0]+overhead, u[1]+v[1]+WEIGHT[k], (k, u[2], v[2])

            if first is None:
                first = join(left, right)
            candidate = join(a, b)
            if best is None or candidate[:2] < best[:2]:
                best = candidate
        assert count, "indistinguishable positions"
        return count, first, best

    result = visit(INDEX)
    return result, visit.cache_info().currsize


def program(tree):
    if isinstance(tree, int):
        return RETURNS[tree]
    k, yes, no = tree
    return gate(k, program(yes), program(no))


def replay(word, plans):
    points = states(word)
    for steps, size, tree in plans:
        p = program(tree)
        assert leaves(p) == size
        times = []
        for x in points:
            count, out = run((p, x))
            assert out == normalize((p, x), limit=6000) == points[0]
            times.append(count)
        assert sum(times) == steps
        yield times


EXAMPLE = "00010111"


def orders():
    costs = certificate()
    fixed = sum(map(leaves, RETURNS))
    variants = []
    for order in permutations(range(3)):
        (_, plan, _), _ = search(EXAMPLE, costs, order)
        steps, size, tree = plan
        assert size == fixed + sum(2**j * WEIGHT[k] for j, k in enumerate(order))
        assert steps == 9679 and size == leaves(program(tree))
        variants.append(dict(order=list(order), size=size, steps=steps))
    return dict(word=EXAMPLE, weights=WEIGHT[:3], fixed=fixed, variants=variants)


def audit():
    costs = certificate()
    rows = {}
    trees = subsets = 0
    for g in profiles():
        if g["period"] != N:
            continue
        for word in g["words"]:
            (count, first, best), visited = search(word, costs)
            assert program(first[2]) == compile_map(word, [0]*N)
            assert leaves(program(best[2])) == best[1]
            assert best[:2] <= first[:2]
            assert (first[0] == 9679) == (g["reads"] == 3)
            assert (best[:2] == (9679, 491)) == (g["reads"] == 3)
            rows[word] = first, best
            trees += count
            subsets += visited
    assert (len(rows), trees, subsets) == (240, 14991360, 19216)
    assert min(b[:2] for a, b in rows.values()) == (9679, 491)
    assert sum(b[0] == 9679 for a, b in rows.values()) == 16
    assert sum(b[0] < a[0] for a, b in rows.values()) == 64
    saving, word = max((a[0]-b[0], w) for w, (a, b) in rows.items())
    assert (saving, word) == (707, "00000110")
    print(len(rows), "layouts,", trees, "trees,", subsets, "subset problems")
    for w in (EXAMPLE, word):
        first, best = rows[w]
        before, after = replay(w, (first, best))
        if w == EXAMPLE:
            assert before == after
        print(w, first[:2], best[:2], before, after)


if __name__ == "__main__":
    print(orders(), flush=True)
    audit()
