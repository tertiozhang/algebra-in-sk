"""Visible lattice points, exact finite patches and counting by primitive direction."""
from functools import cache
from itertools import count, product
from math import gcd, isqrt, prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, I, K, NEXT, app, numeral
from number_remainder import REM
from number_steps import P, ZERO
from partitions import CONS, FOLD, NIL, number, reduce_both
from perfect_divisors import prime
from prime_readings import factors
from quadratic_primes import primes
from rational_paths import PAIR
from strong_divisibility import EQUAL, GCD


VISIBLE = abstract("xy", app(EQUAL, app(GCD, "x", "y"), I))
BETWEEN = abstract("xy", (P, app(GCD, "x", "y")))
TRY = abstract("qha", app(("q", "a"), K, ("h", (NEXT, "a"))))
ANY = abstract("nq", app("n", (TRY, "q"), (K, ZERO), ZERO))
FREE = abstract("ab", K)
# A light at (i,j) uses its residue pair. Test whether a pair remains unused.
other = app("h", "a", "b")
test_second = app(EQUAL, app(REM, "j", "p"), "b", ZERO, other)
mark = abstract("ijab", app(EQUAL, app(REM, "i", "p"), "a", test_second, other))
BLOCK = abstract("pvh", ("v", mark))
GAP = abstract("pm", app(ANY, "p", abstract("a", app(ANY, "p", ("m", "a")))))
FITS = abstract("pl", app(GAP, "p", app(FOLD, (BLOCK, "p"), FREE, "l")))
LENGTH = app(FOLD, abstract("xh", (NEXT, "h")), ZERO)
# Composite moduli are safe to test too: covering one covers each prime factor.
BOUND_STEP = abstract("lnhm", app(app("n", P, app(B, "m", "m")), (K, K),
                                  app(FITS, "m", "l", ("h", (NEXT, "m")), ZERO)))
BOUNDED = abstract("ln", app("n", app(BOUND_STEP, "l", "n"), (K, K), numeral(2)))
ALLOWED = abstract("l", app(BOUNDED, "l", (LENGTH, "l")))


def obstruction(lights):
    for p in primes(isqrt(len(lights))):
        if len({(i % p, j % p) for i, j in lights}) == p*p:
            return p
    return None


def combine(residues):
    """Least positive representative and period for distinct prime moduli."""
    x, period = 0, 1
    for p, a in residues.items():
        x += period * ((a-x) * pow(period, -1, p) % p)
        period *= p
    return x or period, period


def place(lights, dark):
    """Translate disjoint nonnegative offsets; return (X,Y,vertical period) or None."""
    assert lights.isdisjoint(dark)
    if obstruction(lights) is not None:
        return None
    xr, yr = {}, {}
    for p in primes(len(lights)):
        forbidden = {(-i % p, -j % p) for i, j in lights}
        xr[p], yr[p] = next(z for z in product(range(p), repeat=2) if z not in forbidden)
    ceiling = max([len(lights), 1] + [max(i, j) for i, j in lights | dark])
    fresh = (p for p in count(ceiling+1) if prime(p))
    for i, j in sorted(dark):
        # A shared divisor already reserved for this cell needs no replacement.
        if any((xr[p]+i) % p == (yr[p]+j) % p == 0 for p in xr):
            continue
        p = next(fresh)
        xr[p], yr[p] = -i % p, -j % p
    x, _ = combine(xr)
    avoid = {}
    for i, j in lights:
        for p, _ in factors(x+i):
            avoid.setdefault(p, set()).add(-j % p)
    for p, forbidden in sorted(avoid.items()):
        if p in yr:
            assert yr[p] not in forbidden
        else:
            yr[p] = next(b for b in range(p) if b not in forbidden)
    y, period = combine(yr)
    return x, y, period


