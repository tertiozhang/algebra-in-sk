"""Finite guesses for arithmetic with anonymous labels, divisibility and lamps."""
from functools import cache
from itertools import product
from math import isqrt

from analyze import fmt
from clock_bit import abstract, app, leaves
from lamp_matching import NO, YES, listing
from natural_numbers import PLUS, numeral
from number_choice import V6, choose
from sk_engine import reduce_both
from successor_lamps import free

SUM_EQ = abstract("abc", choose(V6, app(PLUS, "a", "b"), "c", NO, YES, NO))
STEP = abstract("rt", app("r", SUM_EQ, "t", NO))
CHECK = abstract("l", app("l", STEP, YES))


@cache
def triple(a, b, c):
    return abstract("f", app("f", numeral(a), numeral(b), numeral(c)))


def encode(rows):
    return listing([triple(*r) for r in rows])


@cache
def check(rows):
    out, steps = reduce_both(app(CHECK, encode(rows), "yes", "no"), 100000)
    assert out in ("yes", "no")
    return out == "yes", steps


def profile(lower, x, y, z):
    # The input is the order on the visible names, with a named bottom 1.
    # On a partial view even a composite can look like an atom.
    domain = lower[x] | lower[y] | lower[z]
    atoms = {p for p in domain if p != 1 and lower[p] == {1, p}}

    def height(p, u):
        return sum(lower[d] & atoms == {p} for d in lower[u])

    return tuple(tuple(height(p, u) for u in (x, y, z)) for p in sorted(atoms))


def view(names):
    return {a: {b for b in names if names[a] % names[b] == 0} for a in names}


def lamp(n):
    return free(n+1, 2)


def collision(n):
    # Sieve c <= 60000 by the first mismatching square-divisor patterns.
    # In each surviving prefix a test sees i and c*i^2 as having the same lamp.
    cap = 60000
    live = set(range(2, cap+1))
    for i in range(2, n+1):
        a = i*i
        off = set()
        for d in range(2, isqrt(a*cap+1)+1):
            try:
                first = (-pow(a, -1, d*d)) % (d*d)
            except ValueError:  # a multiple of a common prime cannot hit -1
                continue
            off.update(range(first, cap+1, d*d))
        if lamp(i):
            live -= off
        else:
            live &= off
        if not live:
            return None
    return min(live)


def renamed(i):
    for a in (2, 3, 4):
        b = 7*a*a
        if i == a:
            return b
        if i == b:
            return a
    return i


def examples():
    for cap, z in ((4, 4), (7, 4), (28, 4), (112, 4), (784, 4), (784, 784)):
        # Generate only the three visible ideals, then their subideals.
        names = {i: renamed(i) for i in range(1, cap+1)
                 if 28 % renamed(i) == 0 or renamed(z) % renamed(i) == 0}
        order = view(names)
        rows = profile(order, 2, 2, z)
        yield dict(cap=cap, z=z, left=sorted(order[2]), right=sorted(order[z]),
                   rows=rows, code=fmt(encode(rows)).upper())


def terms():
    return dict(check=fmt(CHECK).upper(), cases=list(examples()))


def width_guess(order, p, bits, product_of, bound=0):
    """One finite scan. The product oracle is available with complete lists."""
    active = [t for t in order if p not in order[t]]
    if len(active) <= bound:
        return None
    survivors = set(active)
    family = []
    hits = {}

    def still_possible(good, group):
        # Disjoint successful trials each consume a different erroneous lamp
        # under the hypothesis of a true cover. A greedy packing suffices.
        if len(good) <= bound:
            return True
        occupied = set()
        count = 0
        for t in sorted(good):
            cells = {product_of(a, t) for a in group}
            if cells.isdisjoint(occupied):
                count += 1
                if count > bound:
                    return False
                occupied.update(cells)
        return True

    for a in order:
        hits[a] = {t for t in active if not bits(product_of(a, t))}
        family.append(a)
        survivors -= hits[a]
        if still_possible(survivors, family):
            break
    else:
        return None
    # Recheck after every deletion. With a nonzero error allowance, a
    # previously indispensable row may become dispensable on a later pass.
    while True:
        for a in family:
            smaller = [b for b in family if b != a]
            if still_possible(set(active).difference(*(hits[b] for b in smaller)), smaller):
                family = smaller
                break
        else:
            return len(family)


def verify():
    for n, expected in ((4, 7), (8, 582), (14, 56601), (15, None)):
        c = collision(n)
        assert c == expected
        if c is not None:
            true = {i: i for i in range(1, n+1)}
            alt = {i: 1 if i == 1 else c*i*i for i in true}
            assert view(true) == view(alt)
            assert all(lamp(i) == lamp(alt[i]) for i in true)
            assert alt[2]*2 != alt[4] and alt[2]**2 != alt[4]
    print("collision witnesses 7, 582, 56601. Unknown through 60000 at size 15")
    for ex, expected in zip(examples(), (True, False, False, False, False, True), strict=True):
        result, steps = check(ex["rows"])
        print(ex["cap"], ex["z"], ex["rows"], result, steps)
        assert result == expected
    # Use complete ideals, even when a divisor name lies outside the sample.
    whole = view({i: renamed(i) for i in range(1, 113)})
    for x, y, z in product(range(1, 21), repeat=3):
        rows = profile(whole, x, y, z)
        assert check(rows)[0] == (renamed(x)*renamed(y) == renamed(z))
    print("SK leaves", leaves(CHECK), "complete tests", 20**3)
    for p in (2, 3, 5):
        for errors in (set(), {3}, {3, 8}):
            bits = lambda n: lamp(n) != (n in errors)
            guesses = []
            for cap in (4, 8, 16, 64, 256, 2048, 4096):
                order = {i: ({p} if i % p == 0 else set()) for i in range(1, cap+1)}
                guesses.append(width_guess(order, p, bits, int.__mul__, len(errors)))
            print("width", p, sorted(errors), guesses)
            if p == 5 and len(errors) == 2:
                assert guesses[-2] == 21
            assert guesses[-1] == p*(p-1)


if __name__ == "__main__":
    verify()
