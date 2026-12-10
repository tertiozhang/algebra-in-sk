"""Compile the exact mod-four grid into a higher-order SK search wrapper."""
from math import gcd

from analyze import fmt
from clock_bit import abstract, leaves
from diophantine_squares import GAP, MISS, READ, SEARCH, XY, observe, solve
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_division import replay
from number_remainder import send, wrap
from square_windows import full


def grids(m):
    """Infer exact Cartesian grids from projections. None denotes an empty row."""
    if m < 1:
        raise ValueError("Expected a positive modulus")
    rows = [[] for _ in range(m)]
    for x in range(m):
        for d in range(m):
            rows[(x*x+(x+d)**2) % m].append((x, d))

    def axis(values):
        first = min(values)
        stride = gcd(m, *(v-first for v in values))
        if first >= stride or len(values)*stride != m:
            raise ValueError("Missing progression entries")
        return stride, first

    out = []
    for row in rows:
        if not row:
            out.append(None)
            continue
        xs, gaps = (set(col) for col in zip(*row))
        if len(xs)*len(gaps) != len(row):
            raise ValueError("Missing Cartesian corner")
        out.append(axis(xs)+axis(gaps))
    return tuple(out)


def decode(row, reverse):
    a, b, c, d = row
    x, gap = ("v", "u") if reverse else ("u", "v")

    def scale(s, t):
        return t if s == 1 else app(B, numeral(s), t)

    def offset(r, t):
        for _ in range(r):
            t = NEXT, t
        return t

    left = scale(a, x)
    right = app(PLUS, left, scale(c, gap))
    return abstract("uvh", app("h", offset(b, left), offset(b+d, right)))


ROWS = grids(4)
R = wrap(3, I)
SKIP = K, (K, MISS)


def route(reverse):
    cases = [send(decode(g, reverse)) if g else SKIP for g in ROWS]
    return abstract("n", app("n", send(R), R, *(wrap(i, cases[i]) for i in range(3, -1, -1))))


ROUTES = tuple(route(i) for i in range(2))
PLANS = tuple(abstract("jn", app(route_term, "n", "j", "n")) for route_term in ROUTES)


def run(n, i, limit=250000):
    return observe(app(PLANS[i], SEARCH, numeral(n), READ, "m"), limit)


def scan(n, reverse, compiled):
    """Independent arithmetic trace of the monotone Grow/Scan path."""
    row = ROWS[n % 4] if compiled else (1, 0, 1, 0)
    if row is None:
        return None, 0
    a, b, c, d = row

    def point(u, v):
        i, j = (v, u) if reverse else (u, v)
        x = a*i+b
        return x, x+c*j+d if compiled or reverse else v

    u = v = probes = 0
    grow = True
    while True:
        x, y = point(u, v)
        probes += 1
        t = x*x+y*y
        if t == n:
            return (x, y), probes
        if grow and t < n:
            v += 1
        elif grow:
            assert v
            grow = False
            v -= 1
        elif t < n:
            u += 1
        elif v:
            v -= 1
        else:
            return None, probes


DISPLAY = (50, 7, 13, 25, 65, 169, 0)


def comparison(n):
    rows = []
    for i, decoder in enumerate((XY, GAP)):
        a, sa = solve(n, decoder)
        b, sb = run(n, i)
        p, pa = scan(n, i, False)
        q, pb = scan(n, i, True)
        assert a == b == p == q
        rows.append((a, pa, pb, sa, sb))
    return rows


def build():
    return dict(grids=ROWS, terms=[fmt(t).upper() for t in PLANS],
                examples=[dict(n=n, rows=comparison(n)) for n in DISPLAY])


def audit():
    accepted = []
    for m in range(1, 129):
        try:
            table = grids(m)
        except ValueError:
            assert 4 % m and (1+2**2) % m != 1 % m
            continue
        accepted.append(m)
        for x in range(2*m):
            for d in range(2*m):
                r = (x*x+(x+d)**2) % m
                for k, row in enumerate(table):
                    assert (r == k) == (row is not None and x % row[0] == row[1]
                                        and d % row[2] == row[3])
    assert accepted == [1, 2, 4]
    assert ROWS == ((2, 0, 2, 0), (1, 0, 2, 1), (2, 1, 2, 0), None)
    print("one exact grid", accepted, ROWS, [leaves(t) for t in PLANS])
    for r in range(4):
        replay(app(wrap(3-r, I), R), wrap((2-r) % 4, I))
    for plan in PLANS:
        for n in range(3, 68, 4):
            # Even a completely unspecified search operator is erased.
            replay(app(plan, "hole", numeral(n)), MISS)
    try:
        run(13, 0, limit=10)
    except RuntimeError as exc:
        assert "Unknown" in str(exc)
    else:
        raise AssertionError("A reduction timeout is not a miss")
    ref = full(10000)
    totals = [[0, 0] for _ in PLANS]
    for n in range(10001):
        for i in range(2):
            p, pa = scan(n, i, False)
            q, pb = scan(n, i, True)
            assert p == q == ref.get(n, (None, None))[i]
            assert (pb < pa if n else pa == pb == 1)
            totals[i][0] += pa
            totals[i][1] += pb
    print("integer probes through 10000", totals)
    costs = [[0]*6 for _ in PLANS]
    for n in range(66):
        for i, (pair, pa, pb, sa, sb) in enumerate(comparison(n)):
            assert pair == ref.get(n, (None, None))[i]
            for j, amount in enumerate((pa, pb, sa, sb, pa > pb, sa > sb)):
                costs[i][j] += amount
    assert costs == [[949, 359, 1649997, 783863, 65, 52],
                     [858, 356, 2255628, 839088, 65, 64]]
    print("probes, SK steps, strict improvements through 65", costs)
    for row in build()["examples"]:
        print(row)


if __name__ == "__main__":
    audit()
