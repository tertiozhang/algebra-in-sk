"""Greedy three-term geometric progressions. See greedy_ratios.md."""
from functools import lru_cache
from itertools import product
from math import isqrt, prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, PLUS, app, numeral
from partitions import number, reduce_both


def factors(n):
    assert n >= 1
    out = []
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        if e:
            out.append((p, e))
        p += 1
    if n > 1:
        out.append((n, 1))
    return out


def digits(e):
    assert e >= 0
    out = []
    while e:
        e, d = divmod(e, 3)
        out.append(d)
    return out[::-1]


def split(e):
    a = r = 0
    for d in digits(e):
        a, r = 3*a + (d == 1), 3*r + (d == 2)
    return a, r


def allowed(n):
    return all(2 not in digits(e) for _, e in factors(n))


@lru_cache(None)
def local(e):
    """All exponent pairs with 2b-a=e, including ties and reversed order."""
    if not e:
        return ((0, 0),)
    k, d = divmod(e, 3)
    if d < 2:
        return tuple((3*a+d, 3*b+d) for a, b in local(k))
    stay = tuple((3*a, 3*b+1) for a, b in local(k))
    carry = tuple((3*a+1, 3*b) for a, b in local(k+1))
    return stay + carry


def count(e):
    u = v = 1
    for d in digits(e):
        u, v = ((u, u), (u, u+v), (u+v, v))[d]
    return u


def bounded(e):
    u, v, w = 1, 0, 0
    for d in digits(e):
        u, v, w = ((u, v, v), (u, v, u+w), (u+w, u+w, w))[d]
    return u, v, w


def pairs(fs):
    """Return all candidates, even those not earlier than the target."""
    out = [(1, 1)]
    for p, e in fs:
        out = [(a*p**i, b*p**j) for a, b in out for i, j in local(e)]
    return sorted(out)


def earlier(n):
    return [(a, b) for a, b in pairs(factors(n)) if b < n]


# An exponent is a word acting on three digit operations, most significant first.
def word(e):
    t = "z"
    for d in digits(e):
        t = app("uvw"[d], t)
    return abstract("uvwz", t)


# A factored number accepts a reader for each prime power and multiplies results.
END = (K, I)
PACK = abstract("petr", app(B, app("r", "p", "e"), ("t", "r")))
GROW = abstract("cx", app(B, "c", app(B, "x", app(B, "x", "x"))))
unit, base = (GROW, I), (GROW, "p")
FIRST = abstract("pe", app("e", unit, base, unit, I))
RATIO = abstract("pe", app("e", unit, unit, base, I))
KEEP = abstract("pe", app("e", I, I, (K, numeral(0)), I))
MIDDLE = abstract("t", app(B, ("t", FIRST), ("t", RATIO)))

# A pair passes its two arguments to a consumer. The three actions update
# consecutive counts without constructing the pairs of exponents themselves.
PAIR = abstract("xyf", app("f", "x", "y"))
add = app(PLUS, "x", "y")


def update(u, v):
    return abstract("t", ("t", abstract("xy", app(PAIR, u, v))))


J0, J1, J2 = update("x", "x"), update("x", add), update(add, "y")
COUNT = abstract("pe", app("e", J0, J1, J2, app(PAIR, I, I), K))


# For integral ratios keep counts with y<=e, y<e, and y<e+1 at target e+1.
TRIPLE = abstract("xyzf", app("f", "x", "y", "z"))
HEAD = abstract("xyz", "x")


def carry(u, v, w):
    return abstract("t", ("t", abstract("xyz", app(TRIPLE, u, v, w))))


plus = app(PLUS, "x", "z")
R0, R1, R2 = carry("x", "y", "y"), carry("x", "y", plus), carry(plus, plus, "z")
start = app(TRIPLE, I, numeral(0), numeral(0))
WHOLE = abstract("pe", app("e", R0, R1, R2, start, HEAD))
STRICT = abstract("t", app("t", KEEP, (K, numeral(0)), ("t", WHOLE)))


def pack(fs):
    t = END
    for p, e in reversed(fs):
        t = app(PACK, numeral(p), word(e), t)
    return t


def readings(t):
    return [(t, KEEP), (t, FIRST), (t, RATIO), (MIDDLE, t), (t, COUNT), (STRICT, t)]


def observe(t):
    normal, steps = reduce_both(app(t, "f", "x"))
    return number(normal), steps


def build():
    return {k: fmt(t).upper() for k, t in dict(
        pack=PACK, end=END, keep=KEEP, first=FIRST, ratio=RATIO,
        middle=MIDDLE, count=COUNT, strict=STRICT, **{f"e{e}": word(e) for e in range(10)}).items()}


