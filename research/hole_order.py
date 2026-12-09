"""Infer an order for open SK holes, sharing only normalized values on the carrier."""
from collections import Counter, defaultdict
from itertools import product

from adjoin_zero import app, abstract, lower, normalize, plug, raw, solve, upper
from carrier_change import spine, witness
from joint_groups import reduce_sk
from require_idempotence import demand
from transfer.terms import size, step


def names(t):
    if isinstance(t, str):
        return {t} if t.startswith("?") else set()
    return names(t[0]) | names(t[1])


def normal(t):
    # An exhausted analysis is not a reason to discard a candidate.
    end = reduce_sk(t)[0]
    return t if end is None else end


def head_conflict(term, target):
    """Independent prefix check for a closed term whose full evaluation timed out."""
    expected, tail = spine(target)
    for _ in range(32):
        if size(term) > 128:
            return False
        head, args = spine(term)
        if len(args) < (2 if head == "K" else 3):
            return (head, len(args)) != (expected, len(tail))
        term = step(term)
    return False


def plan(template, limits, audit=False):
    """Each hole is an expression in y. The template can additionally use x."""
    _, points, table, _ = witness()
    table[5] = 2
    stats = Counter()
    root = [(app(x, *(x if h == "x" else h for h in template)), y, points[table[i]])
            for i, (x, y) in enumerate(product(points, repeat=2))]

    def visit(rows, remaining, path):
        ready = defaultdict(list)
        active = []
        pending = defaultdict(dict)
        for term, y, goal in rows:
            residual = normal(term)
            if demand(residual, goal, [32], pending[y]) is False:
                stats["conflicts"] += 1
                return
            if residual == goal:
                continue
            active.append((residual, y, goal))
            head, args = spine(residual)
            if head in remaining and not any(names(arg) for arg in args):
                ready[head].append((y, tuple(reversed(args)), goal))
        if not remaining:
            if active:
                raise RuntimeError("unresolved ground obligations")
            yield {}
            return
        if not ready:
            raise RuntimeError("no isolated head hole, joint search required")
        name = min(ready, key=lambda h: (-len(ready[h]), limits[h], h))
        stage = path + (name,)
        stats[stage, "calls"] += 1
        tests = ready[name]
        answers = list(solve(limits[name], tests, stats))
        if audit:
            def matches(t):
                for y, args, goal in tests:
                    # Do not allow a timeout in the control to certify an exclusion.
                    term = app(plug(t, "y", y), *args)
                    end = reduce_sk(term)[0]
                    if end is None:
                        stats["unknown controls"] += 1
                        if head_conflict(term, goal):
                            stats["head conflicts"] += 1
                            return False
                        continue
                    if end != goal:
                        return False
                return True
            possible = {t for t in raw(limits[name]) if matches(t)}
            assert set(answers) == possible
        groups = defaultdict(list)
        for t in answers:
            signature = tuple(normal(plug(t, "y", y)) for y in points)
            groups[signature].append(t)
        stats[stage, "answers"] += len(answers)
        stats[stage, "groups"] += len(groups)
        for signature, choices in groups.items():
            values = dict(zip(points, signature))
            rest = [(plug(t, name, values[y]), y, goal) for t, y, goal in active]
            # Retain syntax even when the remaining constraints can be solved once.
            for env in visit(rest, remaining - {name}, stage):
                for term in choices:
                    yield {**env, name: term}

    answers = []
    for env in visit(root, set(limits), ()):
        body = app("x", *(env.get(h, h) for h in template))
        h = upper(abstract("xy", lower(body)))
        answers.append((env, h))
    return answers, stats


def replay(answers):
    _, points, table, _ = witness()
    table[5] = 2
    costs = Counter()
    for _, h in answers:
        runs = [app(h, x, y) for x, y in product(points, repeat=2)]
        actual = [points.index(upper(normalize(lower(t)))) for t in runs]
        assert actual == table
        bounded = [reduce_sk(t, True)[0] for t in runs]
        costs[size(h), None not in bounded] += 1
    return costs


if __name__ == "__main__":
    p, q, r = "?P", "?Q", "?R"
    two = {p: 3, q: 5}
    for template, expected in [((p,q,"x"),14), (("x",p,q),0), ((p,"x",q),0), ((p,q,r),68)]:
        limits = two if r not in template else {p: 3, q: 6, r: 5}
        answers, stats = plan(template, limits, audit=True)
        costs = replay(answers)
        assert len(answers) == expected
        unique = {h for _, h in answers}
        if r in template:
            assert len(unique) == 56
            distinct_costs = replay([(None, h) for h in unique])
            assert sum(n for (_, passed), n in distinct_costs.items() if passed) == 42
            assert stats[(r,), "answers"] == 17 and stats[(r,), "groups"] == 1
            assert stats[(r,q), "answers"] == 4 and stats[(r,q,p), "calls"] == 3
            assert sum(n for (_, passed), n in costs.items() if passed) == 51
        elif answers:
            assert len(unique) == 14
            assert stats[(q,), "answers"] == 6 and stats[(q,p), "calls"] == 4
            # The same Q y a observations do not license replacing Q y everywhere.
            completions = Counter(env[q] for env, _ in answers)
            assert sorted(completions.values()) == [1, 1, 1, 1, 3, 7]
        else:
            assert stats["conflicts"] == 1 and len(stats) == 1
        print(template, len(answers), "fillings", len(unique), "terms", stats, costs)
