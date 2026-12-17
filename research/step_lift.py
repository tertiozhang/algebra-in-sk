"""Time-bounded synthesis for open targets consisting only of inert variables."""
from collections import Counter

from cube_certificate import raw_count
from equation_terms import Free, Hole
from joint_groups import lower
from natural_numbers import S, app
from partitions import reduce_both
from require_idempotence import demand, refine
from step_balance import ADD, B, MERGE, PHI, lift
from transfer.terms import size

LIFT = ("uabt", app("u", ("a", "t"), ("b", "t")))
PLUS = ("abfx", app("a", "f", app("b", "f", "x")))
COMBINE = ("abtfx", app("a", "t", "f", app("b", "t", "f", "x")))


def search(inputs, goal, limit, *, prune=True):
    """Cover all possible *fastest* closed programs up to this cost.

    S/K-free normal goal. A demanded closed fragment must reach a head
    S or K with too few internal arguments to contract. Any work before
    that point can be done in the source, saving time on first demand.
    Untouched fragments stay arbitrary. See step_balance.md.
    """
    names = {x: Free(x) for x in inputs}

    def split(term):
        children = []
        while isinstance(term, tuple):
            term, child = term
            children.append(split(child))
        return names[term], tuple(children)  # last argument first

    env = {}
    stats = Counter()
    hits = []

    def expand(t):
        if isinstance(t, tuple):
            return expand(t[0]), expand(t[1])
        if not isinstance(t, int):
            return t
        if t in env:
            return expand(env[t])
        return Hole("program", bin(t)[3:])

    def visit(u, stack, want, other, fuel):
        while True:
            while isinstance(u, tuple):
                u, q = u
                stack += (q,)
            # K loses two arguments. S loses one. Unwinding adds arguments.
            if prune and len(stack) > len(want[1])+fuel*2:
                stats["arity"] += 1
                return
            # Positive integers address holes in the source tree. Input
            # atoms are Free objects even if named "S", "K" or "?".
            if isinstance(u, int):
                if u in env:
                    u = env[u]
                    continue
                if not fuel:
                    stats["budget"] += 1
                    return
                stats["fork"] += 1
                a, b = 2*u, 2*u+1
                for v in ["S", "K", ("S", a), ("K", a), (("S", a), b)]:
                    env[u] = v
                    visit(v, stack, want, other, fuel)
                del env[u]
                return
            if u in ("S", "K"):
                if not fuel:
                    stats["budget"] += 1
                    return
                fuel -= 1
                if u == "K" and len(stack) >= 2:
                    u, stack = stack[-1], stack[:-2]
                elif u == "S" and len(stack) >= 3:
                    x, y, z = stack[-1], stack[-2], stack[-3]
                    u, stack = x, stack[:-3]+((y, z), z)
                else:
                    return
                continue
            if want[0] != u or len(stack) != len(want[1]):
                return
            other += tuple(zip(stack, want[1]))
            if not other:
                hits.append((expand(1), limit-fuel))
                return
            u, want = other[-1]
            other = other[:-1]
            stack = ()

    visit(1, tuple(names[x] for x in reversed(inputs)), split(goal), (), limit)
    return hits, stats


def by_size():
    inputs, goal = LIFT
    pending = Counter()

    def accept(t):
        answer = demand(app(t, *inputs), goal, [64], {})
        if answer is None:
            pending[size(t)] += 1
        return answer is True

    hits, stats = refine([(inputs, goal)], 9, accept, 32, normal=False)
    assert pending == {7: 2, 8: 62, 9: 819}
    print("Raw count", raw_count(9), stats, "unknown at 64", pending)
    return set(hits)


def check_family():
    fast = raw = B
    for i in range(6):
        args = "tuvwr"[:i]
        goal = app("a", *args, app("b", *args, "x"))
        for term, n in [(fast, 4+5*i), (raw, 4+9*i)]:
            assert reduce_both(app(term, "a", "b", *args, "x")) == (goal, n)
        fast, raw = lift(fast), (PHI, raw)


def audit():
    check_family()
    hand = app(B, (B, S), B)
    assert reduce_both(app(hand, *LIFT[0])) == (LIFT[1], 13)
    candidates = by_size()
    for task, winner, steps in [(("fgx", app("f", ("g", "x"))), B, 4),
                                (LIFT, PHI, 9), (PLUS, ADD, 9), (COMBINE, MERGE, 14)]:
        hits, stats = search(*task, steps)
        assert hits and {n for _, n in hits} == {steps}
        assert winner in {lower(t) for t, _ in hits}
        assert len(hits) == (2 if task == LIFT else 1)
        if task == LIFT:
            assert {t for t, _ in hits} == candidates
            renamed = ("K", "?", "S", "k")
            assert search(renamed, app("K", ("?", "k"), ("S", "k")), 9)[0] == hits
        for t, n in hits:
            assert reduce_both(app(lower(t), *task[0])) == (task[1], n)
        print("Inputs, minimum steps, optimizers, search:", task[0], steps, len(hits), stats)


if __name__ == "__main__":
    audit()
