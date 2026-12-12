"""Internal common multiples of k-full numbers, one prime at a time."""
from functools import reduce
from itertools import combinations, count, islice, product
from math import prod

from analyze import fmt
from clock_bit import abstract
from consecutive_runs import PAIR
from full_products import factor
from natural_numbers import K, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import ZERO
from sum_boxes import run_number


# (a, b) represents {a} union [b, infinity). Either b=a+k or b=a.
def start(k, e):
    assert k >= 2 and (e == 0 or e >= k)
    return e, e+k


def allows(row, x):
    a, b = row
    return x == a or x >= b


def meet(p, q):
    m, n = map(max, zip(p, q))
    return (m if allows(p, m) and allows(q, m) else n), n


def minima(k, row):
    a, b = row
    return range(a, a+(k if a == b else 1))


def summarize(k, inputs):
    # Entries are positive integers. Positions absent throughout have state (0,k).
    assert k >= 2 and inputs and all(n > 0 for n in inputs)
    rows = {}
    for n in inputs:
        for p, e in factor(n):
            rows[p] = meet(rows.get(p, (0, k)), start(k, e))
    return rows


def two_inputs(k, rows):
    # Synthesize two requirements with exactly this intersection.
    def exponents(i):
        return prod(p**(a-k-i if a == b else a) for p, (a, b) in rows.items())
    return exponents(0), exponents(1)


def expand(k, rows):
    primes = sorted(rows)
    for powers in product(*(minima(k, rows[p]) for p in primes)):
        yield prod(p**e for p, e in zip(primes, powers))


CMP = abstract("xyleg", choose(V6, "x", "y", "l", "e", "g"))
MAX = abstract("xy", app(CMP, "x", "y", "y", "x", "x"))
HAS = abstract("abx", app(CMP, "x", "a", ZERO, K, app(CMP, "x", "b", ZERO, K, K)))
START = abstract("te", app(PAIR, "e", app(PLUS, "e", "t")))
first = app(HAS, "a", "b", "m", app(HAS, "c", "d", "m", "m", "n"), "n")
KEEP = abstract("abcdmn", app(PAIR, first, "n"))
join = app(KEEP, "a", "b", "c", "d", app(MAX, "a", "c"), app(MAX, "b", "d"))
MEET = abstract("pq", ("p", abstract("ab", ("q", abstract("cd", join)))))
PICK = abstract("pi", ("p", abstract("ab", app(CMP, "a", "b", "a",
                                               app(PLUS, "a", "i"), "a"))))


def build():
    ops = dict(pair=PAIR, start=START, has=HAS, meet=MEET, pick=PICK)
    return {name: fmt(term).upper() for name, term in ops.items()}


def encode(row):
    return app(PAIR, *map(numeral, row))


def audit_rows():
    families = triples = 0
    for k in range(2, 7):
        exps = [0, *range(k, 3*k+2)]
        rows = set()
        for size in range(1, len(exps)+1):
            for xs in combinations(exps, size):
                row = reduce(meet, (start(k, x) for x in xs))
                rows.add(row)
                # Direct divisibility, including the first k points of the tail.
                test = range(5*k+2)
                hits = [n for n in test if all(n == x or n-x >= k for x in xs)]
                assert hits == [n for n in test if allows(row, n)]
                assert list(minima(k, row)) == [n for n in hits
                                                if not any(n-d >= k for d in hits)]
                families += 1
        for a, b in rows:
            assert (a == b and a >= 2*k+1) or b == a+k
            assert meet((a, b), (a, b)) == (a, b)
        for p, q in product(rows, repeat=2):
            assert meet(p, q) == meet(q, p) and meet(p, q) in rows
        for p, q, r in product(rows, repeat=3):
            assert meet(meet(p, q), r) == meet(p, meet(q, r))
            triples += 1
    print("exponent families and associativity checks", families, triples)


