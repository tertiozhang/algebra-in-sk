"""Smooth neighbors: reduce exponent families, then synthesize SK pair proofs."""
from collections import deque
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import isqrt, lcm, prod

from analyze import fmt
from clock_bit import abstract
from consecutive_runs import PAIR
from natural_numbers import B, I, K, PLUS, app, numeral
from number_steps import ZERO
from partitions import number, reduce_both
from strong_divisibility import EQUAL
from sum_boxes import run_number


SMALL = (2, 3, 5)


def divisors(n):
    return sorted({v for d in range(1, isqrt(n)+1) if n % d == 0 for v in (d, n//d)})


def smooth(n, primes):
    assert n > 0
    for p in primes:
        while n % p == 0:
            n //= p
    return n == 1


def bounds(primes):
    """Return (base, exponent, sign of neighbor) for a nonsquare upper endpoint."""
    if len(set(primes)) != len(primes) or len(primes) > 3 or any(
            p < 2 or any(p % d == 0 for d in range(2, isqrt(p)+1)) for p in primes):
        raise ValueError("Use at most three distinct primes")
    if 2 not in primes:
        return
    for q in primes:
        period = lcm(2, *(p-1 for p in primes if p != q))
        for n in divisors(period):
            if n % 2:
                yield q, n, -1
        for n in divisors(period//2):
            yield q, n, 1


def roots(primes):
    for q, n, sign in bounds(primes):
        x = q**n
        a = min(x, x+sign)
        if isqrt(a+1)**2 != a+1 and smooth(x+sign, primes):
            yield a


def close(primes):
    # An edge is indexed by its smaller endpoint. Only two other edges can touch it.
    parents = dict.fromkeys(sorted(set(roots(primes))))
    todo = deque(parents)
    while todo:
        a = todo.popleft()
        for b in (a, a+1):
            if b-1 in parents and b in parents and b*b-1 not in parents:
                parents[b*b-1] = (b-1, b)
                todo.append(b*b-1)
    return dict(sorted(parents.items()))


def polynomial(offsets):
    """Coefficients of the monic product of X+i, constant first."""
    coeff = [1]
    for i in offsets:
        coeff = [i*a+b for a, b in zip(coeff+[0], [0]+coeff)]
    return coeff


def synthesize(width):
    # At a root every opposite factor has absolute value 1. Thus all used
    # offsets lie in one interval of width <= 3. The common derivative bounds
    # the degree by the number of distinct roots minus one (see the proof).
    for span in range(2, min(width, 3)+1):
        for degree in range(1, span):
            words = list(combinations_with_replacement(range(span), degree))
            for a, b in product(words, repeat=2):
                if len(set(a+b)) != span or any(abs(i-j) != 1 for i in a for j in b):
                    continue
                left, right = polynomial(a), polynomial(b)
                left[0] += 1
                if left == right:
                    for start in range(width-span+1):
                        yield tuple(i+start for i in a), tuple(j+start for j in b)


def bridge():
    # Collapse the shared middle to one position for synthesis. Use its two
    # copies from opposite proofs when reading the resulting degree-two law.
    (rule,) = [r for r in synthesize(3) if len(r[0]) > 1]
    terms = [app("m", "abd"[i], "acd"[j]) for i, j in rule]
    cross = abstract("cd", app(PAIR, *terms))
    return abstract("mpq", ("p", abstract("ab", ("q", cross))))


# Each proof consumes a product operation, its unit and the three prime labels.
AND = abstract("ab", app("a", "b", ZERO))
BRIDGE = bridge()
FUSE = abstract("pqmuxyz", app(BRIDGE, "m", app("p", *"muxyz"), app("q", *"muxyz")))
VALUE = abstract("p", app("p", B, I, *(numeral(p) for p in SMALL)))
CHECK = abstract("pq", app(EQUAL, app(VALUE, "p", ZERO), app(VALUE, "q", K)))
ALLOW = abstract("pxyz", app("p", AND, K, "x", "y", "z", AND))
EMIT = abstract("pxyzfr", app(ALLOW, "p", "x", "y", "z", app(VALUE, "p", "f", "r"), "r"))
THEN = abstract("pqxyzfr", app("p", *"xyzf", app("q", *"xyzfr")))

READ = abstract("hfxabr", app("h", app("a", "f", "x"), app("b", "f", "x"), "r"))


def word(n):
    assert n > 0
    letters = []
    for p, label in zip(SMALL, "xyz"):
        while n % p == 0:
            n //= p
            letters.append(label)
    assert n == 1
    if not letters:
        return "u"
    t = letters[0]
    for label in letters[1:]:
        t = app("m", t, label)
    return t


@cache
def programs():
    parents = close(SMALL)
    proofs = {}
    for a, source in parents.items():
        if source is None:
            proofs[a] = abstract("muxyz", app(PAIR, word(a), word(a+1)))
        else:
            proofs[a] = app(FUSE, *(proofs[b] for b in source))
    report = abstract("xyzfr", "r")
    for t in reversed(list(proofs.values())):
        report = app(THEN, (EMIT, t), report)
    return proofs, report


def build():
    proofs, report = programs()
    ops = dict(fuse=FUSE, value=VALUE, check=CHECK, allow=ALLOW, report=report, read=READ, plus=PLUS)
    return dict(ops={name: fmt(t).upper() for name, t in ops.items()},
                roots=[fmt(proofs[a]).upper() for a in sorted(set(roots(SMALL)))])


def run(primes):
    # The consumer exposes both Church numerals in each selected pair.
    if not set(primes).issubset(SMALL):
        raise ValueError("The compiled report takes a subset of {2,3,5}")
    get = app(READ, "row", "f", "x")
    flags = [K if p in primes else ZERO for p in SMALL]
    out, steps = reduce_both(app(programs()[1], *flags, get, "end"))
    result = []
    while out != "end":
        ((tag, a), b), out = out
        assert tag == "row"
        result.append((number(a), number(b)))
    return result, steps


def audit_rules():
    tested = 0
    for width in range(1, 7):
        # Independent cross-check, allowing unequal degrees, repeated factors
        # and empty products. Five values determine degree <= 4.
        words = [w for d in range(5) for w in combinations_with_replacement(range(width), d)]
        values = {w: tuple(prod(x+i for i in w) for x in range(1, 6)) for w in words}
        found = {(a, b) for a, b in product(words, repeat=2)
                 if all(y == x+1 for x, y in zip(values[a], values[b]))}
        assert found == set(synthesize(width))
        tested += len(words)**2
    print("universal product rules on three positions", list(synthesize(3)))
    print("independent bounded formula pairs", tested)


def brute(limit, pool):
    # Independent bounded oracle on consecutive products. Reuse each support
    # across all lists of up to three primes from the chosen pool.
    by_support = {}
    for a in range(1, limit+1):
        n = a*(a+1)
        seen = []
        for p in pool:
            if n % p == 0:
                seen.append(p)
                while n % p == 0:
                    n //= p
        if n == 1:
            by_support.setdefault(frozenset(seen), set()).add(a)
    return by_support


def audit():
    pool = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    limit = 100_000
    oracle = brute(limit, pool)
    families = probes = answers = 0
    biggest = 0
    for size in range(4):
        for primes in combinations(pool, size):
            expected = set().union(*(xs for s, xs in oracle.items() if s.issubset(primes)))
            graph = close(primes)
            assert {a for a in graph if a <= limit} == expected
            families += 1
            probes += len(list(bounds(primes)))
            answers += len(graph)
            for a, parents in graph.items():
                assert smooth(a, primes) and smooth(a+1, primes)
                b = isqrt(a+1)
                assert parents == ((b-1, b) if b*b == a+1 else None)
                if parents:
                    assert all(x in graph and x < a for x in parents)
                biggest = max(a, biggest)

            # A second finite check on BOTH exponent bounds, including the
            # square cases discarded by the seed finder.
            for q in primes:
                period = lcm(2, *(p-1 for p in primes if p != q))
                for n in range(1, 65):
                    x = q**n
                    if smooth(x-1, primes):
                        assert period % n == 0
                    if smooth(x+1, primes):
                        assert period % (2*n) == 0 or (q, n) == (2, 3)

    assert oracle[frozenset((2, 3, 5, 7))].issuperset({14})
    assert isqrt(15)**2 != 15
    for bad in [(2, 3, 5, 7), (2, 2), (2, 9), (1,)]:
        try:
            close(bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    assert tuple(close(SMALL)) == (1, 2, 3, 4, 5, 8, 9, 15, 24, 80)
    print("prime sets, signed tests, pairs, largest lower endpoint", families, probes, answers, biggest)
    print("seed tests", list(bounds(SMALL)))
    print("derivations", close(SMALL))


def audit_sk():
    proofs, _ = programs()
    terms = build()
    assert all(set(s) <= set("SK ()") for s in [*terms["ops"].values(), *terms["roots"]])
    costs = []

    def read(t):
        n, steps = run_number(t)
        costs.append(steps)
        return n

    for a, t in proofs.items():
        for b, u in proofs.items():
            assert read(app(CHECK, t, u, I, ZERO)) == (a+1 == b)
        for n, select in ((a, K), (a+1, ZERO)):
            assert read(app(VALUE, t, select)) == n
            rebuilt = 1
            for p in SMALL:
                labels = [I if q == p else ZERO for q in SMALL]
                exponent = read(app(t, PLUS, ZERO, *labels, select))
                rebuilt *= p**exponent
            assert rebuilt == n

    for flags in product((False, True), repeat=3):
        primes = tuple(p for p, flag in zip(SMALL, flags) if flag)
        expected = close(primes)
        for a, t in proofs.items():
            bits = [K if flag else ZERO for flag in flags]
            assert read(app(ALLOW, t, *bits, I, ZERO)) == (a in expected)
        rows, steps = run(primes)
        costs.append(steps)
        assert rows == [(a, a+1) for a in expected]
        print("SK report", primes, rows, steps)
    print("dual reductions and peak contractions", len(costs), max(costs))


if __name__ == "__main__":
    audit_rules()
    audit()
    audit_sk()
