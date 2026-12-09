"""Which transformations become possible when a coordinate may be copied?"""
from itertools import product

from clock_bit import F, S, T, abstract, app, leaves
from first_last import JOIN, PAIR, normalize
from folds import shortest
from merge_cost import gates
from square import rectangle


def single_outputs(n):
    # Search only one output at a time. No dependence pattern is preselected.
    table = rectangle(n, n)
    for h in product(range(n), repeat=n*n):
        if all(h[z] in (h[x], h[y]) for x, row in enumerate(table)
               for y, z in enumerate(row)):
            yield h


def law(t, f):
    # The two disjunctions use only the binary table and the map, no coordinates.
    for x, row in enumerate(t):
        for y, z in enumerate(row):
            p, q, r = f[x], f[y], f[z]
            if not ((t[r][p] == p or t[r][q] == q)
                    and (t[p][r] == p or t[q][r] == q)):
                return False
    return True


def check(n):
    s, t, e, _ = gates(n)
    d = tuple(a*n + a for a, b in product(range(n), repeat=2))
    without = shortest(dict(s=s, t=t, e=e))
    with_copy = shortest(dict(s=s, t=t, e=e, d=d))
    outputs = list(single_outputs(n))
    assert len(outputs) == 2*n**n - n
    paired = {tuple(a*n + b for a, b in zip(u, v)) for u, v in product(outputs, repeat=2)}
    assert paired == with_copy.keys()
    table = rectangle(n, n)
    assert tuple(table[x][s[x]] for x in range(n*n)) == d
    assert all(law(table, f) for f in with_copy)
    if n == 2:
        assert paired == {f for f in product(range(4), repeat=4) if law(table, f)}
    assert all(word.count("d") == 1 for f, word in with_copy.items() if f not in without)
    print(n, "without, with copy, single outputs:", len(without), len(with_copy), len(outputs))


def product_example():
    # Two separate 2x2 grids, with identity on the first and swap on the second.
    small, big = rectangle(2, 2), rectangle(4, 4)
    identity = tuple(range(4))
    swap = gates(2)[0]
    assert law(small, identity) and law(small, swap)

    def pack(i, j):
        a, b = divmod(i, 2)
        c, d = divmod(j, 2)
        return (2*a + c)*4 + 2*b + d

    pairs = list(product(range(4), repeat=2))
    f = [None]*16
    for i, j in pairs:
        f[pack(i, j)] = pack(identity[i], swap[j])
        for k, l in pairs:
            assert big[pack(i, j)][pack(k, l)] == pack(small[i][k], small[j][l])
    assert sorted(f) == list(range(16)) and not law(big, f)
    x, y = 0, 2*4 + 1
    rows = [f[p] // 4 for p in (x, y, big[x][y])]
    assert rows == [0, 3, 1]
    print("identity x swap, output rows on x, y, x*y:", rows)


def check_sk():
    swap = abstract("p", app(PAIR, ("p", F), ("p", T)))
    duplicate = app(S, JOIN, swap)
    size = leaves(duplicate)
    for a, b in [("x", "y"), *product((F, T), repeat=2)]:
        assert normalize(app(duplicate, app(PAIR, a, b))) == normalize(app(PAIR, a, a))
    print("S JOIN swap: open pair and four closed cases verified, leaves:", size)


if __name__ == "__main__":
    for size in (2, 3):
        check(size)
    product_example()
    check_sk()
