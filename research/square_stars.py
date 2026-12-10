"""Direct tests between residue cells and minimum-size star certificates."""
from itertools import product
from math import gcd

import sys

from square_moduli import components, factors, labels, lift, run, tight
from square_orders import norm


def direct(m, a, b):
    d = gcd(m, *(2*t for t in (*a, *b)))
    return (norm(a)-norm(b)) % (m*d) == 0


def bezout(a, b):
    u, v, w, z = 1, 0, 0, 1
    while b:
        q = a//b
        a, b = b, a-q*b
        u, w = w, u-q*w
        v, z = z, v-q*z
    return a, u, v


def split(q, a, b, c, d):
    """Factor a primitive singular matrix modulo q as a column times a row."""
    assert gcd(q, a, b, c, d) == 1 and (a*d-b*c) % q == 0
    t, common = q, gcd(q, a, b)
    while (g := gcd(t, common)) > 1:
        t //= g
    u, v = (a+t*c) % q, (b+t*d) % q
    g, i, j = bezout(u, v)
    s = (i*c+j*d) * pow(g, -1, q) % q
    r = (1-t*s) % q
    assert all((x-y) % q == 0 for x, y in zip((r*u, r*v, s*u, s*v), (a, b, c, d)))
    return u, v, r, s


def cells(m, z):
    x, y, p, q = z
    return (x % m, y % m), (p % m, q % m)


def seed(m, a, b):
    """Construct two sorted equal-norm pairs with the specified residues."""
    if not direct(m, a, b):
        raise ValueError("Incompatible residue cells")
    g = gcd(m, *a, *b)
    M = m//g
    x, y, p, q = (t//g for t in (*a, *b))
    if M % 2:
        # Choose opposite parity patterns without changing either cell.
        x += M*(1-x%2)
        y += M*(y%2)
        p += M*(p%2)
        q += M*(1-q%2)
    turn = (x+y) % 2 and x % 2 == p % 2
    if turn:
        p, q = q, -p
    e = 2 if x % 2 == y % 2 == 1 else 1
    if (norm((x, y))-norm((p, q))) % (2*M*e):
        assert e == 2 and M % 4 == 0
        x += M
    assert all(i % e == 0 for i in (x+p, y+q, y-q, p-x))
    mod = 2*M//e
    u, v, r, s = split(mod, (x+p)//e, (y+q)//e, (y-q)//e, (p-x)//e)
    for t in (0, 1, 2, 4, 8, 16):
        h = t*mod
        U, V, R, S = (u+3*h, v+h, r+h, s+h) if turn else (u+h, v+2*h, r+h, s)
        X, Y, P, Q = U*R-V*S, V*R+U*S, U*R+V*S, V*R-U*S
        if turn:
            P, Q = -Q, P
        if 0 <= X <= Y and 0 <= P <= Q and Y > 0:
            assert all(e*i % 2 == 0 for i in (X, Y, P, Q))
            z = tuple(g*(e*i//2) for i in (X, Y, P, Q))
            assert cells(m, z) == (a, b) and norm(z[:2]) == norm(z[2:])
            return z
    raise AssertionError("The fixed lift bound failed")


def witness(m, a, b):
    initial = z = seed(m, a, b)
    k = 0
    while not tight(z):
        z = lift(z)
        k += 1
    if k:
        small = tuple(v % m for v in initial)
        state = small
        for period in range(1, m**3+1):
            state = tuple(v % m for v in lift(state))
            if state == small:
                k = (k+period-1)//period * period
                break
        else:
            raise AssertionError("The lift must permute residue triples")
    return initial, k


def centers(m):
    points = product(range(m), repeat=2)
    keys = dict(zip(points, labels(m)))
    best = {}
    for a, key in keys.items():
        score = gcd(m, *a), a
        if key not in best or score < best[key]:
            best[key] = score
    assert len(best) == components(m)
    return {a: best[key][1] for a, key in keys.items()}


def expand(record):
    z, k = record
    for _ in range(k):
        z = lift(z)
    return z


def stars(m):
    for a, b in centers(m).items():
        if a != b:
            yield a, b, witness(m, a, b)


def products(m):
    """Independent finite oracle. No gcd or class data in this enumeration."""
    pairs = set()
    for a, b, c, d in product(range(m), repeat=4):
        u = (a*c-b*d) % m, (a*d+b*c) % m
        x, y = a*c+b*d, b*c-a*d
        pairs.add((u, (x % m, y % m)))
        pairs.add((u, (-y % m, x % m)))
    return pairs


def build():
    cases = []
    for m, a, b in ((25, (0, 0), (5, 0)), (4, (3, 1), (1, 1)),
                    (12, (6, 11), (9, 2)), (25, (0, 0), (1, 0))):
        hubs = centers(m)
        path = []
        if direct(m, a, b):
            path = [witness(m, a, b)]
        elif hubs[a] == hubs[b]:
            path = [witness(m, a, hubs[a]), witness(m, b, hubs[b])]
        cases.append(dict(m=m, a=a, b=b, path=path))
    return cases


def audit():
    assert [len(c["path"]) for c in build()] == [2, 1, 1, 0]
    for m in range(1, 17):
        found = products(m)
        grid = list(product(range(m), repeat=2))
        for a, b in product(grid, repeat=2):
            assert direct(m, a, b) == ((a, b) in found)
            if (a, b) in found:
                z = expand(witness(m, a, b))
                assert tight(z) and cells(m, z) == (a, b)
    count = 0
    for m in range(1, 65):
        seen = set()
        longest = 0
        for a, b, record in stars(m):
            z = expand(record)
            assert cells(m, z) == (a, b) and tight(z)
            n = norm(z[:2])
            assert n not in seen
            seen.add(n)
            longest = max(longest, record[1])
        assert len(seen) == m*m-components(m)
        count += len(seen)
        if m in (4, 12, 25, 50, 64):
            print("m, tests, maximum iterations, maximum target digits",
                  m, len(seen), longest, len(str(max(seen))))
    print("verified star edges", count)
    for m in range(1, 33):
        hubs = centers(m)
        gaps = sum(a < b and hubs[a] == hubs[b] and not direct(m, a, b)
                   for a, b in product(hubs, repeat=2))
        assert bool(gaps) == any(p % 4 == 1 and q >= p*p for p, q in factors(m))
        if m == 25:
            assert gaps == 240 and hubs[0, 0] == hubs[5, 0] == (1, 7)
    assert not direct(25, (0, 0), (5, 0))
    try:
        seed(25, (0, 0), (5, 0))
    except ValueError:
        pass
    else:
        raise AssertionError("A nonedge must be refused")
    record = witness(4, (3, 1), (1, 1))
    old = sys.getrecursionlimit()
    try:
        sys.setrecursionlimit(max(old, 6000))
        value, cost = run(*record)
    finally:
        sys.setrecursionlimit(old)
    assert value == expand(record) == (11, 1673, 1177, 1189)
    assert cost == 26607
    print("SK replay", record, value, cost)


if __name__ == "__main__":
    audit()
