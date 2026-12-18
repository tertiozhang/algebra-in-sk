"""Congruences shared by products of coprime summands and shortest witnesses."""
import argparse
from math import gcd, isqrt

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, I, app, numeral
from number_steps import ZERO
from sk_matching import decide
from strong_divisibility import EQUAL, GCD, observe


def equal(a,b,yes,no):
    return app(EQUAL,a,numeral(b),yes,no)


# Input is the normalized sum m >= 2. A singleton has difference gcd zero.
TWO,THREE = numeral(2),numeral(3)
generic = app(GCD,app(B,TWO,"m"),numeral(24))
exception = equal("m",10,numeral(12),generic)
for single in (6,4,3,2):
    exception = equal("m",single,ZERO,exception)
STRIDE = abstract("m",exception)
multiple = equal(app(GCD,"m",numeral(15)),15,THREE,TWO)
size = abstract("dm",equal("d",0,I,equal("d",4,THREE,equal("d",12,TWO,multiple))))
NEED = abstract("m",app(size,(STRIDE,"m"),"m"))


def terms():
    return {"stride":fmt(STRIDE).upper(),"need":fmt(NEED).upper()}


def stride(m):
    if m<2:
        raise ValueError("the normalized sum must be at least two")
    if m in (2,3,4,6):
        return 0
    return 12 if m==10 else gcd(2*m,24)


def witness(m):
    """Return the smaller summand for each product in a shortest certificate."""
    d = stride(m)
    t = m//2
    if d==0:
        return (1,)
    if m%2:
        if m%15==0:
            return 1,2,4
        return t-(2 if m%3==0 else 1),t
    if t%2:
        offsets = (2,4,6) if d==4 else (2,4)
    elif m%60==0:
        odd = t//(t & -t)
        offsets = (1,odd-2,odd+2)
    else:
        offsets = (1,5) if d==24 else (1,3)
    return tuple(t-r for r in reversed(offsets))


def recover(total,common,product):
    """Return the unordered pair in increasing order, or None if impossible."""
    if min(total,common,product)<1 or total%common or product%(common*common):
        return None
    m,p = total//common,product//(common*common)
    if m<2 or not m-1<=p<=m*m//4:
        return None
    d = stride(m)
    if (d and (p-m+1)%d) or gcd(p,m)!=1:
        return None
    disc = m*m-4*p
    delta = isqrt(disc)
    if delta*delta!=disc:
        return None
    return common*((m-delta)//2),common*((m+delta)//2)

def check_products(limit):
    """Exhaust the primitive pairs. No assumptions about witness positions."""
    counts = [0]*4
    for m in range(2,limit+1):
        values = [a*(m-a) for a in range(1,m//2+1) if gcd(a,m-a)==1]
        d = gcd(*(p-values[0] for p in values))
        assert d==stride(m),m
        chosen = witness(m)
        sample = [a*(m-a) for a in chosen]
        assert all(p in values for p in sample)
        assert gcd(*(p-sample[0] for p in sample))==d
        # Sorted products are strictly increasing. Any gap is at least d.
        pair = any(p+d==q for p,q in zip(values,values[1:]))
        size = 1 if not d else 2 if pair else 3
        assert len(chosen)==size,m
        counts[size] += 1
    print("Shortest certificates, normalized sums 2 through",limit,counts[1:])


def check_inverse(limit):
    probes = accepted = 0
    for n in range(2,limit+1):
        actual = {(gcd(a,n-a),a*(n-a)):(a,n-a) for a in range(1,n//2+1)}
        for g in range(1,n//2+2):
            for p in range(n*n//4+2):
                result = recover(n,g,p)
                assert actual.get((g,p))==result,(n,g,p)
                probes += 1
                accepted += result is not None
    assert recover(14,1,17) is None  # correct class, impossible discriminant
    assert recover(28,2,132)==(6,22)
    print("Inverse probes and hits",probes,accepted)


def pointwise_bound(t):
    """Smallest universal multiple of gcd(A(v), B(v)) for integer v."""
    if t<2:
        raise ValueError("offset parameter must be at least two")
    return (2 if t%2 else 4)*t*(t*t-1)


def check_bounds(last):
    for t in range(2,last+1):
        c = 4*t*(t*t-1)
        bound = pointwise_bound(t)
        biggest = 0
        for v in range(c):
            a,b = (v-t)**2-1,(v+t)**2-1
            d = gcd(a,b)
            biggest = max(biggest,d)
            assert bound%d==0
            u,w = v+2*t,2*t-v
            if t%2:
                assert (u+b)%2==(w-a)%2==0
                u,w = (u+b)//2,(w-a)//2
            assert u*a+w*b==bound
        assert biggest==bound
    print("Complete periods of the numerical gcd through t =",last)


def check_sk(limit):
    peak = 0
    for m in range(2,limit+1):
        for term,expected in ((STRIDE,stride(m)),(NEED,len(witness(m)))):
            result,steps = observe((term,numeral(m)))
            assert result==expected,m
            peak = max(peak,steps)
    print("SK step and size through",limit,"peak",peak)
    a,b = "((v-t)*(v-t)-1)","((v+t)*(v+t)-1)"
    rhs = "(1+1)*(1+1)*t*(t*t-1)"
    for lhs in (f"(v+t+t)*{a}+(t+t-v)*{b}",
                f"(v+t+t+{b})*{a}+(t+t-v-{a})*{b}"):
        ok,steps = decide(lhs,rhs,with_proof=True)
        assert ok
        assert not decide(lhs,rhs+"+1",with_proof=True)[0]
        print("SK polynomial proof produced and replayed",steps)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="increase all finite bounds")
    args = parser.parse_args()
    check_products(4096 if args.full else 512)
    check_inverse(96 if args.full else 48)
    check_bounds(36 if args.full else 12)
    check_sk(512 if args.full else 120)
