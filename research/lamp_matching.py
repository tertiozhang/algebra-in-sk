"""One SK verifier for finite matchings read from squarefree successors."""
from functools import cache
from itertools import product
from math import gcd, isqrt, lcm

from analyze import fmt
from clock_bit import abstract, app, leaves
from observable_states import selector
from paradox import K, S
from sk_engine import reduce_both
from successor_lamps import free

YES, NO = K, (S, K)
# g u v returns u for no hits, v for one, NO for two or more.
STEP = abstract("fxguv", app(("f", "x"), app("g", "v", NO), app("g", "u", "v")))
ONE = abstract("zf", app("z", (STEP, "f"), K, NO, YES))
ALL = abstract("zf", app("z", abstract("xg", app(("f", "x"), "g", NO)), YES))
ROWS = abstract("rc", app(ALL, "r", abstract("x", app(ONE, "c", "x"))))
COLS = abstract("rc", app(ALL, "c", abstract("y", app(ONE, "r", abstract("x", ("x", "y"))))))
MATCH = abstract("rc", app(ROWS, "r", "c", app(COLS, "r", "c"), NO))
CONS = abstract("xtfz", app("f", "x", app("t", "f", "z")))


def listing(items):
    out = NO
    for item in reversed(items):
        out = app(CONS, item, out)
    return out


@cache
def columns(n):
    return listing([selector(n, i) for i in range(n)])


@cache
def row(bits):
    return abstract("b", app("b", *(YES if bit else NO for bit in bits)))


def rows(matrix):
    return listing([row(bits) for bits in matrix])


def read(matrix, n):
    assert all(len(bits) == n for bits in matrix)
    answer, steps = reduce_both(app(MATCH, rows(matrix), columns(n), "yes", "no"), 100000)
    assert answer in ("yes", "no")
    return answer == "yes", steps


def sample(c):
    assert gcd(c, 2*11*13) == 1
    return tuple(tuple(free(c*a*b+1, 2) for b in (11, 13)) for a in (2, 4))


def patterns(cap):
    # Sieve all four columns together. If q divides a, there is no hit.
    # Otherwise a*c + 1 is a multiple of q^2 on just one progression.
    off = [0]*(cap+1)
    for i, a in enumerate((22, 26, 44, 52)):
        for q in range(2, isqrt(a*cap+1)+1):
            if gcd(q, a) != 1:
                continue
            first = (-pow(a, -1, q*q)) % (q*q)
            for c in range(first, cap+1, q*q):
                off[c] |= 1 << i
    found = {}
    for c in range(1, cap+1, 2):
        if c % 11 and c % 13:
            m = tuple(tuple(not off[c] & (1 << (2*i+j)) for j in range(2)) for i in range(2))
            found.setdefault(m, c)
            if len(found) == 16:
                break
    return found


def terms():
    def sk(t):
        return fmt(t).upper()
    return dict(match=sk(MATCH), cols=sk(columns(2)), cons=sk(CONS), empty=sk(NO),
                pairs=[sk(row((a, b))) for a, b in product((False, True), repeat=2)],
                codes=[dict(c=c, bits=[int(x) for r in m for x in r])
                       for m, c in patterns(5000).items()])


def verify():
    tested = passed = peak = 0
    for m, n in product(range(4), repeat=2):
        for bits in product((False, True), repeat=m*n):
            matrix = tuple(bits[i*n:(i+1)*n] for i in range(m))
            expected = m == n and all(sum(r) == 1 for r in (*matrix, *zip(*matrix)))
            ok, steps = read(matrix, n)
            assert ok == expected
            tested += 1
            passed += int(ok)
            peak = max(peak, steps)
    print("SK leaves", leaves(MATCH), "matrices", tested, "accepted", passed, "peak", peak)
    found = patterns(5000)
    assert len(found) == 16
    assert len(patterns(4866)) == 15
    oracle = {}
    for c in range(1, 5001):
        if gcd(c, 286) == 1:
            oracle.setdefault(sample(c), c)
    assert found == oracle
    assert [c for m, c in found.items() if read(m, 2)[0]] == [1, 23]
    print("patterns", len(found), "last first witness", max(found.values()))
    # Tag sets {11}, {13} and their union certify 1 + 1 = 2 at prime 2.
    for tag, code in ((11, 1), (13, 3)):
        assert gcd(code, 2*tag) == 1
        assert read(((free(lcm(2, tag, code)+1, 2),),), 1)[0]
    assert read(sample(1), 2)[0]
    assert not read(sample(3), 2)[0]


if __name__ == "__main__":
    verify()
