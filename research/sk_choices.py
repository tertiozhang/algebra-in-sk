"""Discover legal selections by loss of distinction under two SK actions."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product

from analyze import fmt
from clock_bit import abstract
from joint_groups import forms, lower, reduce_sk, show, size, step
from sk_engine import reduce_both


def contexts(limit):
    """Normal one-hole applications. X is inert until the current state arrives."""
    levels = [[], ["X"]]
    fixed = forms(limit-1)
    for n in range(2, limit+1):
        levels.append([t for i in range(1, n) for x in levels[i]
                       for a in fixed if size(a) == n-i
                       for t in ((x, a), (a, x)) if step(t) is None])
    return [t for level in levels[2:] for t in level]


def plug(t, x):
    if t == "X":
        return x
    if isinstance(t, str):
        return t
    return plug(t[0], x), plug(t[1], x)


@lru_cache(None)
def edge(x, u):
    return reduce_sk(plug(u, x))[0]


def orbit(seed, skip, take):
    """Stop at the first failed requirement or search boundary."""
    states, rows = [seed], []
    single = {0}
    for index, (a, b) in enumerate(states):
        row = []
        for u in (skip, take):
            x, y = edge(a, u), edge(b, u)
            if x is None or y is None:
                return "budget"
            if max(size(x), size(y)) > 6:
                return "term cap"
            if x == y:
                if u == skip:
                    return "skip merges"
                if index in single:
                    return "singleton merges"
                row.append(-1)
                continue
            pair = tuple(sorted((x, y), key=show))
            if pair not in states:
                if len(states) == 8:
                    return "pair cap"
                states.append(pair)
            row.append(states.index(pair))
            if u == skip and index in single:
                single.add(row[-1])
        rows.append(tuple(row))
    # A skip-only path may reach an earlier state after it was processed.
    q, seen = 0, set()
    while q not in seen:
        seen.add(q)
        if rows[q][1] < 0:
            return "singleton merges"
        q = rows[q][0]
    return states, tuple(rows)


def minimize(rows):
    """Equivalent if all future decisions give the same survival answers."""
    labels = [0]*len(rows)
    while True:
        signature = [tuple(labels[j] if j >= 0 else -1 for j in row)
                     for row in rows]
        unique = list(dict.fromkeys(signature))
        new = [unique.index(row) for row in signature]
        if labels == new:
            return tuple(unique)
        labels = new


def search(actions):
    reps, counts = {}, Counter()
    for a, b in combinations(forms(2), 2):
        seed = tuple(sorted((a, b), key=show))
        for u, v in permutations(actions, 2):
            result = orbit(seed, u, v)
            if isinstance(result, str):
                counts[result] += 1
                continue
            counts["closed"] += 1
            rule = minimize(result[1])
            spec = (*seed, u, v)
            if rule not in reps or sum(map(size, spec)) < sum(map(size, reps[rule])):
                reps[rule] = spec
    return reps, counts


def weights(rule, length):
    """Keep attainable sums separate until the future behavior agrees."""
    values = [{0}]+[set() for _ in rule[1:]]
    result = []
    for _ in range(length):
        sums = set.union(*values)
        w = next(j for j in range(1, len(sums)+2) if j not in sums)
        result.append(w)
        new = [set() for _ in rule]
        for s, (i, j) in enumerate(rule):
            new[i].update(values[s])
            if j >= 0:
                new[j].update(t+w for t in values[s])
        values = new
    return tuple(result)


def is_fibonacci(rule):
    # Every string without adjacent picks must survive.
    live = [(0, False)]
    for q, last in live:
        for d, r in enumerate(rule[q]):
            if last and d:
                continue
            if r < 0:
                return False
            if (r, bool(d)) not in live:
                live.append((r, bool(d)))
    # No initial run of skips may be followed by two immediate picks.
    q, seen = 0, set()
    while q not in seen:
        seen.add(q)
        j = rule[q][1]
        if j < 0 or rule[j][1] >= 0:
            return False
        q = rule[q][0]
    return True


def apply_rule(rule, word):
    q = 0
    for d in word:
        q = rule[q][d]
        if q < 0:
            return False
    return True


def compile_actions(spec):
    a, b, u, v = map(lower, spec)
    return a, b, abstract("x", u), abstract("x", v)


def replay(spec):
    states, rows = orbit(spec[:2], *spec[2:])
    costs = []
    for (a, b), row in zip(states, rows):
        for op, j in zip(compile_actions(spec)[2:], row):
            outputs = []
            for x in (a, b):
                got, cost = reduce_both((op, lower(x)), 128)
                outputs.append(got)
                costs.append(cost)
            if j < 0:
                assert outputs[0] == outputs[1]
            else:
                assert set(outputs) == set(map(lower, states[j]))
    return costs


def probes(rules):
    # One shortest word per observed answer vector suffices for separation.
    answers = {}
    for n in range(1, 8):
        for word in product((0, 1), repeat=n):
            reply = tuple(apply_rule(rule, word) for rule in rules)
            answers.setdefault(reply, "".join(map(str, word)))
    tests = [[answers[q] for q in triple] for triple in combinations(answers, 3)
             if len(set(zip(*triple))) == len(rules)]
    return min(tests, key=lambda w: (max(map(len, w)), sum(map(len, w))))


@lru_cache(None)
def discovery():
    return search(contexts(4))


def terms():
    reps, _ = discovery()
    fib = [m for m in reps if is_fibonacci(m)]
    ordered = fib + sorted((m for m in reps if m not in fib),
                           key=lambda m: (len(m), m))
    cases = []
    for rule in ordered:
        spec = reps[rule]
        cases.append(dict(expressions=[fmt(t).upper() for t in compile_actions(spec)],
                          contexts=[show(t) for t in spec[2:]], table=rule,
                          weights=weights(rule, 12)))
    return dict(cases=cases, tests=probes(fib))


def deletion_closed(m):
    pairs = [(0, 0)]
    for x, y in pairs:
        for a, b in ((0, 0), (1, 1), (1, 0)):
            i, j = m[x][a], m[y][b]
            if i < 0:
                continue
            if j < 0:
                return False
            if (i, j) not in pairs:
                pairs.append((i, j))
    return True


def gap_only(m):
    """Compare with the only possible distance rule, including infinite bans."""
    pairs = [(0, frozenset())]
    for q, active in pairs:
        for d, j in enumerate(m[q]):
            ok = not d or all(m[x][1] >= 0 for x in active)
            if ok != (j >= 0):
                return False
            if ok:
                after = frozenset(m[x][0] for x in active)
                if d:
                    after = after | {m[0][1]}
                if (j, after) not in pairs:
                    pairs.append((j, after))
    return True


def check():
    reps, counts = discovery()
    print("contexts", len(contexts(4)), counts, edge.cache_info())
    assert sum(counts.values()) == 15*124*123
    assert counts["closed"] == 1605 and len(reps) == 90
    assert counts["budget"] == 857
    assert len({weights(r, 12) for r in reps}) == 80
    fib = [m for m in reps if is_fibonacci(m)]
    assert len(fib) == 5
    assert all((m in fib) == (weights(m, 12) ==
               (1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233)) for m in reps)
    classes = Counter((deletion_closed(m), gap_only(m)) for m in reps)
    print("deletion closed, distance only", classes)
    assert classes == {(True, True): 5, (True, False): 19, (False, False): 66}
    for m, spec in reps.items():
        if gap_only(m):
            print("distance rule", m, *(show(t) for t in spec))
    costs = [cost for spec in reps.values() for cost in replay(spec)]
    print("replayed", len(costs), max(costs))
    for m, spec in reps.items():
        raw = orbit(spec[:2], *spec[2:])[1]
        sums = {0}
        # Independent check without quotienting or grouping sums by state.
        for n, w in enumerate(weights(m, 8), 1):
            assert w == next(i for i in range(1, len(sums)+2) if i not in sums)
            digits = weights(m, n)
            sums = {sum(d*x for d, x in zip(word, digits))
                    for word in product((0, 1), repeat=n) if apply_rule(raw, word)}
    tests = probes(fib)
    print("separators", tests)
    for rule in fib:
        print(rule, *(show(t) for t in reps[rule]),
              "".join(str(int(apply_rule(rule, map(int, s)))) for s in tests))
    assert tests == ["10111", "101011", "1011011"]
    assert all(apply_rule(m, (1, 0, 1, 1)) and not apply_rule(m, (0, 0, 1, 1))
               for m in fib[1:])
    for direction in ("right", "left"):
        actions = [("X", t) if direction == "right" else (t, "X") for t in forms(5)]
        other, stats = search(actions)
        print(direction, len(other), stats)
        assert len(other) == (1 if direction == "right" else 6)


if __name__ == "__main__":
    check()
