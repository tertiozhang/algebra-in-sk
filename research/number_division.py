"""One traversal returns the quotient and remainder of two Church numerals."""
from analyze import fmt, next_sk
from book_replay import cell
from check_synthesis import upper
from clock_bit import abstract
from natural_numbers import B, K, S, NEXT, app, check, layers, numeral
from number_remainder import ZERO, send, wrap
from number_steps import T
from transfer.terms import size, step

# SLOT i q ->* i K (pair q i). LOAD installs these options in descending order.
SLOT = abstract("iq", app("i", K, cell("q", "i")))
LOAD = app(S, app(S, (K, S), app(S, B, (K, NEXT))), (K, SLOT))
RIGHT = S, K


def carry(m):
    # Carry m q ->* m K (Send (N q)) K.
    return app(S, app(S, (K, (m, K)), app(S, (K, T), NEXT)), (K, K))


def expression(n, m):
    start = app(m, K, send(ZERO), K)
    state = app(n, send(carry(m)), start)
    return app(m, LOAD, (K, state), ZERO)


DIV = abstract("nm", expression("n", "m"))


def value(j):
    t = ZERO
    for _ in range(j):
        t = NEXT, t
    return t


def replay(t, target):
    """Two independent normal-order traversals must finish together."""
    other = upper(t)
    for count in range(1001):
        u = next(next_sk(t), None)
        after = step(other)
        if u is None:
            assert after is None and t == target and other == upper(target)
            return count
        assert after is not None
        t, other = u, after
    raise RuntimeError("Unknown after 1000 steps")


def prefix(t, count):
    for _ in range(count):
        t = next(next_sk(t))
    return t


def audit():
    assert (size(SLOT), size(LOAD), size(DIV)) == (30, 46, 144)
    assert check(app(DIV, "n", "m"), expression("n", "m")) == 54
    check(app(SLOT, "i", "q"), app("i", K, cell("q", "i")))
    check((carry("m"), "q"), app("m", K, send((NEXT, "q")), K))
    assert prefix(app(LOAD, "g", "i"), 9) == app(
        "g", app(K, NEXT, "g", "i"), app(K, SLOT, "g", "i"))
    for m in range(1, 10):
        b = numeral(m)
        for r in range(m):
            state = wrap(m-1-r, send("q"))
            successor = wrap(m-2-r, send("q")) if r+1 < m else wrap(m-1, send((NEXT, "q")))
            check((state, carry(b)), successor)
            replay(app(b, LOAD, (K, state), ZERO, "h"), app("h", "q", value(r)))
    for n, m in [(0, 1), (7, 1), (7, 3), (8, 4), (2, 5), (13, 6)]:
        q, r = divmod(n, m)
        t = app(DIV, numeral(n), numeral(m))
        replay((t, "h"), app("h", value(q), value(r)))
        for op, answer in ((K, q), (RIGHT, r)):
            replay(app(t, op, "f", "x"), layers(answer))


def build(limit, divisors):
    data = dict(term=fmt(DIV).upper(), load=fmt(LOAD).upper(), rows=[])
    for m in range(1, divisors+1):
        row = []
        for n in range(limit+1):
            q, r = divmod(n, m)
            a, b = value(q), value(r)
            t = expression(numeral(n), numeral(m))
            head = 20*m + 14*n + 8*q + 2*r + (20 if n else 26)
            exposed = prefix((t, "h"), head)
            assert exposed[0][0] == "h"
            assert replay(exposed[0][1], a) == q+2
            assert replay(exposed[1], b) == r+4
            costs = [
                replay((t, "h"), app("h", a, b)),
                replay((t, K), a),
                replay((t, RIGHT), b),
            ]
            assert costs == [head+q+r+6, head+q+3, head+r+6]
            row.append(costs)
        data["rows"].append(row)
    return data


if __name__ == "__main__":
    audit()
    data = build(12, 5)
    print("144 leaves, 45 symbolic transitions, 65 pairs with both projections")
    print("7 divided by 3, joint and separate", data["rows"][2][7])
