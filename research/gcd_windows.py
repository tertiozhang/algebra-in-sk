"""Reconstruct the starts of a consecutive gcd table. See gcd_windows.md."""
from itertools import combinations, product
from math import gcd, lcm, prod

from clock_meet import MEET, clock, observe
from natural_numbers import app, numeral
from partitions import number, reduce_both
from strong_divisibility import GCD


def powers(n):
    # n is the greatest distance, not the number of cards.
    for p in range(2, n+1):
        if any(p % r == 0 for r in range(2, p)):
            continue
        q = p
        while q*p <= n:
            q *= p
        yield q, q//p


def table(n, x):
    return {(i, j): gcd(x+i, x+j) for i, j in combinations(range(n+1), 2)}


def combine(rows):
    # Each row is a modulus with alternatives. Empty product gives 0 mod 1.
    period = prod(q for q, _ in rows)
    pieces = []
    for q, options in rows:
        other = period//q
        c = other*pow(other, -1, q)
        pieces.append([c*a for a in options])
    for values in product(*pieces):
        yield sum(values) % period


def recover(n, edges):
    """Return independent residue lists, or None for an inconsistent table."""
    if n < 0 or set(edges) != set(combinations(range(n+1), 2)):
        raise ValueError("Expected all unordered pairs in increasing order")
    rows = []
    for q, parent in powers(n):
        def hit(d):
            return next((i for i in range(n+1-d) if edges[i, i+d] == d), None)

        i = hit(q)
        if i is not None:
            phases = [i % q]
        else:
            j = hit(parent)
            if j is None:
                return None
            phases = [a for a in range(n+1-q, q) if (a-j) % parent == 0]
        if not phases:
            return None
        rows.append((q, [(-a) % q for a in phases]))
    # Every combination produces the same table. Test one before expanding.
    return rows if table(n, next(combine(rows))) == edges else None


def count(n, shifts=0):
    return prod(min(q, n+1-q+shifts+r) for q, r in powers(n))


def audit():
    phases = outputs = 0
    for n in range(11):
        period = lcm(*range(1, n+1))
        groups = {}
        for x in range(1, period+1):
            groups.setdefault(tuple(table(n, x).items()), set()).add(x % period)
        assert len(groups) == count(n)
        # Refine each class with the next output, keeping the window width fixed.
        ids = [0]*period
        for label, group in enumerate(groups.values()):
            for phase in group:
                ids[phase] = label
        traces = ids[:]
        for shifts in range(1, n+1):
            pairs = [(a, ids[(i+shifts) % period]) for i, a in enumerate(traces)]
            assert len(set(pairs)) == count(n, shifts)
            labels = {key: i for i, key in enumerate(set(pairs))}
            traces = [labels[key] for key in pairs]
        assert len(set(traces)) == period
        for key, expected in groups.items():
            rows = recover(n, dict(key))
            assert rows is not None and set(combine(rows)) == expected
        print("Cards", n+1, "period", period, "tables", len(groups))
        phases += period
        outputs += len(groups)
    print("Phases", phases, "tables", outputs)
    n = 5
    keys = list(combinations(range(n+1), 2))
    choices = [[a for a in range(1, j-i+1) if (j-i) % a == 0] for i, j in keys]
    exact = {tuple(table(n, x).values()) for x in range(1, 61)}
    for vals in product(*choices):
        assert (recover(n, dict(zip(keys, vals))) is not None) == (vals in exact)
    print("Distance-compatible six-card tables", prod(map(len, choices)), "valid", len(exact))


def obstructions():
    for p in (2, 3, 5, 7, 11, 13):
        n = 2*p-1
        other = lcm(*range(1, n+1))//p
        impossible = table(n, 1)
        impossible[p-1, 2*p-1] = 1
        assert recover(n, impossible) is None
        for i in range(p):
            x = 1 + other*((-1-i)*pow(other, -1, p) % p)
            actual = table(n, x)
            assert [e for e in actual if actual[e] != impossible[e]] == [(i, i+p)]


def replay():
    rows = recover(6, table(6, 1))
    assert rows == [(4, [1]), (3, [1]), (5, [3, 2, 1])]
    assert observe(app(MEET, clock(1, 4), clock(1, 3))) == (1, 12)
    starts = [observe(app(MEET, clock(1, 12), clock(a, 5))) for a in (1, 2, 3)]
    assert starts == [(1, 60), (37, 60), (13, 60)]
    peak = calls = 0
    for x, _ in starts:
        for (i, j), expected in table(6, 1).items():
            out, steps = reduce_both(app(GCD, numeral(x+i), numeral(x+j), "f", "x"), 500000)
            assert number(out) == expected
            calls += 1
            peak = max(peak, steps)
    print("SK clocks", starts, "gcd calls", calls, "peak gcd steps", peak)


if __name__ == "__main__":
    audit()
    obstructions()
    replay()
