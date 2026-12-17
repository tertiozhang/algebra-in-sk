"""One divisor count detects primes common to all squarefree inputs."""
from itertools import combinations, combinations_with_replacement, product
from math import gcd, isqrt, prod

from analyze import fmt
from clock_bit import abstract, leaves
from divisor_levels import SUB
from factorial_marks import PRIME
from natural_numbers import B, I, K, NEXT, PLUS, TWO, app, numeral
from number_division import DIV
from number_steps import ZERO
from prime_readings import factors
from shared_primes import read

# Positive dividend, p >= 2. A nonzero remainder stops the count.
branch = abstract("qr", app("r", (K, ZERO), (NEXT, app("g", "g", "p", "q"))))
STRIP = abstract("gpn", app(DIV, "n", "p", branch))
ORDER = STRIP, STRIP

# For r >= 2, ask D(1,...,1,p-r) with the first prime p > r.
SEEK = abstract("gn", app(PRIME, "n", "n", app("g", "g", (NEXT, "n"))))
AFTER = abstract("r", app(SEEK, SEEK, (NEXT, "r")))
ASK = abstract("rdp", app(ORDER, "p", ("d", app(SUB, "p", "r"))))
COMMON = abstract("rd", app(ASK, "r", "d", (AFTER, "r")))
FIVE = numeral(5)
TRIPLE = abstract("d", app(ORDER, FIVE, app("d", I, I, TWO)))


def oracle(rows):
    """A closed SK divisor-count oracle, with prime exponents supplied by the host."""
    value = I
    for row in rows:
        height = ZERO
        for exponent, variable in zip(row, "ijh", strict=True):
            if exponent:
                term = variable if exponent == 1 else app(B, numeral(exponent), variable)
                height = term if height == ZERO else app(PLUS, height, term)
        value = app(B, value, (NEXT, height))
    return abstract("ijh", value)


def profile(xs):
    tables = [dict(factors(x)) for x in xs]
    return sorted(tuple(t.get(p, 0) for t in tables) for p in set().union(*tables))


def build():
    return {key: fmt(t).upper() for key, t in
            dict(order=ORDER, triple=TRIPLE, common=COMMON,
                 triangle=oracle(profile((6, 10, 15))), star=oracle(profile((6, 10, 14))),
                 double=oracle(profile((6, 6, 6))), rejected=oracle(profile((4, 1, 2)))).items()}


def pair_key(rows):
    # Keep the input positions, forget prime names independently for each pair.
    return tuple(tuple(sorted((r[i], r[j]) for r in rows if r[i] or r[j]))
                 for i, j in combinations(range(3), 2))


def compare_triples(limit=50):
    seen, checked, first = {}, {}, None
    values = [x for x in range(1, limit+1) if all(e == 1 for _, e in factors(x))]
    total = 0
    for z in values:
        for x, y in combinations_with_replacement((v for v in values if v <= z), 2):
            xs = x, y, z
            rows = tuple(profile(xs))
            expected = len(list(factors(gcd(*xs))))
            key = pair_key(rows)
            before, count = seen.setdefault(key, (xs, expected))
            if first is None and count != expected:
                first = before, xs
            if rows not in checked:
                d = oracle(rows)
                raw = read(app(d, I, I, TWO))[0]
                checked[rows] = raw, read((TRIPLE, d))[0]
            raw, got = checked[rows]
            assert raw == prod(e+1 for _, e in factors(x*y*z*z))
            assert got == expected
            total += 1
    assert first == ((6, 10, 14), (6, 10, 15))
    print(total, "triples,", len(checked), "distinct profiles, first collision:", first)


def parity_check(r):
    rows = [row for row in product(range(2), repeat=r) if any(row)]
    even, odd = ([row for row in rows if sum(row) % 2 == bit] for bit in (0, 1))
    assert abs(sum(map(all, even)) - sum(map(all, odd))) == 1
    for i in range(r):
        def project(group):
            return sorted(t for row in group if any(t := row[:i] + row[i+1:]))
        assert project(even) == project(odd)


def shapes(total, size, start=1):
    # Order of the weights is immaterial. Ignore zero weights by the missing-input proof.
    if size == 1:
        yield (total,)
        return
    for a in range(start, total//size+1):
        for rest in shapes(total-a, size-1, a):
            yield (a, *rest)


def smallest_divisor(n):
    return next((d for d in range(2, isqrt(n)+1) if n % d == 0), n)


def weight_check(r):
    p = r+1
    while smallest_divisor(p) != p:
        p += 1
    shorter = 0
    for w in range(r, p-1):
        a = smallest_divisor(w+1)
        b = (w+1)//a
        assert a*b == w+1 and min(a, b) > 1
        for weights in shapes(w, r):
            sums = {0}
            for k in weights:
                sums |= {v+k for v in sums}
            assert {a-1, b-1} <= sums - {0, w}
            shorter += 1
    return p, shorter


def audit():
    compare_triples()
    for r in range(2, 11):
        parity_check(r)
        p, _ = weight_check(r)
        assert read((AFTER, numeral(r)))[0] == p
        # Every input equals the same single prime. D(1,...,1,h) = r+h.
        d = abstract("h", app(PLUS, numeral(r), "h"))
        assert read(app(COMMON, numeral(r), d))[0] == 1
    print("shorter sorted positive weights checked:", sum(weight_check(r)[1] for r in range(2, 101)))
    for xs, expected in [((6, 10, 14), 1), ((6, 10, 15), 0), ((6, 6, 6), 2)]:
        d = oracle(profile(xs))
        short, steps = read((TRIPLE, d))
        general, full = read(app(COMMON, numeral(3), app(d, I, I)))
        assert short == general == expected
        print(xs, "shared:", short, "steps:", steps, full)
    # Outside the promise the same count can encode different answers.
    for xs in [(4, 1, 2), (2, 2, 2)]:
        assert read(app(oracle(profile(xs)), I, I, TWO))[0] == 5
    assert gcd(4, 1, 2) == 1 and gcd(2, 2, 2) == 2
    print("TRIPLE and COMMON leaves:", leaves(TRIPLE), leaves(COMMON))


if __name__ == "__main__":
    audit()
