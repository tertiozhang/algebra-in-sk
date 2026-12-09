"""Search for an open readout using only e, a, z, H and application."""
from collections import Counter
from itertools import product

from adjoin_zero import plug
from rewrite_scope import A, C, E, POINTS, Z, app, close, replay
from transfer.terms import show, size


ENV = {"e": E, "a": A, "z": Z, "H": (C, "w")}


def head(t, fuel=500):
    """Stop at a demanded hole, a rigid head, or a budget overrun."""
    args = []
    while True:
        while isinstance(t, tuple):
            t, y = t
            args.append(y)
        if t in ENV:
            t = ENV[t]
            continue
        if t not in ("S", "K") or len(args) < (2 if t == "K" else 3):
            return t, len(args)
        if not fuel:
            return None
        fuel -= 1
        x, y = args.pop(), args.pop()
        if t == "S":
            z = args.pop()
            args.extend(((y, z), z))
        t = x


def search(limit):
    stats = Counter()
    answers = set()

    def visit(t, holes, leaves):
        stats["partial" if holes else "complete"] += 1
        result = head(t)
        if result is not None:
            name, arity = result
            if not name.startswith("?") and (name, arity) != ("w", 0):
                # A rigid head with extra arguments cannot become bare w.
                stats["cut" if holes else "miss"] += 1
                return
        if not holes:
            if result is None:
                stats["unknown"] += 1
            else:
                answers.add(t)
            return
        h = result[0] if result and result[0] in holes else min(holes)
        for atom in ENV:
            visit(plug(t, h, atom), holes - {h}, leaves)
        if leaves < limit:
            pair = h + "0", h + "1"
            visit(plug(t, h, pair), (holes - {h}).union(pair), leaves + 1)

    visit("?", {"?"}, 1)
    return answers, stats


def control(limit):
    levels = [[], list(ENV)]
    for n in range(2, limit + 1):
        levels.append([t for i in range(1, n) for t in product(levels[i], levels[n-i])])
    hits = set()
    for level in levels:
        for term in level:
            result = head(term)
            assert result is not None, "unresolved control"
            if result == ("w", 0):
                hits.add(term)
    return hits, sum(map(len, levels))


def read(p, q):
    return app(C, p, E, app(C, q, A))


# Generalize the two occurrences of H in the discovered term independently.
L = close("pq", read("p", "q"))


def compare(p, q):
    full = replay(app(L, p, q), q, max_leaves=1200)
    short = replay(app(A, p, q), q)
    return full, short


if __name__ == "__main__":
    hits, stats = search(4)
    checked, count = control(4)
    assert count == 1428 and hits == checked == {(("H", "e"), ("H", "a"))}
    assert not stats["unknown"]
    print("readout", show(next(iter(hits))), "control", count, stats)
    assert replay(app(C, "p", (A, "t"), app(C, "q", A)), "q") == 95
    assert compare("p", "q") == (107, 2)
    for p, q in product(POINTS, repeat=2):
        assert replay(read(p, q), q) == 95
        assert compare(p, q) == (107, 2)
    print("leaves", size(L), size(A), "steps", compare("p", "q"))
