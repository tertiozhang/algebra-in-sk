"""Which unary maps can be the partial application of a given binary operation?"""
from collections import Counter
from itertools import permutations, product

from clock_bit import I, K, abstract, app, leaves
from observable_states import READ, normalize, selector
from partial_extensions import E


# Same E x = x I and same reader as in observable_states. The second field
# now dispatches native application. The fourth selects the transition.
SECOND = abstract("abcde", "b")
Q = abstract("tb", app("t", SECOND, "b"))
U = abstract("abc", Q)
D = abstract("x", ("x", U))
COMBINE = abstract("jabcdwrf", app("w", "r", ("f", "j")))
CALL = abstract("dtx", ("t", COMBINE))


def builder(h, m):
    # Both calls to w w are guarded. M i is a row of the application table.
    dispatch = abstract("b", app("b", CALL, "w", "w", (m, "i")))
    advance = abstract("y", app("y", "w", "w", (h, "i")))
    tag = abstract("v", app("v", "i", dispatch, K, (K, I), advance))
    return abstract("wix", app("x", D, tag, "x"))


def symbolic():
    w, v = builder("h", "m"), builder("g", "p")
    a = normalize(app(w, w, "i"))
    b = normalize(app(v, v, "j"))
    assert normalize((a, D)) == Q
    assert normalize((READ, a)) == "i"
    assert normalize((E, a)) == normalize(app(w, w, ("h", "i")))
    assert normalize((a, b)) == normalize(app(w, w, app("m", "i", "j")))
    assert normalize(app(E, a, b)) == normalize(app(w, w, app("m", ("h", "i"), "j")))


def factor(table, action):
    """Solve M[action[i]] = table[i] by assigning whole rows."""
    rows = [None] * len(table)
    for target, row in zip(action, table, strict=True):
        if rows[target] is not None and rows[target] != row:
            return None
        rows[target] = row
    # Unused rows are unconstrained. Choose one completion, not all.
    return tuple(row if row is not None else table[0] for row in rows)


def encode(values):
    return abstract("u", app("u", *values))


def compile_states(action, native):
    labels = [selector(len(action), i) for i in range(len(action))]
    h = encode([labels[j] for j in action])
    m = encode([encode([labels[j] for j in row]) for row in native])
    w = builder(h, m)
    states = [normalize(app(w, w, q)) for q in labels]
    assert len(set(states)) == len(labels)
    return labels, states


def realize(table, action, native):
    labels, states = compile_states(action, native)
    for i, a in enumerate(states):
        assert leaves(a) and normalize((READ, a)) == labels[i]
        assert normalize((E, a)) == states[action[i]]
        for j, b in enumerate(states):
            assert normalize((a, b)) == states[native[i][j]]
            assert normalize(app(E, a, b)) == states[table[i][j]]


def small_audit():
    # Independent oracle: enumerate every native table before factoring anything.
    rows = list(product(range(2), repeat=2))
    tables = list(product(rows, repeat=2))
    count = 0
    for action in rows:
        possible = {tuple(m[i] for i in action) for m in tables}
        for table in tables:
            native = factor(table, action)
            assert (native is not None) == (table in possible)
            if native is not None:
                assert tuple(native[i] for i in action) == table
                count += 1
    assert count == 40
    # Mixed row classes: the 2 x 2 rectangular band. Test a proper collapse.
    splice = tuple(tuple(2*(i//2) + j%2 for j in range(4)) for i in range(4))
    allowed = [h for h in product(range(4), repeat=4) if factor(splice, h) is not None]
    assert len(allowed) == 84 and (0, 0, 0, 1) not in allowed
    h = (0, 0, 2, 2)
    realize(splice, h, factor(splice, h))


def associative(m):
    return all(m[m[i][j]][k] == m[i][m[j][k]]
               for i, j, k in product(range(len(m)), repeat=3))


def monoid_cases(table):
    """The identity of the input monoid is numbered 0."""
    n = len(table)
    indices = tuple(range(n))
    assert associative(table) and table[0] == indices
    assert all(row[0] == i for i, row in enumerate(table))
    units = [c for c in indices if any(table[c][j] == table[j][c] == 0 for j in indices)]
    translations = {tuple(row[c] for row in table) for c in units}
    for h in permutations(indices):
        m = factor(table, h)
        assert tuple(m[i] for i in h) == table
        assoc = associative(m)
        assert assoc == (h in translations)
        identity = next((i for i in indices if m[i] == indices and
                         all(row[i] == j for j, row in enumerate(m))), None)
        assert identity == (h[0] if assoc else None)
        yield dict(action=h, native=m, associative=assoc, identity=identity)


def build():
    addition = tuple(tuple((i+j) % 3 for j in range(3)) for i in range(3))
    cases = list(monoid_cases(addition))
    assert {h for h in product(range(3), repeat=3) if factor(addition, h) is not None} == {
        c["action"] for c in cases}
    for c in cases:
        realize(addition, c["action"], c["native"])
    assert sum(c["associative"] for c in cases) == 3
    assert sum(c["identity"] == 0 for c in cases) == 1
    return cases


if __name__ == "__main__":
    symbolic()
    small_audit()
    print("Two labels: 40 of 64 pairs. Rectangular band: 84 of 256 maps.")
    counts = Counter()
    for x, y, z, t in product(range(3), repeat=4):
        table = ((0, 1, 2), (1, x, y), (2, z, t))
        if associative(table):
            counts[sum(c["associative"] for c in monoid_cases(table))] += 1
    assert counts == {1: 8, 2: 2, 3: 1}
    print("Three-label monoids with identity 0 by number of surviving maps:", counts)
    print("Addition mod 3:", len(build()), "permutations, 3 associative, 1 keeps identity")
    # Noncommutativity distinguishes right translations from left translations.
    ps = list(permutations(range(3)))
    s3 = tuple(tuple(ps.index(tuple(p[j] for j in q)) for q in ps) for p in ps)
    good = {c["action"] for c in monoid_cases(s3) if c["associative"]}
    assert len(good) == 6 and len(good.intersection(s3)) == 1
    print("S3: 6 of 720 permutations, only 1 also a left translation")
