"""Two disjoint thin prime sets, both covering all integers from 37 on."""
from interval_carries import prime
from two_palettes import prefixes,width,coverage
from analyze import fmt
from clock_bit import abstract
from natural_numbers import I,K,NEXT,app,numeral
from number_steps import ZERO
from prime_coins import INC
from proof_words import CONS
from sk_engine import reduce_both

A=(2,7,11,31,37,41,43,47,53,67)
B=(3,5,13,17,19,23,29,71)

# Offset zero chooses the first argument. A successor passes its predecessor.
TICK=abstract("fnz",app("n","z",abstract("m",app("f","m","z"))))
HIT=abstract("prnz",app(CONS,"p",("r","n")))
EXTEND=abstract("prn",app("p",TICK,app(HIT,"p","r"),"n",("r","n")))
CELL=abstract("vun",app("n","v","u"))
SHOW=abstract("efxpr",app("e",app("p","f","x"),"r"))

def seeds(xs):
    reps={0:()}
    for p in xs:
        for x,ys in list(reps.items()):
            reps.setdefault(x+p,ys+(p,))
    return [reps[n] for n in range(37,37+width(coverage(xs),37))]

def table(rows):
    t=K,ZERO
    for row in reversed(rows):
        u=ZERO
        for p in reversed(row):
            u=app(CONS,numeral(p),u)
        t=app(CELL,u,t)
    return t

def grow(xs,n):
    w=width(coverage(xs),37)
    for j in range(n):
        q=next(p for p in range(w,1,-1) if prime(p))
        yield q
        w+=q

def run(r,n):
    assert n>=37
    term=app(r,app(numeral(n-37),INC,K),app(SHOW,"emit","f","x"),"end")
    ans,cost=reduce_both(term,2_000_000)
    out=[]
    while ans!="end":
        (tag,t),ans=ans
        assert tag=="emit"
        i=0
        while t!="x":
            f,t=t
            assert f=="f"
            i+=1
        out.append(i)
    return out,cost

def terms():
    data={name:fmt(t).upper() for name,t in (
        ("tick",TICK),("extend",EXTEND),("cell",CELL),("show",SHOW),
        ("inc",INC),("cons",CONS),("next",NEXT),("one",I),("zero",ZERO))}
    data["sides"]=[dict(base=xs,rows=seeds(xs),tail=list(grow(xs,4))) for xs in (A,B)]
    return data


def verify():
    # Any disjoint pair can be completed to a partition in either color.
    live=prefixes(37,70)
    forced_a=set.intersection(*map(set,live))
    forced_b={q for q in range(2,71) if prime(q)}-set.union(*map(set,live))
    assert forced_a==set(A) and forced_b==set(B[:-1])
    assert set(A).isdisjoint(B)
    for xs,lo,hi,level,critical in ((A,257,266,262,67),(B,118,128,125,29)):
        assert all(prime(p) for p in xs)
        reps=seeds(xs)
        w=len(reps)
        assert w==hi
        tail=list(grow(xs,13))
        for j,p in enumerate(tail):
            assert lo<<j<=p<=w<=hi<<j
            assert not any(prime(q) for q in range(p+1,w+1))
            w+=p
        assert w>=level<<13
        print("base",xs,"tail",tail,"width",w)
        index=xs.index(critical)+1
        assert all(p<<index>=critical<<i for i,p in enumerate(xs+tuple(tail),1))
        assert lo<<index>=critical<<(len(xs)+1)
        r=table(reps)
        for n,row in enumerate(reps,37):
            assert len(row)==len(set(row)) and set(row)<=set(xs) and sum(row)==n
            assert run(r,n)[0]==list(row)
        w=len(reps)
        used=list(xs)
        for p in tail[:4]:
            r=app(EXTEND,numeral(p),r)
            used.append(p)
            # Test both sides of the new subtraction and old width boundaries.
            for offset in sorted({0,p-1,p,w-1,w,w+p-1}):
                out,_=run(r,37+offset)
                assert len(out)==len(set(out)) and set(out)<=set(used)
                assert sum(out)==37+offset and (p in out)==(offset>=p)
            w+=p
        for n in (37,38,80,164,300,777,1000,2000):
            out,steps=run(r,n)
            assert sum(out)==n and len(out)==len(set(out)) and set(out)<=set(used)
            print(n,out,steps)


if __name__=="__main__":
    verify()
