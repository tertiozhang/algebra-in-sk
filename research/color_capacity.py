"""Distinguish right input colors while preserving reset, splice and associativity."""
from itertools import combinations, product

from clock_bit import abstract, leaves
from observable_states import normalize
from row_factor import E, associative
from hidden_groups import replay


def mixed(u, v):
    """(i *u j) *v k = i *u (j *v k)."""
    return all(v[u[i][j]][k] == u[i][v[j][k]]
               for i, j, k in product(range(len(u)), repeat=3))


def local_tables(n):
    # One local table per right color. The reset shape 0 is a left identity.
    ids = tuple(range(n))
    for rest in product(product(ids, repeat=n), repeat=n-1):
        table = (ids, *rest)
        if associative(table):
            yield table


def audit_small():
    # Independently enumerate local tables, using no assumption on the common image.
    for n, count, edges in [(1, 1, 0), (2, 3, 0), (3, 18, 2)]:
        local = list(local_tables(n))
        assert len(local) == count
        pairs = [(u, v) for u, v in combinations(local, 2) if mixed(u, v) and mixed(v, u)]
        assert len(pairs) == edges
        assert len({t for pair in pairs for t in pair}) == 2*edges
        for u, v in pairs:
            assert {row[0] for row in u} == {row[0] for row in v}
            assert len({row[0] for row in u}) == 2
    assert len(local) + 2*len(pairs) == 22
    assert set(operations(3, 2)) in [set(p) for p in pairs]


def operations(n, q):
    """All possible response strings for a single fixed action of the common monoid."""
    assert 1 <= q <= n
    for code in product(range(q), repeat=n-q):
        indices = (*range(q), *code)
        yield tuple(tuple(j if k == 0 else k for j in range(n)) for k in indices)


def capacity(n, tests):
    return max(q**min(n-q, tests) for q in range(1, n+1))


def witness(n, q):
    ops = list(operations(n, q))
    assert all(mixed(u, v) for u, v in product(ops, repeat=2))
    # Every color is read at shape 0. Test each spare shape, then reuse shape 0.
    codes = [tuple(t[i][0] for i in range(q, n)) for t in ops]
    counts = [len({s[:d] for s in codes}) for d in range(n+1)]
    assert counts == [q**min(n-q, d) for d in range(n+1)]
    return dict(q=q, codes=codes, counts=counts)


def build():
    models = [witness(5, q) for q in range(1, 6)]
    assert [c["counts"][1] for c in models] == [1, 2, 3, 4, 1]
    assert [c["counts"][2] for c in models] == [1, 4, 9, 4, 1]
    return models


def sk_example():
    ops = list(operations(3, 2))
    ids = range(6)
    reset = tuple(i - i % 3 for i in ids)
    splice = tuple(tuple(reset[i] + j % 3 for j in ids) for i in ids)
    native = tuple(tuple(reset[i] + ops[j//3][i % 3][j % 3] for j in ids) for i in ids)
    assert associative(native)
    assert tuple(native[k] for k in reset) == splice
    states = replay(dict(reset=reset, splice=splice, native=native), "native")
    probe = abstract("x", (states[2], (E, "x")))
    # Direct, uninterrupted reduction of the actual closed probe on all six inputs.
    result = [states.index(normalize((probe, x), limit=600)) for x in states]
    assert result == [0, 0, 0, 1, 1, 1]
    print("Probe leaves and responses:", leaves(probe), result)


if __name__ == "__main__":
    audit_small()
    print("3 shapes, 2 colors: 22 associative tables, 4 depend on the right color")
    assert [capacity(n, n) for n in range(1, 8)] == [1, 1, 2, 4, 9, 27, 81]
    for n in range(1, 6):
        examples = [witness(n, q) for q in range(1, n+1)]
        for d in range(n+1):
            assert max(c["counts"][d] for c in examples) == capacity(n, d)
    print("5 shapes, counts after zero, one and two tests:", [m["counts"][:3] for m in build()])
    sk_example()
