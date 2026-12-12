"""Which subsets of 1² through k² can make x? Synthesize three executable labels."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from consecutive_runs import PAIR
from forward_steps import RIGHT, TAIL
from natural_numbers import K, S, app, numeral
from partitions import reduce_both
from transfer.terms import forms, observe, show, size


def total(k):
    return k*(k+1)*(2*k+1)//6


def sums(limit):
    rows = [{0}]
    for k in range(1, limit+1):
        old = rows[-1]
        rows.append(old | {x+k*k for x in old})
    return rows


def discover(rows):
    # Find a central interval long enough to overlap or touch its next translate.
    for k, row in enumerate(rows[1:], 1):
        last = max(set(range(total(k)//2+1)) - row, default=-1)
        if total(k) - 2*last - 1 >= (k+1)**2:
            break
    else:
        raise ValueError("no base interval in these rows")
    # Even after the interval is found, a small gap might still get filled.
    stop = isqrt(last)
    assert stop < len(rows)
    gaps = set(range(last+1)) - rows[stop]
    assert gaps.isdisjoint(row) and set(range(last+1)) - gaps <= row
    extra = set()
    for j, reachable in enumerate(rows[:k+1]):
        t = total(j)
        for x in range(t//2+1):
            if x not in reachable and x not in gaps and t-x not in gaps:
                extra.add((x, t-x))
    return k, gaps, extra


def triangles(rows):
    """Different answers with a fixed left input force different right labels."""
    edges = {}
    for j, row in enumerate(rows):
        for i in range(j):
            for x in range(total(i)+1):
                if x not in rows[i] and x in row:
                    edges.setdefault(total(i)-x, {})[total(j)-x] = x
    for a, neighbours in edges.items():
        for b, c in combinations(sorted(neighbours), 2):
            if c in edges.get(b, {}):
                yield (a, b, c), (neighbours[b], neighbours[c], edges[b][c])


BASE, GAPS, EXTRA = discover(sums(11))
TWINS = {x for pair in EXTRA for x in pair}


def kind(x):
    return 2 if x in GAPS else 1 if x in TWINS else 0


def fits(x, d):
    """Precondition: x,d >= 0 and x+d is the sum of the first k squares."""
    return kind(x) + kind(d) < 2


def witness(k, x):
    if not 0 <= x <= total(k) or not fits(x, total(k)-x):
        return None
    result = []
    for j in range(k, 0, -1):
        d = total(j-1) - x
        if d < 0 or not fits(x, d):
            result.append(j)
            x -= j*j
    assert x == 0
    return tuple(result)


def synthesize():
    """Search p q t yes no. Keep unknown observations apart from contradictions."""
    labels = forms(5)
    stats = Counter()
    solutions = []

    @cache
    def test(p, q, t):
        result = observe(t, p, q, 82) if t == identity else observe(p, q, t, 80)
        stats[result] += 1
        return result

    def both(p, q, t, want):
        return test(p, q, t) == want and test(q, p, t) == want

    # I p q tests bare application p q with two extra steps.
    identity = (("S", "K"), "K")
    for t in [identity, *forms(2)]:
        positive = [a for a in labels if test(a, a, t) == "1"]
        negative = [a for a in labels if test(a, a, t) == "0"]
        for a in positive:
            twins = [p for p in negative if both(a, p, t, "1")]
            gaps = [g for g in negative if both(a, g, t, "0")]
            for p, g in product(twins, gaps):
                if both(p, g, t, "0"):
                    solutions.append((a, p, g, t))
    return sorted(solutions, key=lambda row: sum(map(size, row))), stats



# The smallest of the verified triples. The two variables in the readout
# remain arbitrary, so each test checks a selector, not just one numeral.
PLAIN = app(S, S, (K, (K, K)))
TWIN = app(S, S, RIGHT)
GAP = K, (K, RIGHT)
LABELS = PLAIN, TWIN, GAP
REPEAT = abstract("gh", app("h", PLAIN, ("g", "g")))
MARKS = REPEAT, REPEAT
for index in range(max(GAPS | TWINS), -1, -1):
    MARKS = app(PAIR, LABELS[kind(index)], MARKS)
TAG = abstract("n", app("n", TAIL, MARKS, K))
MEET = abstract("pq", app("p", "q", RIGHT))
FITS = abstract("xd", app(MEET, (TAG, "x"), (TAG, "d")))


def build():
    return {name: fmt(term).upper() for name, term in
            dict(plain=PLAIN, twin=TWIN, gap=GAP, tag=TAG, meet=MEET).items()}


PROBES = ((97, 107), (97, 188), (278, 7), (278, 107), (197, 7), (197, 188))


def audit():
    rows = sums(20)
    assert BASE == 10 and len(GAPS) == 31 and max(GAPS) == 128
    assert EXTRA == {(97, 107)} and not {194, 214} & {total(k) for k in range(11)}
    assert list(triangles(rows[:11])) == [((7, 107, 188), (278, 197, 97))]
    for k, row in enumerate(rows[:12]):
        # Independent enumeration only on the short prefix used in the proof.
        squares = [i*i for i in range(1, k+1)]
        assert row == {sum(c) for j in range(k+1) for c in combinations(squares, j)}
    checked = 0
    for k, row in enumerate(rows):
        if k >= 9:
            assert len(row) == total(k)-61
        for x in range(total(k)+1):
            roots = witness(k, x)
            assert (roots is not None) == (x in row)
            if roots is not None:
                assert len(roots) == len(set(roots))
                assert all(1 <= r <= k for r in roots) and sum(r*r for r in roots) == x
            checked += 1
    print("checked splits", checked, "gaps", sorted(GAPS), "extra", EXTRA)

    solutions, stats = synthesize()
    assert len(solutions) == 3
    assert tuple(map(show, solutions[0])) == tuple(fmt(t).upper().replace(" ", "")
                                                   for t in (*LABELS, RIGHT))
    print("verified triples", len(solutions), "head tests", sum(stats.values()), stats)
    print("tag leaves", leaves(TAG), "meet leaves", leaves(MEET))
    costs = []
    for i, j in product(range(3), repeat=2):
        val, steps = reduce_both(app(MEET, LABELS[i], LABELS[j], "yes", "no"))
        assert val == ("yes" if i+j < 2 else "no")
        costs.append(steps)
    print("nine selector costs", costs)
    for n in range(131):
        val, steps = reduce_both((TAG, numeral(n)))
        assert val == LABELS[kind(n)]
    for x, d in PROBES:
        k, = [j for j in range(11) if total(j) == x+d]
        val, steps = reduce_both(app(FITS, numeral(x), numeral(d), "yes", "no"))
        assert val == ("yes" if x in rows[k] else "no")
        print(k, x, d, val, steps, witness(k, x))


if __name__ == "__main__":
    audit()
