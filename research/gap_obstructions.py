"""Certificates for two mex recurrences and the cost of leaving a tight triple."""
from bisect import bisect_right
from fractions import Fraction as F
from math import comb

from gap_sums import prefix
from natural_numbers import PLUS, app, layers, numeral
from partitions import reduce_both


def candidate(k, c, size):
    """Dummy zero at the front. Extend the proposed seeds by recurrence."""
    if c == 1 and k >= 2:
        b = list(range(k+1)) + [k+2]
    elif c == 2 and k >= 8:
        b = list(range(k)) + [k+1, k+2, k+4]
    else:
        raise ValueError("outside the claimed ranges")
    while len(b) <= size:
        b.append(b[-1]+b[-k-1])
    return b


def upper(b, gap):
    m = [0]
    for j in range(1, len(b)):
        m.append(b[j]+m[max(0, j-gap)])
    return m


def add(x, y):
    return app(PLUS, x, y)


def replay():
    # A decomposition of a nonnegative difference is supplied as an addition.
    b = candidate(8, 2, 26)
    m = upper(b, 6)
    seeds = [(m[j], b[j+2]) for j in range(1, 22)]
    seeds += [(b[i+4], b[i]+b[i+1]) for i in range(14, 23)]
    assert [v-u for u, v in seeds[:21]] == [
        2, 2, 2, 2, 2, 3, 2, 1, 1, 1, 2, 3, 3, 2, 3, 3, 3, 3, 2, 1, 2]
    assert [v-u for u, v in seeds[21:]] == [0, 1, 3, 5, 6, 6, 5, 4, 3]
    peak = 0
    for u, v in seeds:
        term = add(numeral(u), numeral(v-u))
        got, steps = reduce_both(app(term, "f", "x"), 5000)
        assert got == layers(v)
        peak = max(peak, steps)
    # Carry the two slack witnesses through the induction without subtraction.
    lhs = add("b", add(add("m", "p"), "q"))
    rhs = add(add("b", "m"), add("p", "q"))
    want = "u"
    for var in "qpmb":
        want = app(var, "f", want)
    for term in (lhs, rhs):
        got, steps = reduce_both(app(term, "f", "u"), 500)
        assert got == want
        print("slack identity", steps)
    print("SK checks", len(seeds), "largest cost", peak)


def recurrences():
    total = 0
    for c, start in ((1, 2), (2, 8)):
        for k in range(start, 51):
            b = candidate(k, c, 500)
            m = upper(b, k-c)
            end = 20 if k < 8 else 3*k+6
            a, _ = prefix(set(range(1, k+1))-{k-c}, end)
            assert a == b[:end+1]
            total += end
            if c == 1:
                assert all(m[j] < b[j+3] for j in range(1, 498))
                assert all(b[i+4] <= sum(b[i:i+3]) for i in range(1, 497))
            else:
                assert all(m[j] < b[j+2] for j in range(1, 499))
                if k >= 9:
                    assert [b[i]+b[i+1]-b[i+4] for i in range(k-4, k+4)] == [
                        k-8, k-7, k-7, k-6, k-6, k-7, k-8, k-9]
    for k, j in ((3, 5), (4, 7), (5, 8), (6, 11), (7, 22)):
        a, _ = prefix(set(range(1, k+1))-{k-2}, j+1)
        assert all(a[i+1] == a[i]+a[i-k] for i in range(k+2, j))
        assert a[j+1] > a[j]+a[j-k]
        print("outside range", k, j, a[j+1], a[j]+a[j-k])
    print("direct mex positions", total)


def irreducible():
    # F_19[X] modulo X^13-X^12-1. Multiply by X via the recurrence.
    unit = (1,)+(0,)*12
    x = (0, 1)+(0,)*11
    v = unit
    columns = [v]
    for j in range(1, 19*12+1):
        v = (v[12],)+v[:11]+((v[11]+v[12]) % 19,)
        if j % 19 == 0:
            columns.append(v)
    v = x
    for _ in range(13):
        v = tuple(sum(a*b for a, b in zip(row, v)) % 19 for row in zip(*columns))
    assert v == x
    assert all((i**13-i**12-1) % 19 for i in range(19))


def exact_bounds():
    lo, hi = F(1163119, 10**6), F(1163120, 10**6)
    assert lo**12*(lo-1) < 1 < hi**12*(hi-1)
    cap = 1/(1-lo**-11)
    low, high = 1+hi**-11+hi**-22, 1+lo**-11+lo**-22
    assert cap/lo < low and high < lo**2
    assert cap*lo**-13 < low-1
    assert cap*lo**-20 < low-hi and high-lo < hi**-18

    # Exact squared moduli of polynomials at the rational disk center.
    h = F(1, 10000)
    x, y = 9953*h, 4112*h
    def norm2(poly):
        a, b = F(0), F(0)
        for j in range(max(poly), -1, -1):
            a, b = x*a-y*b+poly.get(j, 0), x*b+y*a
        return a*a+b*b
    r, R = F(107, 100), F(108, 100)
    assert (r+h)**2 < x*x+y*y < (R-h)**2
    p = {13: 1, 12: -1, 0: -1}
    q = {30: 1, 19: 1, 8: 1, 31: -1, 11: -1}
    assert norm2(p) < (6*h)**2 and norm2({12: 13, 11: -12}) > 12**2
    assert sum(comb(j, 2)*R**(j-2)*h*h for j in (12, 13)) < h
    assert norm2(q) > F(37, 10)**2
    assert sum(j*R**(j-1)*h for j in q) < F(1, 5)
    assert 1/(1-r**-11) < 2
    print("rational enclosures passed")


def representations(b, value):
    m = upper(b, 11)
    assert value < b[-1]
    def visit(j, rest, last):
        if rest == 0:
            yield ()
            return
        j = min(j, bisect_right(b, rest)-1)
        while j > 0 and m[j] >= rest:
            if last-j != 12:
                for w in visit(j-11, rest-b[j], j):
                    yield w+(j,)
            j -= 1
    yield from visit(len(b)-1, value, len(b)+12)


def triples():
    b = candidate(12, 1, 240)
    for n in (24, 40, 55, 70, 90, 105, 140, 180):
        target = (n-22, n-11, n)
        value = sum(b[i] for i in target)
        words = set(representations(b, value))
        assert target in words and len(words) >= 2
        for w in words:
            assert all(j-i == 11 or j-i >= 13 for i, j in zip(w, w[1:]))
            assert sum(b[i] for i in w) == value
        if n == 70:
            assert words == {target, (6, 19, 35, 51, 71)}
        others = words-{target}
        if n >= 55:
            assert all(w[-2:] == (n-19, n+1) for w in others)
        print(n, value, len(others), min(map(len, others)))


if __name__ == "__main__":
    recurrences()
    replay()
    irreducible()
    exact_bounds()
    triples()
