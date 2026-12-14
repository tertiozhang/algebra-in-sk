"""Products that are cubes. Count by residual sums and compile minimum cases."""
from itertools import combinations_with_replacement, product
from math import prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import K, I, B, PLUS, app, numeral
from number_remainder import ZERO
from partitions import number, reduce_both


def rank(cols):
    """Column rank over F_3."""
    basis = {}
    for col in cols:
        for i in range(len(col)):
            a = col[i]
            if not a:
                continue
            if i not in basis:
                basis[i] = tuple(a*y % 3 for y in col)  # 2 is its own inverse.
                break
            col = tuple((y-a*z) % 3 for y, z in zip(col, basis[i]))
    return len(basis)


def solve(cols):
    """Nonempty input. Count includes the empty selection. Keep least prefix witnesses."""
    origin = (0,)*len(cols[0])
    counts, first = {origin: 1}, {origin: 0}
    hits = []
    for i, col in enumerate(cols):
        opposite = tuple(-x % 3 for x in col)
        if opposite in first:
            hits.append(first[opposite] | (1 << i))
        nxt = counts.copy()
        for s, c in counts.items():
            t = tuple((x+y) % 3 for x, y in zip(s, col))
            nxt[t] = nxt.get(t, 0) + c
            # At this step all new masks exceed every previous one.
            # Translation by the column is injective on the old states.
            first.setdefault(t, first[s] | (1 << i))
        counts = nxt
    r = rank(cols)
    n, total = len(cols), counts[origin]
    if n < 2*r or total != 2**(n-2*r):
        return r, total, None
    # Only at equality can the least witnesses be used as independent switches.
    assert len(hits) == n-2*r
    used = 0
    for mask in hits:
        assert mask.bit_count() % 2 and not used & mask
        used |= mask
    return r, total, hits


def cube(n):
    """Exact check on the product itself, independent of its factorization."""
    lo, hi = 0, 1
    while hi**3 < n:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**3 < n:
            lo = mid
        else:
            hi = mid
    return hi**3 == n


def coordinates(x):
    """The displayed examples only need 2 and 3 after removing cube factors."""
    exps = []
    assert x >= 1
    for p in (2, 3):
        e = 0
        while x % p == 0:
            e += 1
            x //= p
        exps.append(e % 3)
    assert cube(x)
    return tuple(exps)


HOME = abstract("abc", "a")
TURN = abstract("uabc", app("u", "b", "c", "a"))
X = abstract("fxy", app("f", (TURN, "x"), "y"))
Y = abstract("fxy", app("f", "x", (TURN, "y")))
START = abstract("xy", app("x", app("y", I, ZERO, ZERO), ZERO, ZERO))
EITHER = abstract("vfxy", app(PLUS, app("f", "x", "y"), app("v", "f", "x", "y")))


def move(a, b):
    return app(B, (numeral(a), X), (numeral(b), Y))


def switches(n, blocks):
    # Each output is one of the inputs, or the fixed skip selector.
    names = [chr(0x3b1+i) for i in range(len(blocks))]
    outputs = [next((x for x, b in zip(names, blocks) if b >> i & 1), ZERO)
               for i in range(n)]
    return abstract(names+["h"], app("h", *outputs))


CASES = ((2, 16, 54, 8, 27), (2, 16, 54, 128, 8), (2, 16, 54, 128, 250),
         (2, 16, 3, 24), (2, 16, 3, 24, 6), (2, 16, 54, 3, 24, 81),
         (2, 3, 6, 12, 18), (2, 16, 54, 128, 3, 24, 8, 27))


def encode(t):
    return fmt(t).upper()


def build():
    cases = []
    for values in CASES:
        cols = tuple(map(coordinates, values))
        r, _, blocks = solve(cols)
        tied = None if blocks is None else encode(switches(len(cols), blocks))
        cases.append(dict(values=values, cols=cols, rank=r, blocks=blocks, tied=tied))
    return dict(home=encode(HOME), start=encode(START), either=encode(EITHER),
                moves=[encode(move(i, j)) for i, j in product(range(3), repeat=2)], cases=cases)


