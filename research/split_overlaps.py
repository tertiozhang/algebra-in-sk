"""Recover anonymous prime-power membership patterns from adaptive overlaps."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

from analyze import fmt
from clock_bit import abstract, app, leaves
from lamp_matching import ALL, listing, row
from natural_numbers import NEXT, numeral
from observable_states import selector
from partitions import number, reduce_both

# One closed reader for any list of row selectors and any list of columns.
ADD_HIT = abstract("qxn", app(ALL, "q", "x", (NEXT, "n"), "n"))
COUNT = abstract("ql", app("l", (ADD_HIT, "q"), numeral(0)))
EVEN = ("000", "011", "101", "110")
ODD = ("111", "100", "010", "001")
THREE = ("000", "011", "101")
SAMPLES = (THREE, EVEN, ODD)
LIMIT = 50000


def hit(word, q):
    return all(word[i] == "1" for i in q)


def count(words, q):
    return sum(hit(w, q) for w in words)


def deck(words):
    return listing([row(tuple(c == "1" for c in w)) for w in words])


@cache
def query(m, q):
    return listing([selector(m, i) for i in q])


def read(cards, m, q):
    term = app(COUNT, query(m, q), cards, "f", "x")
    out, steps = reduce_both(term, LIMIT)
    return number(out), steps


def solve(support, ask):
    """Invert a square system of overlaps on the given distinct prefixes."""
    if not support:
        return {}
    if len(support) == 1:
        return {next(iter(support)): ask(())}
    # Pick the last varying coordinate. Constant suffixes provide no split.
    k = next(i for i in reversed(range(len(next(iter(support)))))
             if len({w[i] for w in support}) > 1)
    zero = {w[:k] for w in support if w[k] == "0"}
    one = {w[:k] for w in support if w[k] == "1"}
    total = solve(zero | one, ask)
    only = one - zero

    def residual(q):
        known = sum(total[w] for w in only if hit(w, q))
        return ask(q + (k,)) - known

    right = solve(zero & one, residual)
    right.update({w: total[w] for w in only})
    return {w: right[w[:k]] if w[k] == "1" else total[w[:k]] - right.get(w[:k], 0)
            for w in support}


def recover(m, size, ask):
    """The solver sees only the number of splits, total and requested counts."""
    known = {"": size} if size else {}
    for i in range(m):
        left = solve(set(known), lambda q: ask(q + (i,)))
        after = {}
        for w, n in known.items():
            k = left[w]
            if not 0 <= k <= n:
                raise ValueError("inconsistent count")
            if k:
                after[w+"1"] = k
            if n-k:
                after[w+"0"] = n-k
        known = after
    return known


def run(words, m, sk=False):
    asked = {}
    peak = 0
    if sk:
        cards = deck(words)

    def ask(q):
        nonlocal peak
        assert q not in asked and tuple(sorted(set(q))) == q
        n = count(words, q)
        if sk:
            v, cost = read(cards, m, q)
            assert v == n
            peak = max(peak, cost)
            n = v
        asked[q] = n
        return n

    result = recover(m, len(words), ask)
    assert result == Counter(words)
    assert len(asked) == sum(len({w[:i] for w in words}) for i in range(m))
    assert max(map(len, asked), default=0) <= min(m, len(result).bit_length())
    return asked, peak


def menus(m, k):
    return [q for d in range(1, k+1) for q in combinations(range(m), d)]


def parity(m, q, odd):
    return tuple("".join(str(int(i in active)) for i in range(m))
                 for d in range(odd, len(q)+1, 2) for active in combinations(q, d))


def terms():
    def sk(t):
        return fmt(t).upper()
    return dict(reader=sk(COUNT), lists=[sk(deck(w)) for w in SAMPLES],
                words=SAMPLES, queries=[dict(q=q, term=sk(query(3, q))) for q in menus(3, 3)],
                paths=[list(run(w, 3)[0]) for w in SAMPLES])


def verify():
    total = peak = 0
    # Include repetitions, empty columns and duplicates of whole splits.
    for m in range(1, 5):
        universe = ["".join(w) for w in product("01", repeat=m)]
        for size in range(5):
            for words in combinations_with_replacement(universe, size):
                _, cost = run(words, m, sk=(m <= 3))
                peak = max(peak, cost)
                total += 1
    print("multisets", total, "SK leaves", leaves(COUNT), "small peak", peak)
    for words in SAMPLES:
        divisors = [prod(p for p, w in zip((2, 3, 5, 7), words) if w[i]=="1") for i in range(3)]
        print("left divisors", divisors, "adaptive", run(words, 3)[0])
    for q in menus(6, 4):
        a, b = parity(6, q, 0), parity(6, q, 1)
        assert len(a) == len(b) == 2**(len(q)-1)
        pad = ("0"*6,)*(8-len(a))
        a, b = a + pad, b + pad
        assert [t for t in menus(6, 6) if count(a, t) != count(b, t)] == [q]
    # 32 distinct, balanced splits of eight blocks. The first three separate them.
    first = [(4,5,6,7), (2,3,6,7), (1,3,5,7)]
    splits = first + [c for c in combinations(range(8), 4) if c not in first][:29]
    words = tuple("".join("1" if j in c else "0" for c in splits) for j in range(8))
    asked, cost = run(words, 32, sk=True)
    fixed = sum(comb(32, d) for d in range(1, 5))
    print("32 splits", len(asked), "order", max(map(len, asked)), "fixed", fixed, "peak", cost)
    assert (len(asked), max(map(len, asked)), fixed) == (239, 4, 41448)


if __name__ == "__main__":
    verify()
