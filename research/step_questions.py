"""Recover an unknown move using the fewest single-step questions."""
from collections import Counter
from functools import cache
from itertools import product

from clock_bit import abstract, leaves
from missing_step import NO, YES, action, analyze, observe, points, table
from natural_numbers import K, app
from partitions import reduce_both
from step_counts import count


def layout(lengths, spare):
    """root 0, junction 1, k targets, k+spare slots, groups of sources."""
    k = len(lengths)
    assert k >= 2 and min(lengths) >= 1 and spare >= 0
    slots = tuple(range(2+k, 2+2*k+spare))
    n = slots[-1]+1
    groups = {}
    for y, length in enumerate(lengths, 2):
        groups[y] = tuple(range(n, n+length))
        n += length
    a = (0,)*(2+k) + (1,)*len(slots) + tuple(y for y, xs in groups.items() for _ in xs)
    b = (0,)*(2+k+len(slots)) + (1,)*sum(lengths)
    return a, b, slots, groups


def bounds(lengths, spare):
    k = len(lengths)
    if not spare:
        return k-1, k-1
    adaptive = k+spare+sum(n-1 for n in sorted(lengths, reverse=True)[:spare])
    return k+spare+sum(lengths), adaptive


def recover(a, b, ask):
    """Derive the groups from the observations. The oracle supplies only F(x)."""
    plan = analyze(a, b)
    z, = (y for y in plan.step if plan.needed[y])
    groups = {y: plan.outside[y] for y in plan.needed[z]}
    slots = plan.outside[z]
    row = plan.step.copy()
    unused = set(slots)
    for i, (y, xs) in enumerate(groups.items()):
        if len(unused) == 1 and i == len(groups)-1:
            t, = unused
        else:
            t = ask(xs[0])
        unused.remove(t)
        row[xs[0]] = t
        row[t] = y
    for t in sorted(unused):
        row[t] = ask(t)
    multiplicity = Counter(row[t] for t in slots)
    for y, xs in groups.items():
        for x in xs[1:]:
            row[x] = ask(x) if multiplicity[y] > 1 else row[xs[0]]
    result = tuple(row[i] for i in range(len(a)))
    assert observe(result) == (a, b)
    return result


def all_rows(lengths, spare):
    a, b, slots, groups = layout(lengths, spare)
    ys = list(groups)
    for destinations in product(ys, repeat=len(slots)):
        if set(destinations) != groups.keys():
            continue
        options = [[t for t, v in zip(slots, destinations) if v == y]
                   for y in ys for _ in groups[y]]
        for values in product(*options):
            yield (0, 0)+(1,)*len(ys)+destinations+values


def minimax(rows):
    """Exact minimax over all single-point questions, independent of the policy."""
    @cache
    def solve(pool):
        if len(pool) <= 1:
            return 0
        live = sum(min(col) != max(col) for col in zip(*pool))
        if len(pool) > 100:
            # A row with a one-entry neighbor at every live position
            # certifies that even an adaptive strategy must read them all.
            neighbors = set()
            for other in pool[1:]:
                diff = [i for i, (u, v) in enumerate(zip(pool[0], other)) if u != v]
                if len(diff) == 1:
                    neighbors.add(diff[0])
            if len(neighbors) == live:
                return live
        best = live
        for answers in zip(*pool):
            if min(answers) == max(answers):
                continue
            parts = {}
            for row, y in zip(pool, answers):
                parts.setdefault(y, []).append(row)
            worst = 0
            for child in sorted(parts.values(), key=len, reverse=True):
                worst = max(worst, solve(tuple(child)))
                if worst+1 >= best:
                    break
            best = min(best, worst+1)
        return best
    return solve(tuple(rows))


