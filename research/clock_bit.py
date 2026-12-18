"""Closed SK clock and one-bit cell. Run python3 -B research/clock_bit.py."""
from itertools import product
from analyze import fmt, next_sk
from paradox import S, K, I, T, F, app


def occurs(x, term):
    if isinstance(term, str):
        return term == x
    return occurs(x, term[0]) or occurs(x, term[1])


def abstract(names, term):
    """Bind characters of a string, or whole names in a sequence of names."""
    for x in reversed(names):
        assert x not in (S, K)
        if term == x:
            term = I
        elif not occurs(x, term):
            term = (K, term)
        elif term[1] == x and not occurs(x, term[0]):
            term = term[0]
        else:
            term = app(S, abstract((x,), term[0]), abstract((x,), term[1]))
    return term


def reduce_one(term):
    """Rightmost innermost. Only K x y -> x and S x y z -> x z (y z)."""
    if isinstance(term, str):
        return None
    a, z = term
    right = reduce_one(z)
    if right is not None:
        return a, right
    left = reduce_one(a)
    if left is not None:
        return left, z
    if isinstance(a, tuple):
        b, y = a
        if b == K:
            return y
        if isinstance(b, tuple) and b[0] == S:
            return (b[1], z), (y, z)
    return None


def normal(term):
    for used in range(501):
        nxt = reduce_one(term)
        if nxt is None:
            return term
        if used == 500:
            break
        term = nxt
    raise AssertionError("Expected a terminating command")


def leaves(term):
    if isinstance(term, str):
        assert term in (S, K)
        return 1
    return leaves(term[0]) + leaves(term[1])


NOT = abstract("x", app("x", F, T))
CELL = abstract("pbu", app("u", "p", "b", "u"))
RUN = abstract("pbu", app("u", (NOT, "p"), "b", "u"))
PHASE = abstract("pbu", "p")
READ = abstract("pbu", "b")


def write(value):
    return abstract("pbu", app(CELL, "p", value))


def cell(p, b):
    return normal(app(CELL, p, b))


def orbit(start):
    # The visited set observes a run. It never selects a redex or changes a term.
    visited = {}
    term = start
    while term not in visited:
        assert len(visited) < 500
        visited[term] = len(visited)
        nxt = reduce_one(term)
        assert nxt is not None and nxt in next_sk(term)
        term = nxt
    assert term == start
    return visited


def test_binders():
    # In a sequence each name is one variable, even inside an application.
    for names in (("a0", "a1", "a2"), ("foo", "b", "x"), ("sk", "s0", "k0")):
        args = ("first", "second", "third")
        for name, value in zip(names, args):
            term = abstract(names, name)
            leaves(term)
            assert normal(app(term, *args)) == value
        x, y, z = names
        pair = app("free", (x, z), (y, x))
        expected = app("free", ("first", "third"), ("second", "first"))
        assert normal(app(abstract(names, pair), *args)) == expected
    assert abstract("abc", "a") == abstract(("a", "b", "c"), "a")


def test():
    test_binders()
    bits = F, T
    for code in (CELL, RUN, NOT, PHASE, READ, write(F), write(T)):
        leaves(code)
    rings = []
    for b in bits:
        # No callbacks, phase checks or external input inside the transition rule.
        states = orbit((cell(F, b), RUN))
        rings.append(states)
        other = states[(cell(T, b), RUN)]
        peak = max(map(leaves, states))
        assert (other, len(states)) == (41, 81)
        print(f"bit {int(b == T)} | 0 -> 1: {other} | 1 -> 0: {len(states)-other} | "
              f"period: {len(states)} | peak SK leaves: {peak}")
    assert rings[0].keys().isdisjoint(rings[1])
    for p, b in product(bits, repeat=2):
        state = cell(p, b)
        assert normal((state, PHASE)) == p and normal((state, READ)) == b
        for v in bits:
            written = state, write(v)
            assert normal(written) == cell(p, v)
            assert normal((written, READ)) == v
            # Feed a write and RUN as one closed term. No host-side state transfer.
            t = written, RUN
            for _ in range(500):
                if t == (cell(p, v), RUN):
                    break
                t = reduce_one(t)
                assert t is not None
            else:
                raise AssertionError("Did not enter the requested orbit")
    print("4 boundary states, 8 writes with readback and restart, 2 disjoint cycles")
    print("RUN =", fmt(RUN))
    print("initial closed term =", fmt((cell(F, F), RUN)))


if __name__ == "__main__":
    test()
