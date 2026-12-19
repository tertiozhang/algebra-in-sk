"""How long can a progression with unique unordered prime sums be?"""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement

from interval_carries import prime
from analyze import fmt
from clock_bit import abstract
from euclid import decode
from natural_numbers import I,K,NEXT,PLUS,app,numeral
from number_choice import V6,choose
from number_steps import ZERO
from proof_words import CONS
from sk_engine import reduce_both


PAIR=abstract("abc",app("c","a","b"))
EMPTY=abstract("zum","z")
HIT=abstract("abrzum",app("r",app("u","a","b"),(K,(K,"m")),"m"))
visit=abstract("qr",("q",abstract("ab",choose(V6,app(PLUS,"a","b"),"t","r",
                                            app(HIT,"a","b","r"),"r"))))
SCAN=abstract("lt",app("l",visit,EMPTY))
SHOW=abstract("cfxab",app("c",app("a","f","x"),app("b","f","x")))


def scan(xs,t):
    word=ZERO
    for x,y in combinations_with_replacement(xs,2):
        word=app(CONS,app(PAIR,numeral(x),numeral(y)),word)
    term=app(SCAN,word,numeral(t),"absent",app(SHOW,"unique","f","x"),"many")
    out,steps=reduce_both(term)
    if isinstance(out,tuple):
        ((tag,a),b)=out
        assert tag=="unique"
        out=decode(a),decode(b)
    return out,steps


def tri(n):
    return n*(n+1)//2


def masks(k,m,parity):
    """All potentially useful masks for one component containing a loop."""
    bank=[set() for _ in range(k+1)]
    bank[0].add(0)
    mid=range(parity,m,2)

    @lru_cache(None)
    def tail(c,l,r):
        t=k-c-l-r
        return max((a+b)*c+a*r+b*l+a*b+tri(t-a-b)
                   for a in range(t+1) for b in range(t+1-a))

    for c in range(1,min(k,len(mid))+1):
        for centers in combinations(mid,c):
            sums={(x+y)//2 for x,y in combinations_with_replacement(centers,2)}
            if len(sums)<tri(c):
                continue
            initial=sum(1<<x for x in sums)
            seen=set()

            def grow(xs,mask,l,r):
                n=len(xs)
                have=mask.bit_count()
                if have+tri(k-n)>=m:
                    bank[n].add(mask)
                if n==k:
                    return
                left=m-have-tail(c,l+1,r)
                right=m-have-tail(c,l,r+1)
                if left>c+r and right>c+l:
                    return
                # y must have an edge to a chosen vertex at a fresh target.
                counts={}
                for x in xs:
                    for i in range(m):
                        if mask>>i&1:
                            continue
                        y=2*i-x
                        if y<0 or y>=m:
                            counts[y]=counts.get(y,0)+1
                for y,hits in counts.items():
                    if hits<(left if y<0 else right) or y in xs:
                        continue
                    key=tuple(sorted(xs+(y,)))
                    if key in seen:
                        continue
                    seen.add(key)
                    extra=0
                    for x in xs:
                        s=(x+y)//2
                        if 0<=s<m:
                            extra |= 1<<s
                    if not mask&extra:
                        grow(key,mask|extra,l+(y<0),r+(y>=m))

            grow(centers,initial,0,0)
    return bank


def possible(k,m):
    even,odd=[masks(k,m,h) for h in (0,1)]
    for i in range(k+1):
        for j in range(k-i+1):
            need=m-(k-i-j)**2//4
            if tri(i)+tri(j)<need:
                continue
            for a in even[i]:
                for b in odd[j]:
                    if a&b==0 and (a|b).bit_count()>=need:
                        return True  # Necessary condition only.
    return False


# (length, prime at coordinate zero or affine intercept, scale, coordinates)
DATA=[
    (1,3,1,[0]),
    (3,3,1,[0,2]),
    (5,5,1,[0,2,6]),
    (7,7,2,[0,2,5,6]),
    (9,31,2,[-4,0,5,6,8]),
    (12,19,2,[0,2,5,6,9,11]),
    (15,95,3,[-12,-8,-4,12,14,24,26]),
    (20,89,30,[0,2,5,6,13,14,17,19]),
]


def terms():
    return dict(cases=DATA,**{name:fmt(term).upper() for name,term in (
        ("pair",PAIR),("cons",CONS),("scan",SCAN),("show",SHOW),
        ("zero",ZERO),("one",I),("next",NEXT))})


def construction(s,t):
    h=2*t*(s-1)
    xs=[2*t*i+j for i in range(s) for j in (0,1)]
    xs.extend(2*h+3+2*i for i in range(t))
    return xs,2*h,2*s*t+3


def verify():
    for k,(m,a,d,zs) in enumerate(DATA,1):
        assert sorted(set(zs))==zs and len(zs)==k
        ps=[a+d*z for z in zs]
        assert all(prime(q) and q>2 for q in ps)
        peak=0
        for i in range(m):
            pairs=[(x,y) for x,y in combinations_with_replacement(ps,2)
                   if x+y==2*a+2*d*i]
            assert len(pairs)==1
            offset=zs[0]
            (x,y),steps=scan([z-offset for z in zs],2*(i-offset))
            assert pairs[0]==(a+d*(x+offset),a+d*(y+offset))
            peak=max(peak,steps)
        assert possible(k,m)
        assert not possible(k,m+1)
        print(k,m,ps,peak)
    for mask in range(64):
        xs=[x for x in range(6) if mask>>x&1]
        for t in range(11):
            hits=[pair for pair in combinations_with_replacement(xs,2) if sum(pair)==t]
            expected="absent" if not hits else hits[0] if len(hits)==1 else "many"
            assert scan(xs,t)[0]==expected
    for s in range(2,21):
        for t in range(2,21):
            xs,start,m=construction(s,t)
            counts=[0]*m
            for x,y in combinations_with_replacement(xs,2):
                i=x+y-start
                if 0<=i<m:
                    counts[i]+=1
            assert counts==[1]*m


if __name__=="__main__":
    verify()