def audit_sk():
    calls = peak = 0
    for values in CASES:
        cols = tuple(map(coordinates, values))
        n = len(cols)
        r, count, blocks = solve(cols)
        moves = [move(*v) for v in cols]

        def evaluate(mask):
            nonlocal calls, peak
            t = START
            for i, v in enumerate(moves):
                if mask is None:
                    t = app(EITHER, v, t)
                elif mask >> i & 1:
                    t = v, t
            out, cost = reduce_both(app(t, HOME, HOME, "f", "x"), 500000)
            calls += 1
            peak = max(peak, cost)
            return number(out)

        valid = set()
        for mask in range(1 << n):
            good = cube(prod(x for i, x in enumerate(values) if mask >> i & 1))
            assert evaluate(mask) == int(good)
            if good:
                valid.add(mask)
        assert evaluate(None) == count == len(valid)
        if blocks is not None:
            make = switches(n, blocks)
            generated = set()
            for flags in product((K, ZERO), repeat=len(blocks)):
                t, cost = reduce_both(app(make, *flags, "h"), 500000)
                peak = max(peak, cost)
                calls += 1
                mask = 0
                for i in reversed(range(n)):
                    t, bit = t
                    assert bit in (K, ZERO)
                    mask |= (bit == K) << i
                assert t == "h"
                generated.add(mask)
            assert generated == valid
        print(values, "rank", r, "including empty", count, "blocks", blocks)
    print("SK calls", calls, "peak steps", peak, "Either leaves", leaves(EITHER))


def audit():
    cubes = {i**3 for i in range(1, 36**3+1)}  # 36**8 is below the last cube.
    vectors = list(product(range(3), repeat=2))
    tested = minima = edge = 0
    for n in range(1, 9):
        for cols in combinations_with_replacement(vectors, n):
            r, count, blocks = solve(cols)
            # Independent test by actual integer multiplication, with a table
            # of cubes covering all products of these representatives.
            sums = [1]
            for a, b in cols:
                v = 2**a * 3**b
                sums += [s*v for s in sums]
            valid = {i for i, x in enumerate(sums) if x in cubes}
            assert count == len(valid)
            assert r == (0 if not any(a or b for a, b in cols) else
                         2 if any((a*d-b*c) % 3 for a, b in cols for c, d in cols) else 1)
            tested += 1
            if n > 3*r and all(c != (0, 0) for c in cols):
                assert 4*count >= 5*(1 << (n-2*r))
            if n < 2*r:
                continue
            low = 1 << (n-2*r)
            if blocks is None:
                assert 4*count >= 5*low
                edge += 4*count == 5*low
                continue
            minima += 1
            possible = {0}
            for block in blocks:
                possible |= {s | block for s in possible}
            assert possible == valid
    print("Multisets", tested, "at the bound", minima, "exactly 5/4", edge)


def sharp_examples():
    # One minimal solution has to use both copies of every basis vector.
    for r in range(1, 6):
        coords = [tuple(int(i == j) for j in range(r)) for i in range(r)]
        base = coords*2
        zero = (0,)*r
        assert solve(base) == (r, 1, [])
        assert solve(base+[(1,)*r]) == (r, 2, [(1 << (2*r+1))-1])
        # Without any cube, 3r positions can still attain the ordinary bound.
        # At 3r+1 the improved bound is sharp.
        triples = coords*3
        assert solve(triples)[:2] == (r, 2**r)
        assert solve(triples + [coords[0]]) == (r, 5*2**(r-1), None)
        # 32 independent choices at the minimum, or exactly 5/4 of that count.
        assert solve(base + [zero]*32)[:2] == (r, 2**32)
        assert solve(base + [coords[0]]*2 + [zero]*30) == (r, 5*2**30, None)


if __name__ == "__main__":
    sharp_examples()
    audit()
    audit_sk()
