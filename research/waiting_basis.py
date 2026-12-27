"""Enumerate short laws of waiting applications and refute candidate bases."""
import argparse
from collections import Counter, defaultdict
from functools import cache
from itertools import product

from waiting_identities import (CONTRACTION, DISTRIBUTION, EXCHANGE, H, ID,
                                depths, leaves, rename, render, stack, t, y)

NAMES = "xyzt"

# Rows are left translations. These three idempotent magmas are also
# the witnesses for the general lower bound in waiting_identities.md.
PARITY = ((0, 1, 2), (0, 1, 2), (1, 0, 2))
ORDER = ((0, 1, 1, 3), (0, 1, 2, 3), (0, 1, 2, 3), (0, 2, 2, 3))
DEPTH = ((0, 0, 2), (0, 1, 2), (0, 1, 2))
LOWER = (PARITY, ORDER, DEPTH)
FILTERS = LOWER + (((0, 0), (1, 1)),)
FIFTH = ((0, 1, 1, 3, 4), (0, 1, 2, 3, 4), (0, 1, 2, 3, 4),
         (0, 1, 2, 3, 4), (0, 1, 3, 3, 4))


def label(word):
    return dict(zip(dict.fromkeys(word), NAMES))


def alphabet(n, k):
    for w in product(NAMES[:k], repeat=n):
        if len(set(w)) == k:
            yield "".join(w)


@cache
def trees(word):
    """All bracketings with this leaf sequence."""
    if len(word) == 1:
        return (word,)
    return tuple((u, v) for i in range(1, len(word))
                 for u in trees(word[:i]) for v in trees(word[i:]))


def laws(cost):
    """All nontrivial laws at this cost, up to renaming and reversing sides.

    A valid identity has the same support on the two sides. Put the shorter
    side first and introduce new variables from left to right on that side.
    When both sides are equally long keep the earlier canonical orientation.
    """
    if not 0 <= cost <= 7:
        raise ValueError("search uses up to four variables and seven applications")
    for i in range(2, (cost+2)//2+1):
        j = cost+2-i
        for k in range(2, i+1):
            index = defaultdict(list)
            for u in alphabet(i, k):
                if "".join(dict.fromkeys(u)) != NAMES[:k]:
                    continue
                for a in trees(u):
                    index[tuple(sorted(depths(a).items()))].append(a)
            for v in alphabet(j, k):
                for b in trees(v):
                    for a in index.get(tuple(sorted(depths(b).items())), ()):
                        if a == b:
                            continue
                        if i == j:
                            env = label(v)
                            other = rename(b, env), rename(a, env)
                            if render((a, b)) > render(other):
                                continue
                        yield a, b


def evaluate(term, table, env):
    if isinstance(term, str):
        return env[term]
    return table[evaluate(term[0], table, env)][evaluate(term[1], table, env)]


def counterexample(eq, table):
    a, b = eq
    names = sorted(set(leaves(a)) | set(leaves(b)))
    for values in product(range(len(table)), repeat=len(names)):
        env = dict(zip(names, values, strict=True))
        if evaluate(a, table, env) != evaluate(b, table, env):
            return env
    return None


def coverage(eqs, tables):
    """Bit i means that at least one law rejects table i."""
    return sum(1 << i for i, m in enumerate(tables)
               if any(counterexample(eq, m) is not None for eq in eqs))


def tight():
    """Independent enumeration using only the equality case of the lower bound."""
    def attach(sequence, i):
        return stack(*(v if j != i else (y, v) for j, v in enumerate(sequence)), t)

    for i in range(2):
        for word in ("zzx", "zxz", "zxx"):
            for j in range(3):
                a, b = attach("xz", i), attach(word, j)
                env = label(leaves(a))
                yield rename(a, env), rename(b, env)


def finalists():
    candidates = list(tight())
    assert len(set(candidates)) == len(candidates) == 18
    assert all(depths(a) == depths(b) for a, b in candidates)
    retained = [e for e in candidates if coverage((e,), FILTERS) == 15]
    assert len(retained) == 6
    return [e for e in retained if counterexample(e, FIFTH) is not None]


def search(limit):
    assert coverage((ID,), FILTERS + (FIFTH,)) == 0
    assert coverage((CONTRACTION, EXCHANGE, DISTRIBUTION), FILTERS + (FIFTH,)) == 31
    assert coverage((H,), FILTERS + (FIFTH,)) == 31
    counts, costs = Counter(), {0: 0}
    survivors = []
    for n in range(2, limit+1):
        for law in laws(n):
            counts[n] += 1
            mask = coverage((law,), LOWER)
            if n == 7 and mask == 7 and coverage((law,), FILTERS[3:]) == 1:
                survivors.append(law)
            if costs.get(mask, 99) <= n:
                continue
            for key, spent in list(costs.items()):
                costs[key | mask] = min(costs.get(key | mask, 99), spent + n)
    print("valid nontrivial multivariable laws by cost", counts)
    assert counts == {n: k for n, k in [(3, 5), (4, 38), (5, 337), (6, 2808), (7, 25420)]
                      if n <= limit}
    if limit == 7:
        assert costs[7] == 7 and len(survivors) == 6 and H in survivors
        for law in survivors:
            print(render(law), "still possible" if coverage((law,), (FIFTH,))
                  else "refuted by the five-element example")
        left = [e for e in survivors if counterexample(e, FIFTH) is not None]
        assert len(left) == 4 and set(left) == set(finalists())
    else:
        assert costs.get(7, 99) >= 7
    return survivors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    search(7 if args.all else 5)
