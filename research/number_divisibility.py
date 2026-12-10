"""A divisibility test that needs only a finite prefix of the divisor."""
from analyze import fmt, next_sk
from clock_bit import abstract
from natural_numbers import I, K, S, NEXT, app, check, numeral
from number_division import prefix, replay
from number_remainder import ZERO, expression, send
from number_steps import T
from transfer.terms import size


CELL = app(S, (K, K), T)
DUP = app(S, I, I)
X = app(S, (K, NEXT), DUP)
MORE = X, X


def reset(m):
    return app(m, CELL, K, T, I)


def stepper(p):
    return app(S, send(p), (K, I))


def direct(n, m, a, b):
    return app(n, stepper(reset(m)), K, a, (K, b))


def via(n, m, a, b):
    return app(expression(n, m), (K, b), a)


TEST = abstract("nmab", direct("n", "m", "a", "b"))


def repeat(f, n, t):
    for _ in range(n):
        t = f, t
    return t


def cost(n, m):
    if not n:
        return 4
    if m is None:
        return n*n + 30*n + 14
    if not m:
        return 23*n - 5
    q, r = divmod(n, m)
    end = 1 if not r else 12 if r+1 == m else 15
    return 26*n - 2*q - 3 + end


def audit():
    assert (size(TEST), size(MORE)) == (90, 28)
    assert check(app(TEST, "n", "m", "a", "b"), direct("n", "m", "a", "b")) == 56
    check(app(CELL, "u", "a", "b"), ("b", "u"))
    check(app(stepper("p"), "s"), app("s", "p", I))
    check(reset(ZERO), T)
    check((stepper(T), T), T)
    check(app(T, "a", (K, "b")), "b")

    # Two legal orders. The final argument of X (I X) can be reduced first.
    assert prefix(MORE, 2) == (NEXT, (DUP, X))
    t = prefix((DUP, X), 3)
    assert t == (X, (I, X))
    assert prefix(t[1], 2) == X
    for j in range(25):
        z = repeat(I, j, X)
        assert prefix((DUP, z), 2*j+5) == (NEXT, (DUP, (I, z)))

    for n in range(25):
        a = numeral(n)
        yes = "a" if n == 0 else "b"
        hole = repeat(NEXT, n+1, "u")
        assert replay(direct(a, hole, "a", "b"), yes) == (26*n+12 if n else 4)
        if n:
            # At depth n the two closed completions still give different answers.
            for tail, wanted in ((ZERO, "a"), (I, "b")):
                replay(direct(a, repeat(NEXT, n, tail), "a", "b"), wanted)
    for n, m, goal in [(0, 0, "a"), (5, 0, "b"), (9, 3, "a"), (8, 3, "b"),
                       (3, 7, "b"), (5, None, "b")]:
        b = MORE if m is None else numeral(m)
        replay(app(TEST, numeral(n), b, "a", "b"), goal)


def build(limit):
    data = dict(term=fmt(TEST).upper(), cell=fmt(CELL).upper(), more=fmt(MORE).upper(),
                limit=limit, rows=[])
    for m in [*range(limit+1), None]:
        row = []
        for n in range(limit+1):
            a, b = numeral(n), MORE if m is None else numeral(m)
            yes = n == 0 if not m else n % m == 0
            goal = "a" if yes else "b"
            quick = replay(direct(a, b, "a", "b"), goal)
            assert quick == cost(n, m)
            other = None
            if m:
                r = n % m
                other = replay(via(a, b, "a", "b"), goal)
                assert other == 20*m + 14*n + (2*r+11 if r else 7 if n else 13)
            row.append([quick, other])
        data["rows"].append(row)
    return data


if __name__ == "__main__":
    audit()
    data = build(12)
    print("25 open tails and lazy unfoldings, 90-leaf test, 28-leaf input")
    for n, m in [(0, 0), (8, 3), (8, 12), (8, None)]:
        print(n, m, data["rows"][-1 if m is None else m][n])
