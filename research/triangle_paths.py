"""Integer-sided triangles from a single SK iteration and two adjacent matchings."""
from fractions import Fraction
from itertools import combinations_with_replacement

from analyze import fmt
from clock_bit import abstract
from inverse_totients import EMPTY, ONE, UNION
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_remainder import REM
from number_steps import ZERO
from partitions import number, reduce_both

# State at n: U[n:n+2], V[n-4:n], T[n:n+3].  Negative slots contain zero.
START = abstract("zuh", app("h", "u", *(["z"]*8)))
NAMES = "xybcfgijl"
TAKE = abstract(NAMES, "i")
SHIFT = abstract("v", app("h", "y", ("r", "x"), "c", "f", "g", "v",
                          "j", "l", ("e", app("a", "v", "i"))))
STEP = abstract("ardeth", ("t", abstract(NAMES, (SHIFT, app("a", "x", ("d", "b"))))))
RUN = abstract("nardezu", app("n", app(STEP, "a", "r", "d", "e"),
                                     app(START, "z", "u"), TAKE))
COUNT = abstract("n", app(RUN, "n", PLUS, I, I, I, ZERO, I))

LIFT = abstract("pfhz", app("f", abstract("xr", app("h", ("p", "x"), "r")), "z"))
ORIGIN = abstract("h", app("h", ZERO, ZERO, ZERO))
R = abstract("th", ("t", abstract("xyz", app("h", "x", (NEXT, "y"), (NEXT, "z")))))
D = abstract("th", ("t", abstract("xyz", app("h", (NEXT, "x"), (NEXT, "y"),
                                             (NEXT, (NEXT, "z"))))))
E = abstract("th", ("t", abstract("xyz", app("h", (NEXT, "x"), (NEXT, "y"), (NEXT, "z")))))
TRIANGLES = abstract("n", app(RUN, "n", UNION, (LIFT, R), (LIFT, D), (LIFT, E),
                              EMPTY, (ONE, ORIGIN)))
SHOW = abstract("bcd", app("p", *(app(v, "f", "x") for v in "bcd")))
ITEM = abstract("vt", app("q", ("v", SHOW), "t"))
EMIT = abstract("pqfx", ITEM)


def read_count(n):
    v, steps = reduce_both(app(COUNT, numeral(n), "f", "x"))
    return number(v), steps


def read_triangles(n):
    v, steps = reduce_both(app(TRIANGLES, numeral(n), app(EMIT, "tri", "item", "f", "x"), "nil"))
    rows = []
    while v != "nil":
        (name, triple), v = v
        ((tag, x), y), z = triple
        assert name == "item" and tag == "tri"
        rows.append(tuple(number(t) for t in (x, y, z)))
    return sorted(rows), steps

# The input t is the predecessor of the modulus. Multiplying by t negates.
def total(xs):
    v = xs[-1]
    for x in reversed(xs[:-1]):
        v = app(PLUS, x, v)
    return v


NEG = app(B, "t", total("xyf"))
POS = total(["b", "c", "c", "d", NEG])
PREDICT = abstract("txyzbcdef", app(REM, (NEXT, POS), (NEXT, "t")))
STOP = K, ZERO


def forecast(m, window):
    assert m > 1 and len(window) == 8 and all(0 <= x < m for x in window)
    v, steps = reduce_both(app(PREDICT, numeral(m-1), *map(numeral, window), "f", "x"))
    return number(v), steps


