"""Order prime atoms by threshold marks on squarefree products."""
from itertools import product
from clock_bit import abstract, app, T, F
from sk_engine import reduce_both
from fractions import Fraction
from math import isqrt, prod


def primes(start):
    p = start
    while True:
        if all(p%d for d in range(2, isqrt(p)+1)):
            yield p
        p += 1


def ratio(ps):
    return Fraction(prod(p+1 for p in ps), prod(ps))


def closest(k):
    best, win = Fraction(1), ()

    def visit(prefix, value, left):
        nonlocal best, win
        if value >= 2:
            return
        if value > best:
            best, win = value, prefix
        if not left:
            return
        for p in primes(prefix[-1]+1 if prefix else 2):
            a = Fraction(p+1, p)
            # Later factors contribute no more than a.
            if value*a**left <= best:
                break
            visit(prefix+(p,), value*a, left-1)

    visit((), Fraction(1), k)
    return best, win


def panel(p, q):
    """Three distinct witnesses. Used only to generate known-answer fixtures."""
    used = {p, q}
    for _ in range(3):
        support = []
        v = Fraction(1)
        for r in primes(2):
            b = v*Fraction(r+1, r)
            if r in used or b*(q+1) > 2*q:
                continue
            support.append(r)
            used.add(r)
            v = b
            if v*(p+1) > 2*p:
                yield tuple(support)
                break


VOTE = abstract("xy", app("x", app("y", F, T), F))
MAJ = abstract("abc", app("a", app("b", T, "c"), app("b", "c", F)))
PANEL = abstract("abcdef", app(MAJ, *(app(VOTE, a, b) for a, b in ("ab", "cd", "ef"))))


def build():
    from analyze import fmt
    rows = [(5, 7), (5, 11, 13), (5, 11, 17)]
    marks = [int(ratio(row+(p,)) > 2) for row in rows for p in (2, 3)]
    assert marks == [1, 0]*3
    return dict(term=fmt(PANEL).upper(), marks=marks, bases=list(map(prod, rows)))


def check():
    build()
    expected = [(), (2,), (2, 5), (2, 5, 11), (2, 5, 11, 59), (2, 5, 11, 61, 479)]
    for k, support in enumerate(expected):
        v, win = closest(k)
        assert win == support and ratio(win) == v
        # Cross-check the winning product using direct divisor sums.
        m = prod(win)
        assert Fraction(sum(d for d in range(1, m+1) if m % d == 0), m) == v
        print(k, win, v, v/(2-v))
    assert ratio((2, 5, 11, 59, 653)) < v < 2
    for p, q in [(2, 3), (3, 5), (5, 7), (47, 59)]:
        rows = list(panel(p, q))
        assert len(set(rows)) == 3
        assert len({prod(row)*r for row in rows for r in (p, q)}) == 6
        assert all(ratio(row+(p,)) > 2 >= ratio(row+(q,)) for row in rows)
        print(p, q, [len(row) for row in rows])
    costs = []
    for bits in product((0, 1), repeat=6):
        yes = sum(x > y for x, y in zip(bits[::2], bits[1::2])) >= 2
        result, cost = reduce_both(app(PANEL, *((F, T)[b] for b in bits)), 5000)
        assert result == (T if yes else F)
        costs.append(cost)
    print("SK cases, peak steps", len(costs), max(costs))


if __name__ == "__main__":
    check()
