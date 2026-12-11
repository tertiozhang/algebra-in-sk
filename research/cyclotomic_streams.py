"""Compute cyclotomic coefficients by applying signed factors to two SK streams."""
from functools import cache
from math import prod

from analyze import fmt
from clock_bit import abstract
from forward_steps import ALLOW, AT, PAD, UNIT, ZEROS, ZIP
from natural_numbers import B, I, K, app, numeral
from number_division import RIGHT
from partitions import number, reduce_both
from prime_readings import factors
from rational_paths import PAIR
from signed_quadratics import NEG as NEGATE, TRIM

ZERO_STREAM = ZEROS, ZEROS
ADD_STREAM = ZIP, ZIP
SEED = app(PAIR, UNIT, ZERO_STREAM)
# P - N becomes (P + t^d N) - (N + t^d P).
cross = abstract("dab", app(PAIR,
    app(ADD_STREAM, "a", app("d", PAD, "b")),
    app(ADD_STREAM, "b", app("d", PAD, "a"))))
CUT = abstract("dt", ("t", (cross, "d")))
spread = abstract("dab", app(PAIR, app(ALLOW, "d", "a"), app(ALLOW, "d", "b")))
FILL = abstract("dt", ("t", (spread, "d")))
READ = abstract("jt", ("t", abstract("ab", app(PAIR, app(AT, "j", "a"), app(AT, "j", "b")))))

# A description g d a b transforms a series using a for factors and b for inverses.
BASE = abstract("dab", ("a", "d"))
FRESH = abstract("pgdab", app(B, app("g", app(B, "p", "d"), "a", "b"),
                              app("g", "d", "b", "a")))
LIFT = abstract("pgd", app("g", app(B, "p", "d")))


def from_blocks(blocks):
    blocks = tuple(blocks)
    descriptor = BASE
    for p, multiplicity in blocks:
        descriptor = app(FRESH, numeral(p), descriptor)
        for _ in range(1, multiplicity):
            descriptor = app(LIFT, numeral(p), descriptor)
    series = app(descriptor, I, CUT, FILL, SEED)
    return series if blocks else (NEGATE, series)


def plan(n, degree):
    """Generate only divisors d <= degree with nonzero exponent mu(n/d)."""
    if n < 1 or degree < 0:
        raise ValueError("Expected a positive index and a nonnegative degree")
    primes = [p for p, _ in factors(n)]
    base = n // prod(primes)
    todo = [(base, (-1) ** len(primes))] if base <= degree else []
    for prime in primes:
        todo += [(d * prime, -sign) for d, sign in todo if d * prime <= degree]
    return sorted(todo)


def compile_series(n, degree):
    out = (NEGATE, SEED) if n == 1 else SEED
    for d, sign in plan(n, degree):
        out = app(CUT if sign == 1 else FILL, numeral(d), out)
    return out


def prefix(n, degree):
    row = [-1 if n == 1 else 1] + [0] * degree
    for d, sign in plan(n, degree):
        # Descend to read the old coefficient. Ascend to read the new quotient.
        if sign == 1:
            for k in range(degree, d - 1, -1):
                row[k] -= row[k - d]
        else:
            for k in range(d, degree + 1):
                row[k] += row[k - d]
    return row


@cache
def exact(n):
    """Independent definition by monic long division by every proper factor."""
    row = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d:
            continue
        divisor = exact(d)
        q = [0] * (len(row) - len(divisor) + 1)
        for j in reversed(range(len(q))):
            q[j] = row[j + len(divisor) - 1]
            for i, value in enumerate(divisor):
                row[j + i] -= q[j] * value
        assert not any(row)
        row = q
    return tuple(row)


def observe(series, k, *, cancel=False):
    counts = []
    costs = []
    pair = app(READ, numeral(k), series)
    if cancel:
        pair = TRIM, pair
    for side in (K, RIGHT):
        value, steps = reduce_both(app(pair, side, "f", "x"))
        counts.append(number(value))
        costs.append(steps)
    return counts[0] - counts[1], counts, costs


EXAMPLES = ((1, 0), (1, 1), (9, 3), (15, 7), (105, 5), (105, 7), (105, 8),
            (210, 7), (1_062_347, 23), (2_124_694, 23))


def build():
    terms = dict(seed=SEED, cut=CUT, fill=FILL, read=READ, negate=NEGATE,
                 base=BASE, fresh=FRESH, lift=LIFT)
    return dict(terms={k: fmt(t).upper() for k, t in terms.items()},
                examples=[dict(n=n, k=k, blocks=list(factors(n)), plan=plan(n, k)) for n, k in EXAMPLES])


def audit():
    outside = []
    checks = 0
    for n in range(1, 421):
        polynomial = exact(n)
        degree = len(polynomial) - 1
        assert prefix(n, degree + 2) == [*polynomial, 0, 0]
        checks += degree + 3
        outside.extend((n, k, c) for k, c in enumerate(polynomial) if abs(c) > 1)
    assert outside[:2] == [(105, 7, -2), (105, 41, -2)]
    print("Independent coefficients (including two trailing zeros):", checks)
    print("First exceptions:", outside[:2])
    primes = (11, 13, 17, 19, 23)
    n = prod(primes)
    for index in (n, 2 * n):
        row = prefix(index, primes[-1])
        for k, value in enumerate(row):
            expected = 1 - sum(p <= k for p in primes)
            if index == 2 * n and k % 2:
                expected = -expected
            assert value == expected
        print("Cluster prefix at its primes:", index, [row[p] for p in primes])
    costs = []
    for n, k in EXAMPLES:
        expected = exact(n)[k] if n <= 420 else (-4 if n % 2 else 4)
        for term in (compile_series(n, k), from_blocks(factors(n))):
            value, counts, steps = observe(term, k)
            assert value == expected
            costs.extend(steps)
            print(n, k, counts, value, steps)
    for blocks in (((5, 1), (3, 1)), ((3, 2), (2, 2)), ((2, 2), (3, 2))):
        n = prod(p ** e for p, e in blocks)
        term = from_blocks(blocks)
        for k, expected in enumerate(exact(n)):
            value, _, steps = observe(term, k)
            assert value == expected
            costs.extend(steps)
    for n, k in ((105, 7), (15, 2), (210, 7)):
        value, counts, steps = observe(from_blocks(factors(n)), k, cancel=True)
        assert value == exact(n)[k] and min(counts) == 0
        costs.extend(steps)
    print("Two-reducer readings and peak steps:", len(costs), max(costs))


if __name__ == "__main__":
    audit()
