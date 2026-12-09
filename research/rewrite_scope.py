"""Which behavior can a fixed SK observer recover from one multiplication table?"""
from collections import Counter

from adjoin_zero import abstract, app, compile_term, lower, plug, solve, upper
from carrier_change import spine, witness
from coupled_holes import replay, rows
from joint_groups import forms, reduce_sk
from require_idempotence import demand
from transfer.terms import show, size


_, POINTS, _, _ = witness()
E, A, Z = POINTS
OUTER = ("S", ("y", "K"))
IDENTITY = app("S", "K", "y")


def close(names, term):
    return upper(abstract(names, lower(term)))


def inner(b):
    # Applied to t, this reduces to y b t y.
    return app("S", ("y", b), ("K", "y"))


# Human construction after the search. B w t u reduces to t (K w) a.
B = close("wtu", app("t", ("K", "w"), A))
C = close("wxy", app("x", OUTER, inner((B, "w")), "x"))
PROBE = close("prt", ("r", E))
READER = close("h", app("h", PROBE, E))


def obligations(outer):
    """Extract the actual calls to a missing subterm in this particular context."""
    calls = set()
    for x, y, goal in rows():
        end = reduce_sk(app(x, plug(outer, "y", y), "?R", x))[0]
        assert end is not None
        if end == goal:
            continue
        head, args = spine(end)
        assert head == "?R" and len(args) == 1 and args[0] in POINTS
        calls.add((y, (args[0],), goal))
    return calls


def find_difference():
    old = obligations(OUTER)
    new = obligations(IDENTITY)
    assert len(old) == 5 and old < new and new - old == {(E, (E,), E)}
    stats = Counter()
    candidates = list(solve(8, sorted(old, key=repr), stats))
    # A budget overrun on any call is inconclusive. Seek a concrete discrepancy.
    hits = []
    for r in candidates:
        extra = (plug(r, "y", E), E)
        if demand(extra, E, [32], {}) is not False:
            continue
        if all(reduce_sk(app(plug(r, "y", y), *args))[0] == goal for y, args, goal in old):
            hits.append(r)
    print("partial search", stats, "survivors including unknowns", len(candidates))
    assert len(candidates) == 545 and len(hits) == 1
    [r] = hits
    print("witness", show(r))
    assert r == inner(("K", ("K", A)))
    for outer in (OUTER, IDENTITY):
        for subterm in (inner("K"), r):
            h = compile_term(outer, subterm)
            for x, y, goal in rows():
                changed = outer == IDENTITY and subterm == r and x == y == E
                replay(app(h, x, y), A if changed else goal)

    # Independent control restricted to the discovered family R = S (y b) (K y).
    choices = forms(4)
    compatible = []
    for b in choices:
        u = reduce_sk(app(b, A, E), True)[0]
        assert u is not None
        if u == A:
            v = reduce_sk(app(b, E, E), True)[0]
            assert v is not None
            compatible.append((b, v))
    assert len(choices) == 58 and len(compatible) == 4
    assert [inner(b) for b, v in compatible if v != E] == [r]


def demonstrate(w):
    """An inert w checks the open equations. Closed instances feed the atlas."""
    h = (C, w)
    steps = [replay(app(h, x, y), goal) for x, y, goal in rows()]
    read_steps = replay((READER, h), w)
    return h, steps, read_steps


if __name__ == "__main__":
    find_difference()
    for term in (B, C, PROBE, READER):
        assert set(show(term)) <= set("SK()")
    replay(app(B, "w", E, E), "w")
    replay(app(B, "w", A, E), A)
    replay(app(PROBE, "p", "r", "t"), ("r", E))
    _, steps, read_steps = demonstrate("w")
    assert read_steps == 76
    for w in POINTS:
        h, costs, count = demonstrate(w)
        assert (costs, count) == (steps, read_steps)
        print("read", show(w), "from", size(h), "leaves in", count, "steps")
    print("shared product costs", steps)
