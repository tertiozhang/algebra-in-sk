"""A single SK remainder term for all positive Church divisors."""
from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, I, K, S, NEXT, app, check, layers, numeral
from number_flip import replay
from transfer.terms import size

ZERO = numeral(0)


def send(a):
    """send(a) r reduces to r a."""
    return app(S, I, (K, a))


W = app(S, send(K), I)
C = app(S, app(S, (K, S), app(S, B, (K, NEXT))), (K, W))


def expression(n, m):
    """No division, branching or unrolling at construction time."""
    p = app(m, K, I, K)
    t = app(n, send(p), p)
    return app(m, C, (K, t), ZERO)


REM = abstract("nm", expression("n", "m"))


def wrap(j, t):
    for _ in range(j):
        t = K, t
    return t


def audit():
    assert size(C) == 26 and size(REM) == 97
    assert check(app(REM, "n", "m"), expression("n", "m")) == 48
    check((send("a"), "r"), ("r", "a"))
    check((W, "i"), app("i", K, "i"))
    check(app(C, "g", "i"), app("g", (NEXT, "i"), app("i", K, "i")))
    for m in range(1, 13):
        b = numeral(m)
        p = wrap(m-1, I)
        check(app(b, K, I, K), p)
        # Open t retains every option, including the ones an actual state drops.
        options = []
        i_term = ZERO
        for i in range(m):
            options.append(wrap(i, i_term))
            i_term = NEXT, i_term
        replay(app(b, C, (K, "t"), ZERO), app("t", *reversed(options)), False)
        for r in range(m):
            state = wrap(m-1-r, I)
            check((state, p), wrap(m-1-(r+1) % m, I))
            check(app(b, C, (K, state), ZERO, "f", "x"), layers(r))
    for n, m in [(0, 1), (7, 1), (8, 3), (12, 4), (11, 5)]:
        check(app(REM, numeral(n), numeral(m), "f", "x"), layers(n % m))


def build():
    data = dict(limit=12, divisors=5, c=fmt(C).upper(), term=fmt(REM).upper(), rows=[])
    for m in range(1, data["divisors"]+1):
        row = []
        for n in range(data["limit"]+1):
            r = n % m
            call = expression(numeral(n), numeral(m))
            steps = check(app(call, "f", "x"), layers(r))
            assert steps == 20*m + 14*n + 8*r + (7 if n else 13)
            row.append(steps)
        data["rows"].append(row)
    return data


if __name__ == "__main__":
    audit()
    data = build()
    print("One closed term,", size(REM), "leaves. All states and decoders through 12.")
    for m, row in enumerate(data["rows"], 1):
        print("divisor", m, "steps", row)
