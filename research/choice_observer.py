"""One SK discriminator for the operationally distinguishable choice pairs."""
from functools import lru_cache, reduce
from itertools import combinations
from operator import or_

from analyze import fmt
from clock_bit import abstract, app, leaves
from joint_groups import lower, reduce_sk, show, size
from sk_choices import discovery, edge, forms, orbit, terms
from sk_engine import reduce_both

T, F = "K", ("S", "K")
I = F, T
ALPHABET = T, F, I, (T, I), (T, T)


def inventory(cases):
    specs, _ = discovery()
    observations = []
    for c in cases:
        spec = specs[c["table"]]
        states, rows = orbit(spec[:2], *spec[2:])
        dead = {edge(a, spec[3]) for (a, b), row in zip(states, rows) if row[1] < 0}
        observations.append((states, dead))
    points = {x for states, dead in observations for pair in states for x in pair}
    points.update(x for _, dead in observations for x in dead)
    return observations, sorted(points, key=show)


@lru_cache(None)
def normal(t):
    return reduce_sk(t)[0]


@lru_cache(None)
def bit(t):
    result = normal(((t, "a"), "b"))
    return result if result in ("a", "b") else None


def search(points, pairs):
    index = {x: i for i, x in enumerate(points)}
    state = {tuple(points): ()}
    masks = {}
    skipped = 0
    for _ in range(7):
        nxt = {}
        for before, word in state.items():
            for arg in ALPHABET:
                after = tuple(normal((x, arg)) for x in before)
                if None in after or any(size(x) > 14 for x in after):
                    skipped += 1
                    continue
                if after in nxt:
                    continue
                nxt[after] = word+(arg,)
                if all(bit(x) for x in after):
                    mask = sum(1 << i for i, (a, b) in enumerate(pairs)
                               if bit(after[index[a]]) != bit(after[index[b]]))
                    masks.setdefault(mask, word+(arg,))
        state = nxt
    goal = reduce(or_, masks)
    print("masks, skipped extensions, pairs separated", len(masks), skipped, goal.bit_count())
    for triple in combinations(masks, 3):
        if reduce(or_, triple) == goal:
            print("words", [[show(t) for t in masks[k]] for k in triple])
            return tuple(masks[k] for k in triple)
    raise RuntimeError("no three-test cover found")


def probe(word):
    return abstract("x", app("x", *map(lower, word)))


def discriminator(probes):
    t, f = lower(T), lower(F)
    xor = abstract("uv", app("u", app("v", f, t), "v"))
    diff = abstract("pxy", app(xor, ("p", "x"), ("p", "y")))
    a, b, c = [(diff, p) for p in probes]
    return abstract("xy", app(a, "x", "y", t, app(b, "x", "y", t, app(c, "x", "y"))))


def read(op, *args):
    z, cost = reduce_both(app(op, *map(lower, args), "a", "b"), 5000)
    assert z in ("a", "b")
    return z == "a", cost


def build(cases):
    data, points = inventory(cases)
    pairs = sorted({p for st, _ in data for p in st}, key=lambda p: tuple(map(show, p)))
    probes = list(map(probe, search(points, pairs)))
    op = discriminator(probes)
    signatures = {x: tuple(read(p, x)[0] for p in probes) for x in points}
    bad = [(a, b) for a, b in pairs if signatures[a] == signatures[b]]
    failed = [i for i, (st, _) in enumerate(data, 1) if any(p in bad for p in st)]
    return data, points, pairs, probes, op, signatures, bad, failed


def display(cases):
    from choice_repairs import certificates
    _, _, _, probes, op, _, _, failed = build(cases)
    return dict(probes=[fmt(p).upper() for p in probes], different=fmt(op).upper(),
                exceptions=failed, repairs=certificates(cases))


def main():
    data, points, pairs, probes, op, signatures, bad, failed = build(terms()["cases"])
    print("leaves", *map(leaves, probes), leaves(op))
    print("codes", [signatures[t] for t in forms(2)])
    print(len(points), len(pairs), failed)
    print("blind", [(show(a), show(b)) for a, b in bad])
    assert failed == [8, 16, 18, 19, 26, 40, 69, 86, 87]
    good = {frozenset(p) for i, (st, _) in enumerate(data, 1) if i not in failed for p in st}
    assert all(frozenset(p) in good for p in combinations(forms(2), 2))
    costs = []
    for a, b in pairs+[(x, x) for x in points]:
        for x, y in ((a, b), (b, a)):
            result, steps = read(op, x, y)
            assert result == (signatures[x] != signatures[y])
            costs.append(steps)
    print("calls, peak", len(costs), max(costs))
    # For the atlas's eighth representative, recheck each transition with
    # the pure SK detector as the stopping criterion, then minimize again.
    from sk_choices import minimize
    spec = discovery()[0][terms()["cases"][7]["table"]]
    states, rows = orbit(spec[:2], *spec[2:])
    queue, table = [0], []
    for state in queue:
        row = []
        for j in rows[state]:
            if j < 0 or not read(op, *states[j])[0]:
                row.append(-1)
            else:
                if j not in queue:
                    queue.append(j)
                row.append(queue.index(j))
        table.append(row)
    assert minimize(table) == ((0, 1), (0, -1))
    assert len(queue) == 5


if __name__ == "__main__":
    main()
