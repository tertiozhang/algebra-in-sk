"""Exact local exchanges between representations by divisors of 2^(m-1) p^b."""
from collections import defaultdict, deque
from itertools import product

from analyze import fmt
from clock_bit import I, abstract, app, leaves
from natural_numbers import NEXT, PLUS, numeral
from number_choice import V6, choose
from partitions import number
from sk_engine import reduce_both

ZERO = numeral(0)
DOWN = abstract("guvwz", ("u", app("g", ZERO, I, "u", "v", "w", "z")))
SAME = abstract("guvwz", ("v", app("g", ZERO, ZERO, "u", "v", "w", "z")))
UP = abstract("guvwz", ("w", app("g", I, ZERO, "u", "v", "w", "z")))
STEP = abstract("xygab", (choose(V6, app(PLUS, "x", "a"), app(PLUS, "y", "b"),
                                     DOWN, SAME, UP), "g"))
END = abstract("abuvwz", "z")
LIMIT = 200000


def trail(x, y):
    assert len(x) == len(y)
    t = END
    for a, b in reversed(list(zip(x, y))):
        t = app(STEP, numeral(a), numeral(b), t)
    return app(t, ZERO, ZERO)


def read(x, y, p, cap):
    if not (len(x) == len(y) > 0 and 2 <= p <= cap <= 2*p-2 and
            all(0 <= d <= cap for d in x+y) and value(x, p) == value(y, p)):
        raise ValueError("require equal totals and digits in a one-carry range")
    t = trail(x, y)
    word, a = reduce_both(app(t, "down", "stay", "up", "end"), LIMIT)
    length, b = reduce_both(app(t, NEXT, I, NEXT, ZERO, "f", "x"), LIMIT)
    out = []
    while word != "end":
        name, word = word
        out.append({"down": -1, "stay": 0, "up": 1}[name])
    return tuple(out), number(length), max(a, b)


def value(x, p):
    return sum(d*p**i for i, d in enumerate(x))


def carries(x, y, p):
    q = 0
    trace = []
    for a, b in zip(x, y):
        q, r = divmod(a-b+q, p)
        assert r == 0
        trace.append(q)
    assert q == 0
    return tuple(trace)


def path(x, y, p, cap):
    """Move one layer boundary at a time, clearing a full/empty neighbor first."""
    assert len(x) == len(y) and value(x, p) == value(y, p)
    assert all(0 <= d <= cap for d in x+y) and cap >= p
    row = list(x)
    yield tuple(row)
    while tuple(row) != y:
        i = next(j for j, d in enumerate(row) if d != y[j])
        sign = 1 if row[i] > y[i] else -1
        while row[i+1] == (cap if sign == 1 else 0):
            i += 1
        row[i] -= sign*p
        row[i+1] += sign
        assert 0 <= row[i] <= cap and 0 <= row[i+1] <= cap
        yield tuple(row)


CASES = ((5, (1, 4), (6, 3)), (5, (5, 7, 0), (0, 3, 1)),
         (5, (5, 4, 4, 0), (0, 0, 0, 1)), (5, (5, 0, 1), (0, 6, 0)),
         (7, (0, 4), (7, 3)), (11, (2, 8), (13, 7)))


def terms():
    def sk(t):
        return fmt(t).upper()
    return dict(step=sk(STEP), end=sk(END), one=sk(I), zero=sk(ZERO), succ=sk(NEXT),
                examples=[dict(p=p, x=x, y=y) for p, x, y in CASES])


def distances(start, p, cap):
    """Independent graph search, used only for small checks."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        x = queue.popleft()
        for i in range(len(x)-1):
            for s in (1, -1):
                y = list(x)
                y[i] -= p*s
                y[i+1] += s
                if not all(0 <= d <= cap for d in y):
                    continue
                t = tuple(y)
                if t not in dist:
                    dist[t] = dist[x]+1
                    queue.append(t)
    return dist


def verify():
    checked = sk = triples = peak = 0
    for p, m, b in ((3, 2, 4), (5, 3, 3), (7, 3, 2), (3, 3, 2)):
        cap = 2**m-1
        fibers = defaultdict(list)
        for x in product(range(cap+1), repeat=b+1):
            fibers[value(x, p)].append(x)
        assert len(fibers) == 1+value([cap]*(b+1), p)
        for rows in fibers.values():
            coords = {x: carries(x, rows[0], p) for x in rows}
            points = set(coords.values())
            for x in rows:
                dist = distances(x, p, cap)
                assert set(dist) == set(rows)
                for y in rows:
                    trace = carries(x, y, p)
                    assert dist[y] == sum(map(abs, trace)) == len(list(path(x, y, p, cap)))-1
                    checked += 1
                    if cap < 2*p-1:
                        word, steps, cost = read(x, y, p, cap)
                        assert word == trace and steps == dist[y]
                        sk += 1
                        peak = max(peak, cost)
            for a, c, d in product(points, repeat=3):
                middle = tuple(sorted(t)[1] for t in zip(a, c, d))
                assert middle in points
                triples += 1
        if cap < 2*p-1:
            assert len(fibers[p**b]) == b+1
            assert sum(map(abs, carries(fibers[p**b][0], fibers[p**b][-1], p))) == b
        print(p, m, b, "totals", len(fibers))
    for p, x, y in CASES:
        cap = 2**p.bit_length()-1
        word, steps, cost = read(x, y, p, cap)
        assert word == carries(x, y, p) and steps == len(list(path(x, y, p, cap)))-1
        print(p, x, y, word, steps, cost)
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        m = p.bit_length()
        cap = 2**m-1
        half = cap*(p+1)//2
        assert half < p*p
        ways = [(half-p*d, d) for d in range(cap+1) if 0 <= half-p*d <= cap]
        assert len(ways) == 2 and all(a+b == cap for a, b in zip(*ways))
        assert read(*ways, p, cap)[1] == 1
    x, y = (0, 0, 1), (6, 1, 0)
    assert carries(x, y, 3) == (-2, -1, 0)
    assert number(reduce_both(app(trail(x, y), NEXT, I, NEXT, ZERO, "f", "x"), LIMIT)[0]) == 2
    try:
        read(x, y, 3, 7)
    except ValueError:
        pass
    else:
        raise AssertionError("unsafe digit bound accepted")
    print("ordered pairs", checked, "medians", triples, "SK checks", sk,
          "peak", peak, "step leaves", leaves(STEP))


if __name__ == "__main__":
    verify()
