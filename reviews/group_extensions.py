"""Audit shared operations on the 62 saved-size group implementations.

Run from the repository root with python3 -B reviews/group_extensions.py.
The proof for arbitrary arity and term size is in group-extensions.md.
"""
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))

from clock_bit import abstract, app
from joint_groups import lower, measure, reduce_sk, search
from sk_engine import reduce_both
from transfer.terms import S, K, show

R = S, K
I = R, K
# First element acts as identity, second as right projection.
CARRIERS = (((R, R), R), (I, (K, I)), ((R, S), (K, (R, S))))


def groups():
    answers, stats = search()
    presentations = Counter()
    for order, mul, inv, signature in answers:
        measure(order, mul, inv)
        assert signature == ((0, 1, 1, 0), (0, 1))
        pair = next(c for c in CARRIERS if set(c) == set(order))
        presentations[CARRIERS.index(pair), pair.index(order[0])] += 1
    assert presentations == {(0, 0): 6, (1, 0): 16, (2, 0): 16,
                             (1, 1): 12, (2, 1): 12}
    print(len(answers), "groups by carrier and identity", presentations)
    print("binary cell attempts and unresolved", stats["products"], stats["unknown"])
    return answers


@cache
def raw(n):
    # Retain reducible trees. Search by the number of leaves before reduction.
    if n == 1:
        return S, K
    return tuple((u, v) for i in range(1, n)
                 for u in raw(i) for v in raw(n - i))


def profile(term):
    cells = []
    for pair in CARRIERS:
        for x in pair:
            end, _, _ = reduce_sk((term, x), replay=True)
            cells.append("?" if end is None else pair.index(end) if end in pair else "-")
    return tuple(cells)


def unary():
    seen = Counter()
    cutoff = Counter()
    found = []
    for n in range(1, 7):
        assert len(set(raw(n))) == len(raw(n)) == (2, 4, 16, 80, 448, 2688)[n - 1]
        counts = Counter()
        for term in raw(n):
            cells = profile(term)
            if "?" in cells:
                cutoff["terms"] += 1
                cutoff["cells"] += cells.count("?")
            if "-" in cells:  # One definite failure suffices, even with a cutoff elsewhere.
                counts["outside"] += 1
            elif "?" in cells:
                counts["unknown"] += 1
            elif cells == (0, 1) * 3:
                counts["identity"] += 1
            else:
                counts[cells] += 1
                found.append((n, term))
        print(n, "leaves", counts)
        if n <= 5:
            seen.update(counts)
    assert seen == {"outside": 503, "identity": 47}
    assert counts == {"outside": 2458, "identity": 227, (0,) * 6: 1, "unknown": 2}
    assert cutoff == {"terms": 9, "cells": 33}
    print("cutoffs before checking closure", cutoff)
    assert found == [(6, app(S, (S, S), S, R))]
    h = found[0][1]
    assert reduce_sk((h, "X"), replay=True)[:2] == (("X", "X"), 8)
    w = S, R
    assert reduce_sk(h, replay=True) == (app(S, w, (R, w)), 2, 9)
    print("shortest witnessed non-identity", show(h))
    return h


def compare(answers, h):
    counts = Counter()
    for order, mul, _, _ in answers:
        e = order[0]
        values = {x: reduce_sk((h, x), replay=True)[0] for x in order}
        assert set(values.values()) <= set(order)
        # Original multiplication terms may differ. Use the actual one in each row.
        def combine(x, y):
            return reduce_sk(app(mul, x, y), replay=True)[0]

        hom = all(values[combine(x, y)] == combine(values[x], values[y])
                  for x, y in product(order, repeat=2))
        counts[values[e] == e, hom] += 1
    assert counts == {(True, True): 38, (False, False): 24}
    print("fixes e, preserves multiplication", counts)


def realize(names, outputs):
    """A decision tree for any table that returns A on the all-A tuple."""
    assert outputs[0] == 0 and len(outputs) == 2 ** len(names)

    def node(prefix):
        if len(prefix) == len(names):
            if outputs[int(prefix, 2)]:
                return names[prefix.index("1")]
            return names[0], names[0]
        x = names[len(prefix)]
        return app(x, lower(K), lower(K), lower(I), node(prefix + "0"), node(prefix + "1"))

    return abstract(names, node(""))


def all_tables(n):
    names = "xyz"[:n]
    tests = 0
    observed = set()
    # Integers here only index rows of an operation table.
    rows = tuple(product(range(2), repeat=n))
    for tail in product(range(2), repeat=len(rows) - 1):
        table = (0,) + tail
        h = realize(names, table)
        for pair in CARRIERS:
            domain = tuple(map(lower, pair))
            actual = []
            for idx in rows:
                out, _ = reduce_both(app(h, *(domain[i] for i in idx)), 5000)
                actual.append(domain.index(out))
                tests += 1
            assert tuple(actual) == table
        observed.add(table)
    assert len(observed) == 2 ** (2**n - 1)
    print("arity, tables, cells", n, len(observed), tests)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    terms = groups()
    witness = unary()
    compare(terms, witness)
    for arity in (1, 2, 3):
        all_tables(arity)
