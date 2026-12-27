"""Church representatives and exact free-symbol readouts in arbitrary SK contexts."""
import argparse
from collections import Counter
from itertools import product
from math import comb

from book_replay import BOOK, I, K, R, S, app, check
from check_synthesis import upper
from clock_bit import abstract, leaves
from equation_terms import atoms
from joint_groups import lower
from natural_numbers import NEXT, PLUS, TIMES, layers, numeral
from number_steps import H
from require_idempotence import refine
from sk_engine import BudgetExhausted, reduce_both, try_reduce

ZERO = K, I
LONG = NEXT, ZERO
ARGS = ("f", "x")


def natural(t):
    """Read only a literal f^n x, with f and x fresh and irreducible."""
    count = 0
    while isinstance(t, tuple) and t[0] == "f":
        t = t[1]
        count += 1
    return count if t == "x" else None


def exposed(t, budget):
    """Does weak-head reduction expose a free symbol, ignoring the arguments?"""
    stack = []
    steps = 0
    while True:
        while isinstance(t, tuple):
            t, arg = t
            stack.append(arg)
        if t not in (S, K):
            return True
        if len(stack) < (3 if t == S else 2):
            return False
        if steps == budget:
            raise BudgetExhausted(budget)
        x, y = stack.pop(), stack.pop()
        if t == S:
            z = stack.pop()
            stack.extend(((y, z), z))
        t = x
        steps += 1


def first_depth(t, names, budget):
    """For a certified open variable-tree action, the first exposed prefix."""
    for d in range(len(names) + 1):
        if exposed(app(t, *names[:d]), budget):
            return d
    raise ValueError("no exposed prefix")


def trees(alphabet, largest):
    """Retain proper subtrees only. Generate the largest level incrementally."""
    levels = [[], list(alphabet)]
    yield from alphabet
    for length in range(2, largest + 1):
        level = []
        for width in range(1, length):
            for t in product(levels[width], levels[length-width]):
                if length < largest:
                    level.append(t)
                yield t
        levels.append(level)


