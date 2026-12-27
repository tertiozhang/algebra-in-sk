"""Test minimum-premise SK certificates against complete small tables."""
import argparse
from collections import Counter
from functools import cache
from itertools import combinations, product

from action_laws import waiting
from book_replay import BOOK, app
from check_sk_consequence import ASSOC, COMMUTE, ERASE, LATE, path, result, unpack
from natural_numbers import numeral
from number_contexts import natural
from sk_certificate import CHECK, SOUND, verify
from sk_consequence import observe
from sk_equations import run
from sk_lemma_library import length
from sk_premises import BASE, CORE, COUNTER, EXECUTE, ONE, PAIR, observe_core, request
from waiting_basis import counterexample, evaluate
from waiting_identities import H, ID, leaves, x, y, z
from waiting_infinity import STILL
from waiting_theories import Boundary, JOIN

# A model code is -1 for J or r >= 0 for C_r. In a Counter certificate
# the code is 0 for J. C_0 cannot be a countermodel.
LAWS = tuple(Boundary(n, e).law() for n in range(4) for e in (False, True))+(H,)


@cache
def table(r):
    return (JOIN if r == -1 else Boundary(r, False)).table()


@cache
def holds(law, r):
    return counterexample(law, table(r)) is None


@cache
def letters(goal):
    return tuple(sorted(set(leaves(goal[0])) | set(leaves(goal[1]))))


@cache
def obstructions(goal):
    # All relevant chain sizes from the syntax alone. No use of the
    # search program's left-turn counts or its predicted answer.
    size = max(sum(1 for _ in leaves(side)) for side in goal)
    return tuple(r for r in range(-1, size+1) if not holds(goal, r))


def models(rows, goal):
    return [r for r in obstructions(goal) if all(holds(eq, r) for eq in rows)]


def minimal(rows, goal):
    """Try actual subsets, including the empty one, in cardinality order."""
    for n in range(len(rows)+1):
        for subset in combinations(rows, n):
            if not models(subset, goal):
                return n
    return None


def decode(t):
    tag, fields = t, []
    while isinstance(tag, tuple):
        tag, f = tag
        index = natural(f)
        assert index is not None
        fields.append(index)
    assert len(fields) == {"one": 2, "pair": 3, "base": 0, "counter": 2}[tag]
    return (tag, *reversed(fields))


def data(info):
    kind, *args = info
    if kind == "base":
        return BASE
    if kind == "counter":
        i, h = args
        return app(COUNTER, numeral(i), path(h))
    return app(ONE if kind == "one" else PAIR, *(path(a) for a in args))


def reference(info, rows, goal, strict):
    """Match the certificate protocol directly against finite tables."""
    kind, *args = info
    if kind == "base":
        return not obstructions(goal)
    if kind == "counter":
        i, h = args
        r = h or -1
        if not all(holds(eq, r) for eq in rows):
            return False
        t = table(r)
        env = {name: len(t)-1 if j == i else 0 for j, name in enumerate(letters(goal))}
        if evaluate(goal[0], t, env) == evaluate(goal[1], t, env):
            return False
        return not strict or len(t) == min(len(table(v)) for v in models(rows, goal))
    d, *indices = args
    if any(i >= len(rows) for i in indices):
        return False
    if not holds(goal, d) or holds(rows[indices[0]], d+1):
        return False
    if kind == "pair" or not holds(goal, -1):
        if holds(rows[indices[-1]], -1):
            return False
    return not strict or (not holds(goal, d+1) and minimal(rows, goal) == len(indices))


def certified(rows, goal, cert, strict=True):
    out = run(verify(rows, goal, cert, strict=strict), 3000000)
    assert out.status == "ok", (goal, rows, out)
    return out.value == "valid", out.steps


def solve(rows, goal, execute=True):
    term = request(rows, goal)
    answer, steps = result(observe_core(term))
    info = decode(answer)
    assert reference(info, rows, goal, True), (info, rows, goal)
    # The checker gets the original unevaluated solver call.
    ok, checked = certified(rows, goal, term)
    assert ok, (rows, goal, info)
    if execute:
        out, _ = result(observe((EXECUTE, term)))
        if info[0] == "counter":
            _, i, h = info
            expected = waiting(h) if h else STILL
            assert unpack(out, letters(goal)) == (letters(goal)[i], expected)
        else:
            assert out == "follows"
    return info, steps, checked


