"""A fixed closed SK normal form that searches a cycle of unknown length."""
from itertools import permutations, product

from adjoin_zero import plug
from analyze import fmt
from clock_bit import I, K, S, abstract, app, leaves
from cycle_order import run
from marked_cycle import E, READ, states
from observable_states import normalize, selector
from row_factor import encode
from synthesize import trace
from uniform_recovery import builder


# Delay duplication until the input arrives. The two copies of h cost one occurrence.
D = app(S, I, I)
ENTRY = app(S, app(S, (K, D), (K, "h")), I)
BODY = abstract("wx", app("r", "x", "x", app("w", "w", ("e", "x"))))
H = plug(plug(BODY, "r", READ), "e", E)
P = plug(ENTRY, "h", H)


def path(t, goal):
    """A proof with free symbols can be instantiated under any application context."""
    seq = trace(t, 80)
    assert seq[-1] == normalize(t) == goal
    return len(seq)-1


def rules():
    assert normalize(P) == P and leaves(P) == 68
    start = path((ENTRY, "x"), app("h", "h", "x"))
    body = path(app(BODY, "w", "x"), app("r", "x", "x", app("w", "w", ("e", "x"))))
    yes = path(app(K, "a", "b"), "a")
    no = path(app((K, I), "a", "b"), "b")
    assert (start, body, yes, no) == (12, 19, 1, 3)
    return start, body, yes, no


def measure(t, goal):
    steps, out = run(t)
    assert out == normalize(t, limit=6000) == goal
    return steps


def staged(word, points):
    """Check the concrete subreductions between the four open paths in rules()."""
    start, body, yes, no = rules()
    costs = []
    for i, x in enumerate(points):
        marked = word[i] == "1"
        cost = body + measure((READ, x), K if marked else (K, I))
        if marked:
            costs.append(cost + yes)
        else:
            y = points[(i+1) % len(word)]
            costs.append(cost + no + measure((E, x), y))
    return start, costs


def example(word):
    points = states(word)
    start, costs = staged(word, points)
    if "1" not in word:
        # H H A_i returns to the identical term after one lap with this schedule.
        return dict(word=word, entry=start, lap=sum(costs), costs=costs)
    targets, staged_steps, normal = [], [], []
    for i, x in enumerate(points):
        j, steps = i, start
        while word[j] == "0":
            steps += costs[j]
            j = (j+1) % len(word)
        targets.append(j)
        staged_steps.append(steps + costs[j])
        normal.append(measure((P, x), points[j]))
    assert all(targets[j] == j for j in targets)
    return dict(word=word, targets=targets, staged=staged_steps, leftmost=normal)


def build():
    return dict(program=fmt(P).upper(), size=leaves(P), pair=witness(),
                examples=[example(word) for word in ("10000000", "00010111", "00000000")])


def cycles(h, marks):
    """Unmarked cycles, recorded once regardless of where the orbit started."""
    found = set()
    for i in range(len(h)):
        path = []
        while not marks[i] and i not in path:
            path.append(i)
            i = h[i]
        if i in path:
            found.add(frozenset(path[path.index(i):]))
    return found


def solutions(h, marks):
    ids = range(len(h))
    return [f for f in product(ids, repeat=len(h))
            if all(f[i] == (i if marks[i] else f[h[i]]) for i in ids)]


def audit():
    # The finite check counts abstract functions, not SK program texts.
    total = unique = possible = 0
    for n in range(1, 5):
        ids = range(n)
        for h in product(ids, repeat=n):
            for marks in product((0, 1), repeat=n):
                loops = cycles(h, marks)
                fs = solutions(h, marks)
                assert len(fs) == n**len(loops)
                total += 1
                unique += len(fs) == 1
                # Two encodings can agree just on one unmarked cycle, shifted by h.
                candidates = [f for f in fs if all(
                    f[i] in c and f[h[i]] == h[f[i]] for c in loops for i in c)]
                assert len(candidates) == int(all(len(c) == 1 for c in loops))
                if candidates:
                    step = tuple(i if marks[i] else h[i] for i in ids)
                    out = tuple(ids)
                    for _ in range(n-1):
                        out = tuple(step[i] for i in out)
                    assert candidates == [out]
                    possible += 1
    assert (total, unique, possible) == (4330, 2166, 3858)
    print(total, "marked graphs,", unique, "unique abstract,", possible, "uniform")


def fixed_point():
    # A tail of length two ending at an unmarked fixed point. The scan keeps
    # unfolding there, yet the bounded iteration gives a uniform solution.
    keys = [selector(3, i) for i in range(3)]
    w = builder(encode([(K, I)]*3), encode([keys[j] for j in (1, 2, 2)]), (K, I))
    points = [normalize(app(w, w, key)) for key in keys]
    assert len(set(points)) == 3
    one = abstract("x", app(READ, "x", "x", (E, "x")))
    two = abstract("x", (one, (one, "x")))
    for i, x in enumerate(points):
        assert normalize((READ, x)) == (K, I)
        assert normalize((E, x)) == points[min(i+1, 2)]
        assert all(normalize((x, y)) == y for y in points)
        assert normalize((two, x), limit=1500) == points[2]


def witness():
    # Attach a marked predecessor to one end of an unmarked two-cycle.
    h, marks = (1, 0, 0), (0, 0, 1)
    perms = [p for p in permutations(range(3)) if all(
        p[h[i]] == h[p[i]] and marks[p[i]] == marks[i] for i in range(3))]
    assert perms == [(0, 1, 2)]
    # Lift two copies to four actual SK states, sharing only the cycle.
    left, right = (0, 1, 2), (1, 0, 3)
    keys = [selector(4, i) for i in range(4)]
    w = builder(encode([(K, I), (K, I), K, K]),
                encode([keys[j] for j in (1, 0, 0, 1)]), (K, I))
    points = [normalize(app(w, w, key)) for key in keys]
    assert len(set(points)) == 4
    for side in (left, right):
        for i, j in enumerate(side):
            x = points[j]
            assert normalize((READ, x)) == (K if marks[i] else (K, I))
            assert normalize((E, x)) == points[side[h[i]]]
            for k in side:
                assert normalize((x, points[k])) == points[k]
    assert points[left[1]] == points[right[0]]
    fs = solutions(h, marks)
    assert len(fs) == 3
    assert all(points[left[f[1]]] != points[right[f[0]]] for f in fs)
    return dict(left=left, right=right, outputs=[(left[f[1]], right[f[0]]) for f in fs])


if __name__ == "__main__":
    audit()
    fixed_point()
    data = build()
    print(data["pair"], flush=True)
    one, many, empty = data["examples"]
    assert sum(one["staged"]) == 7648 and sum(one["leftmost"]) == 19165
    assert many["targets"] == [3, 3, 3, 3, 5, 5, 6, 7]
    assert empty["lap"] == 2040
    for row in data["examples"]:
        print(row)