def visible_count(width, height):
    """Count primitive positive pairs, grouping equal quotient rectangles."""
    @cache
    def solve(a, b):
        result = a*b
        d = 2
        while d <= a:  # a <= b
            u, v = a//d, b//d
            last = min(a//u, b//v)
            result -= (last-d+1)*solve(u, v)
            d = last+1
        return result
    value = solve(*sorted((width, height)))
    return value, solve.cache_info().currsize


def offsets(side):
    return [(i, j) for j in range(side) for i in range(side)]


def read_mask(x, y, cells):
    return sum(1 << k for k, (i,j) in enumerate(cells) if gcd(x+i, y+j) == 1)


def small_witnesses():
    # Small display coordinates keep Church-number reductions practical.
    cells = offsets(2)
    witnesses = {}
    for x, y in product(range(1, 22), repeat=2):
        witnesses.setdefault(read_mask(x, y, cells), (x, y))
    assert set(witnesses) == set(range(15))
    return witnesses


def audit_patterns():
    for side in (2, 3):
        cells = offsets(side)
        accepted = 0
        for mask in range(1 << len(cells)):
            lights = {xy for k, xy in enumerate(cells) if mask & (1 << k)}
            cert = place(lights, set(cells)-lights)
            if cert is None:
                # For these squares the parity test alone implies rejection.
                assert {(i % 2, j % 2) for i, j in lights} == set(product(range(2), repeat=2))
            else:
                x, y, period = cert
                for shift in (0, 1, 11):
                    assert read_mask(x, y+shift*period, cells) == mask
                accepted += 1
        print("Square side / realizable exact patterns:", side, accepted)
    # Cover all nine residue pairs mod 3 without covering all four parity pairs.
    scattered = {(2*i,2*j) for i,j in product(range(3), repeat=2)}
    assert obstruction(scattered) == 3
    assert place(scattered, set()) is None
    for xy in scattered:
        rest = scattered - {xy}
        x,y,_ = place(rest, {xy})
        assert all(gcd(x+i,y+j) == 1 for i,j in rest)
        assert gcd(x+xy[0],y+xy[1]) > 1
    # Each prime can be the first obstruction, right at the square-root bound.
    for p in (2, 3, 5, 7, 11, 13):
        step = prod(primes(p-1))
        critical = {(step*i, step*j) for i,j in product(range(p), repeat=2)}
        assert obstruction(critical) == p
        assert all(obstruction(critical-{point}) is None for point in critical)
    for side in (4, 5):
        cells = offsets(side)
        x, y, _ = place(set(), set(cells))
        assert read_mask(x,y,cells) == 0
    print("Small all-hidden square:", small_witnesses()[0])


def audit_counts():
    for a,b in product(range(31), repeat=2):
        assert visible_count(a,b)[0] == sum(gcd(x,y)==1 for x,y in product(range(1,a+1),range(1,b+1)))
    for n in (10, 100, 1000, 1000000):
        # The diagonal contributes (1,1), and each new row and column add phi(k) each.
        phi = list(range(n+1))
        for p in range(2,n+1):
            if phi[p] == p:
                for k in range(p,n+1,p):
                    phi[k] -= phi[k]//p
        value, states = visible_count(n,n)
        assert value == 2*sum(phi[1:])-1
        print("Square side / visible count / cached rectangles:", n, value, states)


def read(term):
    normal, steps = reduce_both(app(term, "f", "x"))
    return number(normal), steps


def encode(lights):
    out = NIL
    for i, j in reversed(sorted(lights)):
        out = app(CONS, app(PAIR, numeral(i), numeral(j)), out)
    return out


def audit_sk():
    costs = []
    for a,b in product(range(1,9), repeat=2):
        v, n = read(app(VISIBLE, numeral(a), numeral(b), I, ZERO))
        g, m = read(app(BETWEEN, numeral(a), numeral(b)))
        assert (v,g) == (int(gcd(a,b)==1), gcd(a,b)-1)
        costs.extend([n,m])
    for mask in range(16):
        lights = {xy for k,xy in enumerate(offsets(2)) if mask & (1 << k)}
        v,n = read(app(FITS, numeral(2), encode(lights), I, ZERO))
        assert v == int(mask != 15)
        costs.append(n)
        decision, steps = read(app(ALLOWED, encode(lights), I, ZERO))
        assert decision == v
        costs.append(steps)
    scattered = {(2*i,2*j) for i,j in product(range(3), repeat=2)}
    for lights in (scattered, scattered-{(2,4)}):
        decision, steps = read(app(ALLOWED, encode(lights), I, ZERO))
        assert decision == int(lights != scattered)
        costs.append(steps)
        for p in (2,3):
            v,n = read(app(FITS,numeral(p),encode(lights),I,ZERO))
            assert v == int(len({(a%p,b%p) for a,b in lights}) < p*p)
            costs.append(n)
    print("Two-reducer observations and maximum steps:", len(costs), max(costs))


def build():
    witnesses = small_witnesses()
    terms = dict(visible=VISIBLE, between=BETWEEN, fits=FITS, allowed=ALLOWED)
    return dict(terms={k:fmt(t).upper() for k,t in terms.items()},
                anchors=[witnesses.get(mask) for mask in range(16)])


if __name__ == "__main__":
    audit_patterns()
    audit_counts()
    audit_sk()
