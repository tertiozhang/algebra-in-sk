"""Quarter a target in pure SK and audit exact costs on powers of four."""
import sys

from analyze import fmt
from clock_bit import abstract, leaves
from diophantine_squares import GAP, HIT, MISS, READ, SEARCH, XY, observe, reference, solve
from natural_numbers import B, I, K, NEXT, TWO, app, numeral
from number_division import prefix, replay, value
from number_steps import T, ZERO
from square_descent import run as halve

TWICE = abstract("xy", app(HIT, app(B, TWO, "x"), app(B, TWO, "y")))
TURN = abstract("tabcd", app("t", "b", "c", "d", app(B, "a", NEXT)))
START = abstract("abcd", app("a", ZERO))
AGAIN = abstract("q", app("r", "r", "j", "q", TWICE, MISS))
FALLBACK = K, ("j", "n")
SPLIT = app("n", TURN, START, AGAIN, FALLBACK, FALLBACK, FALLBACK)
BODY = abstract("rjn", app("n", (K, SPLIT), app(HIT, ZERO, ZERO)))
QUARTER = app(BODY, BODY)
MODES = (XY, GAP)


def quarter(n, d):
    # The initial upper-case copy of a unary input has depth n + O(1).
    # Restore the caller's limit. The SK contraction budget stays unchanged.
    old = sys.getrecursionlimit()
    try:
        if n > 4096:
            raise ValueError("Replay range is 0 through 4096")
        sys.setrecursionlimit(max(old, n + 512))
        return observe(app(QUARTER, (SEARCH, d), numeral(n), READ, "m"))
    finally:
        sys.setrecursionlimit(old)


def costs(k):
    """Control, then two totals, in the original reader and reduction order."""
    assert k >= 1
    control = 40 * 4**k + k*k + 107*k + 64
    return [control] + [control + a * 2**k + 34*k + b
                        for a, b in ((50, 490), (146, 1340))]


def arguments(t, name, n):
    args = []
    for _ in range(n):
        t, v = t
        args.append(v)
    assert t == name
    return args[::-1]


def local_rules():
    # Stop at the stated head, leaving unselected branches completely raw.
    # A discarded argument can be any expression, even a divergent one.
    assert prefix(app(NEXT, "u", "v", "w"), 5) == ("v", app("u", "v", "w"))
    assert prefix(app(T, "u", "v"), 5) == ("v", app(K, "u", "v"))
    branches = arguments(prefix(app(BODY, "r", "j", "n"), 16), "n", 2)
    move, seed, again, *others = arguments(prefix((branches[0], "z"), 43), "n", 6)
    assert move == app(K, TURN, "n") and seed == app(K, START, "n")
    assert all(prefix((v, "q"), 4) == ("j", "n") for v in others)
    r, j, q, hit, miss = arguments(prefix((again, "q"), 26), "r", 5)
    assert (r, j, q) == ((I, "r"), "j", "q")
    assert prefix(hit, 3) == TWICE and prefix(miss, 3) == MISS
    a, b, c, delay = arguments(prefix(app(TURN, "t", "a", "b", "c", "d"), 20), "t", 4)
    assert (a, b, c) == ("b", "c", "d")
    assert prefix((delay, "z"), 15) == ("a", app(K, NEXT, "a", "z"))
    assert prefix(app(START, "a", "b", "c", "d"), 12) == ("a", app(K, ZERO, "a"))
    # Each output coordinate is read twice, with distinct fixed overheads.
    x, y = arguments(prefix(app(TWICE, "x", "y", "c", "m"), 31), "c", 2)
    for t, var, extra in ((x, "x", 12), (y, "y", 14)):
        assert replay(app(t, "f", "z"), app(var, "f", app(var, "f", "z"))) == extra
    assert prefix(app(B, TWO, "x", "f", "z"), 9) == app("x", "f", app(I, ("x", "f"), "z"))
    x, y = arguments(prefix(app(READ, "x", "y"), 9), "p", 2)
    for t, var, u, v, steps in ((x, "x", "f", "a", 4), (y, "y", "g", "b", 5)):
        assert prefix(t, steps) == app(var, app(K, u, var), app(K, v, var))
    # A quotient of one still has one pending K at each constructor.
    one = app(K, NEXT, "u", app(K, ZERO, "v"))
    for d, steps, left, right in ((XY, 496, 6, 17), (GAP, 1346, 44, 75)):
        x, y = arguments(prefix(app(SEARCH, d, one, "c", "m"), steps), "c", 2)
        assert replay(app(x, "f", "a"), "a") == left
        assert replay(app(y, "g", "b"), ("g", "b")) == right
    for n in range(25):
        choices = "abcd"
        replay(app(numeral(n), TURN, START, *choices), (choices[n % 4], value(n // 4)))


def powers():
    for k in range(1, 7):
        n = 4**k
        control, *totals = costs(k)
        for d, expected in zip(MODES, totals):
            assert quarter(n, d) == ((0, 2**k), expected)
        yield [k, control, *totals]


def build():
    leaves(QUARTER)
    return dict(term=fmt(QUARTER).upper(), rows=list(powers()))


def audit():
    assert [leaves(t) for t in (TWICE, TURN, START, BODY, QUARTER)] == [60, 41, 18, 271, 542]
    local_rules()
    targets = sorted(set(range(21)) | {25, 40, 50, 64, 80, 100, 128, 200})
    for n in targets:
        pairs = reference(n)
        for d in MODES:
            want = (pairs[0] if d == XY else pairs[-1]) if pairs else None
            assert quarter(n, d)[0] == want
    assert quarter(50, XY)[1] == 16264 > solve(50, XY)[1]
    print("mixed targets", len(targets), "two goals")
    for k, control, direct, gap in powers():
        print("power", k, "control", control, "direct", direct, "gap", gap)
        if k <= 4:
            previous = [halve(4**k, d, MODES[1-i], 2*k) for i, d in enumerate(MODES)]
            assert all(pair == (0, 2**k) for pair, _ in previous)
            print("two half layers per quarter", [cost for _, cost in previous])
    assert solve(64, XY)[1] == 8497 and solve(64, GAP)[1] == 95194


if __name__ == "__main__":
    audit()
