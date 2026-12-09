"""What can one SK program recover uniformly across all readable encodings?"""
from itertools import product

from clock_bit import I, K, abstract, app, leaves
from color_capacity import operations
from observable_states import READ, normalize, selector
from row_factor import D, E, Q, encode


# Keep the original public reader (field 1). Direct application now uses field 3.
THIRD = abstract("abcde", "c")
PRIVATE = abstract("dtx", ("t", THIRD))
COMBINE = abstract("abcdewrf", app("w", "r", ("f", "c")))
CALL = abstract("dtx", ("t", COMBINE))


def builder(public, reset, native):
    dispatch = abstract("b", app("b", CALL, "w", "w", (native, "i")))
    advance = abstract("y", app("y", "w", "w", (reset, "i")))
    tag = abstract("v", app("v", (public, "i"), dispatch, "i", (K, I), advance))
    return abstract("wix", app("x", D, tag, "x"))


def symbolic():
    w = builder("p", "h", "m")
    a, b = [normalize(app(w, w, i)) for i in ("i", "j")]
    assert normalize((a, D)) == Q
    assert normalize((READ, a)) == ("p", "i")
    assert normalize((a, PRIVATE)) == "i"
    assert normalize((E, a)) == normalize(app(w, w, ("h", "i")))
    assert normalize((a, b)) == normalize(app(w, w, app("m", "i", "j")))


def double(h, m, shared):
    """Identify the two copies precisely on a closed subset. Check overlaps."""
    ids = tuple(range(len(h)))
    projection = ids + tuple(i for i in ids if i not in shared)
    second = tuple(i if i in shared else projection.index(i, len(ids)) for i in ids)
    reset = [None] * len(projection)
    native = [[None]*len(projection) for _ in projection]
    for side in (ids, second):
        for i, x in enumerate(side):
            assert reset[x] in (None, side[h[i]])
            reset[x] = side[h[i]]
            for j, y in enumerate(side):
                assert native[x][y] in (None, side[m[i][j]])
                native[x][y] = side[m[i][j]]
    # No single copy contains the remaining pairs. They impose no requirements.
    table = [[0 if value is None else value for value in row] for row in native]
    return projection, reset, table, (ids, second)


def replay(h, m, shared):
    projection, reset, native, sides = double(h, m, shared)
    labels = [selector(len(h), i) for i in range(len(h))]
    keys = [selector(len(projection), i) for i in range(len(projection))]
    w = builder(encode([labels[i] for i in projection]), encode([keys[i] for i in reset]),
                encode([encode([keys[j] for j in row]) for row in native]))
    states = [normalize(app(w, w, key), limit=900) for key in keys]
    assert len(set(states)) == len(keys)
    for i, a in enumerate(states):
        assert leaves(a) > 0
        assert normalize((READ, a), limit=900) == labels[projection[i]]
        assert normalize((a, PRIVATE), limit=900) == keys[i]
        assert normalize((E, a), limit=900) == states[reset[i]]
        for j, b in enumerate(states):
            assert normalize((a, b), limit=900) == states[native[i][j]]
    for side in sides:
        assert tuple(projection[i] for i in side) == tuple(range(len(h)))
        for i, x in enumerate(side):
            assert reset[x] == side[h[i]]
            assert [native[x][y] for y in side] == [side[j] for j in m[i]]
    same = {i for i, (a, b) in enumerate(zip(*sides)) if states[a] == states[b]}
    assert same == shared
    print("Shared labels", sorted(same), "normal forms", len(states), "products", len(states)**2)


def algebra():
    ops = list(operations(3, 2))
    h = tuple(i-i%3 for i in range(6))
    m = tuple(tuple(h[i]+ops[j//3][i%3][j%3] for j in range(6)) for i in range(6))
    return h, m


def generate(h, m, seeds):
    known = set(seeds)
    while True:
        more = {h[i] for i in known} | {m[i][j] for i, j in product(known, repeat=2)}
        if more <= known:
            return known
        known.update(more)


def build():
    h, m = algebra()
    sets = [{i for i in range(6) if mask & (1 << i)} for mask in range(64)]
    closed = [s for s in sets if all(h[i] in s for i in s) and
              all(m[i][j] in s for i, j in product(s, repeat=2))]
    closures = []
    for s in sets:
        reached = generate(h, m, s)
        assert reached == set.intersection(*(u for u in closed if s <= u))
        double(h, m, reached)
        assert (len(reached) == 6) == bool(s & {0, 1, 2} and s & {3, 4, 5} and s & {2, 5})
        closures.append(sum(1 << i for i in reached))
    pairs = [s for s, out in zip(sets, closures) if len(s) == 2 and out == 63]
    assert len(pairs) == 5
    return dict(reset=h, native=m, closures=closures)


if __name__ == "__main__":
    symbolic()
    data = build()
    print("64 seed sets. Generating sets:", data["closures"].count(63), flush=True)
    replay(*algebra(), {0, 1, 2})
