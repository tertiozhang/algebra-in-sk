"""Inverse totients by prime-power blocks and a reusable covering cycle."""
from functools import cache
from math import gcd, isqrt, prod

from analyze import fmt
from clock_bit import abstract
from consecutive_runs import PAIR
from natural_numbers import B, I, K, PLUS, app, numeral
from number_steps import ZERO
from partitions import number, reduce_both


def prime(x):
    return x >= 2 and all(x % i for i in range(2, isqrt(x)+1))


def divisors(n):
    if type(n) is not int or n < 1:
        raise ValueError("Positive integer required")
    return sorted({f for i in range(1, isqrt(n)+1) if n % i == 0 for f in (i, n//i)})


def choices(t):
    ds = divisors(t)
    return ds, [d+1 for d in ds if prime(d+1)]


def costs(t, p):
    # e copies of p together contribute (p-1) p^(e-1).
    c, e = p-1, 1
    while t % c == 0:
        yield c, e
        c *= p
        e += 1


def inverse(t):
    _, ps = choices(t)

    @cache
    def solve(i, d):
        if i == len(ps):
            return (1,) if d == 1 else ()
        result = list(solve(i+1, d))
        p = ps[i]
        for c, e in costs(d, p):
            result.extend(p**e * v for v in solve(i+1, d//c))
        return tuple(result)
    return sorted(solve(0, t))


# Different consumers interpret the same prime-power updates.
EMPTY = abstract("hz", "z")
ONE = abstract("xhz", app("h", "x", "z"))
UNION = abstract("uvhz", app("u", "h", app("v", "h", "z")))
CROSS = abstract("muvhz", app("u", abstract("xr", app("v",
           abstract("yw", app("h", app("m", "x", "y"), "w")), "r")), "z"))


def update(rows):
    # rows[i] lists (source slot, exponent) for nontrivial uses of one prime.
    # All right-hand sides refer to the old table, including cost one for p=2.
    slots = [chr(0x3b1+i) for i in range(len(rows))]
    out = []
    for old, sources in zip(slots, rows):
        t = old
        for pos, e in sources:
            factor = "x"
            for _ in range(1, e):
                factor = app("m", "x", factor)
            t = app("a", t, app("m", factor, slots[pos]))
        out.append(t)
    body = abstract(slots, app("h", *out))
    return abstract("amxfh", ("f", body))


def table(size, plans):
    tags = [chr(0x410+i) for i in range(len(plans))]
    f = abstract("h", app("h", "u", *(["z"]*(size-1))))
    for rows, x in zip(plans, tags):
        f = app(update(rows), "a", "m", x, f)
    return abstract(list("amzu")+tags, f)


def routes(ds, p):
    return [[(ds.index(d//c), e) for c, e in costs(d, p)] for d in ds]


@cache
def program(t):
    ds, ps = choices(t)
    return table(len(ds), [routes(ds, p) for p in ps])


def slot(ds, d):
    names = [chr(0x3b1+i) for i in range(len(ds))]
    return abstract(names, names[ds.index(d)])


def reading(t, d, mode, allowed=None):
    ds, ps = choices(t)
    allowed = ps if allowed is None else allowed
    if mode == "list":
        alg = [UNION, (CROSS, B), EMPTY, (ONE, I)]
        tags = [(ONE, numeral(p)) if p in allowed else EMPTY for p in ps]
    else:
        assert mode in ("count", "sum")
        alg = [PLUS, B, ZERO, I]
        tags = [(I if mode == "count" else numeral(p)) if p in allowed else ZERO for p in ps]
    return app(program(t), *alg, *tags, slot(ds, d))


def integer(t):
    v, steps = reduce_both(app(t, "f", "x"))
    return number(v), steps


SHOW = abstract("vt", app("cons", app("v", "f", "x"), "t"))


def values(t):
    v, steps = reduce_both(app(t, SHOW, "nil"))
    result = []
    while v != "nil":
        (name, x), v = v
        assert name == "cons"
        result.append(number(x))
    return sorted(result), steps


P = 271129


def cycle():
    # A residue r needs a common divisor along the whole progression.
    for d in range(1, 25):
        values = [gcd((1 << d)-1, (P << r)+1) for r in range(d)]
        if 1 not in values:
            return tuple(next(p for p in divisors(v) if p > 1) for v in values)
    raise AssertionError("No cycle within the search budget")


WHEEL = cycle()
TAIL = abstract("t", ("t", ZERO))


def wheel():
    tail = "g", "g"
    for v in reversed(WHEEL):
        tail = app(PAIR, numeral(v), tail)
    loop = abstract("g", tail)
    return loop, loop


MARK = abstract("ba", app("a", ("b", TAIL), wheel(), K))


def certify(j, a):
    """A Fermat failure or an element of order q-1, both exact."""
    q = (P**j << a)+1
    if pow(2, q-1, q) != 1:
        return False
    if pow(3, q-1, q) == 1 and all(gcd(pow(3, (q-1)//r, q)-1, q) == 1 for r in (2, P)):
        return True
    raise ArithmeticError(("Unclassified", j, a))


def offers():
    return [(j, a) for j in range(1, 6) for a in range(1, 59) if certify(j, a)]


def bundles(items):
    # Track the charge in factors P (0 to 5) by addition of degrees.
    return table(6, [[[(b-j, 1)] if b >= j else [] for b in range(6)]
                     for j, a in items])


def sums(items):
    return app(bundles(items), UNION, (CROSS, PLUS), EMPTY, (ONE, ZERO),
               *((ONE, numeral(a)) for j, a in items))


EXAMPLES = (8, 14, 1, 2, 4, 6, 7, 10, 12, 16, 18, 24)


def build():
    def closed(t):
        s = fmt(t).upper()
        assert set(s) <= set("SK ()")
        return s
    rows = []
    for t in EXAMPLES:
        ds, ps = choices(t)
        rows.append(dict(t=t, ds=ds, ps=ps, term=closed(program(t)),
                         slots=[closed(slot(ds, d)) for d in ds]))
    items = offers()
    return dict(rows=rows, prime=P, items=items,
                slots=[closed(slot(list(range(6)), b)) for b in range(6)],
                terms=dict(empty=closed(EMPTY), single=closed(ONE), union=closed(UNION),
                           cross=closed(CROSS), wheel=closed(MARK), bundles=closed(bundles(items))))


def sieve(limit):
    phi = list(range(limit+1))
    for p in range(2, limit+1):
        if phi[p] == p:
            for i in range(p, limit+1, p):
                phi[i] -= phi[i]//p
    return phi


def audit_inverse():
    # phi(n)^2 >= n/2 bounds this independent finite check.
    limit = 400
    expected = [[] for _ in range(limit+1)]
    phi = sieve(2*limit**2)
    for i, t in enumerate(phi[1:], 1):
        if t <= limit:
            expected[t].append(i)
    for t in range(1, limit+1):
        assert inverse(t) == expected[t]
    for i in range(1, 501):
        assert phi[i] == sum(gcd(i, d) == 1 for d in range(1, i+1))
    print("targets, sieve bound, total preimages", limit, len(phi)-1, sum(map(len, expected)))
    for t in (1, 8, 14, 24):
        print(t, inverse(t))


def audit_large():
    assert prime(P) and (P-1) & (P-2)
    assert len(WHEEL) == 24
    for d in range(1, 24):
        assert any(gcd(2**d-1, (P << a)+1) == 1 for a in range(d))
    for a, v in enumerate(WHEEL):
        assert 1 < v < P and (P*2**a+1) % v == 0 and (2**24-1) % v == 0
    for b in range(1, 25):
        if gcd(b, 6) == 1:
            for a in range(24):
                assert (P**b * 2**a+1) % WHEEL[a*b % 24] == 0
    items = offers()
    assert items == [(2, 12), (2, 44), (3, 46), (4, 40)]
    costs_by_degree = [[] for _ in range(6)]
    for mask in range(1 << len(items)):
        subset = [x for i, x in enumerate(items) if mask >> i & 1]
        b = sum(j for j, a in subset)
        if b <= 5:
            costs_by_degree[b].append(sum(a for j, a in subset))
    assert list(map(sorted, costs_by_degree)) == [[0], [], [12, 44], [46], [40, 56], [58, 90]]
    witness = prod((P**j << a)+1 for j, a in items if (j, a) in ((2, 12), (3, 46)))
    print("cycle", WHEEL)
    print("prime offers, costs by degree", items, costs_by_degree)
    print("target and both first preimages", P**5 << 58, witness, 2*witness)
    return items, costs_by_degree


def audit_sk(items, costs_by_degree):
    steps = []

    def check(read, t, expected):
        actual, cost = read(t)
        assert actual == expected, (actual, expected)
        steps.append(cost)

    for t in EXAMPLES:
        expected = inverse(t)
        check(values, reading(t, t, "list"), expected)
        check(integer, reading(t, t, "count"), len(expected))
        check(integer, reading(t, t, "sum"), sum(expected))
    ds, ps = choices(8)
    for mask in range(1 << len(ps)):
        allowed = [p for i, p in enumerate(ps) if mask >> i & 1]
        for d in ds:
            target = [v for v in inverse(d) if all(v % p for p in ps if p not in allowed)]
            check(values, reading(8, d, "list", allowed), target)
            check(integer, reading(8, d, "count", allowed), len(target))
    print("small inverse readings and peak", len(steps), max(steps))
    for b in (1, 5):
        for a in range(25):
            check(integer, app(MARK, numeral(b), numeral(a)), WHEEL[a*b % 24])
    for b, expected in enumerate(costs_by_degree):
        check(values, (sums(items), slot(list(range(6)), b)), sorted(expected))
    print("total dual readings and peak contractions", len(steps), max(steps))


if __name__ == "__main__":
    audit_inverse()
    audit_sk(*audit_large())
    build()
