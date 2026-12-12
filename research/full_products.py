"""Multiply k-full factorizations by a synthesized list of subset gcds."""
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import gcd, prod
from pathlib import Path

from analyze import fmt
from clock_bit import abstract
from consecutive_runs import PAIR
from natural_numbers import B, I, K, app, numeral
from number_division import DIV
from strong_divisibility import GCD
from sum_boxes import run_number


def value(row):
    k = len(row)
    return prod(x**(k+i) for i, x in enumerate(row))


def factor(n):
    assert n > 0
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        if e:
            yield p, e
        p += 1
    if n > 1:
        yield n, 1


def encode(n, k):
    out = [1]*k
    for p, e in factor(n):
        if e < k:
            return None
        q, r = divmod(e, k)
        out[0] *= p**(q-bool(r))
        if r:
            out[r] *= p
    return tuple(out)


def correction(k, i, j):
    # Each prime can be in at most one marked slot in either operand.
    r = (i+j) % k
    carry = (2*k+i+j-(k+r if r else 0))//k
    return (carry, *(int(t == r)-int(t == i)-int(t == j) for t in range(1, k)))


def tables(k):
    labels = range(1, k)
    cells = list(combinations_with_replacement(labels, 2))
    target = list(zip(*(correction(k, i, j) for i, j in cells)))
    probes = {s: tuple(int(i in s and j in s) for i, j in cells)
              for size in labels for s in combinations(labels, size)}
    return target, probes


