"""Read prime exponents of prefix-constrained shuffles from a diagram boundary."""
from collections import Counter
from functools import lru_cache
from math import factorial, prod

from analyze import fmt
from clock_bit import abstract
from core_hooks import hooks
from divisor_levels import SUB
from natural_numbers import I, K, NEXT, PLUS, TIMES, app, numeral
from number_division import DIV
from number_steps import ZERO
from partitions import CONS, NIL, number, partitions, reduce_both

# K = gap, K I = bead. At position i, walk i+d, i+2d, ... to count beads.
TAIL = abstract("w", app("w", ZERO, NIL))
jump = app("d", TAIL, "w")
visit = abstract("br", app("b", I, NEXT, app("g", "g", "d", jump)))
ray = abstract("gdw", app("w", visit, ZERO))
RAY = ray, ray
add = abstract("br", app("b", (PLUS, app(RAY, "d", jump)), I,
                         app("g", "g", "d", "r")))
scan = abstract("gdw", app("w", add, ZERO))
H = scan, scan
GAP = abstract("dw", app(SUB, app(DIV, app(H, I, "w"), "d", K), app(H, "d", "w")))
advance = abstract("pwgd", app(PLUS, app(GAP, "d", "w"),
                             ("g", app(TIMES, "p", "d"))))
EXP = abstract("pjw", app("j", app(advance, "p", "w"), (K, ZERO), "p"))


def boundary(rows):
    beads = {width + len(rows) - i - 1 for i, width in enumerate(rows)}
    return "".join("B" if i in beads else "." for i in range(max(beads, default=-1)+1))


def encode(w):
    t = NIL
    for ch in reversed(w):
        t = app(CONS, K if ch == "." else ZERO, t)
    return t


def read(t):
    out, steps = reduce_both(app(t, "f", "x"))
    return number(out), steps


@lru_cache(None)
def deals(rows):
    """Last draw can be removed from precisely the legal corners."""
    if not rows:
        return 1
    return sum(deals(tuple(v for v in rows[:i] + (x-1,) + rows[i+1:] if v))
               for i, x in enumerate(rows) if i+1 == len(rows) or x > rows[i+1])


def powers(p, n):
    d = p
    while d <= n:
        yield d
        d *= p


def valuation(x, p):
    assert x > 0
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def pairs(w, d):
    return sum(w[i] == "." and w[j] == "B" for i in range(len(w))
               for j in range(i+d, len(w), d))


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)


def audit():
    diagrams = valuations = descents = 0
    for n in range(23):
        odd = 0
        counts = Counter()
        for r in partitions(n):
            rows = r[::-1]
            w, lengths, f = boundary(rows), hooks(rows), deals(rows)
            assert f * prod(lengths.elements()) == factorial(n)
            odd += f % 2
            diagrams += 1
            loss = {}
            for d in range(1, n+1):
                h = pairs(w, d)
                assert h == sum(lengths[m] for m in range(d, n+1, d))
                loss[d] = n//d - h
                assert loss[d] >= 0
            for p in PRIMES:
                v = valuation(f, p)
                assert sum(loss[d] for d in powers(p, n)) == v
                valuations += 1
                if n < p:
                    continue
                top = max(powers(p, n))
                if n >= 2*top:
                    continue
                slides = [i for i in range(len(w)-top) if w[i]+w[i+top] == ".B"]
                assert len(slides) <= 1
                if slides:
                    i, = slides
                    core = w[:i]+"B"+w[i+1:i+top]+"."+w[i+top+1:]
                    small = tuple(reversed([core[:j].count(".") for j, a in enumerate(core)
                                            if a == "B" and "." in core[:j]]))
                    assert sum(small) == n-top and valuation(deals(small), p) == v
                    counts[p, small] += 1
                    descents += 1
                else:
                    assert v > 0
        assert odd == 1 << sum(j for j in range(n.bit_length()) if n & (1 << j))
        for p in PRIMES:
            top = max(powers(p, n), default=0)
            if n < 2*top:
                for r in partitions(n-top):
                    assert counts[p, r[::-1]] == top
        if n in (4, 8, 13):
            print("size", n, "odd shapes", odd, "binary descents", sum(
                c for (p, _), c in counts.items() if p == 2))
    print("diagrams, valuations, top slides", diagrams, valuations, descents)


SAMPLES = ((2, 2), (3, 1), (3, 2), (3, 2, 1), (4, 2, 2), (5, 1, 1, 1), (4, 3, 2, 1))


def build():
    return dict(terms={k: fmt(t).upper() for k, t in
                       dict(h=H, exp=EXP, cons=CONS, nil=NIL, bead=ZERO).items()},
                samples=[dict(rows=r, word=boundary(r), count=deals(r)) for r in SAMPLES])


def replay():
    costs = []
    for rows in [r[::-1] for n in range(8) for r in partitions(n)] + list(SAMPLES[4:]):
        n, w, f = sum(rows), encode(boundary(rows)), deals(rows)
        lengths = hooks(rows)
        for d in range(1, n+2):
            h, steps = read(app(H, numeral(d), w))
            assert h == sum(x % d == 0 for x in lengths.elements())
            costs.append(steps)
        for p in (2, 3, 5):
            j = len(list(powers(p, n)))
            v, steps = read(app(EXP, numeral(p), numeral(j), w))
            assert v == valuation(f, p)
            costs.append(steps)
    # A single layer can suggest the wrong parity.
    for d, expected in ((2, 0), (4, 1)):
        value, steps = read(app(GAP, numeral(d), encode("..BB")))
        assert value == expected
        costs.append(steps)
    print("SK observations, max steps", len(costs), max(costs))


if __name__ == "__main__":
    audit()
    replay()
