"""Long division of factorial digits. A carry also measures a later digit jump."""
from math import factorial, gcd

from analyze import fmt
from clock_bit import abstract, leaves
from factoradic import DEAL, PREFIX, REPEAT, VALUE
from factorial_zeros import factors, threshold
from natural_numbers import B, I, K, NEXT, PLUS, TWO, app, numeral
from number_division import DIV
from number_steps import ZERO
from partitions import CONS, NIL, convert, number
from permutation_sign import ROW
from sk_engine import reduce_both


# d and v are the output digit and next remainder. Input digits arrive low index first.
CUT = abstract("qxru", app(DIV, app(PLUS, app(B, "r", "u"), "x"), "q"))
emit = abstract("dv", app("h", "d", app("t", (NEXT, "r"), "v")))
TURN = abstract("qhxtru", app(CUT, "q", "x", "r", "u", emit))
SPLIT = abstract("qawhz", app("w", app(TURN, "q", "h"), (K, (K, "z")), TWO, "a"))
STREAM = abstract("mc", app(PREFIX, "m", (REPEAT, "c")))
WORD = abstract("qacm", app(SPLIT, "q", "a", app(STREAM, "m", "c")))

# Skip i columns and use the incoming remainder to jump k complete periods.
advance = abstract("dv", app("t", (NEXT, "r"), "v"))
PASS = abstract("qctru", app(CUT, "q", "c", "r", "u", advance))
read = abstract("dv", app(PLUS, "d", app(B, "j", "u")))
JUMP = abstract("qcjru", app(CUT, "q", "c", "r", "u", read))
AT = abstract("qacij", app("i", app(PASS, "q", "c"), app(JUMP, "q", "c", "j"), TWO, "a"))


def start(q, a, c):
    """Smallest n >= 1 from which adding q to the index adds the carry."""
    b = q // gcd(q, a-2*c)
    return threshold(factors(b), 1) if b > 1 else 1


def build():
    return {k: fmt(t).upper() for k, t in (("word", WORD), ("at", AT))}


def plan(q, a, c, index):
    """Return a safe column and a number of q-column jumps, counting columns from 1."""
    if not (q >= 1 and 0 <= a < q and c in (0, 1) and index >= 1):
        raise ValueError("Expected q>0, 0<=a<q, constant digit 0 or 1 and positive index")
    first = start(q, a, c)
    jumps = max(0, (index-first)//q)
    return index-jumps*q, jumps


def digit(q, a, c, index, *, direct=False):
    n, j = plan(q, a, c, index)
    if direct:
        n, j = index, 0
    term = app(AT, *map(numeral, (q, a, c, n-1, j)))
    v, cost = reduce_both(app(term, "f", "x"))
    return number(v), cost


def columns(q, a, c, length):
    h = a
    for n in range(1, length+1):
        d, v = divmod((n+1)*h+c, q)
        yield d, h
        h = v


def audit():
    streams = checks = 0
    for q in range(1, 65):
        for a in range(q):
            for c in (0, 1):
                t = start(q, a, c)
                pairs = list(columns(q, a, c, max(12, 3*q)))
                for n, (d, h) in enumerate(pairs[:2*q], 1):
                    other, u = pairs[n+q-1]
                    assert 0 <= d <= n
                    assert (n >= t) == (h == u) == (other == d+h)
                    checks += 1
                if not c:
                    assert max((i for i, (d, _) in enumerate(pairs, 1) if d), default=0) == t-1
                if q <= 12:
                    w = app(WORD, *map(numeral, (q, a, c, 12)))
                    ds, _ = convert(app(w, CONS, NIL))
                    assert ds == tuple(d for d, _ in pairs[:12])
                    # Independent floor of each scaled prefix from the factorial series.
                    actual = 0
                    for i, d in enumerate(ds, 2):
                        actual = i*actual+d
                        e = sum(factorial(i)//factorial(j) for j in range(i+1))
                        assert actual == ((a-2*c)*factorial(i)+c*e)//q
                    assert digit(q, a, c, t+q)[0] == pairs[t+q-1][0]
                    streams += 1
    print(checks, "carry comparisons,", streams, "SK streams of length 12 and jumps")
    for q, a, c in [(4, 3, 1), (12, 11, 0)]:
        w = app(WORD, *map(numeral, (q, a, c, 3)))
        assert number(reduce_both(app(VALUE, w, "f", "x"))[0]) == 17
        assert convert(app(ROW, numeral(4), (DEAL, w)))[0] == (3, 4, 2, 1)
    assert [start(12, a, 1) for a in range(3)] == [3, 4, 1]
    assert plan(12, 0, 1, 14) == (14, 0)
    assert digit(12, 0, 1, 14)[0] == 6
    # Jumping from column 2 too early predicts 0+1 instead of 6.
    assert list(columns(12, 0, 1, 2))[-1] == (0, 1)
    for i in (15, 51, 12003):
        d, cost = digit(12, 0, 1, i)
        assert d == list(columns(12, 0, 1, i))[-1][0]
        raw = None
        if i < 60:
            v, raw = digit(12, 0, 1, i, direct=True)
            assert v == d
        print("Digit", i, "=", d, "jump steps", cost, "direct steps", raw)
    print("Leaf counts", leaves(WORD), leaves(AT))


if __name__ == "__main__":
    audit()
