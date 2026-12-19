"""Adaptive one-rule probes with known LCM and baseline coefficient."""
from functools import lru_cache
from itertools import combinations
from math import prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import app
from peak_probe import audit, signed
from sk_engine import reduce_both

# Entries in a proper probe column through four primes are -1, 0, +1, +2.
VALUES = (-1, 0, 1, 2)
TAGS = [abstract("mzpd", c) for c in "mzpd"]
STOP = abstract("otx", "x")
ASK = abstract("qmzpdotx", app("t", "q", app("o", "q",
               *(app(c, "o") for c in "mzpd"), "t", "x")))


@lru_cache(None)
def addresses(count):
    names = [f"slot{i}" for i in range(count)]
    return [abstract(names, c) for c in names]


def compile_sk(tree, slots):
    if tree is None:
        return STOP
    q, children = tree
    return app(ASK, slots[q-1], *(compile_sk(c, slots) for c in children))


def replay(program, row, slots):
    oracle = abstract("q", app("q", *(TAGS[VALUES.index(v)] for v in row[1:-1])))
    out, steps = reduce_both(app(program, oracle, "ask", "end"), 100000)
    trace = []
    while out != "end":
        (label, address), out = out
        assert label == "ask"
        trace.append(slots.index(address)+1)
    return trace, steps


def fixed(rows):
    # A fixed set must hit every difference. Keep only minimal differences.
    diff = sorted({sum(1 << (q-1) for q in range(1, len(a)-1) if a[q] != b[q])
                   for a, b in combinations(rows, 2)}, key=int.bit_count)
    need = []
    for d in diff:
        if not any(d & e == e for e in need):
            need.append(d)

    @lru_cache(None)
    def hit(todo):
        if not todo:
            return ()
        return min(((q+1,)+hit(tuple(d for d in todo if not d >> q & 1))
                    for q in range(todo[0].bit_length()) if todo[0] >> q & 1), key=len)
    return hit(tuple(need))


def adaptive(rows):
    parts = [tuple(sum(1 << i for i, x in enumerate(column) if x == v) for v in VALUES)
             for column in list(zip(*rows))[1:-1]]
    assert all(sum(groups) == (1 << len(rows))-1 for groups in parts)

    @lru_cache(None)
    def plan(pool, depth):
        if pool.bit_count() <= 1:
            return None
        if pool.bit_count() > 4**depth:
            return False
        choices = {}
        for q, partition in enumerate(parts, 1):
            groups = tuple(pool & g for g in partition)
            if pool in groups:
                continue
            key = tuple(sorted((g for g in groups if g), key=int.bit_count, reverse=True))
            choices.setdefault(key, (q, groups))
        for key in sorted(choices, key=lambda v: v[0].bit_count()):
            if all(plan(g, depth-1) is not False for g in key):
                q, groups = choices[key]
                return q, tuple(plan(g, depth-1) for g in groups)
        return False

    for depth in range(len(parts)+1):
        tree = plan((1 << len(rows))-1, depth)
        if tree is not False:
            return depth, tree
    raise AssertionError("Indistinguishable candidates")


def walk(tree, row):
    trace = []
    while tree is not None:
        q, children = tree
        trace.append(q)
        tree = children[VALUES.index(row[q])]
    return trace


def pivot(row, bit):
    """Use only the baseline and selected entries of the change table."""
    n = len(row).bit_length()-1
    sides = [s for s in range(1 << n) if not s & bit]
    boundary = signed([-row[s | bit] for s in sides], n-1)
    active = [s for s, v in zip(sides, boundary) if v]
    assert active and set(boundary) <= {0, 1}
    values = {}
    cost = len(sides)-1  # the full coordinate is supplied for free
    for s, swing in zip(sides, boundary):
        if any(s & a == s for a in active):
            value = 0
        elif any(s & a == a for a in active):
            value = 1
        else:
            cost += 1
            tail = sum((-1)**t.bit_count()*values[t] for t in sides if t < s and s & t == t)
            value = (-1)**s.bit_count()*(row[s]-tail)
        values[s], values[s | bit] = value, value+swing
    return tuple(values[i] for i in range(len(row))), cost


def groups(powers):
    primes = (2, 3, 5, 7)[:len(powers)]
    cases, classes = audit(powers, primes)
    for base in sorted({c["base"] for c in cases}):
        rows = [row for row in classes.values() if -row[-1] == base]
        yield base, rows


def terms():
    ps = (2, 3, 5, 7)
    cases, _ = audit(ps, ps)
    rows = [c for c in cases if c["base"] == 1]
    changes = [c["delta"] for c in rows]
    depth, tree = adaptive(changes)
    return dict(ask=fmt(ASK).upper(), stop=fmt(STOP).upper(),
                slots=[fmt(s).upper() for s in addresses(14)],
                tags=[fmt(s).upper() for s in TAGS],
                fixed=fixed(changes), depth=depth, tree=tree,
                cases=[dict(xs=c["xs"], answers=c["delta"][1:-1]) for c in rows])


def five_primes():
    # Build monotone truth tables from a lower and an upper slice.
    tables = [0, 1]
    for k in range(5):
        tables = [a | (b << (1 << k)) for a in tables for b in tables if a & b == a]
    counts = {}
    for t in tables:
        f = tuple(t >> i & 1 for i in range(32))
        if all(any(f[i] != f[i | (1 << j)] for i in range(32)) for j in range(5)):
            result, cost = pivot(signed(f, 5), 1)
            assert result == f and cost <= 24
            counts[cost] = counts.get(cost, 0)+1
    assert sum(counts.values()) == 6894 and max(counts) == 24
    print("five essential primes, pivot costs", sorted(counts.items()))


def verify():
    five_primes()
    peak = calls = 0
    for powers in [(2, 3, 5), (4, 3, 5), (2, 3, 5, 7), (4, 3, 5, 7)]:
        n = len(powers)
        slots = addresses((1 << n)-2)
        summary = []
        for base, rows in groups(powers):
            tests = fixed(rows)
            assert len({tuple(r[q] for q in tests) for r in rows}) == len(rows)
            depth, tree = adaptive(rows)
            assert depth <= len(tests)
            program = compile_sk(tree, slots)
            paths = set()
            for row in rows:
                path, steps = replay(program, row, slots)
                assert path == walk(tree, row) and len(path) <= depth
                paths.add(tuple((q, row[q]) for q in path))
                peak, calls = max(peak, steps), calls+1
                f, cost = pivot(row, 1)
                assert signed(f, n) == row and cost <= 2**n-2**((n-1)//2)-2**(n//2)
            assert len(paths) == len(rows)
            summary.append((base, len(rows), len(tests), depth))
        print("M", prod(powers), "baseline, classes, fixed, adaptive", summary)
        assert max(x[2] for x in summary) == 2**n-2-n
        assert max(x[3] for x in summary) == 2**(n-1)-1
    print("SK traces", calls, "peak steps", peak)


if __name__ == "__main__":
    verify()
