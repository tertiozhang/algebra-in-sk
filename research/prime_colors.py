"""How far can one arbitrary bit per prime classify n from n(n+1)?"""
from functools import cache
from math import isqrt

from clock_bit import abstract, leaves
from natural_numbers import K, app
from number_steps import ZERO
from observable_states import selector
from partitions import reduce_both
from prime_readings import factors


# A rule returns 0 at exponent zero (complement a column if needed).
# On [2,1088] report presence except at these five inputs.
HIDE = {(2, 3), (2, 4), (2, 5), (3, 2), (3, 5)}

# Coordinates for 16 lower-bound witnesses. Other positive counts report 1.
SLOTS = ((2, 2), (2, 3), (2, 6), (3, 1), (3, 2), (5, 1), (5, 2), (11, 1),
         (11, 2), (2, 1), (2, 4), (2, 5), (2, 7), (3, 3), (3, 4), (3, 5),
         (3, 6), (5, 3), (7, 2), (13, 2), (17, 2))
WITNESSES = (394233, 494282, 738669, 795123, 861617, 926377, 1008427, 1008491,
             1442541, 1442797, 1459053, 1616339, 1713136, 1745585, 1910193, 1975731)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def records():
    return {n: dict(factors(n * (n + 1))) for n in range(1, 1090)}


def failures(rows, hidden, start=2):
    """All prime/nonprime collisions, indexed by their complete common word."""
    groups = {}
    for n, row in rows.items():
        if n >= start:
            word = tuple(p for p, e in row.items() if (p, e) not in hidden)
            groups.setdefault(word, ([], []))[prime(n)].append(n)
    return {(p, m) for neg, pos in groups.values() for p in pos for m in neg}


def cover_size(masks, count):
    """Minimum number of sets covering count objects. Return infinity on a gap."""
    @cache
    def cost(rest):
        if not rest:
            return 0
        pivot = rest & -rest
        return 1 + min((cost(rest & ~a) for a in masks if a & pivot),
                       default=float('inf'))

    return cost((1 << count) - 1)


def lower_bound(rows):
    masks = {}
    for j, word in enumerate(WITNESSES):
        hidden = {slot for i, slot in enumerate(SLOTS) if not word >> i & 1}
        for pair in failures(rows, hidden):
            masks[pair] = masks.get(pair, 0) | (1 << j)
    return len(masks), cover_size(set(masks.values()), len(WITNESSES))


# For a pair to work without consulting any other bits, all its other
# exponents must agree. At 2 we only compare positive exponents, so use
# the answer at exponent one as origin in that column.
KEYS = SLOTS[:9]


def discover(rows):
    """Search for a small refutation using the nine chosen binary contrasts."""
    width = 1 << len(KEYS)
    universe = (1 << width) - 1
    cols = {key: sum(1 << j for j in range(width) if j >> i & 1)
            for i, key in enumerate(KEYS)}
    # Store the residual exponents as an exact key to avoid a Cartesian scan.
    buckets, masks = {}, {}
    for n, row in rows.items():
        if n == 1:
            continue
        other = tuple((p, e) for p, e in row.items()
                      if (p, e) not in cols and (p, e) != (2, 1))
        group = buckets.setdefault(other, ([], []))
        for m in group[not prime(n)]:
            same = universe
            for p in (2, 3, 5, 11):
                a, b = row.get(p, 0), rows[m].get(p, 0)
                same &= ~(cols.get((p, a), 0) ^ cols.get((p, b), 0))
            if same:
                masks.setdefault(same, (n, m) if prime(n) else (m, n))
        group[prime(n)].append(n)

    maximal = [a for a in masks if not any(a != b and a & b == a for b in masks)]
    choices = [tuple(a for a in maximal if a >> j & 1) for j in range(width)]
    order = sorted(range(width), key=lambda j: len(choices[j]))

    @cache
    def cover(rest):
        if not rest:
            return ()
        j = next(j for j in order if rest >> j & 1)
        return min(((a,) + cover(rest & ~a) for a in choices[j]), key=len)

    result = cover(universe)
    return [(masks[a], a) for a in result]


def validate(rows, result):
    """Independently replay the constraints without bit-parallel comparisons."""
    for (p, n), mask in result:
        assert prime(p) and not prime(n) and n > 1
        a, b = rows[p], rows[n]
        diff = [(q, a.get(q, 0), b.get(q, 0)) for q in a.keys() | b.keys()
                if a.get(q) != b.get(q)]
        for q, i, j in diff:
            assert all((q, e) in KEYS or e == (1 if q == 2 else 0) for e in (i, j))
        for k in range(1 << len(KEYS)):
            bits = {key: (k >> t) & 1 for t, key in enumerate(KEYS)}
            hit = all(bits.get((q, i), 0) == bits.get((q, j), 0) for q, i, j in diff)
            assert hit == bool((mask >> k) & 1)


def plan(result):
    """Minimize worst-case probes of individual contrast bits for this list."""
    width = 1 << len(KEYS)
    cols = [sum(1 << j for j in range(width) if j >> i & 1) for i in range(len(KEYS))]

    @cache
    def best(rest):
        for r, (_, mask) in enumerate(result):
            if not rest & ~mask:
                return 0, 1, r
        options = []
        for i, col in enumerate(cols):
            if rest & col and rest & ~col:
                a, b, yes = best(rest & col)
                c, d, no = best(rest & ~col)
                options.append((1 + max(a, c), b + d, (i, yes, no)))
        return min(options, key=lambda x: x[:2])

    return best((1 << width) - 1)


def compile_tree(tree, size):
    """A leaf returns a selector. The SK program itself decides which row to use."""
    if isinstance(tree, int):
        return K, selector(size, tree)
    i, yes, no = tree
    ask = ("h", selector(len(KEYS), i))
    return abstract("h", app(ask, (compile_tree(yes, size), "h"),
                                    (compile_tree(no, size), "h")))


def replay(result):
    depth, tips, tree = plan(result)
    op = compile_tree(tree, len(result))
    labels = ["pair" + str(i) for i in range(len(result))]
    print("Worst depth, leaves in chosen tree, SK size:", depth, tips, leaves(op))
    used = set()
    for j in range(1 << len(KEYS)):
        bits = [K if j >> i & 1 else ZERO for i in range(len(KEYS))]
        reader = abstract("v", app("v", *bits))
        out, _ = reduce_both(app(op, reader, *labels), 5000)
        index = labels.index(out)
        assert result[index][1] >> j & 1
        used.add(index)
    assert len(used) == len(result)
    print("SK-selected collisions:", 1 << len(KEYS))


def build():
    from analyze import fmt
    result = discover(records())
    _, _, tree = plan(result)
    op = compile_tree(tree, len(result))
    reader = abstract(["b" + str(i) for i in range(len(KEYS))] + ["q"],
                      app("q", *("b" + str(i) for i in range(len(KEYS)))))
    return dict(keys=KEYS, pairs=[pair for pair, _ in result], hidden=sorted(HIDE),
                operator=fmt(op).upper(), reader=fmt(reader).upper())


def audit():
    rows = records()
    assert failures(rows, HIDE, 1) == {(109, 1089)}
    print("First collision of the explicit rule:", failures(rows, HIDE, 1))
    size, minimum = lower_bound(rows)
    print("Pairs hitting at least one witness, minimum cover:", size, minimum)
    result = discover(rows)
    assert len(result) == minimum == 12
    validate(rows, result)
    replay(result)
    print("Optimal pairs:", [pair for pair, _ in result])


if __name__ == "__main__":
    audit()
