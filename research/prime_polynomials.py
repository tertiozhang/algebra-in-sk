"""Prime support of polynomial values. Integer coefficients, constant term first."""
import argparse
from fractions import Fraction
from itertools import product
from math import gcd, lcm

from clock_bit import leaves
from natural_numbers import I, K, app
from prime_euclid import closed, diff
from prime_proof import D, PRIME, mul, must_reject
from prime_reverse import names
from proof_builder import close, quantify, use, var
from sk_engine import reduce_both
from sk_evidence import all_of, apply, arr, check


ONE = (1,)
T = (0, 1)


def poly(cs):
    cs = list(cs)
    while cs and not cs[-1]:
        cs.pop()
    return tuple(cs)


def value(p, n):
    result = 0
    for c in reversed(p):
        result = result*n + c
    return result


def scale(p, c):
    return poly(c*x for x in p)


def plus(p, q):
    r = [0]*max(len(p), len(q))
    for v in (p, q):
        for i, c in enumerate(v):
            r[i] += c
    return poly(r)


def times(p, q):
    r = [0]*(len(p)+len(q)-1)
    for i, c in enumerate(p):
        for j, d in enumerate(q):
            r[i+j] += c*d
    return poly(r)


def divide(p, q):
    if not q:
        raise ZeroDivisionError
    result = [0]*(len(p)-len(q)+1)
    while p and len(p) >= len(q):
        i = len(p)-len(q)
        result[i] = Fraction(p[-1], q[-1])
        p = plus(p, (0,)*i+scale(q, -result[i]))
    return poly(result), p


def integral(p):
    if any(c.denominator != 1 for c in p):
        raise ValueError("integer coefficients required")
    return poly(map(int, p))


def quotient(p, q):
    v, r = divide(p, q)
    if r:
        raise ValueError("not divisible")
    return integral(v)


