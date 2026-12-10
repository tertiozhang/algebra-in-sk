"""One closed SK term reconstructs addition from a coupled shift on nine points."""
from collections import Counter
from functools import lru_cache
from itertools import product

from analyze import fmt, next_sk
from book_replay import B, I, L, R, app, bind, cell
from check_synthesis import upper
from clock_bit import K, S, leaves
from transfer.terms import step


Z = range(3)
X = range(9)
DIGITS = [bind("abc", name) for name in "abc"]
POINTS = [cell(x, y) for x, y in product(DIGITS, repeat=2)]
E = POINTS[0]
INC = bind("x", app("x", DIGITS[1], DIGITS[2], DIGITS[0]))
V = bind("p", cell(("p", L), (INC, ("p", R))))


def power(i, f, reverse=False):
    """Select I, f, f squared. Reversing the last two gives negative powers."""
    square = app(B, f, f)
    return app(i, I, square, f) if reverse else app(i, I, f, square)


def lift(c):
    signal = app(("p", L), *(DIGITS[i] for i in c))
    return bind("p", cell((INC, ("p", L)), (power(signal, INC), ("p", R))))


# q = (j, v). Transport p by U^j, then correct the vertical displacement.
SHIFT = power(("q", L), "u")
HEIGHT = ((SHIFT, E), R)
MAKE = bind("upq", (power(("q", R), V), (power(HEIGHT, V, True), (SHIFT, "p"))))
TRIPLE = bind("fp", app("f", "p", app("f", "p", "p")))

# J chooses between the first two actions by inspecting the point it receives.
J = bind("abdp", app(("p", R), ("a", "p"), ("b", "p"), ("a", "p")))
Q = cell(J, DIGITS[0])
EXTEND = bind("fp", app("f", "p", Q))


@lru_cache(None)
def normal(t):
    """Leftmost innermost. Memoize proof fragments, charge every occurrence."""
    if isinstance(t, str):
        return t, 0
    f, left = normal(t[0])
    x, right = normal(t[1])
    cost = left + right
    root = (f, x)
    if isinstance(f, tuple) and f[0] == K:
        target = f[1]
    elif isinstance(f, tuple) and isinstance(f[0], tuple) and f[0][0] == S:
        target = (f[0][1], x), (f[1], x)
    else:
        return root, cost
    assert next(next_sk(root)) == target
    assert step(upper(root)) == upper(target)
    result, rest = normal(target)
    return result, cost + 1 + rest


def reduce(t):
    try:
        result, steps = normal(t)
    except RecursionError as exc:
        raise RuntimeError("Unknown at recursion limit") from exc
    if steps > 3000:
        raise RuntimeError("Unknown beyond 3000 contractions")
    return result, steps


def point(t):
    return POINTS.index(reduce(t)[0])


def translation(c, p):
    i, u = divmod(p, 3)
    return 3 * ((i + 1) % 3) + (u + c[i]) % 3


def up(p):
    i, u = divmod(p, 3)
    return 3 * i + (u + 1) % 3


def forced_table(c):
    """Propagate translations from the identity, independently of SK compilation."""
    rows = {0: tuple(X)}
    todo = [0]
    while todo:
        p = todo.pop()
        for action in (up, lambda x: translation(c, x)):
            q = action(p)
            row = tuple(action(x) for x in rows[p])
            if q in rows:
                assert rows[q] == row
            else:
                rows[q] = row
                todo.append(q)
    assert len(rows) == 9
    return tuple(rows[i] for i in X)