def audit_greedy(limit=4096):
    # Literal greedy tests. No prime factors or digit criterion in the oracle.
    rational, integral = set(), set()
    total = extra = max_count = 0
    for n in range(1, limit+1):
        old = []
        for b in range(1, n):
            a, rem = divmod(b*b, n)
            if not rem and b in rational and a in rational:
                old.append((a, b))
        if not old:
            rational.add(n)
        if not any(n % (r*r) == 0 and n//r in integral and n//(r*r) in integral
                   for r in range(2, isqrt(n)+1)):
            integral.add(n)
        assert old == earlier(n)
        total_int = prod(bounded(e)[0] for _, e in factors(n)) - int(n in integral)
        assert total_int == sum(b % a == 0 for a, b in old)
        assert (n in rational) == (n in integral) == allowed(n)
        total += len(old)
        extra += sum(b % a != 0 for a, b in old)
        max_count = max(max_count, len(old))
    print("through", limit, "kept", len(rational), "witnesses", total,
          "noninteger ratios", extra, "max witnesses", max_count)


def audit_digits(width=7):
    # One extra digit suffices for both exponents, by the carry argument.
    bound = 3**width
    ok = [sum(bit*3**i for i, bit in enumerate(bits))
          for bits in product(range(2), repeat=width+1)]
    brute = [set() for _ in range(bound)]
    for a, b in product(ok, repeat=2):
        e = 2*b-a
        if 0 <= e < bound:
            brute[e].add((a, b))
    for e, expected in enumerate(brute):
        assert set(local(e)) == expected and len(local(e)) == count(e) == len(expected)
        a, r = split(e)
        u, v, w = bounded(e)
        assert u == sum(j <= e for i, j in expected)
        assert v == sum(j < e for i, j in expected)
        assert w == sum(j <= e for i, j in local(e+1))
        assert (a, a+r) in expected and a+2*r == e
    u, v = 1, 1
    for w in range(1, 11):
        u, v = v, u+v
        alt = sum((2-i%2)*3**i for i in range(w))
        assert max(map(count, range(3**w))) == count(alt) == v
    print("exponents", bound, "largest count through ten digits", v)


def audit_families():
    assert earlier(32) == [(2, 8), (8, 16)]
    assert earlier(36) == [(1, 6), (16, 24)]
    assert earlier(288) == [(2, 24), (8, 48), (162, 216)]
    assert earlier(800) == [(2, 40), (8, 80)]
    for k in range(1, 11):
        ps = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)[:k]
        u = prod(ps)
        all_pairs = pairs([(p, 2) for p in ps])
        old = [(a, b) for a, b in all_pairs if b < u*u]
        assert len(old) == 2**(k-1)
        assert [(a, b) for a, b in old if b % a == 0] == [(1, u)]
    for d in range(2, 9):
        e = 3**d-1
        shifts = {e-b for a, b in local(e)}
        assert shifts == {e//2} | {-(3**i+1)//2 for i in range(d)}
        near = pairs([(2, e), (3, 2)])
        assert sum(b < 2**e*9 for a, b in near) == 3
    for d, q in ((2, 17), (3, 8209), (4, 1099511627791)):
        assert all(q % i for i in range(2, isqrt(q)+1))
        e = 3**d-1
        assert q > 2**(e//2)
        far = pairs([(2, e), (q, 2)])
        assert sum(b < 2**e*q*q for a, b in far) == d+1
    print("squarefree squares up to ten primes, near and distant bases checked")


def audit_sk():
    steps = []
    for n in [*range(1, 129), 288, 800, 900]:
        fs = factors(n)
        t = pack(fs)
        values = []
        for term in readings(t):
            v, work = observe(term)
            values.append(v)
            steps.append(work)
        keep, a, r, b, c, strict = values
        assert strict == sum(y % x == 0 for x, y in earlier(n))
        assert keep == allowed(n) == (r == 1)
        assert b == a*r and n == b*r and allowed(a) and allowed(b)
        assert c == len(pairs(fs))
        if r > 1:
            assert (a, b) in earlier(n)
    for e in range(3**6):
        v, work = observe(app(COUNT, numeral(2), word(e)))
        steps.append(work)
        assert v == len(local(e))
        x, work = observe(app(WHOLE, numeral(2), word(e)))
        steps.append(work)
        assert x == sum(j <= e for i, j in local(e))
    print("SK observations", len(steps), "largest", max(steps))
    print("leaves for Pack, First, Ratio, Keep, Middle, Count, Strict",
          [leaves(t) for t in (PACK, FIRST, RATIO, KEEP, MIDDLE, COUNT, STRICT)])


if __name__ == "__main__":
    audit_greedy()
    audit_digits()
    audit_families()
    audit_sk()
