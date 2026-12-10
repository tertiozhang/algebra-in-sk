"""Emit successor layers in doubling blocks under ordinary tree reduction."""
from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import abstract
from natural_numbers import B, I, K, S, NEXT, app, numeral
from number_divisibility import DUP, MORE, cost, direct
from number_division import prefix, replay
from transfer.terms import size, step

# L h y ->* h (h y).  G x h ->* h (x x (L h)).
L = app(S, B, I)
R = app(S, app(S, (K, S), app(S, (K, K), DUP)), (K, L))
G = app(S, (K, (S, I)), R)
V = app(G, G, NEXT)


def total(d):
    """Cost of exposing d successive N heads in V, without reading the tail."""
    if not d:
        return 0
    k = d.bit_length() - 1
    return 8*d + 3 - 6*d.bit_count() + k*(k+12)


def gap(i):
    """Cost from the previous layer to layer i, counting from one."""
    if i == 1:
        return 5
    j = (i & -i).bit_length() - 1
    return 13 + 8*j if i == 1 << j else 2 + 6*j


def observe(t, depth):
    """Record first exposure of each N. Strip only the inert outer N."""
    ns = upper(NEXT)
    u = upper(t)
    for _ in range(depth):
        for count in range(1001):
            if isinstance(t, tuple) and t[0] == NEXT:
                assert u[0] == ns and u[1] == upper(t[1])
                yield count
                t, u = t[1], u[1]
                break
            if count == 1000:
                raise RuntimeError("Unknown after 1000 steps for one layer")
            t = next(next_sk(t))
            u = step(u)
            assert (t[0] == NEXT) == (u[0] == ns)



def audit():
    assert G == abstract("xh", ("h", app("x", "x", app(B, "h", "h"))))
    assert size(V) == 63
    w, h = G, "f"
    for j in range(12):
        doubled = app(K, L, w, h)
        assert prefix(app(G, w, h), 5) == (h, app(R, w, h))
        assert prefix(app(R, w, h), 10+2*j) == app(G, (I, w), doubled)
        assert prefix((doubled, "y"), 6) == (h, app(I, h, "y"))
        w, h = (I, w), doubled

    used = 0
    for i, count in enumerate(observe(V, 1024), 1):
        used += count
        assert count == gap(i) and used == total(i)
    assert list(observe(MORE, 64)) == [2] + [2*i+1 for i in range(2, 65)]
    for n in range(1, 15):
        assert (total(n+1) < n*n+4*n+2) == (n >= 9)


def build(limit):
    costs = []
    for n in range(limit+1):
        term = direct(numeral(n), V, "a", "b")
        actual = replay(term, "b" if n else "a")
        assert actual == (26*n + 12 + total(n+1) if n else 4)
        assert (actual < cost(n, None)) == (n >= 9)
        costs.append(actual)
    return dict(term=fmt(V).upper(), costs=costs,
                u=list(observe(MORE, limit+1)), v=list(observe(V, limit+1)))


if __name__ == "__main__":
    audit()
    data = build(12)
    print("63 leaves, 1024 layers verified:", total(1024), "steps")
    for n in (0, 8, 9, 12):
        print(n, cost(n, None), data["costs"][n])
