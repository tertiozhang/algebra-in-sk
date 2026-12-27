"""Decide divisibility from independent lists of exponents of x, y, xy, x²y."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import gcd

from anonymous_windows import DIFF, encode
from clock_bit import abstract
from natural_numbers import I, K, PLUS, TIMES, app, numeral
from number_steps import ZERO
from partitions import CONS, FOLD, NIL, number
from sk_engine import reduce_both


AXES = ((1, 0), (0, 1))
VIEWS = AXES + ((1, 1), (2, 1))
BOUND = 5


def readings(row, views=VIEWS):
    # Columns describe distinct primes. An absent exponent is not reported.
    return tuple(tuple(sorted(t for a, b in row if (t := u*a + v*b)))
                 for u, v in views)


def divides(row):
    return all(a <= b for a, b in row)


def switch(slopes, shift=0):
    """Split Y^shift (1-X)(1-Y) product(X^v-Y^u) by coefficient sign."""
    assert slopes and len(set(slopes)) == len(slopes)
    poly = {(0, shift): 1, (1, shift): -1,
            (0, shift+1): -1, (1, shift+1): 1}
    for u, v in slopes:
        assert u > 0 and v > 0 and gcd(u, v) == 1
        updated = Counter()
        for (a, b), count in poly.items():
            updated[a+v, b] += count
            updated[a, b+u] -= count
        poly = {k: n for k, n in updated.items() if n}
    return tuple(tuple(sorted(pair for pair, n in poly.items()
                              for _ in range(sign*n))) for sign in (1, -1))


def find_weights(bound, views, limit, peak):
    """Search signed lookup tables. Minimize the sum of absolute entries."""
    # Each prime contributes one entry per nonzero observation.
    keys = [(u, v, t) for u, v in views for t in range(1, (u+v)*bound+1)]
    equations = []
    uses = [0] * len(keys)
    for a, b in product(range(bound+1), repeat=2):
        if a == b == 0:
            continue
        terms = tuple(i for i, (u, v, t) in enumerate(keys) if u*a+v*b == t)
        for i in terms:
            uses[i] += 1
        low, high = (0, 0) if a <= b else (1, peak)
        equations.append((terms, low, high))

    # Propagate the same partial table through every equation before branching.
    def tighten(lo, hi):
        changed = True
        while changed:
            changed = False
            for indices, low, high in equations:
                floor = sum(lo[i] for i in indices)
                ceiling = sum(hi[i] for i in indices)
                if ceiling < low or floor > high:
                    return False
                for i in indices:
                    p = low - (ceiling - hi[i])
                    q = high - (floor - lo[i])
                    if p > lo[i]:
                        lo[i] = p
                        changed = True
                    if q < hi[i]:
                        hi[i] = q
                        changed = True
        return True

    best, cost, visits = None, limit*len(keys)+1, 0
    order = sorted(range(-limit, limit+1), key=lambda v: (abs(v), -v))

    def visit(lo, hi):
        nonlocal best, cost, visits
        visits += 1
        if not tighten(lo, hi):
            return
        lower = sum(max(0, x, -y) for x, y in zip(lo, hi))
        if lower >= cost:
            return
        index = min((i for i in range(len(keys)) if lo[i] < hi[i]),
                    key=lambda i: (hi[i]-lo[i], -uses[i], i), default=None)
        if index is None:
            best, cost = dict(zip(keys, lo)), lower
            return
        for value in order:
            if lo[index] <= value <= hi[index]:
                left, right = lo.copy(), hi.copy()
                left[index] = right[index] = value
                visit(left, right)

    visit([-limit]*len(keys), [limit]*len(keys))
    if best is None:
        return None, visits
    return tuple(tuple(best[u, v, t] for t in range(1, (u+v)*bound+1))
                 for u, v in views), visits


def score(weights, lists):
    return sum(table[x-1] for table, xs in zip(weights, lists, strict=True)
               for x in xs)


def check_switches():
    for slopes in (((1, 1),), VIEWS[2:], ((1, 1), (2, 1), (1, 2)),
                   ((3, 2), (2, 5)), ((1, 3), (5, 1), (2, 3))):
        u = sum(i for i, _ in slopes)
        v = sum(j for _, j in slopes)
        for offset in (0, v, v+1):
            left, right = switch(slopes, offset)
            assert left != right and (0, 0) not in left + right
            assert max(a for a, b in left+right) == v+1
            assert max(b for a, b in left+right) == u+1+offset
            assert readings(left, AXES+slopes) == readings(right, AXES+slopes)
            assert (divides(left), divides(right)) == (offset >= v, offset > v)


def check_small():
    """Independently group every pair on at most four primes at cap six."""
    cells = tuple(product(range(7), repeat=2))[1:]
    total, ambiguous, conflicting = 0, None, None
    for count in range(1, 5):
        seen = {}
        for row in combinations_with_replacement(cells, count):
            total += 1
            key = readings(row)
            if key in seen:
                cap = max(max(xs, default=0) for xs in key[:2])
                ambiguous = cap if ambiguous is None else min(cap, ambiguous)
                if seen[key] != divides(row):
                    conflicting = cap if conflicting is None else min(cap, conflicting)
            else:
                seen[key] = divides(row)
    assert (total, ambiguous, conflicting) == (270724, 4, 6)
    return total, ambiguous, conflicting


# A Church numeral advances through a Scott list of weights. Include index 0.
HEAD = abstract("l", app("l", K, ZERO))
TAIL = abstract("l", app("l", (K, I), NIL))
TALLY = abstract("w", app(FOLD, abstract("et", app(
    PLUS, (HEAD, app("e", TAIL, "w")), "t")), ZERO))
IS_ZERO = abstract("n", app("n", (K, ZERO), K))


def compile_score(weights):
    # No prefix subtraction. Either partial sum may temporarily lead.
    def side(sign):
        out = ZERO
        for arg, table in zip("abcd", weights, strict=True):
            lookup = encode([0]+[max(0, sign*i) for i in table])
            out = app(PLUS, app(TALLY, lookup, arg), out)
        return out
    return abstract("abcd", app(DIFF, side(1), side(-1)))


# Optional closed front end for tests with unobserved columns as SK pairs.
PAIR = abstract("abf", app("f", "a", "b"))
EMIT = abstract("et", app("e", (K, app(CONS, "e", "t")), "t"))
WEIGHTED = abstract("ab", app(PLUS, app(TIMES, "u", "a"), app(TIMES, "v", "b")))
READ = abstract("uv", app(FOLD, abstract("pt", app(EMIT, ("p", WEIGHTED), "t")), NIL))


def observe(row, u, v):
    out = NIL
    for a, b in reversed(row):
        out = app(CONS, app(PAIR, numeral(a), numeral(b)), out)
    return app(READ, numeral(u), numeral(v), out)


def check_sk(weights):
    op = compile_score(weights)
    costs = []

    def check(row, nested=False):
        lists = readings(row)
        expected = score(weights, lists)
        assert (expected == 0) == divides(row)
        if nested:
            # Rotate each view independently. The decoder never sees the pairs.
            lists_sk = [observe(row[i:]+row[:i], u, v)
                        for i, (u, v) in enumerate(VIEWS)]
        else:
            lists_sk = [encode(xs) for xs in lists]
        term = app(op, *lists_sk)
        result, cost = reduce_both(app(term, "f", "x"))
        assert number(result) == expected
        costs.append(cost)
        verdict, cost = reduce_both(app(IS_ZERO, term, "yes", "no"))
        assert verdict == ("yes" if divides(row) else "no")
        costs.append(cost)

    check(())
    for pair in product(range(BOUND+1), repeat=2):
        check((pair,), nested=True)
    for row in (*switch(VIEWS[2:]), *switch(((1, 1),), 1),
                ((1, 2), (2, 2), (3, 4), (4, 5), (5, 5)),
                ((4, 0), (4, 3), (0, 5), (2, 1), (5, 5))):
        check(row)
        check(row, nested=True)
    return len(costs), max(costs)


def check():
    check_switches()
    print("pairs, first ambiguity, first divisibility conflict", check_small())
    for limit in (1, 2, 3):
        weights, visits = find_weights(BOUND, VIEWS, limit, 5)
        assert (weights is None) == (limit < 3)
        print("coefficient bound, visited boxes", limit, visits)
    assert sum(abs(n) for table in weights for n in table) == 32
    print("weights", weights)
    for a in range(BOUND+1):
        row = [score(weights, readings([(a, b)])) for b in range(BOUND+1)]
        assert all(1 <= v <= 5 for v in row[:a]) and not any(row[a:])
        print("scores", a, row)
    print("dual SK calls, peak", check_sk(weights))


if __name__ == "__main__":
    check()