# Compile a policy for one or more extra slots. The same term handles all moves
# over the two rows. A query takes a point and a continuation for its answer.
@cache
def policy(lengths, extra):
    assert extra > 0
    a, b, slots, groups = layout(lengths, extra)
    cells = points(len(a))
    # Initially all slots survive. Each reply crosses one off by label.
    eq = table([table([YES if i == j else NO for j in range(len(a))])
                for i in range(len(a))])
    drop = abstract("tpv", app(eq, "t", "v", NO, ("p", "v")))
    advance = abstract("qrp", ("q", abstract("t", ("r", app(drop, "t", "p")))))
    spare = cells[slots[-1]]
    for t in reversed(slots[:-1]):
        spare = app("p", cells[t], cells[t], spare)
    choose = abstract("p", spare)
    # Each unused slot reveals a group with more than one choice.
    mark = abstract("ygv", app(eq, "y", "v", YES, ("g", "v")))
    ask_slot = abstract("qrtpg", app("q", "t",
                        abstract("y", app("r", app(drop, "t", "p"), app(mark, "y", "g")))))
    collect = abstract("qrpg", app(ask_slot, "q", "r", (choose, "p"), "p", "g"))
    tails = "e"
    for y, xs in reversed(list(groups.items())):
        if len(xs) > 1:
            branch = "z"
            for x in reversed(xs[1:]):
                branch = app("q", cells[x], (K, branch))
            tails = (abstract("z", app("g", cells[y], branch, "z")), tails)
    rest = abstract("pg", tails)
    for _ in range(extra):
        rest = app(collect, "q", rest)
    rest = abstract("p", app(rest, "p", (K, NO)))
    for xs in reversed(list(groups.values())):
        rest = app(advance, ("q", cells[xs[0]]), rest)
    return abstract("qe", (rest, (K, YES)))


@cache
def recorder(n):
    marks = tuple(f"v{i}" for i in range(n))
    body = app("emit", app("x", *marks), app(("f", "x"), *marks), ("h", ("f", "x")))
    return abstract("fxh", body)


def transcript(lengths, extra, f):
    query = recorder(len(f)), action(f)
    out, steps = reduce_both(app(policy(lengths, extra), query, "done"), 2_000_000)
    path = []
    while out != "done":
        (((tag, x), y), out) = out
        assert tag == "emit"
        path.append((int(x[1:]), int(y[1:])))
    assert len(dict(path)) == len(path) and all(f[x] == y for x, y in path)
    return path, steps


def fixed_minimum(rows):
    """Hit each pairwise difference using a minimum set of coordinates."""
    masks = set()
    for i, f in enumerate(rows):
        for g in rows[:i]:
            masks.add(sum(1 << j for j, (x, y) in enumerate(zip(f, g)) if x != y))

    @cache
    def cover(todo):
        if not todo:
            return 0
        chosen = min(todo, key=int.bit_count)
        return 1 + min(cover(tuple(m for m in todo if not m & (1 << j)))
                       for j in range(chosen.bit_length()) if chosen & (1 << j))
    return cover(tuple(sorted(masks)))


def run(lengths, spare):
    a, b, slots, groups = layout(lengths, spare)
    pool = list(all_rows(lengths, spare))
    fixed, opt = bounds(lengths, spare)
    assert count(analyze(a, b)) == len(pool)
    costs = Counter()
    peak = 0
    for f in pool:
        assert observe(f) == (a, b)
        queries = []

        def ask(x):
            queries.append(x)
            return f[x]

        assert recover(a, b, ask) == f
        assert len(set(queries)) == len(queries)
        costs[len(queries)] += 1
        if spare:
            path, steps = transcript(lengths, spare, f)
            assert queries == [x for x, _ in path]
            peak = max(peak, steps)
    assert max(costs) == opt
    if len(pool) <= 288:
        assert fixed_minimum(pool) == fixed and minimax(pool) == opt
    print(lengths, spare, len(a), len(pool), fixed, opt, sorted(costs.items()), peak)


if __name__ == "__main__":
    for lengths, d in [((1,1),0), ((3,2,1),0), ((1,1),1), ((2,2),1), ((3,1),1), ((2,2),2), ((1,1),3),
                       ((1,1,1),1), ((3,3,3),1), ((4,1,2),2), ((2,3,2,1),1)]:
        run(lengths, d)