def audit_numbers():
    # Sieve the carrier independently. Build multiple sets by multiplication.
    limit = 100_000
    pairs = 0
    for k in range(2, 6):
        ok = bytearray([1])*(limit+1)
        prime = bytearray(ok)
        for p in range(2, limit+1):
            if prime[p]:
                pk = p**k
                for n in range(p, limit+1, p):
                    prime[n] = 0
                    if n % pk:
                        ok[n] = 0
        carrier = [n for n in range(1, limit+1) if ok[n]]
        multiples = {x: {x*y for y in carrier if x*y <= limit}
                     for x in carrier if x <= 256}
        for x, y in product(multiples, repeat=2):
            rows = summarize(k, (x, y))
            assert summarize(k, two_inputs(k, rows)) == rows
            targets = multiples[x] & multiples[y]
            small = {z for z in expand(k, rows) if z <= limit}
            assert {z*t for z in small for t in carrier if z*t <= limit} == targets
            assert all(z % t or not ok[z//t] for z in small for t in small if z != t)
            pairs += 1
    print("integer pairs up to 256 checked through", limit, pairs)


def audit_compression():
    for k in range(2, 21):
        def scalar(x, y):
            return meet(start(k, x), start(k, y))[0]

        def brackets(xs):
            return {scalar(scalar(x, y), z) for x, y, z in
                    (xs, xs[1:]+xs[:1], xs[2:]+xs[:2])}

        found = next(xs for xs in combinations([0, *range(k, k+3)], 3)
                     if len(brackets(xs)) > 1)
        assert found == (k, k+1, k+2)
        assert brackets(found) == {2*k+2, 3*k+1}
        row = reduce(meet, (start(k, x) for x in found))
        assert list(minima(k, row)) == list(range(2*k+2, 3*k+2))

    primes = [2, 3, 5, 7, 11, 13]
    for k in range(2, 6):
        t = 2*k+1
        for bits in product(range(2), repeat=len(primes)):
            rows = {p: (t, t if bit else t+k) for p, bit in zip(primes, bits)}
            assert summarize(k, two_inputs(k, rows)) == rows
            # All current minima agree. A continuation at one prime separates its bit.
            for bit, p in zip(bits, primes):
                assert meet(rows[p], start(k, t+1))[0] == (t+1 if bit else t+1+k)

    base = prod(islice((p for p in count(2) if list(factor(p)) == [(p, 1)]), 64))
    rows = summarize(2, [base**i for i in (2, 3, 4)])
    assert len(rows) == 64 and set(rows.values()) == {(6, 6)}
    assert summarize(2, two_inputs(2, rows)) == rows
    print("minimal outputs counted without expansion", prod(len(minima(2, s)) for s in rows.values()))


def audit_sk():
    count = peak = 0

    def check(t, expected):
        nonlocal count, peak
        actual, cost = run_number(t)
        assert actual == expected, (actual, expected)
        count += 1
        peak = max(peak, cost)

    def read(t, row):
        for sel, n in zip((K, ZERO), row):
            check((t, sel), n)

    for k in range(2, 6):
        exps = (0, k, k+1, 2*k, 2*k+1)
        states = [start(k, e) for e in exps] + [(s, s) for s in (2*k+1, 2*k+2)]
        for e in exps:
            read(app(START, numeral(k), numeral(e)), start(k, e))
        for s in states:
            for n in range(3*k+2):
                check(app(encode(s), HAS, numeral(n), numeral(1), ZERO), int(allows(s, n)))
            for i, n in enumerate(minima(k, s)):
                check(app(PICK, encode(s), numeral(i)), n)
        for p, q in product(states, repeat=2):
            read(app(MEET, encode(p), encode(q)), meet(p, q))
        a, b, c = [app(START, numeral(k), numeral(e)) for e in range(k, k+3)]
        for t in (app(MEET, app(MEET, a, b), c), app(MEET, a, app(MEET, b, c))):
            read(t, (2*k+2,)*2)
        if k == 2:
            for i in (0, 1):
                check(app(PICK, t, numeral(i)), 6+i)
            read(app(MEET, app(MEET, a, b), app(START, numeral(2), numeral(6))), (6, 8))
    print("dual SK readings and peak contractions", count, peak)


if __name__ == "__main__":
    audit_rows()
    audit_numbers()
    audit_compression()
    audit_sk()