def primitive(row):
    d = gcd(*row)
    if d == 0:
        return tuple(row)
    if next(x for x in row if x) < 0:
        d = -d
    return tuple(x//d for x in row)


def remainder(row, pivots):
    for i, b in pivots:
        if row[i]:
            row = primitive([b[i]*x-row[i]*y for x, y in zip(row, b)])
    return primitive(row)


def basis(rows):
    pivots = []
    for row in rows:
        b = remainder(row, pivots)
        if any(b):
            pivots.append((next(i for i, x in enumerate(b) if x), b))
    return pivots


def coefficients(target, probes):
    """Solve exactly over Q and require integer powers in the recovered formulas."""
    n = len(probes)
    a = [list(map(Fraction, r)) for r in zip(*probes, *target)]
    for i in range(n):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return None
        a[i], a[j] = a[j], a[i]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in range(len(a)):
            if j != i and a[j][i]:
                a[j] = [x-a[j][i]*y for x, y in zip(a[j], a[i])]
    if any(any(r) for r in a[n:]):
        return None
    rows = list(zip(*a[:n]))[n:]
    if any(x.denominator != 1 for row in rows for x in row):
        return None
    return tuple(tuple(map(int, row)) for row in rows)


@cache
def synthesize(k):
    """Use symmetric probes for construction. The lower bound also covers asymmetric ones."""
    size = {2: 1, 3: 3, 4: 5, 5: 9}[k]
    target, probes = tables(k)
    t = basis(target)
    assert len(t) == k-1
    # A candidate space containing the target only has this much extra dimension.
    extra = size-len(t)
    images = {s: remainder(row, t) for s, row in probes.items()}
    directions = sorted({r for r in images.values() if any(r)})
    tried = 0
    for selection in combinations(directions, extra):
        tried += 1
        v = basis(selection)
        if len(v) < extra:
            continue
        possible = [s for s, r in images.items() if not any(remainder(r, v))]
        if len(possible) < size:
            continue
        for keys in combinations(possible, size):
            weights = coefficients(target, [probes[s] for s in keys])
            if weights is not None:
                return keys, weights, tried
    raise AssertionError("no construction in this search family")


def ask(x, y, subset):
    return gcd(prod(x[i] for i in subset), prod(y[i] for i in subset))


def multiply(x, y):
    """Straight-line arithmetic on the two certificates, with no factoring."""
    keys, weights, _ = synthesize(len(x))
    gs = [ask(x, y, s) for s in keys]
    result = []
    for a, b, row in zip(x, y, weights):
        top = a*b*prod(g**c for g, c in zip(gs, row) if c > 0)
        bottom = prod(g**(-c) for g, c in zip(gs, row) if c < 0)
        q, r = divmod(top, bottom)
        assert not r
        result.append(q)
    return tuple(result)



# A direct two-slot term, using ordinary Church arithmetic throughout.
def times(*terms):
    if not terms:
        return I
    out = terms[-1]
    for x in reversed(terms[:-1]):
        out = app(B, x, out)
    return out


def quotient(x, y):
    return app(DIV, x, y, K)


PUT = abstract("abcdg", app(PAIR, times("a", "c", "g", "g", "g"),
                           times(quotient("b", "g"), quotient("d", "g"))))
MUL = abstract("pq", ("p", abstract("ab", ("q", abstract("cd",
                       app(PUT, "a", "b", "c", "d", app(GCD, "b", "d")))))))


def pack(terms):
    return abstract("h", app("h", *terms))


def vector(row):
    return pack([numeral(n) for n in row])


def projections(n):
    slots = "abcdefijlmnopqrtuvwxyz"[:n]
    assert len(slots) == n
    return tuple(abstract(slots, i) for i in slots)


@cache
def compile_plan(k):
    keys, rows, _ = synthesize(k)
    slots = projections(k)
    selectors = projections(len(keys))

    def block(p, indices):
        return times(*[(p, slots[i]) for i in indices])

    tests = [app(GCD, block("p", s), block("q", s)) for s in keys]
    ask_all = abstract("pq", pack(tests))
    outputs = []
    for i, row in enumerate(rows):
        def copies(sign):
            return [("g", sel) for sel, c in zip(selectors, row) for _ in range(sign*c)]
        top = times(("p", slots[i]), ("q", slots[i]), *copies(1))
        bottom = times(*copies(-1))
        outputs.append(quotient(top, bottom) if copies(-1) else top)
    finish = abstract("pqg", pack(outputs))
    join = abstract("pq", app(finish, "p", "q", app(ask_all, "p", "q")))
    return ask_all, finish, join


def example(k, i):
    return tuple(2 if t == i else 1 for t in range(k))


def build():
    data = {"pair": fmt(PAIR).upper(), "mul": fmt(MUL).upper(), "gcd": fmt(GCD).upper()}
    for k in range(2, 6):
        keys, rows, _ = synthesize(k)
        ask_all, finish, _ = compile_plan(k)
        data[str(k)] = dict(keys=keys, weights=rows, ask=fmt(ask_all).upper(),
                            finish=fmt(finish).upper(),
                            slots=[fmt(t).upper() for t in projections(k)],
                            tests=[fmt(t).upper() for t in projections(len(keys))])
    return data



def ring_remainder(k, terms):
    """Reduce an integer polynomial modulo 1 + X + ... + X^(k-1)."""
    v = [0]*k
    for power, coefficient in enumerate(terms):
        v[power % k] += coefficient
    return tuple(x-v[-1] for x in v[:-1])


def linear_image(k, vector):
    # H_m = (X^m - 1 - m*(X-1))/(X-1)^2 has descending coefficients.
    return ring_remainder(k, (sum(c*max(k+i-1-j, 0) for i, c in enumerate(vector))
                              for j in range(2*k-2)))


def check_dictionary():
    for k in range(2, 17):
        for i, j in product(range(1, k), repeat=2):
            v = correction(k, i, j)
            assert sum((k+h)*c for h, c in enumerate(v)) == 0
            # Multiply the two prefix basis polynomials directly.
            row = [0]*(i+j-1)
            for u, w in product(range(i), range(j)):
                row[u+w] += 1
            expected = ring_remainder(k, row)
            assert linear_image(k, v) == expected
            # Invert the prefix basis and lift it via the cells (1,h).
            coordinates = [x-y for x, y in zip(expected, expected[1:]+(0,))]
            columns = [correction(k, 1, h) for h in range(1, k)]
            lift = tuple(sum(c*t for c, t in zip(coordinates, r)) for r in zip(*columns))
            assert lift == v
    print("Integer multiplication dictionary checked for k from 2 through 16")


def check_lower_maps():
    # Check the full multiplication tables of the algebras used for the lower bounds.
    for k in range(2, 6):
        cells = range(1, k)
        basis_size = k-1
        for i, j in product(cells, repeat=2):
            carry, *differences = correction(k, i, j)
            if k == 4:
                # 1, t, 1+t+t^2 in F_2[t]/(t^3).
                v = ((1, 0, 0), (0, 1, 0), (1, 1, 1))
                a, b, c = differences
                mapped = (b+c, c, a+b+c+carry)
                expected = [sum(v[i-1][h]*v[j-1][d-h] for h in range(d+1))
                            for d in range(3)]
                assert all((x-y) % 2 == 0 for x, y in zip(mapped, expected))
            else:
                # For k=2 the one output carry is odd.
                if k == 2:
                    assert carry % 2
                else:
                    expected = [int((i+j) % k == t)+int(i == t)+int(j == t) for t in cells]
                    assert all((x-y) % 2 == 0 for x, y in zip(differences, expected))
        if k in (3, 5):
            vs = list(product((0, 1), repeat=basis_size))[1:]
            for u, v in product(vs, repeat=2):
                out = [0]*k
                for i, j in product(cells, repeat=2):
                    if u[i-1] and v[j-1]:
                        out[(i+j) % k] += 1
                        out[i] += 1
                        out[j] += 1
                assert any(x % 2 for x in out[1:])


def check_printed_plans():
    """Check every signed exponent in the worked tables against the synthesized program."""
    text = Path(__file__).with_suffix(".md").read_text(encoding="utf-8")
    labels = ("base", "slot 1", "slot 2", "slot 3", "slot 4")
    for k in range(2, 6):
        keys, weights, _ = synthesize(k)
        lines = text.split(f"\nk = {k} ", 1)[1].splitlines()
        assert lines[0].split() == ["".join(map(str, s)) for s in keys]
        for name, row, line in zip(labels, weights, lines[1:k+1]):
            assert line.startswith(name) and tuple(map(int, line[len(name):].split())) == row
        assert len(lines[1:k+1]) == k


def audit():
    check_printed_plans()
    check_dictionary()
    check_lower_maps()
    for k in range(2, 6):
        keys, weights, tried = synthesize(k)
        for i, j in product(range(1, k), repeat=2):
            coefficients_at_cell = tuple(sum(c for c, s in zip(row, keys) if i in s and j in s)
                                         for row in weights)
            assert coefficients_at_cell == correction(k, i, j)
        print("k, queries, projected selections visited", k, len(keys), tried, keys)

        # Independent direct enumeration checks existence and uniqueness in a finite interval.
        limit = 10000
        found = {}

        def extend(prefix, current, used):
            i = len(prefix)
            if i == k:
                assert current not in found
                found[current] = tuple(prefix)
                return
            t = 1
            while current*t**(k+i) <= limit:
                if i == 0 or (gcd(used, t) == 1 and all(e == 1 for _, e in factor(t))):
                    extend(prefix+[t], current*t**(k+i), used*t if i else used)
                t += 1

        extend([], 1, 1)
        assert all(found.get(n) == encode(n, k) for n in range(1, limit+1))
        for a, b in product(found, repeat=2):
            assert multiply(found[a], found[b]) == encode(a*b, k)
        print("certificates and ordered products", len(found), len(found)**2)

        # Put a different prime in every collision cell simultaneously.
        primes = iter((2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53))
        x, y = [6]+[1]*(k-1), [10]+[1]*(k-1)
        for i, j in product(range(1, k), repeat=2):
            p = next(primes)
            x[i] *= p
            y[j] *= p
        assert multiply(x, y) == encode(value(x)*value(y), k)


def audit_sk():
    count = peak = 0

    def observe(t):
        nonlocal count, peak
        result, cost = run_number(t)
        count += 1
        peak = max(peak, cost)
        return result

    for k in range(2, 6):
        keys, _, _ = synthesize(k)
        ask_all, finish, join = compile_plan(k)
        for i, j in product(range(k), repeat=2):
            x, y = example(k, i), example(k, j)
            p, q = vector(x), vector(y)
            gs = tuple(observe(app(ask_all, p, q, t)) for t in projections(len(keys)))
            assert gs == tuple(ask(x, y, s) for s in keys)
            # Re-encode the SK readings once, so a reused query need not be reduced again.
            answer = tuple(observe(app(finish, p, q, vector(gs), t)) for t in projections(k))
            assert answer == encode(2**(2*k+i+j), k)
        # Also check the composed SK program with no staging at a wrap.
        x, y = example(k, 1), example(k, k-1)
        assert tuple(observe(app(join, vector(x), vector(y), t))
                     for t in projections(k)) == multiply(x, y)

    for x, y in [((3, 2), (1, 6)), ((3, 2), (1, 2)), ((2, 2), (1, 3)),
                 ((1, 1), (1, 2)), ((1, 3), (1, 3))]:
        t = app(MUL, vector(x), vector(y))
        assert tuple(observe((t, s)) for s in (K, (K, I))) == multiply(x, y)
    print("dual SK observations and peak contractions", count, peak)


if __name__ == "__main__":
    audit()
    audit_sk()
