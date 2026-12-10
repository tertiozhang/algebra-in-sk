"""Two readings of a prime factorization: its value and least two-square multiplier."""
from math import isqrt, prod

from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import abstract
from natural_numbers import B, I, app, layers, numeral
from number_steps import Z, ZERO
from transfer.terms import step

FIRST = abstract("abcd", "a")
TURN = abstract("habcd", app("h", "b", "c", "d", "a"))
VALUE = abstract("pe", ("e", "p"))
odd = app("e", Z, ZERO)
bit = app("p", TURN, FIRST, ZERO, ZERO, ZERO, odd)
NEED = abstract("pe", (bit, "p"))
EXAMPLES = (15, 21, 45, 63, 7, 9, 25, 1)


def factors(n):
    """Supply one block per distinct prime, externally. The empty product is 1."""
    assert n >= 1
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            yield p, e
        p += 1
    if n > 1:
        yield n, 1


def record(blocks):
    terms = [app("h", numeral(p), numeral(e)) for p, e in blocks]
    out = terms.pop() if terms else I
    for term in reversed(terms):
        out = app(B, term, out)
    return abstract("h", out)


def read(tree, reader, expected):
    t = app(tree, reader, "f", "x")
    other = upper(t)
    for i in range(10001):
        u, v = next(next_sk(t), None), step(other)
        if u is None:
            assert v is None and t == layers(expected) and other == upper(t)
            return i
        assert v is not None
        t, other = u, v
    raise RuntimeError("Unknown after 10,000 SK contractions")


def multiplier(blocks):
    return prod(p for p, e in blocks if p % 4 == 3 and e % 2)


def example(n):
    blocks = list(factors(n))
    tree = record(blocks)
    m = multiplier(blocks)
    # The displayed witness is an independent illustration, outside SK.
    x, y = next((a, isqrt(n*m-a*a)) for a in range(isqrt(n*m)+1)
                if isqrt(n*m-a*a)**2 == n*m-a*a)
    return dict(blocks=blocks, term=fmt(tree).upper(), value=n, need=m, pair=[x, y],
                steps=[read(tree, VALUE, n), read(tree, NEED, m)])


def build():
    return dict(readers=[fmt(t).upper() for t in (VALUE, NEED)],
                examples=[example(n) for n in EXAMPLES])


def audit(limit=100000):
    # Generate the actual sums first, without consulting any factorization.
    sums = {x*x+y*y for x in range(isqrt(limit)+1)
            for y in range(isqrt(limit-x*x)+1)}
    needed = [0] + [multiplier(factors(n)) for n in range(1, limit+1)]
    assert all((n in sums) == (needed[n] == 1) for n in range(1, limit+1))
    # n*n always works. Up to sqrt(limit) we can check every smaller candidate.
    for n in range(1, isqrt(limit)+1):
        assert next(m for m in range(1, n+1) if n*m in sums) == needed[n]
        for m in range(1, isqrt(limit)+1):
            assert (n*m in sums) == (needed[n] == needed[m])
            assert (n*m in sums) == (m % needed[n] == 0 and m//needed[n] in sums)
    for n in range(1, 65):
        example(n)
    # Deliberately violate the input convention. Two separate 3s give 9, not 1.
    read(record([(3, 1), (3, 1)]), NEED, 9)
    print("positive sums:", len(sums)-1, "through", limit, "pair side:", isqrt(limit))


if __name__ == "__main__":
    audit()
    for row in build()["examples"]:
        print(row["blocks"], row["value"], row["need"], row["steps"])
