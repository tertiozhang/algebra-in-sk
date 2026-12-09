"""Use one associativity test to recognize any subset of a finite word domain."""
from itertools import product

from analyze import fmt
from associativity_probe import JUDGE, YES, NO, measure
from clock_bit import abstract, app, leaves
from free_products import INV, classify, inverse
from probe_grid import grid, row, col
from quadratic_words import LETTERS, reduce_free as nf, word


def comm(u, v):
    return nf(u + v + inverse(u) + inverse(v))


def plug(pattern, x):
    return nf(pattern.replace("x", x).replace("X", inverse(x)))


def compile_test(pattern):
    body = "z"
    for c in reversed(pattern):
        body = c, body
    plan = abstract("ABabxXz", body)
    op = abstract("uABab", app(plan, *LETTERS, app("u", *LETTERS), app(INV, "u", *LETTERS)))
    return abstract("u", (JUDGE, (op, "u")))


def masks(pattern, pool):
    return tuple(classify(plug(pattern, x)) for x in pool)


def line(probe):
    p, q = probe
    return comm(p+"x"+q, "B")


def heights(s):
    """Indices of the conjugates B^i A B^-i in a reduced, B-balanced word."""
    i = 0
    labels = set()
    for c in s:
        if c in "Aa":
            labels.add(i)
        else:
            i += 1 if c == "B" else -1
    assert i == 0
    return labels


def merge(u, v, domain):
    # Try the shortest shift first. Only a genuine spurious zero needs repair.
    raw = comm(u, v)
    conflicts = [x for x in domain if plug(u, x) and plug(v, x) and not plug(raw, x)]
    if not conflicts:
        return raw, 0
    ends = [(max(heights(a)), min(heights(b))) for x in domain
            if (a := plug(u, x)) and (b := plug(v, x))]
    k = max(1, 1 + max(i-j for i, j in ends))
    return comm(u, "B"*k + v + "b"*k), k


def predicate(domain, targets):
    """Compile a subset on the promised finite domain. No assertion outside it."""
    assert domain and set(targets) <= set(domain)
    if not targets:
        return "a"  # fixed rejection
    marker = "A"
    if len({x.count("A") - x.count("a") for x in domain}) > 1:
        bound = max(map(len, domain))
        marker = "B"*bound + "A" + "b"*bound
    level = [comm("x"+inverse(z), marker) for z in targets]
    while len(level) > 1:
        following = [merge(level[i], level[i+1], domain)[0] for i in range(0, len(level)-1, 2)]
        level = following + (level[-1:] if len(level) % 2 else [])
    return level[0]


def audit():
    for pool in (grid(2, 3), ["", "A", "a", "B", "b", "AB"]):
        for want in product((False, True), repeat=len(pool)):
            targets = [x for x, ok in zip(pool, want) if ok]
            assert masks(predicate(pool, targets), pool) == want
    # A raw commutator can vanish with neither argument trivial.
    u = comm("x", "A")
    v = inverse(u)
    pool = grid(2, 2)
    assert plug(u, "AB") and plug(v, "AB") and not plug(comm(u, v), "AB")
    safe, shift = merge(u, v, pool)
    assert shift and masks(safe, pool) == masks(u, pool)
    check(safe, [0], pool)
    print("128 subset checks, collision repaired with shift", shift)


def check(pattern, ids, pool):
    expected = tuple(i in ids for i in range(len(pool)))
    assert masks(pattern, pool) == expected
    op = compile_test(pattern)
    costs = [measure((op, word(x)), YES if ok else NO) for x, ok in zip(pool, expected)]
    return dict(pattern=pattern, yes=sorted(ids), costs=costs, leaves=leaves(op))


def build():
    pool = grid(4, 4)
    baseline, copied = [], []
    for side, coord in ((row, lambda i: i//4), (col, lambda i: i%4)):
        for i in range(3):
            p, q = side(i)
            baseline.append(check(p+"x"+q, [j for j in range(16) if coord(j) == i], pool))
        for i, j in ((0, 1), (0, 2)):
            pattern, shift = merge(line(side(i)), line(side(j)), pool)
            assert shift == 0
            ids = [k for k in range(16) if coord(k) in (i, j)]
            copied.append(check(pattern, ids, pool))
    for plan in (baseline, copied):
        assert len({tuple(i in test["yes"] for test in plan) for i in range(16)}) == 16
    totals = [[sum(t["costs"][i] for t in plan) for i in range(16)] for plan in (baseline, copied)]
    assert all(a < b for a, b in zip(*totals))
    tiny = grid(2, 2)
    subsets = []
    for mask in range(16):
        ids = [i for i in range(4) if mask & (1 << i)]
        pattern = predicate(tiny, [tiny[i] for i in ids])
        subsets.append(check(pattern, ids, tiny))
    return dict(tiny=tiny, subsets=subsets, baseline=baseline, copied=copied, totals=totals,
                terms=[fmt(compile_test(t["pattern"])).upper() for t in copied])


if __name__ == "__main__":
    audit()
    data = build()
    print("Lengths and occurrences", [(len(t["pattern"]), t["pattern"].lower().count("x"))
                                      for t in data["copied"]])
    print("Total SK steps", list(map(sum, data["totals"])))