def textbook():
    for lang in ("zh", "en"):
        text = (BOOK / lang / "which-laws.md").read_text(encoding="utf-8")
        lesson = text.split('<a id="minimum-premises"></a>')[1]
        assert lesson.split("```text\n")[1].split("\n```")[0] == "C    x (y z) ≈ z"
    a, b, c = ASSOC, LATE, ((x, (y, z)), z)
    assert solve([a, b], ERASE) == (("pair", 1, 0, 1), 13244, 37973)
    assert solve([a, b, c], ERASE) == (("one", 1, 2), 15683, 21371)
    assert solve([c, a, b], ERASE) == (("one", 1, 0), 4591, 9981)
    old = data(("pair", 1, 0, 1))
    assert certified([a, b, c], ERASE, old, False) == (True, 5288)
    assert certified([a, b, c], ERASE, old) == (False, 25905)


def sample():
    assert [length(p) for p in (CORE, CHECK, SOUND, EXECUTE)] == [3491, 4401, 3469, 129]
    a, b = ASSOC, LATE
    for rows, expected in [
        ((a,), ("counter", 0, 0)), ((b,), ("counter", 0, 2)),
        ((a, b), ("pair", 1, 0, 1)), ((b, a), ("pair", 1, 1, 0)),
        ((a, b, ERASE), ("one", 1, 2))]:
        info, steps, checked = solve(rows, ERASE)
        assert info == expected
        print("example", info, steps, checked)
    old = data(("pair", 1, 0, 1))
    assert certified([a, b, ERASE], ERASE, old, False)[0]
    assert not certified([a, b, ERASE], ERASE, old)[0]
    assert not certified([a, b], ERASE, data(("pair", 1, 1, 0)), False)[0]
    # A genuine but unnecessarily large countermodel.
    big = data(("counter", 0, 4))
    assert certified([], ASSOC, big, False)[0]
    assert not certified([], ASSOC, big)[0]
    # For x=z, both J and C_1 are legitimate smallest countermodels.
    for h in (0, 1):
        assert certified([], (x, z), data(("counter", 0, h)))[0]
    for goal in (ID, H, (("k", "S"), ("k", "S"))):
        assert solve([], goal)[0] == ("base",)
    p = verify([a, b], ERASE, old)
    r = run(p)
    assert r.value == "valid" and run(p, r.steps-1).status == "unknown"
    assert run(p, r.steps).value == "valid"


def sweep(depth, full):
    laws = LAWS if full else (ASSOC, ERASE, LATE, COMMUTE)
    totals = Counter()
    for rows in product(laws, repeat=depth):
        for goal in laws:
            info, cost, joint = solve(rows, goal)
            totals[info[0]] += 1
            totals["steps"] += cost
            totals["combined"] += joint
    assert sum(totals[x] for x in ("base", "one", "pair", "counter")) == len(laws)**(depth+1)
    print("input rows", depth, totals, flush=True)
    return totals


def attempts(full):
    """Also try a repeated slot, an absent third slot and an absent label."""
    yield ("base",)
    n = 4 if full else 2
    for d in range(n):
        for i in range(3):
            yield ("one", d, i)
            for j in range(3):
                yield ("pair", d, i, j)
    for i in range(3):
        for h in range(n+1):
            yield ("counter", i, h)


def variations(full):
    laws = LAWS[:6] if full else (ASSOC, LATE, ERASE)
    candidates = [(info, data(info)) for info in attempts(full)]
    totals = Counter()
    for a, b, goal in product(laws, repeat=3):
        rows = a, b
        for info, cert in candidates:
            ok, minimum = [certified(rows, goal, cert, s)[0] for s in (False, True)]
            assert ok == reference(info, rows, goal, False), (info, rows, goal)
            assert minimum == reference(info, rows, goal, True), (info, rows, goal)
            assert ok or not minimum
            totals["strict" if minimum else "sound only" if ok else "rejected"] += 1
    print("offered certificates", totals, flush=True)
    return totals


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    textbook()
    sample()
    full = args.all
    sums = sum((sweep(depth, full) for depth in range(4 if full else 3)), Counter())
    print("search total", sums, flush=True)
    alternatives = variations(full)
    if full:
        assert sums == Counter(base=820, one=4560, pair=320, counter=1680,
                               steps=95220746, combined=318082158)
        assert alternatives == {"strict": 331, "sound only": 633, "rejected": 12860}
    else:
        assert sums == Counter(one=48, pair=4, counter=32, steps=732233, combined=1979521)
        assert alternatives == {"strict": 24, "sound only": 46, "rejected": 848}
