"""Completing two bounded-digit prefixes by one merged list of place values."""
from itertools import combinations, product
from math import comb, gcd

from analyze import fmt
from circle_order import LE
from clock_bit import abstract, app, leaves
from natural_numbers import I, K, NEXT, PLUS, numeral
from prime_rotations import C
from sk_engine import reduce_both


def places(p, q, P, Q):
    """Largest remaining place first. Half digits in two odd bases."""
    if min(p,q)<3 or not (p%2 and q%2) or min(P,Q)<1:
        raise ValueError("use odd bases >= 3 and positive powers")
    if P>p*Q or Q>q*P:
        raise ValueError("the smaller scale omits a required place")
    rows = []
    for side,b,scale in ((0,p,P),(1,q,Q)):
        while scale>1:
            scale,r = divmod(scale,b)
            if r:
                raise ValueError("not a base power")
            rows.append((scale,side,b//2))
    return sorted(rows,reverse=True)


def first(rows, x, y):
    """Smallest common value, assuming the two initial hulls meet."""
    a = [x,y]
    for w,s,c in rows:
        # A digit below this would leave even the largest suffix too small.
        d = max(0,(a[1-s]-a[s]-w//2+w-1)//w)
        assert d<=c
        a[s] += d*w
    assert a[0]==a[1]
    return a[0]


def complete(p,q,P,Q,x,y):
    rows = places(p,q,P,Q)
    if max(x,y)>min(x+P//2,y+Q//2):
        return None
    return first(rows,x,y)


def allowed(n,b):
    if n<0:
        return False
    while n:
        n,d = divmod(n,b)
        if d>b//2:
            return False
    return True


# Use one place copy. t is the capacity of the remaining copies on this side.
MOVE = abstract("wtfxy",app(LE,"y",app(PLUS,"x","t"),
                            app("f","x","y"),app("f",app(PLUS,"x","w"),"y")))


def plan(p,q,P,Q):
    out = []
    for w,s,c in places(p,q,P,Q):
        for j in reversed(range(c)):
            out.append((w,s,w//2+j*w))
    return out


def instruction(steps):
    term = K
    for w,s,t in reversed(steps):
        if s:
            term = C,term
        term = app(MOVE,numeral(w),numeral(t),term)
        if s:
            term = C,term
    return term


def replay(steps,x,y):
    term = app(instruction(steps),numeral(x),numeral(y),"f","x")
    out,steps = reduce_both(term,300000)
    n = 0
    while out!="x":
        assert isinstance(out,tuple) and out[0]=="f"
        n += 1
        out = out[1]
    return n,steps


EXAMPLES = [(3,5,9,5,9,10), (3,7,81,49,81,98), (3,7,9,7,117,119),
            (5,7,125,49,125,147)]


def terms():
    return dict(move=fmt(MOVE).upper(),swap=fmt(C).upper(),one=fmt(I).upper(),
                next=fmt(NEXT).upper(),zero=fmt(numeral(0)).upper(),
                cases=[dict(p=p,q=q,P=P,Q=Q,x=x,y=y,steps=plan(p,q,P,Q))
                       for p,q,P,Q,x,y in EXAMPLES])


def align(p,q,start,a=1,b=1,offset=0):
    """Choose powers for n and n+offset, after padding legal leading words."""
    if min(p,q)<3 or not (p%2 and q%2) or gcd(p,q)!=1 or min(a,b,start)<1:
        raise ValueError("positive words and lower bound, coprime odd bases")
    if not allowed(a,p) or not allowed(b,q):
        raise ValueError("forbidden prefix")
    while a*p<=b:
        a *= p
    while b*q<=a:
        b *= q
    P = Q = 1
    while a*P<start:
        P *= p
    while b*Q-offset<start:
        Q *= q
    while True:
        x,y = a*P,b*Q-offset
        if P>p*Q:
            Q *= q
        elif Q>q*P:
            P *= p
        elif x+P//2<y:
            P *= p
        elif y+Q//2<x:
            Q *= q
        else:
            return P,Q,x,y


def successor(p,q,start):
    """At most one path across the cutoff and one path to a minimum."""
    P,Q,_,_ = align(p,q,start)
    rows = places(p,q,p*P,q*Q)
    lo,hi = [0,0],[p*P//2,q*Q//2]
    visits = 0
    backup = None
    for k,(w,s,c) in enumerate(rows):
        visits += 1
        # Child d has hull [lo[s] + d*w, lo[s] + d*w + w//2].
        left = max(start,lo[1-s])
        if left>hi[1-s]:
            break
        a = max(0,(left-lo[s]+w//2)//w)
        b = min(c,(hi[1-s]-lo[s])//w)
        if a>b:
            break
        lo[s] += a*w
        hi[s] = lo[s]+w//2
        if max(lo)>=start:
            backup = k+1,lo
            break
        if a<b:
            other = lo.copy()
            other[s] += w
            backup = k+1,other
    assert backup is not None
    k,base = backup
    return first(rows[k:],*base),visits+len(rows)-k,len(rows)


def band(x,b):
    w = 1
    gap = 1
    while w<=x:
        w *= b
        if x%w>w//2:
            gap = w
    return (x//gap+1)*gap if gap>1 else x, gap


def cover(p,q,start,answer):
    """A shortest cover of [start,answer) by single-base forbidden intervals."""
    x = start
    trace = []
    while x<answer:
        stop,w,b = max((*band(x,b),b) for b in (p,q))
        assert x<stop<=answer and x%w>w//2 and stop%w==0
        trace.append((x,stop,w,b))
        x = stop
    widths = [w for _,_,w,_ in trace]
    if widths:
        i = widths.index(max(widths))
        assert all((a<b if j<i else a>b)
                   for j,(a,b) in enumerate(zip(widths,widths[1:])))
    assert allowed(answer,p) and allowed(answer,q)
    return trace


def check_intervals():
    checks = runs = peak = 0
    for p,q in combinations((3,5,7,9),2):
        for i,j in product(range(5),repeat=2):
            P,Q = p**i,q**j
            if max(P,Q)>125 or P>p*Q or Q>q*P:
                continue
            left = [x for x in range(P) if allowed(x,p)]
            right = [y for y in range(Q) if allowed(y,q)]
            hits = {}
            for x,y in product(left,right):
                hits.setdefault(x-y,x)
            for k in range(-(Q//2)-1,P//2+2):
                actual = complete(p,q,P,Q,0,k)
                assert actual==hits.get(k)
                assert (actual is not None)==(- (Q//2)<=k<=P//2)
                checks += 1
                if max(P,Q)<=9 and actual is not None:
                    a,b = max(0,-k),max(0,k)
                    n,cost = replay(plan(p,q,P,Q),a,b)
                    assert n==actual+a
                    runs += 1
                    peak = max(peak,cost)
    print("offsets, small SK cases, peak",checks,runs,peak)


def check_next():
    checks = longest = 0
    for p,q in combinations((3,5,7,11,13),2):
        good = [n for n in range(1,20001) if allowed(n,p) and allowed(n,q)]
        # Compare exact successors with the next member of the exhaustive list.
        for left,entry in zip([0]+good,good):
            for n in range(left+1,entry+1):
                value,visits,depth = successor(p,q,n)
                assert value==entry and visits<=2*depth
                trace = cover(p,q,n,value)
                longest = max(longest,len(trace))
                checks += 1
        for n in (10**6,10**20,10**50):
            value,visits,depth = successor(p,q,n)
            assert visits<=2*depth and value>=n
            trace = cover(p,q,n,value)
            longest = max(longest,len(trace))
            if (p,q,n)==(3,5,10**6):
                print("cutoff, answer, exclusions",n,value,trace)
    print("successors, longest certificate including large cases",checks,longest)


def main():
    check_intervals()
    check_next()
    tests = 0
    for p,q in combinations((3,5,7,11,13),2):
        for u,v,k in product((1,p,p+1),(1,q,q+1),(-2026,-1,0,1,2026)):
            P,Q,x,y = align(p,q,10**6,u,v,k)
            z = complete(p,q,P,Q,x,y)
            assert z>=10**6 and allowed(z,p) and allowed(z+k,q)
            for n,b,a in ((z,p,u),(z+k,q,v)):
                while n>a:
                    n //= b
                assert n==a
            tests += 1
    print("offset prefix examples",tests)
    for p,q,P,Q,x,y in EXAMPLES:
        z,cost = replay(plan(p,q,P,Q),x,y)
        assert z==complete(p,q,P,Q,x,y)
        assert comb(2*z,z)%p and comb(2*z,z)%q
        print("SK",p,q,x,y,z,cost)
    blocks = [(3,81,810),(5,125,750),(7,343,686)]
    for (p,P,x),(q,Q,y) in combinations(blocks,2):
        assert complete(p,q,P,Q,x,y) is not None
    for n,which in ((810,(3,5)),(840,(3,7)),(750,(5,7))):
        assert all(x<=n<=x+P//2 and allowed(n,p) for p,P,x in blocks if p in which)
    assert not any(all(allowed(n,p) for p,_,_ in blocks) for n in range(810,813))
    print("leaves",leaves(MOVE),leaves(C))


if __name__=="__main__":
    main()
