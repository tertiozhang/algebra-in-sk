"""Fibonacci weights with every partial map inside the selection actions."""
from clock_bit import abstract, app
from sk_choices import terms, weights, is_fibonacci
from sk_engine import reduce_both
from collections import Counter


def compose(f, g):
    return tuple(g[i] for i in f)

def actions(rule):
    n = len(rule)
    generators = tuple(zip(*(tuple(n if j < 0 else j for j in row)
                             for row in (*rule, (-1, -1)))))
    queue = [tuple(range(n+1))]
    words = {queue[0]: ""}
    for f in queue:
        for d, g in enumerate(generators):
            h = compose(f, g)
            if h not in words:
                words[h] = words[f]+str(d)
                queue.append(h)
    return words

def powers(f):
    seen = {}
    g = tuple(range(len(f)))
    while g not in seen:
        seen[g] = len(seen)
        g = compose(g, f)
    return seen[g], len(seen)-seen[g]


def family(n):
    # Start, first pick, then triples R_i, P_i, Q_i. -1 means rejection.
    def ready(i):
        return 2+3*i

    rows = [(0, 1), (ready(0), -1)]
    for i in range(n):
        rows.extend([(ready((i+1) % n), ready(i)+1),
                     (ready(1-i if i < 2 else i), ready(i)+2),
                     (ready(1 if i == 0 else i), ready(i) if i else -1)])
    return tuple(rows)


def replay(rule):
    names = tuple(f"x{i}" for i in range(len(rule)+1))
    states = [reduce_both(abstract(names, x))[0] for x in names]
    assert len(set(states)) == len(names)
    costs = []
    for column in zip(*rule, (-1, -1)):
        op = abstract("z", app("z", *(states[i] for i in column)))
        for x, i in zip(states, column):
            y, cost = reduce_both((op, x))
            assert y == states[i]
            costs.append(cost)
    return len(costs), max(costs)


def check_corner(n):
    rule = family(n)
    assert is_fibonacci(rule)
    assert weights(rule, 12) == (1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233)
    dead = len(rule)
    ready = tuple(range(2, dead, 3))

    def run(q, word):
        for d in word:
            if q == dead:
                break
            j = rule[q][int(d)]
            q = dead if j < 0 else j
        return q

    def action(word):
        return tuple(run(q, word) for q in range(dead+1))

    for i, q in enumerate(ready):
        assert run(0, "10"+"0"*i) == q
        assert [r for r in ready if run(r, "0"*((-i) % n)+"111") == dead] == [q]
    e = action("1010")
    assert set(e) == set(ready) | {dead} and compose(e, e) == e
    blocks = list(map(action, ("0", "10", "110", "111")))
    queue = [e]
    seen = {e}
    for f in queue:
        assert compose(e, f) == compose(f, e) == f
        for b in blocks:
            g = compose(f, b)
            if g not in seen:
                seen.add(g)
                queue.append(g)
    assert len({tuple(f[i] for i in ready) for f in seen}) == len(seen) == (n+1)**n
    return len(seen), replay(rule)


def check():
    totals = Counter()
    examples = []
    for case in terms()["cases"]:
        words = actions(case["table"])
        periods = {powers(f)[1] for f in words}
        units = sum(len(set(f)) == len(f) for f in words)
        totals[max(periods), units] += 1
        if len(examples) < 5:
            examples.append((len(words), max(periods), units))
    print(examples, totals)
    assert examples == [(6, 1, 1), (8, 1, 1), (39, 3, 1), (19, 2, 1), (55, 3, 1)]
    assert sum(totals.values()) == 90 and totals[1, 1] == 42
    assert sum(v for (_, u), v in totals.items() if u > 1) == 8
    for n in range(2, 6):
        print(n, check_corner(n))


if __name__ == "__main__":
    check()
