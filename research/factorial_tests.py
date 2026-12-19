"""A minimum universal list of sign checks for balanced factorial ratios."""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import factorial, gcd, isqrt, prod

from analyze import fmt
from circle_order import LE
from clock_bit import abstract, app, leaves
from natural_numbers import I, K, NEXT, PLUS, TIMES, numeral
from number_division import DIV
from sk_engine import reduce_both


def row(m, x):
    return tuple(k*x.numerator//x.denominator for k in range(m+1))


def fractions(m):
    return sorted(Fraction(a,b) for b in range(2,m+1)
                  for a in range(1,b) if gcd(a,b)==1)


def split(m, x, points):
    """Return two nonzero rows adding to this row, or None for a required row."""
    if x.denominator==m and x.numerator>1:
        return Fraction(1,m), points[points.index(x)-1]
    if x == Fraction(m-2,m-1):
        a = next((a for a in range(2,m-1) if gcd(a,m)==1), None)
        if a is not None:
            j = points.index(Fraction(a,m))
            return points[j-1], 1-points[j+1]
    return None


def prime(m):
    p = m*(m-1)+1
    while any(p%d==0 for d in range(2,isqrt(p)+1)):
        p += 1
    return p


def bank(m):
    if m<2:
        raise ValueError("need at least two multipliers")
    ps = fractions(m)
    p = prime(m)
    return p,[(x,-(-p*x.numerator//x.denominator)) for x in ps if not split(m,x,ps)]


def carries(m):
    return [(i,j) for i in range(1,m) for j in range(1,min(i,m-i)+1)]


def mask(v, pairs):
    return sum((v[i+j]-v[i]-v[j])<<k for k,(i,j) in enumerate(pairs))


def separator(m, pairs, bits, weight=1):
    """Sum the absent carries, charge one present carry."""
    coeff = [0]*(m+1)
    chosen = bits & -bits
    for k,(i,j) in enumerate(pairs):
        bit = 1<<k
        n = -1 if bit==chosen else 0 if bits & bit else weight
        coeff[i+j] += n
        coeff[i] -= n
        coeff[j] -= n
    return coeff


def dot(c,v):
    return sum(a*b for a,b in zip(c,v))


def valuation(c,n,p):
    out = 0
    q = p
    while q <= (len(c)-1)*n:
        out += sum(a*(k*n//q) for k,a in enumerate(c))
        q *= p
    return out


def quotient(c,n):
    top = prod(factorial(k*n)**a for k,a in enumerate(c) if a>0)
    bottom = prod(factorial(k*n)**(-a) for k,a in enumerate(c) if a<0)
    return Fraction(top,bottom)


def part(k):
    return app(DIV,app(TIMES,numeral(k),"n"),"p",K)


# n<p. The floor for the extra n! is zero.
PROBE = abstract("np",app(LE,app(PLUS,part(2),app(TIMES,numeral(2),part(3))),part(7)))
EXAMPLE = (0,1,-1,-2,0,0,0,1)


def read(n,p):
    if not 0<=n<p:
        raise ValueError("probe needs 0 <= n < p")
    ans,cost = reduce_both(app(PROBE,numeral(n),numeral(p),"ok","bad"),100000)
    assert ans in ("ok","bad")
    return ans=="ok",cost


def terms():
    p, tests = bank(7)
    return dict(probe=fmt(PROBE).upper(),one=fmt(I).upper(),next=fmt(NEXT).upper(),
                prime=p,tests=[dict(label=str(x),n=n) for x,n in tests])


def check_rows(m):
    ps = fractions(m)
    p, tests = bank(m)
    rows = {x:row(m,x) for x in ps}
    pairs = carries(m)
    patterns = {x:mask(v,pairs) for x,v in rows.items()}
    assert len(set(patterns.values())) == len(ps) and all(patterns.values())
    minimal = [x for x,u in patterns.items() if not any(v!=u and not v&~u
                                                      for v in patterns.values())]
    assert minimal == [x for x,_ in tests]
    for x,n in tests:
        assert 0<n<p and row(m,Fraction(n,p)) == rows[x]
        c = separator(m,pairs,patterns[x])
        assert dot(c,range(m+1)) == 0
        assert valuation(c,n,p) == -1
        for y,v in rows.items():
            assert (dot(c,v)<0)==(x==y)
    for x in ps:
        parts = split(m,x,ps)
        if parts:
            a,b = parts
            assert 0<a<x and 0<b<x
            assert rows[x] == tuple(i+j for i,j in zip(rows[a],rows[b]))
    if m<=10:
        sums = {tuple(i+j for i,j in zip(u,v))
                for u,v in combinations_with_replacement(rows.values(),2)}
        assert minimal == [x for x,v in rows.items() if v not in sums]
    return len(ps),len(tests)


def examples():
    # Each candidate has one n!, one (mn)! and three factorials below.
    for m in range(2,8):
        for i,j,k in combinations_with_replacement(range(1,m),3):
            if i+j+k != m+1:
                continue
            c = [0]*(m+1)
            c[1] = c[m] = 1
            for t in (i,j,k):
                c[t] -= 1
            yield tuple(c)


def isolated_rows(m, n):
    primes = [p for p in range(2,m*n+1)
              if all(p%d for d in range(2,isqrt(p)+1))]
    isolated = {}
    for p in primes:
        active = set()
        q = p
        while q<=m*n:
            v = row(m,Fraction(n%q,q))
            if any(v):
                active.add(v)
            q *= p
        if len(active)==1:
            isolated[active.pop()] = p
    return isolated


def short_certificate():
    # A human-readable cover of the first 29 inputs, plus two later gaps.
    cases = [EXAMPLE, (0,0,0,-1,-2,1,1,0), (0,0,0,-1,-1,-1,2,0)]
    assert all(dot(c,range(8))==0 for c in cases)
    assert [quotient(c,30).denominator for c in cases]==[43,17,37]
    remaining = set(range(1,30)) | {31,32}
    for c in cases:
        remaining = {n for n in remaining if quotient(c,n).denominator!=1}
        print("still uncovered",sorted(remaining))
    assert not remaining
    for n,x in [(24,Fraction(2,3)),(25,Fraction(3,4)),(29,Fraction(4,5))]:
        known = isolated_rows(7,n)
        assert [y for y,_ in bank(7)[1] if row(7,y) not in known]==[x]


def single_input(m, limit):
    """Try one whole quotient. Keep a counterexample for every smaller input."""
    ps = fractions(m)
    pairs = carries(m)
    required = [x for x,_ in bank(m)[1]]
    for n in range(1,limit+1):
        isolated = isolated_rows(m,n)
        missing = next((x for x in required if row(m,x) not in isolated),None)
        if missing is None:
            return n,[isolated[row(m,x)] for x in required]
        # A mixed probe can hide every negative contribution of this row.
        bits = mask(row(m,missing),pairs)
        c = separator(m,pairs,bits,(m*n).bit_length())
        assert dot(c,range(m+1))==0 and dot(c,row(m,missing))==-1
        assert quotient(c,n).denominator==1
    return None


def main():
    total = kept = 0
    for m in range(2,33):
        count,required = check_rows(m)
        total += count
        kept += required
        if m<=10 or m==32:
            print("order, all, required",m,count,required)
    print("rows, individual separators",total,kept)
    best = []
    for c in examples():
        m = len(c)-1
        p,tests = bank(m)
        failures = [n for _,n in tests if valuation(c,n,p)<0]
        first = next((i for i in range(1,p) if quotient(c,i).denominator>1),None)
        assert bool(failures) == (first is not None)
        if first is not None:
            best.append((first,c))
    assert max(best)==(9,EXAMPLE)
    print("family, nonintegral, latest first failure",len(list(examples())),len(best),max(best))
    assert quotient(EXAMPLE,9).denominator==13
    p,tests = bank(7)
    assert [n for _,n in tests if not read(n,p)[0]]==[29]
    short_certificate()
    common,primes = single_input(7,30)
    assert common==30
    for (x,_),q in zip(tests,primes):
        assert q*q>7*common and row(7,Fraction(common%q,q))==row(7,x)
    assert [q for q in primes if not read(common%q,q)[0]]==[43]
    assert quotient(EXAMPLE,common).denominator==43
    print("first universal input and primes",common,primes)
    assert not read(2,3)[0] and quotient(EXAMPLE,2)==14014
    calls = cost = 0
    for q in (2,3,5,7,11,13,43):
        for n in range(q):
            ok,steps = read(n,q)
            calls += 1
            cost = max(cost,steps)
            assert ok == (dot(EXAMPLE,row(7,Fraction(n,q)))>=0)
            if q>7:
                assert ok == (quotient(EXAMPLE,n).denominator%q!=0)
    print("leaves, checks, max steps",leaves(PROBE),calls,cost)
    print("two witnesses",read(9,13),read(29,43))


if __name__=="__main__":
    main()
