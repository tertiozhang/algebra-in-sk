"""Two additions with the same multiplication, represented by SK shift operators."""
from itertools import combinations, count, product
from math import gcd, isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from factorial_zeros import factors
from natural_numbers import B, I, K, NEXT, app, numeral
from number_steps import ZERO
from root_lifts import XOR
from sk_engine import reduce_both
from strong_divisibility import EQUAL


# A polynomial acts on a two-argument predicate. X and Y shift its inputs.
EMPTY = K, (K, (K, ZERO))
X = abstract("f", app(B, "f", NEXT))
Y = B, X
ADD = abstract("pqfij", app(XOR, app("p", "f", "i", "j"), app("q", "f", "i", "j")))
DELTA = abstract("abij", app(EQUAL, "a", "i", app(EQUAL, "b", "j"), ZERO))
COEFF = abstract("pab", app("p", app(DELTA, "a", "b"), ZERO, ZERO))


def powers(dim, degree):
    return [(n-j, j) for n in range(degree, -1, -1)
            for j in range(n+1 if dim == 2 else 1)]


def multiply(p, q):
    out = set()
    for (a, b), (i, j) in product(p, q):
        out.symmetric_difference_update({(a+i, b+j)})
    return frozenset(out)


def primes():
    for n in count(2):
        if all(n % d for d in range(2, isqrt(n)+1)):
            yield n


def labels(dim, limit):
    """Name irreducibles in degree order. Products inherit ordinary integer labels."""
    assert dim in (1, 2)
    names = {frozenset(): 0, frozenset({(0, 0)}): 1}
    layers = [[]]
    ps = primes()
    for d in range(1, limit+1):
        for i in range(1, d//2+1):
            for p, q in product(layers[i], layers[d-i]):
                r = multiply(p, q)
                label = names[p]*names[q]
                existing = names.setdefault(r, label)
                assert existing == label
        layers.append([])
        basis = powers(dim, d)
        for size in range(1, len(basis)+1):
            for terms in combinations(basis, size):
                if sum(terms[0]) < d:
                    continue
                p = frozenset(terms)
                if p not in names:
                    names[p] = next(ps)
                layers[d].append(p)
    assert len(set(names.values())) == len(names) == 2**len(powers(dim, limit))
    return names


def encode(p):
    out = EMPTY
    for i, j in sorted(p):
        t = I
        for shift in [X]*i + [Y]*j:
            t = shift if t == I else app(B, shift, t)
        out = t if out == EMPTY else app(ADD, t, out)
    return out


def support(term, dim, bound):
    """Caller proves a degree bound. Without it a finite grid cannot certify equality."""
    result = set()
    for i, j in powers(dim, bound):
        bit, _ = reduce_both(app(COEFF, term, numeral(i), numeral(j), "yes", "no"))
        assert bit in ("yes", "no")
        if bit == "yes":
            result.add((i, j))
    return frozenset(result)


def prescribe(n):
    """Reserve only finitely many prime names. Return None only on a divisibility obstruction."""
    if n < 1 or gcd(6, n) != 1:
        return None
    needed = factors(n)
    degree, irreducibles = 0, []
    while len(irreducibles) < len(needed):
        degree += 1
        # New prime labels in the univariate enumeration name irreducibles.
        irreducibles = [frozenset((0, i) for i, _ in p)
                        for p, label in labels(1, degree).items()
                        if label > 1 and factors(label) == [(label, 1)]]
    tags = {2: frozenset({(1, 0)})}
    m = frozenset({(0, 0)})
    for (p, e), poly in zip(needed, irreducibles):
        tags[p] = poly
        for _ in range(e):
            m = multiply(m, poly)
    tags[3] = tags[2] ^ m
    return tags


def polynomial(n, tags):
    if not n:
        return frozenset()
    out = frozenset({(0, 0)})
    for p, e in factors(n):
        for _ in range(e):
            out = multiply(out, tags[p])
    return out


def build():
    ops = dict(zero=EMPTY, one=I, x=X, y=Y, add=ADD, mul=B, coeff=COEFF)
    return {name: fmt(t).upper() for name, t in ops.items()}


def audit():
    domain = (0, 1, 2, 3, 4, 6, 9)
    for dim in (1, 2):
        names = labels(dim, 3)
        by_label = {v: k for k, v in names.items()}
        assert names[by_label[2] ^ by_label[3]] == (1 if dim == 1 else 5)
        for a, b in product(domain, repeat=2):
            p, q = by_label[a], by_label[b]
            assert multiply(p, q) == polynomial(a*b, by_label)
            for op, expected, degree in [(ADD, p ^ q, 2), (B, multiply(p, q), 4)]:
                assert support(app(op, encode(p), encode(q)), dim, degree) == expected
        print(dim, "variables,", len(names), "polynomials through degree 3, 98 SK operations")

    hits = 0
    for n in range(126):
        tags = prescribe(n)
        if tags is None:
            assert n % 2 == 0 or n % 3 == 0
            continue
        m = polynomial(n, tags)
        degree = max(1, max(i+j for i, j in m))
        x, y = encode(tags[2]), encode(tags[3])
        assert support(app(ADD, x, y), 2, degree) == m
        assert support(app(B, x, y), 2, degree+1) == polynomial(6, tags)
        # 6 + 9 = 3n and 4 + 9 = n^2, with no intermediate decoding.
        nine = app(B, y, y)
        for left, target in [(app(B, x, y), 3*n), (app(B, x, x), n*n)]:
            assert support(app(ADD, left, nine), 2, 2*degree) == polynomial(target, tags)
        hits += 1
    assert hits == 42
    print(hits, "prescribed sums and products, ADD and B leaves:", leaves(ADD), leaves(B))


if __name__ == "__main__":
    audit()
