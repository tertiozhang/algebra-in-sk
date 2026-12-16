"""One decimal output, different input bases. Read digits most significant first."""
from itertools import combinations
from math import factorial

from analyze import fmt
from clock_bit import abstract
from factorial_unit import UNITS, base, scale
from natural_numbers import app
from sk_engine import reduce_both

# Nonzero residues mod 5 are four-way selectors. The three tags mean 0, 1, >=2.
MUL = abstract("vu", app("v", "u", (scale(2), "u"), (scale(3), "u"), (scale(4), "u")))
PACK = abstract("uvth", app("h", "u", "v", "t"))
ZERO, ONE, MANY = (abstract("abc", c) for c in "abc")
START = app(PACK, UNITS[1], UNITS[1], ZERO)


def digit(r):
    tag = app("t", (ZERO, ONE)[r], MANY, MANY) if r < 2 else MANY
    u = (scale(factorial(r) % 5), app(MUL, "v", "u"))
    v = (scale(2**r % 5), "v")
    update = abstract("uvt", app(PACK, u, v, tag))
    return abstract("x", ("x", update))


DIGITS = tuple(map(digit, range(5)))
# External labels a,b,c,d,e stand for the decimal digits 1,6,2,8,4.
DISPLAY = abstract("abcdeuvt", app("t", "a", "a", app("u", *"bcde")))
READ = app(DISPLAY, *"abcde")


def machine(n):
    assert n >= 0
    t = START
    for r in base(n, 5):
        t = DIGITS[r], t
    return t


def observe(t):
    out, steps = reduce_both((t, READ))
    return (1, 6, 2, 8, 4)["abcde".index(out)], steps


def last(n):
    assert n >= 0
    u, v = 1, 1
    for r in base(n, 5):
        u, v = u*v*factorial(r) % 5, v*2**r % 5
    return 1 if n < 2 else u if u % 2 == 0 else u+5


def split_fives(n):
    assert n > 0
    h = 0
    while n % 5 == 0:
        n //= 5
        h += 1
    return h, n


def witness(x, y, radix):
    """Two consecutive suffixes. At least one must separate x and y."""
    assert radix >= 2 and x >= 0 and y >= 0 and x != y
    h, m = split_fives(radix)
    if m == 1:
        raise ValueError("input base must have a factor other than five")
    j, _ = split_fives(abs(y-x))
    power = 5**j
    k, a = 0, 1
    while a < 5*power:
        k, a = k+1, a*m
    for c in (1, 2, 3):
        s = (c*power - a*x) % (5*power)
        if s and (a*y+s) % (5*power):
            t = s*5**(h*k)
            assert 1 <= t < radix**k
            return k, t-1, t
    raise AssertionError("at most two choices forbidden")


def profile(x, k):
    """One sample per group of 5**k suffixes. Positive decimal prefixes."""
    assert x >= 1 and k >= 0
    return tuple(last(x*10**k+s*5**k) for s in range(2**k))


def delayed(limit, depth):
    groups = [list(range(1, limit+1))]
    counts = []
    for k in range(depth+1):
        keep = []
        for group in groups:
            parts = {}
            for x in group:
                parts.setdefault(profile(x, k), []).append(x)
            keep.extend(g for g in parts.values() if len(g) >= 2)
        groups = keep
        counts.append(sum(len(g)*(len(g)-1)//2 for g in groups))
    pairs = sorted(pair for group in groups for pair in combinations(group, 2))
    return counts, pairs


def states():
    seen = {}
    for n in range(125):
        seen.setdefault((last(n), last(5*n)), n)
    assert len(seen) == 18
    return tuple(seen.values())



def audit():
    exact = 1
    for n in range(10001):
        if n:
            exact *= n
        stripped = exact
        while stripped % 10 == 0:
            stripped //= 10
        assert stripped % 10 == last(n)
        exact = stripped
    checks = 0
    for radix in (2, 3, 6, 10, 15, 20, 50, 100):
        for x, y in combinations(range(64), 2):
            k, lo, hi = witness(x, y, radix)
            n, m = x*radix**k, y*radix**k
            assert last(n+lo) != last(m+lo) or last(n+hi) != last(m+hi)
            checks += 1
    print("direct stripped products", 10001, "suffix certificates", checks)

    # Validate the block identity, including the extra sign at k=1.
    for q in range(1, 21):
        for h in range(5):
            for r in range(5**h):
                assert last(q*5**h+r) % 5 == last(q)*pow(2, h*q, 5)*last(r) % 5
    assert last(21*10) != last(56*10) and last(42) == last(112)
    counts, pairs = delayed(1000, 6)
    assert pairs == [(141, 891)]
    for k in range(8):
        a, b = profile(141, k), profile(891, k)
        assert all((x == y) == (k <= 6) for x, y in zip(a, b))
    print("indistinguishable pairs by depth", counts, pairs)


def replay():
    costs = []

    def check(t, n):
        value, steps = observe(t)
        assert value == last(n)
        costs.append(steps)

    # All 90 edges and both readouts of each target state.
    for n in states():
        t = machine(n)
        check(t, n)
        check((DIGITS[0], t), 5*n)
        for r in range(5):
            after = DIGITS[r], t
            check(after, 5*n+r)
            check((DIGITS[0], after), 5*(5*n+r))
    for x in (141, 891):
        for k in range(8):
            for s in range(2**k):
                n = x*10**k+s*5**k
                check(machine(n), n)
    print("SK observations, peak steps", len(costs), max(costs))


def build():
    terms = dict(start=START, display=DISPLAY)
    terms.update({f"d{i}": t for i, t in enumerate(DIGITS)})
    assert all(set(fmt(t)) <= set("sk() ") for t in terms.values())
    return {k: fmt(t).upper() for k, t in terms.items()}


if __name__ == "__main__":
    audit()
    replay()