def certify(c):
    u = lift(c)
    f, setup = reduce((MAKE, u))
    assert [point((u, p)) for p in POINTS] == [translation(c, i) for i in X]
    table = tuple(tuple(point(app(f, p, q)) for q in POINTS) for p in POINTS)
    assert table == forced_table(c)
    assert all(table[0][x] == table[x][0] == x for x in X)
    assert all(0 in row for row in table)
    assert all(table[x][y] == table[y][x] for x, y in product(X, repeat=2))
    assert all(table[table[x][y]][z] == table[x][table[y][z]]
               for x, y, z in product(X, repeat=3))
    triple = [point(app(TRIPLE, f, p)) for p in POINTS]
    assert triple == [table[i][table[i][i]] for i in X]
    assert triple == [(p // 3) * sum(c) % 3 for p in X]
    return table, triple, setup, leaves(f)


def transport(source, target, a, b):
    """Any group isomorphism is forced by the images of 10 and 01."""
    image = {0: 0}
    todo = [0]
    while todo:
        x = todo.pop()
        for step_from, step_to in ((3, a), (1, b)):
            y = source[x][step_from]
            z = target[image[x]][step_to]
            if y in image:
                if image[y] != z:
                    return None
            else:
                image[y] = z
                todo.append(y)
    assert len(image) == 9
    if len(set(image.values())) != 9:
        return None
    assert all(image[source[x][y]] == target[image[x]][image[y]]
               for x, y in product(X, repeat=2))
    return image


def isomorphic(source, target, left, right):
    for a, b in product(X, repeat=2):
        t = transport(source, target, a, b)
        if t and all(t[left[x]] == right[t[x]] for x in X):
            return True
    return False


def classes(items):
    groups = []
    for c, (table, probe) in items.items():
        for group in groups:
            other, ext = items[group[0]]
            if isomorphic(table, other, probe, ext):
                group.append(c)
                break
        else:
            groups.append([c])
    return groups


def build():
    assert Q not in POINTS
    extended = {}
    assert len(set(POINTS)) == 9
    assert [point((V, p)) for p in POINTS] == [up(i) for i in X]
    for d, name in zip(DIGITS, "abc"):
        assert reduce(app(d, "a", "b", "c"))[0] == name
    forms = set()
    by_key = {}
    shifts = []
    kinds = Counter()
    for c in product(Z, repeat=3):
        key = 3 * ((c[1] - c[0]) % 3) + (c[2] - c[0]) % 3
        table, triple, setup, size = certify(c)
        u = lift(c)
        f = reduce((MAKE, u))[0]
        forms.add(f)
        probe = [point(app(EXTEND, f, p)) for p in POINTS]
        assert probe == [translation(c, i) if i % 3 == 1 else i for i in X]
        assert [(probe[3 * i + 1] % 3 - 1) % 3 for i in Z] == list(c)
        extended[c] = table, probe
        # The table is computed first. Its key is a separate classification test.
        assert by_key.setdefault(key, table) == table
        order = 3 if not any(triple) else 9
        p = 0
        orbit = []
        while p not in orbit:
            orbit.append(p)
            p = translation(c, p)
        assert p == 0 and len(orbit) == order
        kinds[order] += 1
        shifts.append(dict(signal="".join(map(str, c)), key=key, orbit=orbit,
                           term=fmt(u).upper(), setup=setup, leaves=size, probe=probe))
    assert len(forms) == 27
    assert len(set(by_key.values())) == len(by_key) == 9
    assert kinds == {3: 9, 9: 18}
    plain = {c: (table, list(X)) for c, (table, _) in extended.items()}
    assert sorted(map(len, classes(plain))) == [9, 18]
    assert len(classes(extended)) == 27
    tables = ["".join(str(z) for row in by_key[i] for z in row) for i in X]
    normal.cache_clear()
    return dict(make=fmt(MAKE).upper(), triple=fmt(TRIPLE).upper(),
                argument=fmt(Q).upper(), extend=fmt(EXTEND).upper(),
                shifts=shifts, tables=tables)


def audit():
    # Independent small control. Allow the new second coordinate to depend on both.
    commuting = set()
    for columns in product(Z, repeat=9):
        if all(columns[up(p)] == (columns[p] + 1) % 3 for p in X):
            commuting.add(columns)
    assert commuting == {tuple(translation(c, p) % 3 for p in X)
                         for c in product(Z, repeat=3)}
    data = build()
    binary = [s for s in data["shifts"] if "2" not in s["signal"]]
    assert len({s["key"] for s in binary}) == 7
    assert Counter(len(s["orbit"]) for s in binary) == {3: 2, 9: 6}
    for s in data["shifts"]:
        assert s["setup"] == 83
    print("19683 vertical rules ->", len(commuting), "commuting shifts ->",
          len(data["tables"]), "additions -> 2 group types")
    print("Closed SK leaves:", leaves(MAKE), "for the builder,", leaves(TRIPLE),
          "for tripling. Binary shifts:", len(binary), "with 7 distinct tables.")
    print("Fixed argument:", leaves(Q), "leaves. Extended isomorphism classes: 27")


if __name__ == "__main__":
    audit()
