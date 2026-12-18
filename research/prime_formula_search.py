"""Search pairs of rational-coefficient polynomials by indexing their roots."""
import argparse
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import gcd

from prime_orbits import pair
from prime_polynomials import (T, formulas, missing, plus, poly, quotient,
                               scale, squarefree, times)


@cache
def divisors(n):
    return tuple(i for i in range(1,n+1) if n%i == 0)


def lines(p):
    """Every rational root, as a primitive factor, exactly once."""
    i = 0
    if not p[0]:
        yield T
        while not p[i]:
            i += 1
    if i+1 == len(p):
        return
    for a in divisors(abs(p[-1])):
        for b in divisors(abs(p[i])):
            if gcd(a,b) > 1:
                continue
            for z in (-b,b):
                v = p[-1]
                for t in range(len(p)-2,i-1,-1):
                    v = v*z + p[t]*a**(len(p)-1-t)
                if not v:
                    yield (-z,a)


def simple(p):
    """Detect repeated roots by Euclid with integer pseudo-remainders."""
    if not p:
        raise ValueError("zero polynomial")
    if len(p)==1:
        return True
    q = tuple(i*p[i] for i in range(1,len(p)))
    while len(q)>1:
        while len(p)>=len(q):
            shift = len(p)-len(q)
            r = [x*q[-1] for x in p]
            for j,y in enumerate(q):
                r[j+shift] -= y*p[-1]
            p = poly(r)
        if p:
            common = gcd(*p)
            p = tuple(c//common for c in p)
        p,q = q,p
    return bool(q)


def product(f):
    x,d = f
    return times(x, plus(x,(d,)))


def drops(key, f):
    x,d = f
    for p in (x,plus(x,(d,))):
        for root in lines(p):
            yield quotient(key,root)


def candidates(pool, stats):
    """Index repeated-root cards only. The pool must be replayable."""
    repeated = defaultdict(list)
    above = defaultdict(list)
    for f in pool():
        stats["inputs"] += 1
        x,d = f
        if simple(x) and simple(plus(x,(d,))):
            continue
        stats["repeated"] += 1
        key = times(squarefree(x),squarefree(plus(x,(d,))))
        repeated[key].append(f)
    for key,group in repeated.items():
        yield from combinations(group,2)
        for smaller in drops(key,group[0]):
            for f in group:
                for other in repeated.get(smaller,()):
                    yield f,other
            if len(smaller)%2 == 1:
                above[smaller].extend(group)

    # Two simple cards both have even root counts. Equal sets would force
    # identical input functions, already excluded by reduced coefficients.
    for f in pool():
        x,d = f
        if not simple(x) or not simple(plus(x,(d,))):
            continue
        key = product(f)
        common = gcd(*key)
        key = tuple(c//common for c in key)
        for bucket in (repeated,above):
            for other in bucket.get(key,()):
                yield f,other
        for smaller in drops(key,f):
            for other in repeated.get(smaller,()):
                yield f,other


def audit_index():
    pool = tuple(formulas(2,2,2))
    for f in pool:
        p = product(f)
        assert simple(p) == (len(squarefree(p)) == len(p))
    predicted = [frozenset(hit) for hit in candidates(lambda: pool,Counter())]
    exact = {frozenset((x,y)) for x,y in combinations(pool,2)
             if len(missing(product(x),product(y))) <= 2}
    assert set(predicted) == exact and len(predicted) == len(exact)
    print(len(pool), "formulas, independently checked",len(exact),"shortlisted pairs")


def zhang(f, g):
    """Recognize the substitution identity without extracting a square root."""
    (x,d), (y,e) = sorted((f,g),key=lambda v:len(v[0]))
    # For u^2=3x+4, the other formula gives 4y+2=u(3x+1).
    l = plus(scale(y,4),(2*e,))
    r = plus(scale(x,3),(d,))
    return (scale(times(l,l),d**3) ==
            scale(times(plus(scale(x,3),(4*d,)),times(r,r)),e**2))


def scan(height, degree, den, verbose=False):
    stats = Counter()
    pool = lambda: formulas(height,degree,den)
    for f,g in candidates(pool,stats):
        m = pair(f,g)
        assert m is not None
        tag = "periodic" if m.line is None else "one root"
        label = tag + (" infinite" if m.infinite() else " finite")
        stats[label] += 1
        if m.line is None and m.infinite() and zhang(f,g):
            stats["Zhang substitutions"] += 1
        if verbose:
            print(label,f,g,m.line,m.alphabet,flush=True)
    print(dict(stats),flush=True)
    return stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--box", nargs=3, type=int, metavar=("HEIGHT","DEGREE","DEN"))
    args = parser.parse_args()
    if args.box:
        scan(*args.box,verbose=True)
    else:
        audit_index()
        assert scan(2,3,2) == dict(inputs=581, repeated=66,
                                   **{"one root infinite":14,"one root finite":3})
        example = ((-4,0,1),3), ((-2,-3,0,1),4)
        assert pair(*example).infinite() and zhang(*example)
        assert not zhang((T,1),((-1,0,1),1))
