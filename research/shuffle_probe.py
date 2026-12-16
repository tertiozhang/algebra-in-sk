"""Leading shuffle coefficients as multiplicity probes for Lyndon factors."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, factorial

from analyze import fmt
from clock_bit import abstract, leaves
from colex_faces import BIN
from lyndon import ACT, CONS, LT, NIL, T, F, check as read_stack, lyndon, split, word, words
from natural_numbers import I, K, NEXT, PLUS, TIMES, TWO, app, layers, numeral
from number_division import DIV
from number_steps import ZERO
from sk_engine import reduce_both

# Read the multiplicity of a given Lyndon word in a decreasing list.
tail = app("g", "g", "l", "t")
visit = abstract("vt", app(LT, "v", "l", ZERO,
                           app(LT, "l", "v", tail, (NEXT, tail))))
scan = abstract("glr", app("r", ZERO, visit))
MULT = abstract("lw", app(scan, scan, "l", app(ACT, "w", NIL)))
WAYS = abstract("mr", app(BIN, app(PLUS, "m", "r"), "r"))
PROBE = abstract("lw", (WAYS, app(MULT, "l", "w")))

NOT = abstract("b", app("b", F, T))
# This shortcut is promised only at r = 1, 2, 4, ... .
FAST = abstract("lwr", app(DIV, app(MULT, "l", "w"), "r", K, NOT, T))
ODD = abstract("qr", app("q", "r", NOT, F))
DOUBLE = abstract("n", app(TIMES, "n", TWO))
digit = abstract("qgr", app("q", "r", I, NEXT, (DOUBLE, ("g", (DOUBLE, "r")))))
RECOVER = abstract("hq", app("h", (digit, "q"), (K, ZERO), I))


def check(t, n):
    result, steps = reduce_both(app(t, "f", "x"), 500000)
    assert result == layers(n)
    return steps


# Merge descending Lyndon lists to return the greatest shuffle, still factored.
take_left = app(CONS, "u", app("g", "g", "a", app(CONS, "v", "b")))
take_right = app(CONS, "v", app("g", "g", app(CONS, "u", "a"), "b"))
compare = abstract("vb", app(LT, "u", "v", take_right, take_left))
head = abstract("ua", app("y", app(CONS, "u", "a"), compare))
merge = abstract("gxy", app("x", "y", head))
WIN = abstract("uv", app(merge, merge, app(ACT, "u", NIL), app(ACT, "v", NIL)))
POWER = abstract("lr", app(TIMES, "r", "l"))


def formula(packets):
    """Add each packet's factors to the accumulated multiplicities."""
    counts = Counter()
    ways = 1
    for w in packets:
        for l, r in Counter(split(w)).items():
            counts[l] += r
            ways *= comb(counts[l], r)
    return tuple(sorted(counts.elements(), reverse=True)), ways


@lru_cache(None)
def best(packets):
    """Independent oracle on letters only. Track ties between source labels."""
    high, ways = "", 1
    for i, w in enumerate(packets):
        if not w:
            continue
        rest = packets[:i] + (w[1:],) + packets[i+1:]
        suffix, n = best(rest)
        trial = w[0] + suffix
        if trial > high:
            high, ways = trial, n
        elif trial == high:
            ways += n
    return high, ways


# Words for the atlas. The multiplicity is deliberately not supplied.
SAMPLES = [("KKS", "KS"), ("SKKS", "KKS")] + [
    ("S" + "KS"*i + "K", "KS") for i in range(8)
]


def audit():
    # All triples, including empty packets and ties. Source order is labelled.
    pool = list(words(4))
    for packets in product(pool, repeat=3):
        parts, n = formula(packets)
        assert ("".join(parts), n) == best(packets)
    assert best(("SK", "KS")) == ("SKSK", 1)
    assert best(("KS",)*4) == ("KS"*4, factorial(4))
    assert best(("KS"*2, "KS"*2)) == ("KS"*4, 6)
    print("packet triples", len(pool)**3, "memo states", best.cache_info().currsize)

    queries = 0
    for p in (2, 3, 5, 7):
        for j in range(4):
            r = p**j
            for m in range(256):
                assert (comb(m+r, r)-1) % p == m//r % p
                queries += 1
            assert all(comb(r+b, b) % p == 1 for b in range(r))
    print("prime digit checks", queries)


def replay():
    costs = []
    for x, y in product(words(2), repeat=2):
        parts, _ = formula((x, y))
        costs.append(read_stack(app(WIN, word(x), word(y)), parts))
    for w, l in SAMPLES:
        assert lyndon(l)
        m = split(w).count(l)
        packet, factor = word(w), word(l)
        probe = app(PROBE, factor, packet)
        fast = app(FAST, factor, packet)
        for r in (1, 2, 4):
            parts, n = formula((w, l*r))
            assert ("".join(parts), n) == best((w, l*r))
            copies = numeral(r)
            costs.append(read_stack(app(WIN, packet, app(POWER, factor, copies)), parts))
            costs.append(check((probe, copies), n))
        for q in ((ODD, probe), fast):
            costs.append(check(app(RECOVER, numeral(3), q), m % 8))

    # Eight and zero give the same three parity answers. Retry the exact path
    # above the initial budget, without treating exhaustion as a failed law.
    args = word("KS"), word("S" + "KS"*8 + "K")
    exact = ODD, app(PROBE, *args)
    via, cost = reduce_both(app(RECOVER, numeral(3), exact, "f", "x"),
                            500000, max_budget=1000000)
    assert via == layers(0)
    quick = check(app(RECOVER, numeral(3), app(FAST, *args)), 0)
    print("m=8 exact and shortcut", cost, quick)
    # Outside the promise: C(1+3,3) is even but floor(1/3) is even too.
    l = word("K")
    for term, goal in (((ODD, app(PROBE, l, l)), "y"), (app(FAST, l, l), "x")):
        assert reduce_both(app(term, numeral(3), "x", "y"))[0] == goal
    print("regular observations", len(costs), "max", max(costs),
          "RECOVER leaves", leaves(RECOVER))


def build():
    terms = dict(win=WIN, power=POWER, probe=PROBE, odd=ODD, fast=FAST, recover=RECOVER)
    return dict(terms={k: fmt(t).upper() for k, t in terms.items()}, samples=SAMPLES)


if __name__ == "__main__":
    audit()
    replay()
