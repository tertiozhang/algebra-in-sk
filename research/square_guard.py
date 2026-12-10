"""A common-prefix lower bound and a factor-preserving input for two squares."""
from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import abstract, leaves
from diophantine_squares import MISS, READ, SEARCH, observe, reference
from natural_numbers import B, I, K, NEXT, app, layers, numeral
from number_divisibility import repeat
from number_division import prefix, replay
from square_quarter import MODES, TWICE, arguments
from transfer.terms import step

# (c,k) denotes c times 4^k. Neither component needs to be canonical.
PAIR = abstract("uvh", app("h", "u", "v"))
EVAL = abstract("uv", app("v", (B, numeral(4)), "u"))
UP = abstract("z", app("z", TWICE, MISS))
FULL = abstract("jp", ("p", abstract("uv", app("v", UP, ("j", "u")))))
BASE_ONLY = abstract("jp", ("p", abstract("uv", ("j", "u"))))
YES = K, (K, "yes")
BASES = (1, 3, 50)
DEPTHS = tuple(range(7))


def packed(c, k):
    return app(PAIR, numeral(c), numeral(k))


def decide(t, limit=250000):
    t = app(t, YES, "no")
    other = upper(t)
    for steps in range(limit + 1):
        u = next(next_sk(t), None)
        v = step(other)
        if u is None:
            assert v is None and t == other and t in ("yes", "no")
            return t, steps
        assert v is not None
        t, other = u, v
    raise RuntimeError("Unknown: decision budget exhausted")


def bare_cost(t, target, limit=250000):
    for count in range(limit + 1):
        u = next(next_sk(t), None)
        if u is None:
            assert t == target
            return count
        t = u
    raise RuntimeError("Unknown: readout budget exhausted")


def constants(c, i):
    """Head and two readout costs at the fixed base with one pending K."""
    pairs = reference(c)
    goal = (pairs[0] if i == 0 else pairs[-1]) if pairs else None
    t = app(SEARCH, MODES[i], app(K, numeral(c), "unused"), "hit", "miss")
    for h in range(250001):
        if t == "miss":
            assert goal is None
            return None, h, 0
        if isinstance(t[0], tuple) and t[0][0] == "hit":
            assert goal is not None
            terms = arguments(t, "hit", 2)
            s = sum(bare_cost(app(v, "f", "x"), layers(n)) for v, n in zip(terms, goal))
            return goal, h, s
        t = next(next_sk(t))
    raise RuntimeError("Unknown: base search budget exhausted")


def test(c, k, i, fixed):
    pair, h, s = fixed
    j = SEARCH, MODES[i]
    p = packed(c, k)
    decision = decide(app(BASE_ONLY, j, p))
    assert decision == (("yes", h + 28) if pair else ("no", h + 26))
    value, cost = observe(app(FULL, j, p, READ, "m"))
    expected = tuple(x * 2**k for x in pair) if pair else None
    assert value == expected
    extra = 0 if k else 6  # K I for zero versus the positive numeral spine
    if pair:
        predicted = h + 27 + 42*k + (s + 26 + sum(pair)) * 2**k + extra
    else:
        predicted = h + 33 + 14*k + extra
    assert cost == predicted, (c, k, i, cost, predicted)
    return [value, cost, decision[1]]


def samples():
    for c in BASES:
        for i in range(2):
            fixed = constants(c, i)
            yield [c, i, [test(c, k, i, fixed) for k in DEPTHS]]


def build():
    def sk(t):
        leaves(t)
        return fmt(t).upper()
    return dict(pair=sk(PAIR), evaluate=sk(EVAL), full=sk(FULL), baseOnly=sk(BASE_ONLY),
                bases=BASES, depths=DEPTHS, rows=list(samples()))


def delayed(t, x):
    assert t[0] == (K, x)


def local_rules():
    # The marked successor exposes its action in five head steps.
    assert prefix(app(NEXT, "u", "a", "b"), 5) == ("a", app("u", "a", "b"))
    assert prefix(app(I, "a", "b"), 2) == ("a", "b")
    p = app(PAIR, "u", "v")
    arg, = arguments(prefix(app(BASE_ONLY, "j", p), 26), "j", 1)
    delayed(arg, "u")
    move, seed = arguments(prefix(app(FULL, "j", p), 33), "v", 2)
    delayed(move, UP)
    a, b = arguments(prefix((move, "z"), 5), "z", 2)
    delayed(a, TWICE)
    delayed(b, MISS)
    arg, = arguments(prefix(seed, 3), "j", 1)
    delayed(arg, "u")
    # A divergent exponent is a strictness probe only, outside the input domain.
    delta = abstract("x", ("x", "x"))
    for c in (1, 3):
        for d in MODES:
            def ask(tail):
                return decide(app(BASE_ONLY, (SEARCH, d), app(PAIR, numeral(c), tail)))
            assert ask("hole") == ask((delta, delta)) == ask(I)


def unary_probe(n, d):
    """First demand on the open tail. The proof covers arbitrary solvers."""
    t = app(SEARCH, d, repeat(NEXT, n-1, "hole"), YES, "no")
    for count in range(250001):
        z = t
        while isinstance(z, tuple):
            z = z[0]
        if z == "hole":
            assert count >= 5*(n-1)
            return count
        assert z not in ("yes", "no")
        t = next(next_sk(t))
    raise RuntimeError("Unknown: open prefix budget exhausted")


def audit():
    local_rules()
    for c in range(6):
        for k in range(3):
            assert replay(app(packed(c, k), EVAL, "f", "x"), layers(c * 4**k)) > 0
    for n in range(1, 18):
        for d in MODES:
            demanded = unary_probe(n, d)
            tag, steps = decide(app(SEARCH, d, numeral(n)))
            assert tag == ("yes" if reference(n) else "no")
            assert steps >= demanded + 2
    for c in (0, 4, 5, 7, 12, 25):
        for i in range(2):
            fixed = constants(c, i)
            for k in range(3):
                pair = test(c, k, i, fixed)[0]
                answers = reference(c * 4**k)
                assert pair == ((answers[0] if i == 0 else answers[-1]) if answers else None)
    for c, i, row in samples():
        print("base", c, "goal", i, "decision", row[0][2], "full", [r[1] for r in row])
        if c == 50:
            assert row[4] == [[(16, 112), 19283, 14460], [(80, 80), 7964, 5365]][i]
    print("34 open-tail probes, 78 full answers and 78 decisions checked")


if __name__ == "__main__":
    audit()
