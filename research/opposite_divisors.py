"""Splitting a reduced fraction into two reciprocals. See opposite_divisors.md."""
from math import gcd, prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, PLUS, I, K, NEXT, app, numeral
from number_division import DIV
from partitions import CONS, NIL, convert, reduce_both
from prime_readings import factors

# A row is (divisor, complementary factor). A number runs a right fold.
ONE = abstract("hz", app("h", I, I, "z"))
ATOM = abstract("phz", app("h", I, "p", app("h", "p", I, "z")))
CROSS = abstract("wt", app("h", app(B, "u", "w"), app(B, "v", "t")))
JOIN = abstract("mnh", app("m", abstract("uv", app("n", CROSS))))
OFFER = abstract("dfnhz", app("h", "d", "f", app("n", "h", "z")))

# Reuse the same number twice. A nonzero remainder resumes the search.
HIT = abstract("qr", app("r", (K, "z"), app("b", app(B, "q", "g"), app(B, "q", "f"))))
TEST = abstract("abdfegz", app(DIV, app(PLUS, "d", "e"), "a", HIT))
RUN = abstract("anbz", app("n", abstract("df", app("n", app(TEST, "a", "b", "d", "f"))), "z"))
BOTH = abstract("xy", app(CONS, "x", app(CONS, "y", NIL)))
YES = abstract("xy", K)
NO = K, I


def build():
    return {key: fmt(t).upper() for key, t in
            dict(one=ONE, atom=ATOM, join=JOIN, offer=OFFER, run=RUN,
                 both=BOTH, yes=YES, no=NO).items()}


def direct(a, n):
    """Independent oracle. Order the denominators, then solve for the second."""
    for x in range(n//a + 1, 2*n//a + 1):
        y, r = divmod(n*x, a*x-n)
        if not r:
            return x, y
    return ()


def phi(a):
    return prod((p-1)*p**(e-1) for p, e in factors(a))


def representatives(a, n):
    """Stop at half the units plus one. No pair test or solution selection."""
    if a < 3 or n < 1 or gcd(a, n) != 1:
        raise ValueError("Require a >= 3, n >= 1 and gcd(a,n) = 1")
    limit = phi(a)//2
    seen = {1: 1}
    for p, e in factors(n):
        for _ in range(e):
            old = len(seen)
            for r, d in tuple(seen.items()):
                seen.setdefault(r*p % a, d*p)
                if len(seen) > limit:
                    return tuple(seen.values())
            if len(seen) == old:
                break
    return tuple(seen.values())


def witness(a, n, ds):
    index = {d % a: d for d in ds}
    for d in ds:
        e = index.get(-d % a)
        if e:
            q = (d+e)//a
            return q*(n//e), q*(n//d)
    return ()


def integer(n):
    """Build small numerals literally. Keep a large power symbolic."""
    if n <= 64:
        return numeral(n)
    if n & (n-1) == 0:
        return integer(n.bit_length()-1), numeral(2)
    double = app(B, numeral(2), integer(n//2))
    return (NEXT, double) if n % 2 else double


def full(n):
    """No modular preprocessing. A repeated prime may emit a row twice."""
    t = ONE
    for p, e in factors(n):
        leaf = ATOM, integer(p)
        for _ in range(e):
            t = leaf if t == ONE else app(JOIN, t, leaf)
    return t


def compact(a, n):
    t = NO  # K I is also the empty right fold.
    for d in reversed(representatives(a, n)):
        t = app(OFFER, integer(d), integer(n//d), t)
    return t


def observe(a, n, t, expected):
    query = app(RUN, numeral(a), t)
    flag, i = reduce_both(app(query, YES, NO, "yes", "no"))
    pair, j = convert(app(query, BOTH, NIL))
    assert flag == ("yes" if expected else "no") and bool(pair) == bool(expected), (a,n)
    if pair:
        x, y = pair
        assert x > 0 and y > 0 and a*x*y == n*(x+y)
    return pair, max(i, j)


def parts(a):
    # A modulus 2 never needs a test. Its only unit equals its negative.
    return tuple(p**e for p, e in factors(a) if p**e > 2)


def check_math():
    cases = wins = 0
    first_bad = {}
    for n in range(1, 1001):
        for a in range(3, 121):
            if gcd(a, n) != 1:
                continue
            cases += 1
            ds = representatives(a, n)
            assert len(ds) <= phi(a)//2 + 1
            assert all(n%d == 0 for d in ds)
            assert len({d % a for d in ds}) == len(ds)
            pair = witness(a, n, ds)
            assert bool(pair) == bool(direct(a, n)), (a, n)
            if pair:
                x, y = pair
                assert a*x*y == n*(x+y)
                wins += 1
            elif n > a and a not in first_bad and all(direct(q, n) for q in parts(a)):
                first_bad[a] = n
    assert set(first_bad) == {a for a in range(3, 121) if len(parts(a)) >= 2 and a != 12}
    assert first_bad[15] == 16 and first_bad[30] == 289
    print("Coprime inputs, successes, locally misleading numerators", cases, wins, len(first_bad))
    print("First local failures", sorted(first_bad.items())[:8])
    # A repeated generator reaches the bound exactly. Check minimality on
    # all smaller exponents, then use a mixed pair for the noncyclic case.
    for a, p in ((3, 2), (5, 2), (7, 3), (11, 2), (13, 2), (17, 3), (19, 2)):
        m = phi(a)//2
        assert all(not witness(a, p**j, representatives(a, p**j)) for j in range(m))
        assert witness(a, p**m, representatives(a, p**m))
    for a, p, q in ((8, 3, 5), (12, 5, 7)):
        assert not direct(a, p) and not direct(a, q) and direct(a, p*q)


def check_sk():
    for name, am, nm in (("full",16,16), ("compact",30,64)):
        runs = worst = 0
        for a in range(3, am+1):
            for n in range(1, nm+1):
                if gcd(a, n) != 1:
                    continue
                t = full(n) if name == "full" else compact(a, n)
                _, steps = observe(a, n, t, direct(a, n))
                worst = max(worst, steps)
                runs += 1
        print(name, runs, "inputs with two readers, max steps", worst)
    for a,n,expect in ((3,16,True), (5,16,True), (15,16,False), (5,17,False),
                       (3,289,True), (5,289,True), (15,289,False), (12,35,True)):
        assert bool(direct(a,n)) == expect
        print(a, n, observe(a, n, compact(a, n), expect))
    for e in (5, 10000):
        n = 2**e
        assert representatives(15, n) == (1,2,4,8)
        print("15 / 2^", e, observe(15, n, compact(15, n), False))
    # Reading just the decision need not evaluate the huge pair of outputs.
    yes, steps = reduce_both(app(RUN, numeral(5), compact(5, 2**10000), YES, NO, "yes", "no"))
    assert yes == "yes"
    print("5 / 2^10000 decision", yes, steps)


if __name__ == "__main__":
    print("Leaves in Run, Join, Offer", leaves(RUN), leaves(JOIN), leaves(OFFER))
    check_math()
    check_sk()