def primitive(p):
    if not p:
        raise ValueError("zero polynomial")
    den = lcm(*(c.denominator for c in p))
    cs = integral(scale(p, den))
    content = gcd(*cs) * (1 if p[-1] > 0 else -1)
    return tuple(c//content for c in cs)


def common(p, q):
    while q:
        p, q = q, divide(p, q)[1]
    return primitive(p)


def squarefree(p):
    return quotient(primitive(p), common(p, poly(i*c for i,c in enumerate(p) if i)))


def unmatched(p, q):
    """One copy of each factor unique to p, then the entire remaining cofactor."""
    a = squarefree(p)
    u = quotient(a, common(a, q))
    return u, quotient(p, u)


def bezout(u, q):
    """Return integral polynomials a, b and positive N with u*a - q*b = N."""
    p, r = u, q
    a, b, c, d = ONE, (), (), (-1,)
    while r:
        f, rem = divide(p, r)
        p, r = r, rem
        a, c = c, plus(a, scale(times(f, c), -1))
        b, d = d, plus(b, scale(times(f, d), -1))
    if len(p) != 1:
        raise ValueError("a common root prevents a constant certificate")
    a, b = (scale(v, Fraction(1, p[0])) for v in (a, b))
    n = lcm(*(x.denominator for x in a+b))
    a, b = integral(scale(a, n)), integral(scale(b, n))
    if plus(times(u, a), scale(times(q, b), -1)) != (n,):
        raise ValueError("bad Bezout identity")
    return a, b, n


def certificate(p, q):
    p, q = integral(p), integral(q)
    u, i = unmatched(p, q)
    v, j = unmatched(q, p)
    return (u, i, bezout(u, q)), (v, j, bezout(v, p))


# Fixed prime, arbitrary integers u,v,i,j,a,b,c,d. The checker has no
# polynomial operations. The two *differences* are its actual conclusion.
P, Q = mul("u","i"), mul("v","j")
L = diff(mul("u","a"), mul(Q,"b"))
R = diff(mul("v","c"), mul(P,"d"))
UP = tuple(all_of("x", all_of("y", arr(D(z), D(mul("x","y"))))) for z in "xy")
ENV = PRIME, *UP, closed(D)
ARGS = arr(D(P), D(Q)), arr(D(Q), D(P)), D(mul("u","v"))
SYMBOLS = "uvijabcd"


def claim(target, args=ARGS):
    goal = arr(*args, D(target))
    for symbol in reversed(SYMBOLS):
        goal = all_of(symbol, goal)
    return goal


CLAIM = claim(mul(L,R))


def proof():
    prime, left, right, sub = env = tuple(var(k,t) for k,t in zip("plrs", ENV))
    forward, backward, source = args = tuple(var(k,t) for k,t in zip("fgh", ARGS))

    def branch(x, y, i, a, b, transport, inject):
        d = var("witness", D(x))
        first = apply(use(left, x, a), d)
        other = apply(transport, apply(use(left, x, i), d))
        second = apply(use(left, y, b), other)
        both = apply(use(sub, mul(x,a), mul(y,b)), first, second)
        return close([d], apply(use(inject, L, R), both))

    l = branch("u", Q, "i", "a", "b", forward, left)
    r = branch("v", P, "j", "c", "d", backward, right)
    result = apply(use(prime, "u", "v", D(mul(L,R))), l, r, source)
    return quantify(env, SYMBOLS, close(args, result))


def audit_proof():
    cert = proof()
    term = check(cert, arr(*ENV, CLAIM))
    must_reject(cert, arr(*ENV[:-1], CLAIM))
    must_reject(cert, arr(*ENV, claim(L)))
    must_reject(cert, arr(*ENV, claim(mul(L,R), ARGS[1:])))
    must_reject(cert, arr(*ENV, claim(mul(L,R), (ARGS[0], ARGS[0], ARGS[2]))))
    costs = []
    for select, inject, transport in ((K, "left", "forward"), ((K,I), "right", "back")):
        output, steps = reduce_both(app(term, select, "left", "right", "sub",
                                        "forward", "back", "proof"))
        second = ("left", (transport, ("left", "proof")))
        assert output == (inject, app("sub", ("left", "proof"), second))
        costs.append(steps)
    print("Checked two-way support transfer", leaves(term), "leaves, paths", costs)


def cards(x, k, s, den=1):
    """x/den is the base, k the multiplier. Clear the same denominator squared."""
    if s not in (-1, 1) or den <= 0:
        raise ValueError("bad sign or denominator")
    y = times(k, x)
    return times(x, plus(x,(den,))), times(y, plus(y,(den*s,)))


def missing(p, q):
    a, b = squarefree(p), squarefree(q)
    both = common(a,b)
    return times(quotient(a,both), quotient(b,both))


def formulas(limit, degree, denominators):
    for d in range(1, degree+1):
        for a in product(range(-limit,limit+1), repeat=d):
            for b, c in product(range(1,limit+1), range(1,denominators+1)):
                if gcd(*a,b,c) == 1:
                    yield a+(b,), c


def scan(limit, degree, denominators):
    """Use a box covering all five candidates from the classification."""
    count = 0
    survivors = set()
    for x, den in formulas(limit, degree, denominators):
        for s in (-1, 1):
            p, q = cards(x, T, s, den)
            count += 1
            r = missing(p, q)
            if len(r) <= 2:
                survivors.add((x, den, s, r))
    expected = {((-2,1), 1, 1, T), (T, 1, -1, (-1,1)),
                ((-1,-1,1), 1, 1, (1,1)), ((-1,1,1), 1, -1, (-1,1)),
                ((-4,1), 4, 1, (-2,1))}
    assert survivors == expected
    print(count, "signed formulas, five survivors including the false lead")


def audit_values():
    # Independent rational roots, including nonmonic and repeated factors.
    roots = ((1,2), (-3,1), (0,1))
    products = {}
    for exps in product(range(3), repeat=len(roots)):
        p = (6 if sum(exps)%2 else -5,)
        for root,e in zip(roots, exps):
            for _ in range(e):
                p = times(p,root)
        products[p] = {r for r,e in zip(roots,exps) if e}
    products[1,0,1] = {(1,0,1)}
    products[1,0,2,0,1] = {(1,0,1)}
    checks = hits = 0
    for p,q in product(products,repeat=2):
        (u,i,(a,b,n)), (v,j,(c,d,m)) = certificate(p,q)
        r = ONE
        for root in products[p]^products[q]:
            r = times(r,root)
        assert missing(p,q) == times(u,v) == r
        assert times(u,i) == p and times(v,j) == q
        for t in range(-6,7):
            x,y = value(p,t),value(q,t)
            if not x*y:
                continue
            checks += 1
            assert value(u,t)*value(a,t) - y*value(b,t) == n
            assert value(v,t)*value(c,t) - x*value(d,t) == m
            if names(abs(x)) == names(abs(y)):
                hits += 1
                assert names(abs(value(r,t))) <= names(n*m)
    assert missing((1,0,1), ONE) == (1,0,1)
    for call in (lambda: certificate((), ONE), lambda: bezout(T,T),
                 lambda: integral((Fraction(1,2),)), lambda: quotient(T,(1,1))):
        try:
            call()
        except ValueError:
            continue
        raise AssertionError("bad polynomial certificate")
    print(checks, "nonzero pairs,", hits, "matching supports")


def audit_cards():
    # Small signs include x<k, x=k, x>k and the spurious rational case.
    count = hits = 0
    for k in range(2,151):
        for s, x, condition in (
            (1, k-2, k),
            (-1, k, k-1),
            (1, k*(k-1)-1, k+1),
            (-1, k*(k+1)-1, k-1),
            (1, k//4-1 if k%4==0 else 0, 3),
        ):
            if x < 2:
                continue
            count += 1
            same = names(x) | names(x+1) == names(k*x) | names(k*x+s)
            assert same == (condition & (condition-1) == 0)
            hits += same
    print(count, "classified inputs,", hits, "matches")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    audit_proof()
    audit_values()
    audit_cards()
    scan(4, 4 if args.full else 2, 4)
