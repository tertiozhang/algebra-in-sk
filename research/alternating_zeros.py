"""Two moves that erase in isolation and compute when alternated."""
from functools import cache
from itertools import product

from clock_bit import abstract, leaves
from equation_terms import atoms
from natural_numbers import B, I, K, NEXT, S, TIMES, app, numeral
from number_steps import ZERO
from partitions import reduce_both
from rational_paths import PAIR
from synthesize import candidates, check_law, solve


LAWS = ("J(E, f)=E", "J(D(x), f)=f(x)")
DELTA = app(S, I, I)
THETA = app(S, (K, K), DELTA)
DIRECT = abstract("t", ("t", K))
SOME = abstract("xzh", ("h", "x"))


def synthesize():
    expected = {(j, K, SOME) for j in (DIRECT, DELTA)}
    for method in ("enumerate", "holes", "adaptive"):
        hits, stats, eqs = solve("JED", LAWS, bound=2, extra=2, limit=None, strategy=method)
        assert {tuple(sol[x] for x in "JED") for sol in hits} == expected
        print(method, stats["product"], stats["tested"], stats["unresolved"], stats["solutions"])
        extra, s, _ = solve("JED", LAWS, bound=2, extra=2, limit=None, strategy=method, refine_unknown=True)
        assert extra == hits and not s["unresolved"]
    return eqs


def nf(t):
    return reduce_both(t, 20000)[0]


def ports():
    # Left and right use two copies of the same optional value.
    empty = app(PAIR, K, K)
    left = abstract("x", app(PAIR, (SOME, "x"), K))
    right = abstract("x", app(PAIR, K, (SOME, "x")))
    return empty, left, right


EMPTY, LEFT, RIGHT = ports()


@cache
def moves(j, e=K, d=SOME):
    send = app(j, ("t", K), app(B, d, "f"))
    back = app(j, ("t", ZERO), app(B, d, "f"))
    u = abstract("ft", app(PAIR, e, send))
    v = abstract("ft", app(PAIR, back, e))
    return u, v


def verify():
    for j in (DIRECT, DELTA):
        u, v = moves(j)
        pairs = [
            (app(u, "f", app(u, "g", "t")), EMPTY),
            (app(v, "f", app(v, "g", "t")), EMPTY),
            (app(u, "f", (LEFT, "x")), (RIGHT, ("f", "x"))),
            (app(v, "g", (RIGHT, "x")), (LEFT, ("g", "x"))),
            (app(v, "g", app(u, "f", (LEFT, "x"))), (LEFT, ("g", ("f", "x")))),
        ]
        for lhs, rhs in pairs:
            assert nf(lhs)==nf(rhs)
        print("SK leaves:", leaves(j), leaves(u), leaves(v))
        print("SK steps:",[reduce_both(t, 5000)[1] for t,_ in pairs])

def join(eqs):
    """Independent classification by joining the two laws on J."""
    hits, rest = [], []
    discarded = 0
    for j in candidates(2, 2, 2):
        def valid(i, name, arity):
            for x in candidates(arity, 2, 2):
                verdict, _ = check_law(eqs[i], {"J":j, name:x}, 64)
                if verdict != "refuted":
                    yield x, verdict

        for (e, s), (d, t) in product(valid(0, "E", 0), valid(1, "D", 1)):
            if s == t == "proved":
                hits.append((j, e, d))
            elif "x" not in atoms(nf((d, "x"))) or "f" not in atoms(nf(app(j, "p", "f"))):
                discarded += 1
            else:
                rest.append((j, e, d))
    assert set(hits) == {(j, K, SOME) for j in (DIRECT, DELTA)}
    assert discarded == 48 and set(rest) == {(DELTA, e, SOME) for e in (DELTA, THETA)}
    print("Joined, erased, remaining:", len(hits), discarded, len(rest))


# One fixed alternating pair can carry a program g and its current input x.
# An active left port holds Pair g x, an active right port holds its update.
ADVANCE = abstract("p", ("p", abstract("gx", app(PAIR, "g", ("g", "x")))))
U, V = moves(DIRECT)
WRITE = U, ADVANCE
RETURN = V, I
CYCLE = app(B, RETURN, WRITE)
BEGIN = abstract("gx", (LEFT, app(PAIR, "g", "x")))
READ = abstract("p", app(DIRECT, ("p", K), abstract("z", ("z", ZERO))))
RUN = abstract("ngx", (READ, app("n", CYCLE, app(BEGIN, "g", "x"))))


def build():
    from analyze import fmt

    left = abstract("u", ("l", ("u", ZERO)))
    right = abstract("u", ("r", ("u", ZERO)))
    see = abstract("elrp", ("p", abstract("ab", app("a", app("b", "e", right), left))))
    double = abstract("m", (NEXT, app(TIMES, numeral(2), "m")))
    ops = dict(begin=BEGIN, write=WRITE, back=RETURN, see=see, double=double,
               empty=EMPTY, direct=DIRECT, self=DELTA, some=SOME, run=RUN)
    return {name:fmt(t).upper() for name,t in ops.items()}


def work():
    for j in (DIRECT, DELTA):
        u, v = moves(j)
        for op in (u, v):
            assert nf(app(op, "f", EMPTY)) == nf(EMPTY)
            # Neither the map nor an untyped input need normalize.
            omega = DELTA, DELTA
            assert nf(app(op, omega, app(op, omega, omega))) == nf(EMPTY)
    assert nf(app(DIRECT, DELTA, "h")) == K
    one = app(CYCLE, app(BEGIN, "g", "x"))
    assert nf(one) == nf(app(BEGIN, "g", ("g", "x")))
    assert nf((READ, one)) == ("g", "x")
    print("Fixed program leaves:", leaves(RUN))
    for n in range(9):
        out, steps = reduce_both(app(RUN, numeral(n), "g", "x"), 1_000_000)
        expected = "x"
        for _ in range(n):
            expected = "g", expected
        assert out == expected
        print("Cycles, contractions:", n, steps)
    # Iterate the update m -> 2m+1; no intermediate decoding.
    update = abstract("m", (NEXT, app(TIMES, numeral(2), "m")))
    for n in range(8):
        out, steps = reduce_both(app(RUN, numeral(n), update, ZERO, "tick", "end"), 2_000_000)
        value = 0
        while out != "end":
            tag, out = out
            assert tag == "tick"
            value += 1
        assert value == 2**n-1
    print("Seven iterations:", value, steps)


if __name__ == "__main__":
    join(synthesize())
    verify()
    work()
