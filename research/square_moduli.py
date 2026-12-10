"""A general order test, with a pure SK Pell step producing pairs of solutions."""
from itertools import product
from math import isqrt

from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import abstract, leaves
from natural_numbers import PLUS, B, TWO, app, numeral
from square_orders import norm, signature
from transfer.terms import step


def add(a, b):
    return app(PLUS, a, b)


def twice(t):
    return app(B, TWO, t)


FOUR = abstract("xypqh", app("h", "x", "y", "p", "q"))
SUM = add("p", "q")
SHIFT = add(SUM, twice("y"))
ADVANCE = abstract("xypq", app(FOUR, "x", add("y", twice(add(SUM, "y"))),
                              add("p", SHIFT), add("q", SHIFT)))
LIFT = abstract("t", ("t", ADVANCE))
READ = abstract("xypq", app("mark", *(app(c, "f", "a") for c in "xypq")))
SEEDS = ((0, 1, 0, 1), (1, 1, 1, 1), (3, 4, 0, 5))


def lift(z):
    x, y, p, q = z
    w = p + q + 2*y
    return x, y + 2*(p+q+y), p+w, q+w


def tight(z):
    x, y, p, q = z
    return (0 <= x <= y and 0 <= p <= q and x*x < 2*y+1
            and (q-p)**2 < 2*(p+q)+1 and norm((x,y)) == norm((p,q)))


def run(seed, k, limit=250000):
    t = app(numeral(k), LIFT, app(FOUR, *map(numeral, seed)), READ)
    other = upper(t)
    for steps in range(limit+1):
        u = next(next_sk(t), None)
        v = step(other)
        if u is None:
            assert v is None and upper(t) == other
            values = []
            for _ in range(4):
                t, chain = t
                n = 0
                while chain != "a":
                    assert chain[0] == "f"
                    chain = chain[1]
                    n += 1
                values.append(n)
            assert t == "mark"
            return tuple(reversed(values)), steps
        assert v is not None
        t, other = u, v
    raise RuntimeError("Unknown: SK lift budget exhausted")


def components(m):
    assert m >= 1
    return m if m % 2 else 3*m//2


def factors(m):
    assert m >= 1
    p = 2
    while p*p <= m:
        power = 1
        while m % p == 0:
            power *= p
            m //= p
        if power > 1:
            yield p, power
        p += 1
    if m > 1:
        yield m, m


def local(x, y, p, power):
    if p % 4 == 1:
        return (x*x+y*y) % power
    while power > 1 and x % p == y % p == 0:
        x, y, power = x//p, y//p, power//p
    if power == 1:
        return 0
    return power, (x*x+y*y) % (2*power if p == 2 else power)


def labels(m):
    parts = list(factors(m))
    return [tuple(local(x, y, p, power) for p, power in parts)
            for x, y in product(range(m), repeat=2)]


def comparisons(cap):
    # Visit lattice points once, retaining only extrema for each norm.
    pairs = {}
    for x in range(isqrt(cap//2)+1):
        for y in range(x, isqrt(cap-x*x)+1):
            n = x*x+y*y
            pairs[n] = pairs.get(n, ((x, y), None))[0], (x, y)
    return sorted((n, a, b) for n, (a, b) in pairs.items() if a != b)


def cutoff(m, edges):
    keys = labels(m)
    target = components(m)
    assert len(set(keys)) == target
    parent = list(range(m*m))

    def root(x, y):
        i = x % m * m + y % m
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    needed = len(parent) - target
    if not needed:
        return 0
    for n, a, b in edges:
        u, v = root(*a), root(*b)
        if u != v:
            assert keys[u] == keys[v]
            parent[u] = v
            needed -= 1
            if not needed:
                return n
    raise RuntimeError("Unknown: incomplete comparison certificate for m=" + str(m))


def cutoffs():
    edges = comparisons(250000)
    return [cutoff(m, edges) for m in range(1, 65)]


def build():
    def sk(t):
        leaves(t)
        return fmt(t).upper()

    rows = []
    for i, seed in enumerate(SEEDS):
        z = seed
        for k in range(4 if i == 0 else 3):
            value, steps = run(seed, k)
            assert value == z and norm(z[:2]) == norm(z[2:])
            assert tight(z) or (i == 2 and k == 0)
            rows.append((i, k, z, steps))
            z = lift(z)
    return dict(four=sk(FOUR), lift=sk(LIFT), read=upper(READ),
                seeds=SEEDS, rows=rows, cutoffs=cutoffs())


def check_products(m):
    # Independent of the lattice search: generate h*r and epsilon*h*conjugate(r).
    keys = labels(m)
    parent = list(range(m*m))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for a, b, c, d in product(range(m), repeat=4):
        i = root((a*c-b*d) % m * m + (a*d+b*c) % m)
        x, y = a*c+b*d, b*c-a*d
        for u, v in ((x, y), (-y, x)):
            j = root(u % m * m + v % m)
            assert keys[i] == keys[j]
            parent[j] = i
    assert len({root(i) for i in range(m*m)}) == components(m)


def audit():
    for m in range(1, 17):
        check_products(m)
    data = build()
    assert data["cutoffs"][11] == 2533
    assert data["cutoffs"][63] == 134317
    grid = product(range(12), repeat=2)
    assert len({(k, signature(z)) for k, z in zip(labels(12), grid)}) == 18
    assert [(n, a, b) for n, a, b in comparisons(105625) if n in (16400, 105625)] == [
        (16400, (4, 128), (80, 100)), (105625, (0, 325), (204, 253))]
    for m in range(1, 65):
        seed = SEEDS[2]
        z = seed
        # The orbit lies in a finite invertible system. This cap is only for this audit.
        for _ in range(4*m*m):
            z = lift(z)
            if all((u-v) % m == 0 for u, v in zip(z, seed)):
                break
        else:
            raise RuntimeError("Unknown: modular return budget exhausted")
        assert tight(z)
    print("modulus, classes, comparisons, last necessary target")
    for m in (1, 2, 3, 4, 9, 12, 25, 32, 60, 64):
        print(m, components(m), m*m-components(m), data["cutoffs"][m-1])
    for row in data["rows"]:
        print("SK", row)


if __name__ == "__main__":
    audit()
