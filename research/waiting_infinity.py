"""Smallest closed SK terms that never expose a free input, at any arity."""
import argparse
from collections import Counter
from math import comb

from action_laws import spine
from analyze import next_sk
from book_replay import I, K, S, app
from clock_bit import leaves
from joint_groups import forms, lower
from number_contexts import DELTA, exposed, trees
from sk_engine import reduce_both

M = app(S, S, K)
P = M, (K, M)
Q = M, (S, M)
STILL = app(S, (K, M), (K, (K, M)))
GROW = app(S, (S, M), (K, (S, M)))

# The first fresh argument may remain inside a template.
A = app(S, K, "a")
L = app(S, M, "a")
O = S, A
V = O, O
R = app(S, O, O)
C = app(S, (S, I), I)

# The note proves each of these families closed under a continued
# head demand. The executable part certifies entry into the families.
SEEDS = {P: "P", STILL: "P", Q: "Q", GROW: "Q",
         (L, (K, L)): "LK", (L, (S, L)): "LS",
         (V, V): "VV", (V, R): "VR", (DELTA, DELTA): "DD", (C, C): "CC"}


def exposure(t, limit):
    """Number of fresh arguments first needed, or None at the step cutoff."""
    args = []
    supplied = 0
    for n in range(limit+1):
        while isinstance(t, tuple):
            t, child = t
            args.append(child)
        if isinstance(t, int):
            return supplied
        assert t in (S, K)
        if n == limit:
            break
        while len(args) < (2 if t == K else 3):
            args.insert(0, supplied)
            supplied += 1
        if t == K:
            t = args.pop()
            args.pop()
        else:
            t, y, z = args.pop(), args.pop(), args.pop()
            args.extend(((y, z), z))
    return None


def simplify(t):
    """Find one K contraction or start returning the argument of S K u."""
    if not isinstance(t, tuple):
        return None
    f, x = t
    if isinstance(f, tuple):
        if f[0] == K:
            return f[1]
        if f[0] == (S, K):
            return (K, x), (f[1], x)
    u = simplify(f)
    if u is not None:
        return u, x
    u = simplify(x)
    return None if u is None else (f, u)


def entry(t):
    """Supply at most three additional fresh letters and reach a proved prefix."""
    for arity in range(4):
        v = app(t, *"abc"[:arity])
        for steps in range(64):
            p = v
            while isinstance(p, tuple):
                if p in SEEDS:
                    return SEEDS[p], arity, steps
                p = p[0]
            u = simplify(v)
            if u is None:
                h, args = spine(v)
                if h not in (S, K) or len(args) < (2 if h == K else 3):
                    break
                u = next(next_sk(v))
            assert u in next_sk(v)
            v = u
    raise AssertionError("unresolved term")


def raw(n):
    return sum(2**r * comb(2*r-2, r-1)//r for r in range(1, n+1))


def normal_counts(n):
    counts = [0, 2]
    for r in range(2, n+1):
        counts.append(2*counts[r-1] + sum(counts[i]*counts[r-1-i] for i in range(1, r-1)))
    return sum(counts)


def census(normal):
    largest = 10 if normal else 7
    all_terms = ([lower(u) for u in forms(largest)] if normal
                 else list(trees((S, K), largest)))
    size = normal_counts if normal else raw
    assert len(set(all_terms)) == len(all_terms) == size(largest)
    hits = Counter()
    first = Counter()
    absorbed = []
    for t in all_terms:
        assert leaves(t) <= largest
        if normal:
            assert next(next_sk(t), None) is None
        d = exposure(t, 128)
        if d is None:
            family, used, steps = entry(t)
            assert leaves(t) == largest and used <= 3
            hits[family, used] += 1
            # Every finalist normalizes when given no arguments. At four
            # arguments the note proves nonnormalization outside the P family.
            nf = reduce_both(t, 128)[0]
            if family == "P":
                assert reduce_both(app(t, *"abcd"), 128)[0] == STILL
                if nf == STILL:
                    absorbed.append(t)
        else:
            first[d] += 1
            probes = tuple(f"p{i}" for i in range(d))
            assert exposed(app(t, *probes), 128)
            assert not exposed(app(t, *probes[:-1]), 128)
    assert sum(hits.values()) == (18 if normal else 5)
    assert absorbed == [STILL if normal else P]
    print("normal" if normal else "raw", "shorter", size(largest-1), "all", len(all_terms),
          "first depths", sorted(first.items()), "non-exposing", hits)


def reaches(t, target, bound):
    """Look for a nonempty path. Only the actual SK rule instances are tried."""
    seen = level = {t}
    for i in range(1, bound+1):
        following = {u for v in level for u in next_sk(v)}
        if target in following:
            return i
        level = following - seen
        seen.update(level)
    raise AssertionError("missing advertised finite reduction")


def equations():
    assert reduce_both(app(M, "x", "y"))[0] == app("x", "y", "x")
    assert reduce_both(P) == (STILL, 1) and reduce_both(Q) == (GROW, 1)
    assert reduce_both((STILL, "a")) == (STILL, 5)
    for t in P, STILL:
        assert reaches((t, "x"), t, 4) == 4
    for t in Q, GROW:
        assert reaches((t, "x"), (t, ("x", (S, M))), 4) == 4
    lk, ls = (L, (K, L)), (L, (S, L))
    assert reaches(lk, lk, 5) == 5
    assert reaches(ls, (ls, (("a", (S, L)), (S, L))), 5) == 5
    assert reduce_both(app(L, "x"))[0] == app("x", ("a", "x"), "x")
    assert reduce_both(app(O, "p", "q"))[0] == ("q", ("p", "q"))
    assert reduce_both((DELTA, "x"))[0] == ("x", "x")
    assert reduce_both((C, "x"))[0] == ("x", ("x", "x"))
    assert reduce_both(app(P, *("x",)*10))[0] == STILL
    print("M, P, normal P", [leaves(t) for t in (M, P, STILL)],
          "normal P one argument", reduce_both((STILL, "x"))[1], "steps")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    equations()
    census(False)
    if args.all:
        census(True)
