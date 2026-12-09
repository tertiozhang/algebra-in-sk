"""Directional copies of an unknown word in one associativity query."""
from collections import Counter
from itertools import combinations, product

from analyze import fmt
from copy_grid import check, compile_test, masks, plug
from quadratic_words import reduce_free as nf
from free_products import classify, inverse
from probe_grid import grid


def pair_word(u, v):
    # Test x (u^-1 v) x^-1 = v u^-1. Both sides have fixed net counts.
    return "x"+nf(inverse(u)+v)+"X"+nf(u+inverse(v))


def shorter(u, v):
    # Rotate an identity test, then absorb a final power of B or one 'a' in J.
    # Net counts are input-independent, so the added constant is the only
    # possible accepted value. No claim of global minimality.
    for s in (pair_word(u, v), pair_word(v, u)):
        for k in range(len(s)):
            t = s[k:] + s[:k]
            yield t.rstrip("Bb")
            if t.endswith("a"):
                yield t[:-1]


def build():
    pool = grid(4, 4)
    pairs = []
    for i, j in combinations(range(16), 2):
        if i//4 == j//4 or i%4 == j%4:
            continue
        u, v = pool[i], pool[j]
        candidates = set(shorter(u, v))
        pattern = min(candidates, key=lambda s: (len(s), s))
        assert pattern.count("x") == pattern.count("X") == 1
        assert masks(pattern, pool) == tuple(k in (i, j) for k in range(16))
        pairs.append(check(pattern, [i, j], pool))
    assert len(pairs) == 72
    small = grid(2, 2)
    diag = check(pairs[0]["pattern"], [0, 3], small)
    assert pairs[0]["yes"] == [0, 5]
    return dict(pairs=pairs, diagonal=diag,
                term=fmt(compile_test(diag["pattern"])).upper())


def positive_words(n):
    """Grow reduced constants only. A suffix can increase A-count up to its length."""
    def extend(s, height):
        remaining = n - len(s)
        if not -remaining <= height <= remaining + 1:
            return
        if "x" in s and height in (0, 1):
            yield s
        if remaining:
            for c in "ABabx":
                if not s.endswith(c.swapcase()):
                    yield from extend(s+c, height + (c in "Ax") - (c == "a"))
    return extend("", 0)


def possible(s, side):
    """Net B-count at each A-height is a linear function of the two coordinates."""
    h = 0
    fixed, starts = Counter(), Counter()
    for c in s:
        if c == "x":
            starts[h] += 1
            h += 1
        elif c in "Aa":
            h += 1 if c == "A" else -1
        else:
            fixed[h] += 1 if c == "B" else -1
    assert h in (0, 1)
    candidates = set(range(side*side))
    for k in fixed.keys() | starts.keys() | {a+1 for a in starts}:
        if h == 0 and k == 0:
            continue
        a, b, c = starts[k], starts[k-1], fixed[k]
        candidates = {i for i in candidates if a*(i//side) + b*(i%side) + c == 0}
        if not candidates:
            break
    return candidates


def audit():
    pool = grid(4, 4)
    counts = Counter()
    patterns = set()
    # Compare the prefix pruning with unpruned raw words, allowing adjacent inverse constants.
    short = {s for s in positive_words(5) if any(masks(s, pool))}
    for n in range(1, 6):
        for letters in product("ABabx", repeat=n):
            raw = "".join(letters)
            if "x" in raw and any(masks(raw, pool)):
                assert nf(raw) in short
    for s in positive_words(7):
        ids = possible(s, 4)
        yes = frozenset(i for i, x in enumerate(pool) if classify(plug(s, x)))
        assert yes <= ids
        if len(yes) > 1:
            assert len(yes) == 4
            assert len({i//4 for i in yes}) == 1 or len({i%4 for i in yes}) == 1
        counts[s.count("x")] += 1
        counts["survivors"] += len(ids)
        patterns.add(yes)
    assert [counts[i] for i in range(1, 5)] == [3877, 3825, 1190, 35]
    assert counts["survivors"] == 4304 and len(patterns) == 25
    print("Positive contexts by occurrences, cells surviving the linear filter", counts)
    print("Distinct masks", len(patterns), "of 25 possible")


if __name__ == "__main__":
    audit()
    out = build()
    print(len(out["pairs"]), "opposite pairs. Diagonal:", out["diagonal"])
