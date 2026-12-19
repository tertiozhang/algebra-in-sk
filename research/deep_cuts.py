"""A binary divisibility family with exponentially many rounding layers."""
import argparse
from fractions import Fraction
from itertools import product
from math import ceil

from analyze import fmt
from clock_bit import abstract
from euclid import decode
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_division import DIV
from number_steps import ZERO
from prime_monomials import CELL
from sk_engine import BudgetExhausted, reduce_both
from strict_means import LIMIT, run

# Fold the paired cuts in descending order of their multipliers.
LENGTH = LIMIT,numeral(2)
DOUBLE = abstract("u",app(PLUS,"u","u"))
push = abstract("pu",app("f",(DOUBLE,"u"),("p",(NEXT,"u"))))
PROOF = abstract("mfz",app((LENGTH,"m"),push,(K,"z"),I))
# ceil((w*a+b)/(w+1)) = floor((w*a+b+w)/(w+1)).
top = app(PLUS,app(B,"w","a"),app(PLUS,"b","w"))
ROUND = abstract("wab",app(DIV,top,(NEXT,"w"),K))
combine = abstract("wp",("p",abstract("ab",app(CELL,app(ROUND,"w","a","b"),
                                                   app(ROUND,"w","b","a")))))
EMIT = abstract("wz",app("tag",app("w","f","x"),"z"))
REPORT = abstract("ab",app("pair",app("a","f","x"),app("b","f","x")))


def terms():
    return {"proof":fmt(PROOF).upper(),"round":fmt(ROUND).upper(),
            "emit":fmt(abstract(["tag","f","x"],EMIT)).upper()}


def script(m,budget=2000000):
    t,cost = reduce_both(app(PROOF,numeral(m),EMIT,"end"),budget)
    weights = []
    while t!="end":
        (tag,w),t = t
        assert tag=="tag"
        weights.append(decode(w))
    return weights[::-1],cost


def direct(m,budget=2000000):
    t = (LENGTH,numeral(m))
    initial = app(CELL,t,(DOUBLE,t))
    result,cost = reduce_both(app(PROOF,numeral(m),combine,initial,REPORT),budget)
    (tag,a),b = result
    assert tag=="pair"
    return (decode(a),decode(b)),cost


def mix(w,a,b):
    t,cost = reduce_both(app(ROUND,numeral(w),numeral(a),numeral(b),"f","x"),2000000)
    return decode(t),cost

def rules(m):
    # Indices 1..m and m+1..2m are the two chains. 0 is constant zero.
    if type(m) is not int or m<1:
        raise ValueError("positive chain length required")
    y,t = m+1,2*m+1
    a = [((y,i+2 if i+1<m else 0),) for i in range(m)]
    b = [((t,y+i+1 if i+1<m else 0),) for i in range(m)]
    return tuple(a+b+[((1,t),)])


def point(m,x,d):
    # Equality along each chain except possibly at its final row.
    a = [x-(2**i-1)*(d+1) for i in range(m)]
    b = [x+2**i*d-2*(2**i-1) for i in range(m)]
    return (*a,*b,x+1)


def least(m):
    h = 2**m
    chain = tuple(2*(h-2**i) for i in range(m))
    return chain+chain+(2*h-1,)


def feasible(rows,point):
    vals = (0,*point)
    return min(point)>=0 and all(2*vals[v]>=1+sum(vals[i] for i in r)
                                 for v,group in enumerate(rows,1) for r in group)


def collapsed(m):
    # Each validated step raises the left intercept by exactly one.
    t = app(PROOF,numeral(m),(K,NEXT),(LENGTH,numeral(m)),"f","x")
    result,cost = reduce_both(t,2000000)
    return decode(result),cost

def raw(m):
    """Original rows on A0,...,A(m-1), B0,...,B(m-1), T. RHS is one."""
    n = 2*m+1
    return [tuple(2*(j==v)-r.count(j) for j in range(1,n+1))
            for v,(r,) in enumerate(rules(m),1)]


def initial(m):
    """Replay elimination on all coordinates, starting with the raw system."""
    rows = raw(m)
    left = [2**j for j in reversed(range(m))]
    L = sum(left)
    blank = [0]*m
    p = left+blank+[0]
    q = blank+left+[L]
    def total(counts):
        return tuple(sum(a*b for a,b in zip(counts,col)) for col in zip(*rows))
    assert total(p)==tuple((L+1)*(i==0)-L*(i==m) for i in range(len(rows)))
    assert total(q)==tuple((L+1)*(i==m)-L*(i==0) for i in range(len(rows)))
    return sum(p),sum(q)


def replay(m,weights,sk=False):
    a,b = initial(m)
    s = a
    for w in weights:
        # Coefficients in the (X,d) coordinates. Require exact division
        # of both left sides before rounding the right sides.
        if not s or w<=0 or w*s-(s+1)!=(w+1)*(s-1) or w*(s+1)-s!=(w+1)*s:
            return False
        u,v = ceil(Fraction(w*a+b,w+1)),ceil(Fraction(w*b+a,w+1))
        if sk:
            assert mix(w,a,b)[0]==u and mix(w,b,a)[0]==v
        s,a,b = s-1,u,v
    return s==0 and a==b==2*(2**m-1)


def lower(m):
    # Consecutive half-integral survivors. The last coordinate T also
    # realizes the height, so it can be copied into an extra height variable.
    L = 2**m-1
    rows = rules(m)
    ends = [point(m,2*L,d) for d in (0,1)]
    for q in ends+[least(m)]:
        assert feasible(rows,q) and max(q)==q[-1]==2*L+1
        assert feasible(rows,tuple(v+1 for v in q))
    assert all(sum(row)>=0 for row in raw(m))
    for r in range(L+1):
        p = point(m,Fraction(3*L+r,2),Fraction(1,2))
        assert feasible(rows,p) and max(p)==p[-1]
        assert all(2*a==b+c-(L-r) for a,b,c in zip(p,*ends))
        assert (max(p)<2*L+1)==(r<L)


def audit(full):
    # Independent exhaustive count vectors within the smallest height.
    for m in (1,2):
        w = least(m)
        hits = [q for q in product(range(max(w)+1),repeat=len(w)) if feasible(rules(m),q)]
        assert hits and tuple(map(min,zip(*hits)))==w
        assert min(map(max,hits))==max(w)
        print("integer box",m,len(hits))
    for m in range(1,6 if full else 4):
        L = 2**m-1
        weights,cost = script(m)
        assert len(weights)==L and replay(m,weights,True)
        assert not replay(m,weights[:-1])
        for i in range(len(weights)):
            altered = weights.copy()
            altered[i] += 1
            assert not replay(m,altered)
        lower(m)
        mask,history,_ = run(2,rules(m))
        assert not any(mask) and history[-1]==least(m)
        assert collapsed(m)[0]==2*L
        if m<=2:
            assert direct(m)[0]==(2*L,2*L)
        print("depth, inputs, rounds, height exponent, mean updates, emit cost",
              m,2*m+1,L,2*L+1,len(history)-1,cost)
    if full:
        try:
            result,cost = direct(3,2000000)
        except (BudgetExhausted,MemoryError) as error:
            print("direct m=3 unknown at two million, staged proof checked",type(error).__name__)
        else:
            assert result==(14,14)
            print("direct m=3",cost)
    for m in range(1,11 if full else 6):
        assert collapsed(m)[0]==2*(2**m-1)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    audit(parser.parse_args().full)