def number_census(size, budget=64):
    counts, groups = Counter(), Counter()
    witnesses = {}
    for t in trees((S, K), size):
        result = try_reduce(app(t, *ARGS), budget)
        if result.status == "unknown":
            counts["unknown"] += 1
            continue
        n = natural(result.value)
        if n is None:
            counts["other"] += 1
            continue
        d = first_depth(t, ARGS, result.steps)
        assert d == 2 or (d == n == 1)
        if d == 1:
            assert reduce_both((t, "f"), budget)[0] == "f"
        groups[n, d] += 1
        witnesses.setdefault((n, d), t)
        counts["numerals"] += 1
    assert sum(counts.values()) == sum(2**i * comb(2*i-2, i-1)//i for i in range(1, size+1))
    print("closed terms", sum(counts.values()), counts, "value/depth", sorted(groups.items()))
    print("first witnesses", sorted(witnesses.items())[:5])
    if size == 10 and budget == 64:
        assert counts == {"other": 4865690, "numerals": 952475, "unknown": 22641}
        assert groups == {(0, 2): 377727, (1, 1): 466498, (1, 2): 107867, (2, 2): 382, (3, 2): 1}
    return counts, groups


def replace(t, v):
    if t == "h":
        return v
    if isinstance(t, str):
        return t
    return replace(t[0], v), replace(t[1], v)


def context_census(size, budget=64):
    counts = Counter()
    first = {}
    for term in trees((S, K, "h"), size):
        a = replace(term, I)
        if a == term:
            continue
        b = replace(term, LONG)
        short, long = (try_reduce(app(t, *ARGS), budget) for t in (a, b))
        if short.status == "unknown" or long.status == "unknown":
            key = "unknown"
        else:
            x, y = natural(short.value), natural(long.value)
            assert y is None or x == y
            key = "neither" if x is None else "short only" if y is None else "same number"
        counts[key] += 1
        first.setdefault(key, term)
    assert sum(counts.values()) == sum((3**i-2**i)*comb(2*i-2,i-1)//i for i in range(1, size+1))
    assert first["short only"] == (K, "h")
    print("contexts", sum(counts.values()), counts, "shortest difference", first["short only"])
    if size == 7 and budget == 64:
        assert counts == {"neither": 225914, "same number": 59754,
                          "short only": 15967, "unknown": 1406}
    return counts


# The late representative starts from zero. The early one uses the same
# state transition as predecessor and a different, synthesized seed.
J = S, R
LATE = abstract("n", app("n", NEXT, ZERO))
SEED = app(S, app(S, (S, (S, S)), K), (K, ZERO))
EARLY = abstract("n", app("n", H, SEED, I))
ALL = abstract("cn", ("c", (LATE, "n")))
SOME = abstract("cn", ("c", (EARLY, "n")))
DELTA = app(S, I, I)
LOOP = app(S, (K, DELTA), (K, DELTA))
SUSPENDED = NEXT, app(S, (K, R), LOOP)


def search_seed():
    """Only count completed simultaneous successes. Preserve unresolved candidates."""
    constraints = ((I, ZERO), (NEXT, I))
    tests = [((upper(x),), upper(y)) for x, y in constraints]
    statuses = Counter()

    def replay(t):
        unresolved = False
        for x, goal in constraints:
            result = try_reduce((lower(t), x), 128)
            if result.status == "unknown":
                unresolved = True
            elif result.value != goal:
                statuses["refuted"] += 1
                return False
        statuses["unknown" if unresolved else "proved"] += 1
        return not unresolved

    found, stats = refine(tests, 11, replay, fuel=48)
    assert stats["complete"] == sum(statuses.values())
    assert statuses == {"refuted": 3917, "unknown": 4878, "proved": 1}
    assert list(map(lower, found)) == [SEED]
    print("seed search", stats, statuses, "leaves", leaves(SEED))


def canonical_examples():
    assert reduce_both(SUSPENDED, 0) == (SUSPENDED, 0)
    # A finite run gives only an unknown. The absence of a normal form
    # for this partial application is justified separately by a head path.
    assert try_reduce((SUSPENDED, "f"), 128).status == "unknown"
    assert reduce_both((SEED, "x"))[0] == app("x", (K, "x"), ZERO, ("x", ZERO))
    assert reduce_both((SEED, I))[0] == ZERO
    assert reduce_both((SEED, NEXT))[0] == I
    samples = [I, LONG, J, SUSPENDED]
    assert [first_depth(t, ARGS, 32) for t in samples] == [1, 2, 2, 2]
    for t in samples:
        assert reduce_both(app(t, *ARGS))[0] == layers(1)
        assert reduce_both((EARLY, t))[0] == I
        assert reduce_both((LATE, t))[0] == LONG
        # K looking at one input distinguishes early success from no pure answer.
        assert reduce_both(app(SOME, K, t, *ARGS))[0] == "x"
        assert reduce_both(app(ALL, K, t, *ARGS))[0] == app(S, (K, "x"), I)
        for operator in (SOME, ALL):
            assert reduce_both(app(operator, (PLUS, I), t, *ARGS))[0] == layers(2)
    slow = ZERO
    for n in range(33):
        for t in (numeral(n), slow):
            a = reduce_both((EARLY, t))[0]
            b = reduce_both((LATE, t))[0]
            assert (a, b) == (numeral(n), slow)
            assert first_depth(b, ARGS, 1000) == 2
            assert first_depth(a, ARGS, 1000) == (1 if n == 1 else 2)
        slow = NEXT, slow
    assert (leaves(EARLY), leaves(LATE)) == (44, 16)
    print("one read costs", [reduce_both(app(t, *ARGS))[1] for t in samples])


def choice_pairs():
    """Recover the six pairs from the earlier atlas without listing them here."""
    from choice_observer import build, terms

    bad = build(terms()["cases"])[-2]
    depths = []
    for pair in bad:
        a, b = map(lower, pair)
        for r in range(1, 5):
            names = "abcd"[:r]
            x, y = (reduce_both(app(t, *names))[0] for t in (a, b))
            if x == y and atoms(x) <= set(names):
                depths.append((first_depth(a, names, 128), first_depth(b, names, 128)))
                break
        else:
            raise AssertionError("missing shared open action")
    assert depths == [(1, 2), (3, 3), (3, 3), (4, 4), (2, 2), (2, 3)]
    print("choice pairs", depths)


def textbook():
    blocks = [(BOOK / lang / "reading-one.md").read_text(encoding="utf-8")
              .split("```text\n", 1)[1].split("\n```", 1)[0] for lang in ("zh", "en")]
    assert blocks[0] == blocks[1]
    print("textbook", check(blocks[0]))


def small():
    assert reduce_both(I, 0)[0] == I and reduce_both(LONG, 0)[0] == LONG
    assert reduce_both((I, "x"))[0] == "x"
    assert reduce_both((LONG, "x"))[0] == app(S, (K, "x"), I)
    for alt in (I, LONG):
        assert reduce_both(app(alt, *ARGS))[0] == layers(1)
        assert reduce_both(app(K, alt, *ARGS))[0] == reduce_both((alt, "x"))[0]
    print("open one", reduce_both((LONG, "x")))
    for n in range(13):
        for t in (numeral(n), (ZERO, (K, S)) if n == 1 else (I, numeral(n))):
            value, steps = reduce_both(app(t, *ARGS))
            assert value == layers(n)
            assert first_depth(t, ARGS, steps) == (1 if n == 1 else 2)
    for f, ans in ((PLUS, 2), (TIMES, 1)):
        for p, q in product((I, LONG), repeat=2):
            assert reduce_both(app(f, p, q, *ARGS))[0] == layers(ans)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    textbook()
    small()
    canonical_examples()
    if args.all:
        search_seed()
        choice_pairs()
    number_census(10 if args.all else 6)
    context_census(7 if args.all else 5)
