"""Refine two mutually dependent open SK expressions, one demanded node at a time."""
from collections import Counter, defaultdict
from itertools import product

from adjoin_zero import abstract, app, lower, plug, raw, upper
from analyze import next_sk
from carrier_change import witness
from hole_order import plan
from joint_groups import reduce_sk
from require_idempotence import demand
from transfer.terms import show, size, step


P, Q = "?P", "?Q"


def rows():
    _, points, table, _ = witness()
    table[5] = 2
    return [(x, y, points[i]) for (x, y), i in zip(product(points, repeat=2), table)]


def body(x, p, q):
    return app(x, p, (q, p), x)


def search(limits, order):
    tests = rows()
    stats = Counter()
    answers = set()

    def visit(p, q, holes):
        stats["partial" if holes else "complete"] += 1
        pending = defaultdict(dict)
        needed = None
        for i in order:
            x, y, goal = tests[i]
            u, v = plug(p, "y", y), plug(q, "y", y)
            result = demand(body(x, u, v), goal, [32], pending[y])
            if result is False:
                stats["cut" if holes else "miss"] += 1
                return
            if isinstance(result, str) and needed is None:
                needed = result
        if not holes:
            answers.add((p, q))  # Includes unresolved cases until replay.
            return
        h = needed or min(holes)
        owner = h[:2]
        choices = ["S", "K", "y"]
        if size(p if owner == P else q) < limits[owner]:
            # Replacing one leaf by two increases the minimum cost by one.
            choices.append((h + "0", h + "1"))
        for value in choices:
            rest = holes - {h}
            if isinstance(value, tuple):
                rest = rest.union(value)
            if owner == P:
                visit(plug(p, h, value), q, rest)
            else:
                visit(p, plug(q, h, value), rest)

    visit(P, Q, {P, Q})
    return answers, stats


def classify(p, q, tests):
    # A constant right argument cannot implement the identity row.
    if "y" not in show((p, q)):
        return "constant"
    results = [demand(body(x, plug(p, "y", y), plug(q, "y", y)), goal, [128], {})
               for x, y, goal in tests]
    if False in results:
        return "wrong"
    return "unknown" if None in results else "confirmed"


def replay(t, goal, max_leaves=1024):
    for n in range(501):
        assert size(t) <= max_leaves
        v = step(t)
        assert next(next_sk(lower(t)), None) == lower(v)
        if v is None:
            assert t == goal
            return n
        t = v
    raise AssertionError("unresolved compiled program")


def ignores(expr, row):
    # A fresh inert U proves independence by substitution. Otherwise require
    # an actual closed counterexample, since a failed proof is inconclusive.
    def outcomes(arg):
        for x, y, goal in row:
            end = reduce_sk(app(plug(expr, "y", y), arg, x))[0]
            yield None if end is None else end == goal
    if all(outcomes("U")):
        return True
    assert False in outcomes("S")
    return False


def control(tests):
    # Independently enumerate the slice Q = S (y y) V and check full trees.
    hits = set()
    for p, v in product(raw(3), repeat=2):
        q = app("S", ("y", "y"), v)
        unknown = False
        for x, y, goal in tests:
            t = body(x, plug(p, "y", y), plug(q, "y", y))
            end = reduce_sk(t)[0]
            if end is None:
                unknown = True
            elif end != goal:
                break
        else:
            assert not unknown
            hits.add((p, q))
    return hits


def experiment():
    tests = rows()
    limits = {P: 3, Q: 6}
    try:
        plan((P, (Q, P), "x"), limits)
    except RuntimeError as err:
        assert "no isolated head hole" in str(err)
    else:
        raise AssertionError("expected mutually dependent holes")
    first, e_first = search(limits, range(9))
    candidates, a_first = search(limits, (5, 4, 3, 0, 1, 2, 6, 7, 8))
    assert first == candidates
    assert (e_first["complete"], a_first["complete"]) == (9294, 2007)
    print("raw pairs", len(raw(3)) * len(raw(6)), "e first", e_first, "a first", a_first)
    status = Counter()
    classes = defaultdict(list)
    compiled = set()
    for p, q in candidates:
        label = classify(p, q, tests)
        status[label] += 1
        if label != "confirmed":
            continue
        h = upper(abstract("xy", lower(body("x", p, q))))
        for x, y, goal in tests:
            replay(app(h, x, y), goal)
        compiled.add(h)
        classes[ignores(p, tests[:3]), ignores(q, tests[3:6])].append((p, q))
    print(status, "distinct SK terms", len(compiled))
    assert len(compiled) == 32
    print("ignore argument on e and a rows", {k: len(v) for k, v in sorted(classes.items())})
    assert status == {"constant": 164, "wrong": 18, "unknown": 112, "confirmed": 32}
    assert {k: len(v) for k, v in classes.items()} == {
        (True, False): 14, (False, True): 10, (True, True): 7, (False, False): 1}
    [(p, q)] = classes[False, False]
    subset = {(u, v) for u, v in candidates if isinstance(v, tuple)
              and v[0] == ("S", ("y", "y")) and size(v[1]) <= 3}
    assert control(tests) == subset == {(p, q)}
    print("both arguments matter", show(p), show(q))
    # Recover the old multiplication with a free argument, before compilation.
    f, points, _, _ = witness()
    e, a, z = points
    for y, goal in zip(points, ("T", ("T", a), z)):
        u, v = plug(p, "y", y), plug(q, "y", y)
        assert reduce_sk(app(v, u, "T"))[0] == goal
        assert reduce_sk(app(f, y, "T"))[0] == goal
        assert reduce_sk(app(u, (v, u), e))[0] == reduce_sk(app(v, u, e))[0] == y

    # Replace the outer P by an identity, the inner Q P by an implementation
    # of F y, or both. Measure only ordinary SK steps after abstraction.
    identity = app("S", "K", "y")
    old = app("S", ("y", "K"), ("K", "y"))
    for y in points:
        assert reduce_sk((plug(identity, "y", y), "T"))[0] == "T"
        assert reduce_sk((plug(old, "y", y), "T"))[0] == reduce_sk(app(f, y, "T"))[0]
    costs = []
    for outer, inner in product((p, identity), ((q, p), old)):
        h = upper(abstract("xy", lower(app("x", outer, inner, "x"))))
        steps = [replay(app(h, x, y), goal) for x, y, goal in tests]
        costs.append((size(h), sum(steps)))
        print("leaves, total steps", costs[-1], steps)
    assert costs == [(50, 283), (36, 238), (43, 284), (29, 226)]


if __name__ == "__main__":
    experiment()
