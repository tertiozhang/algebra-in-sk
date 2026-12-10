"""Invert sums over divisors. Separate exact returns from repeated cycles."""
from itertools import product
from math import lcm

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import I, K, NEXT, app, numeral
from number_divisibility import TEST
from number_steps import P, ZERO
from signed_quadratics import ADD, NEG, PAIR, read_pair


O = app(PAIR, ZERO, ZERO)
# A failed test discards f j before recursion. Only proper divisors force it.
take = app(TEST, "n", "j", (ADD, ("f", "j")), I)
STEP = abstract("nfgj", (take, ("g", (NEXT, "j"))))
BELOW = abstract("fn", app((P, "n"), app(STEP, "n", "f"), (K, O), I))
SUM = abstract("fn", app(ADD, ("f", "n"), app(BELOW, "f", "n")))
LOOP = abstract("hfn", app(ADD, ("f", "n"),
                           (NEG, app(BELOW, app("h", "h", "f"), "n"))))
EXACT = LOOP, LOOP

WORDS = abstract("qn", app(PAIR, ("n", "q"), ZERO))
CYCLE = abstract("amn", app(TEST, "n", "a", app(PAIR, "m", ZERO), O))
EITHER = abstract("abmn", app(TEST, "n", "a", app(PAIR, "m", ZERO),
                              app(CYCLE, "b", "m", "n")))


def build():
    terms = dict(total=SUM, exact=EXACT, words=WORDS, cycle=CYCLE, either=EITHER)
    return {name: fmt(t).upper() for name, t in terms.items()}


def value(t):
    a, b = read_pair(t)
    return a-b


def invert(row):
    exact = []
    for n, count in enumerate(row, 1):
        exact.append(count-sum(x for d, x in enumerate(exact, 1) if n % d == 0))
    return tuple(exact)


def antichains(ds):
    # Including d rules out every larger multiple of d.
    if not ds:
        yield ()
        return
    d, rest = ds[0], ds[1:]
    yield from antichains(rest)
    for tail in antichains([x for x in rest if x % d]):
        yield (d,) + tail


def patterns(m):
    ds = [d for d in range(1, m+1) if m % d == 0]
    for roots in antichains(ds):
        row = tuple(m if any(n % d == 0 for d in roots) else 0 for n in range(1, m+1))
        yield roots, row


def audit():
    # Independent small oracle. Only this check lists every two-valued prefix.
    count = 0
    for m in range(1, 13):
        slow = set()
        for row in product((0, m), repeat=m):
            if any(row[d-1] > row[n-1] for d in range(1, m+1) for n in range(2*d, m+1, d)):
                continue
            if all(x % n == 0 for n, x in enumerate(invert(row), 1)):
                slow.add(row)
        fast = dict(patterns(m))
        assert len(fast) == len(slow) and set(fast.values()) == slow
        for roots, row in fast.items():
            assert (min(invert(row)) >= 0) == (len(roots) <= 1)
        bad = [roots for roots in fast if len(roots) > 1]
        if m <= 6:
            assert bad == ([(2, 3)] if m == 6 else [])
        count += len(fast)
        print("height", m, "pass", len(fast), "impossible", len(bad))
    print(count, "antichains compared with 8190 prefixes")

    # The starting position matters. Only a word with no smaller return counts.
    words = cases = 0
    for q, limit in [(0, 4), (1, 6), (2, 6), (3, 4)]:
        f = (WORDS, numeral(q))
        for n in range(1, limit+1):
            b = numeral(n)
            primitive = sum(all(w[j:]+w[:j] != w for j in range(1, n))
                            for w in product(range(q), repeat=n))
            assert value(app(EXACT, f, b)) == primitive
            assert primitive % n == 0
            assert value(app(SUM, (EXACT, f), b)) == q**n
            words += q**n
            cases += 1
    print(cases, "color and length pairs,", words, "words")

    a, b, m = map(numeral, (2, 3, 6))
    p, q = app(CYCLE, a, m), app(CYCLE, b, m)
    either = app(EITHER, a, b, m)
    together = abstract("n", app(ADD, (p, "n"), (q, "n")))
    for f, row in [(p, (0,6,0,6,0,6)), (q, (0,0,6,0,0,6)),
                   (either, (0,6,6,6,0,6)), (together, (0,6,6,6,0,12))]:
        exact = invert(row)
        for n, x in enumerate(row, 1):
            j = numeral(n)
            assert value((f, j)) == x
            assert value(app(EXACT, f, j)) == exact[n-1]
            assert value(app(EXACT, (SUM, f), j)) == x
        print(row, "=>", exact)
    assert read_pair(app(EXACT, either, m)) == (6, 12)
    assert read_pair(app(EXACT, (WORDS, a), m)) == (68, 14)
    for u, v in product(range(1, 13), repeat=2):
        h = lcm(u, v)
        row = [h if n % u == 0 or n % v == 0 else 0 for n in range(1, h+1)]
        assert invert(row)[-1] == (h if u == v else 0 if h in (u, v) else -h)
    print("S/K leaves:", [leaves(t) for t in (STEP, BELOW, SUM, LOOP, EXACT, WORDS, CYCLE, EITHER)])


if __name__ == "__main__":
    audit()
