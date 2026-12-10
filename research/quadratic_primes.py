"""Which natural primes stay prime in N[sqrt(2)]? Produce exact witnesses."""
from itertools import product
from math import isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, TWO, app, numeral
from number_divisibility import TEST
from number_division import DIV
from number_steps import P, ZERO
from partitions import number, reduce_both
from quadratic_actions import ACT, PAIR, point, read_pair

# The input is promised to be a natural prime. Positions 3 and 5 survive.
HEAD = abstract("abcdefgh", "a")
TURN = abstract("tabcdefgh", app("t", *"bcdefgha"))
STAYS = abstract("pyn", app("p", TURN, HEAD, *"nnnynynn"))

# At most floor(p/2) steps, starting from s=1. Test p | 2s^2 - 1.
test_value = (P, app(B, TWO, app(B, "u", "u")))
TRY = abstract("pgu", app(TEST, test_value, "p", "u", ("g", (NEXT, "u"))))
SEEK = abstract("p", app(DIV, "p", TWO, K, (TRY, "p"), (K, ZERO), I))

# On success r = p - 2s. Neither input is divisible by p.
r_term = app(app(B, TWO, "u"), P, "p")
FACTORS = abstract("puh", app("h", app(PAIR, r_term, I), app(PAIR, I, "u")))
both = abstract("ab", app(TEST, "a", "p", app(TEST, "b", "p", "y", "n"), "n"))
HIT = abstract("pzyn", ("z", both))


def build():
    return {k: fmt(t).upper() for k, t in
            dict(stays=STAYS, seek=SEEK, factors=FACTORS, hit=HIT).items()}


def yes(term):
    answer, _ = reduce_both(app(term, "yes", "no"))
    assert answer in ("yes", "no")
    return answer == "yes"


def seek(n):
    answer, _ = reduce_both(app(SEEK, numeral(n), "f", "x"))
    return number(answer)


def primes(limit):
    return [p for p in range(2, limit+1) if all(p % i for i in range(2, isqrt(p)+1))]


def check_mixed():
    # z = a + b*t, t^2 = 2. Force X/z to have a negative t coefficient
    # while keeping X and X^2/z in the nonnegative carrier.
    for a, b in product(range(1, 65), repeat=2):
        u = max(2*a, 4*b)
        x, y = a*u-2*b, b*u-a
        c, d = a*(u*u+2)-4*b*u, b*(u*u+2)-2*a*u
        assert min(x, y, c, d) > 0
        assert (x*x+2*y*y, 2*x*y) == (a*c+2*b*d, a*d+b*c)
        assert a*y-b*x == -(a*a-2*b*b) != 0
    # z = 1+t, u = 4. Replay both products as closed SK terms.
    z, v, quotient = point(1, 1), point(2, 3), point(2, 10)
    assert read_pair(app(ACT, v, v)) == read_pair(app(ACT, z, quotient)) == (22, 12)
    print("4096 mixed pairs and a direct SK square witness for 1 + sqrt(2)")


def audit():
    assert tuple(map(leaves, (STAYS, SEEK, FACTORS, HIT))) == (195, 358, 136, 302)
    assert all(set(text) <= set("SK ()") for text in build().values())
    assert read_pair(app(ACT, point(0, 1), point(0, 1))) == (2, 0)
    # Integer oracles. These do not perform the SK computation.
    witnesses = {}
    for p in primes(3000):
        roots = [r for r in range(p) if (r*r-2) % p == 0]
        survives = p % 8 in (3, 5)
        assert survives == (not roots)
        if p < 14:
            # Count all ordered nonzero residues whose product vanishes.
            zeros = sum((a*c+2*b*d) % p == (a*d+b*c) % p == 0
                        for a, b, c, d in product(range(p), repeat=4)
                        if (a or b) and (c or d))
            assert (zeros == 0) == survives
        if p <= 97:
            assert yes((STAYS, numeral(p))) == survives
        if p == 2 or survives:
            continue
        r, = (v for v in roots if v % 2)
        s = (p-r)//2
        h, rem = divmod(r*s+1, p)
        assert rem == 0 and h > 0 and r+2*s == p
        witnesses[p] = r, s, h

    for p in primes(23):
        n = numeral(p)
        s = seek(p)
        if p not in witnesses:
            assert s == 0
            continue
        r, expected, h = witnesses[p]
        assert s == expected
        give = app(FACTORS, n, numeral(s))
        x, y, xy = (give, K), (give, ZERO), (give, ACT)
        assert read_pair(x) == (r, 1) and read_pair(y) == (1, s)
        assert read_pair(xy) == read_pair(app(ACT, point(p, 0), point(1, h))) == (p, p*h)
        assert [yes(app(HIT, n, z)) for z in (x, y, xy)] == [False, False, True]
        print(p, (r, 1), (1, s), "=", (p, 0), (1, h))
    # Feed the SK search result directly into the factor builder.
    assert read_pair(app(FACTORS, numeral(7), (SEEK, numeral(7)), ACT)) == (7, 7)
    print(len(primes(3000)), "integer checks,", len(witnesses), "odd prime witnesses")
    print("25 SK classifications, 9 SK searches, 3 divisibility certificates, 1 fused search")
    check_mixed()


if __name__ == "__main__":
    audit()