def direct(n):
    return [(a, b, n-a-b) for a in range(1, n//3+1) for b in range(a, (n-a)//2+1)
            if a+b > n-a-b]


def nearest(n):
    return ((n + 3*(n % 2))**2 + 24)//48


def build():
    def closed(t):
        s = fmt(t).upper()
        assert set(s) <= set("SK ()")
        return s
    return dict(count=closed(COUNT), triangles=closed(TRIANGLES), predict=closed(PREDICT),
                emit=closed(EMIT), limit=25)

def chains(n):
    # One member for every odd q and gap d whose interval contains n.
    for q in range(1, n//3+1, 2):
        for d in range((n-3*q+3)//4, (n-3*q)//2+1):
            k = n-3*q-2*d
            yield (q+(k+1)//2, q+d, q+d+k//2)


def collisions(sign):
    alive = set(range(3))
    rejected = {}
    for n in range(4, 31, 2):
        for j in sorted(alive):
            hits = {}
            for row in direct(n):
                moved = tuple(sorted(x+(i == j)*sign for i, x in enumerate(row)))
                assert min(moved) > 0 and sum(moved[:2]) > moved[2]
                if moved in hits:
                    rejected[j] = (hits[moved], row, moved)
                    alive.remove(j)
                    break
                hits[moved] = row
    assert alive == ({0} if sign < 0 else {2})
    return rejected


def geometry():
    print("collisions", collisions(-1), collisions(1))
    count = 0
    for n in range(301):
        rows = direct(n)
        assert rows == sorted(chains(n)) and len(rows) == nearest(n)
        count += len(rows)
        if n % 2 == 0:
            continue
        starts = {(a,b,c) for a,b,c in rows if b == c}
        ends = {(a,b,c) for a,b,c in rows if a == b}
        assert set(rows)-starts == {(a,b,c+1) for a,b,c in direct(n-1)}
        assert set(rows)-ends == {(a-1,b,c) for a,b,c in direct(n+1)}
    print("triangles through perimeter 300", count)


def determinant():
    h = [[Fraction(nearest(i+j)) for i in range(9)] for j in range(9)]
    det = 1
    for i in range(9):
        j = next(k for k in range(i,9) if h[k][i])
        if j != i:
            h[i], h[j] = h[j], h[i]
            det *= -1
        det *= h[i][i]
        for j in range(i+1, 9):
            ratio = h[j][i] / h[i][i]
            h[j] = [x-ratio*y for x,y in zip(h[j], h[i])]
    return det


def memory():
    assert determinant() == 1
    checked = 0
    for m in range(2, 101):
        p = 12*m
        vals = [nearest(n) % m for n in range(2*p)]
        assert vals[:p] == vals[p:]
        assert vals[p-5:p+4] == [0]*8+[1]
        assert len({tuple(vals[n:n+8]) for n in range(p)}) == p
        checked += p
    print("distinct eight-term windows, moduli 2 to 100", checked)

    # Check the affine predictor and the pair of ambiguous shorter windows
    # for general weighted sums, including repeated weights and shifted starts.
    cases = 0
    for size in range(1, 5):
        for weights in combinations_with_replacement(range(1, 6), size):
            degree = sum(weights)
            den = [1]
            for w in weights:
                den = [a-b for a,b in zip(den+[0]*w, [0]*w+den)]
            q = [sum(den[:i+1]) for i in range(degree)]
            for start in range(degree):
                seq = [int(n == start) for n in range(80)]
                for w in weights:
                    for n in range(w, len(seq)):
                        seq[n] += seq[n-w]
                for n in range(degree-1, len(seq)):
                    assert sum(c*seq[n-j] for j,c in enumerate(q)) == 1
                # Extend the first state backwards using the unit leading
                # coefficient, checking the zero block before the first 1.
                past = seq[:degree]
                for _ in range(degree-1-start):
                    previous = -sum(c*x for c,x in zip(den[:-1],reversed(past))) // den[-1]
                    past.insert(0, previous)
                assert past[:degree] == [0]*(degree-1)+[1]
                cases += 1
    print("weight multisets with shifts", cases)


def audit_sk():
    steps = []
    for n in range(26):
        expected = direct(n)
        count, nc = read_count(n)
        rows, nr = read_triangles(n)
        assert rows == expected and count == len(rows)
        steps.extend([nc, nr])
    for n in range(3, 26, 2):
        for r,d,idx in ((STOP,I,0), (I,STOP,1)):
            t = app(RUN, numeral(n), PLUS, r, d, I, ZERO, I)
            v, cost = reduce_both(app(t, "f", "x"))
            assert number(v) == sum(t[idx] == t[idx+1] for t in direct(n))
            steps.append(cost)
    print("list, count and endpoint readings", len(steps))
    for m in range(2, 9):
        for n in range(12*m):
            w = [nearest(j)%m for j in range(n, n+8)]
            v, cost = forecast(m, w)
            assert v == nearest(n+8)%m
            steps.append(cost)
    print("dual reductions, peak steps", len(steps), max(steps))


if __name__ == "__main__":
    geometry()
    memory()
    audit_sk()
    build()
