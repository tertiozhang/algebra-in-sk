"""Avoid one prime, split one target, or split the whole tail of targets."""
from functools import reduce
from operator import and_

from prime_coins import T,F,app,abstract,numeral,SHOW,I,K,fmt
from prime_cover import small_primes
from sk_engine import reduce_both
P=small_primes(151)

def rows(n):
    ways=[[] for _ in range(n+1)]
    ways[0]=[0]
    for i,p in enumerate(P):
        for j in range(n,p-1,-1):
            ways[j].extend(x|1<<i for x in ways[j-p])
    return ways

def pair(u,v):
    return abstract("h",app("h",u,v))

# g p fills all remaining with True
# r p q y z returns y list or z
def push(b):
    return abstract("u",app("y",app("pair",b,"u")))
skip=app("r",("p",F),("q",T),push(F),"z")
take=app("r",("p",T),("q",F),push(T),skip)
leaf=abstract("pqyz",app("p",app("q",("y","end"),"z"),"z"))
check=abstract("pqyz",app("g",("p",T),app("g",("q",T),take,"z"),"z"))
layer=abstract("gr",pair(abstract("p",("g",("p",T))),check))
step=abstract("u",("u",layer))
BOTH=abstract(["pair","end","n","p","q","y","z"],app("n",step,pair(I,leaf),F,"p","q","y","z"))
FORK=abstract("lrb",app("b","l","r"))
LIFT=abstract("hfgx",app("h",("f","x"),("g","x")))
AND=abstract("uv",app("u","v",F))
def one(n,i,ws):
    if 0 in ws or not ws:
        out=T if ws else F
        for _ in range(n-i):out=(K,out)
        return out
    # Shannon expansion with supersets removed from the include branch.
    assert i<n
    low=tuple(m for m in ws if not m>>i&1)
    hi=sorted((m&~(1<<i) for m in ws),key=int.bit_count)
    red=[]
    for m in hi:
        if not any(a&m==a for a in red):
            red.append(m)
    if len(ws)==len(low):return (K,one(n,i+1,low))
    return app(FORK,one(n,i+1,red),one(n,i+1,low))

def coalesce(n):
    comb=AND
    for _ in range(n):
        comb=(LIFT,comb)
    return comb


def compile_rows(targets):
    assert targets and 2<=min(targets)<=max(targets)<=P[-1]
    n=sum(p<=max(targets) for p in P)
    tests=rows(max(targets))
    comb=coalesce(n)
    data=[one(n,0,tests[i]) for i in targets]
    while len(data)>1:
        data=[app(comb,*data[i:i+2]) if i+1<len(data) else data[i]
              for i in range(0,len(data),2)]
    return n,data[0]


def solve(targets):
    n,p=compile_rows(targets)
    # Give 2 to the first side by color symmetry.
    term=app(BOTH,app(SHOW,"yes","no"),"end",numeral(n-1),(p,T),(p,F),I,"fail")
    out,steps=reduce_both(term,5_000_000)
    if out=="fail":
        return None,steps
    xs=[2]
    for q in P[1:n]:
        tag,out=out
        assert tag in ("yes","no")
        if tag=="yes":
            xs.append(q)
    assert out=="end"
    return xs,steps


def coverage(xs):
    bits=1
    for p in xs:
        bits|=bits<<p
    return bits


def width(bits,n):
    suffix=bits>>n
    return ((suffix+1)&~suffix).bit_length()-1


def prefixes(start,last):
    # After assigning p, all targets below the next prime are final.
    states=[(5,1,[2])]
    for i,p in enumerate(P[1:],2):
        if p>last:
            break
        live=[]
        for a,b,xs in states:
            for u,v,chosen in ((a|a<<p,b,xs+[p]),(a,b|b<<p,xs)):
                if start+width(u&v,start)>=min(last+1,P[i]):
                    live.append((u,v,chosen))
        states=live
        if not states:
            break
    return [xs for _,_,xs in states]


def all_splits(last):
    # Independent, exhaustive oracle for short instances, including color swaps.
    masks=[1]
    for p in P:
        if p>last:
            break
        masks.extend([bits|bits<<p for bits in masks])
    return [x&y for x,y in zip(masks,reversed(masks))]


SMALL=(28,29,32,34)
def terms():
    n=sum(p<=max(SMALL) for p in P)
    tests=rows(max(SMALL))
    return dict(targets=SMALL,primes=P[:n],
                tests=[fmt(one(n,0,tests[t])).upper() for t in SMALL],
                both=fmt(BOTH).upper(),comb=fmt(coalesce(n)).upper())


def verify():
    data=rows(36)
    assert [t for t in range(1,37) if not data[t] or reduce(and_,data[t])]==[1,2,3,4,6,8,9,10,11,12]
    assert reduce(and_,data[12])==1<<P.index(7)
    assert len(data[27])==5
    oracle=all_splits(36)
    for t in range(13,37):
        disjoint=any(not x&y for x in data[t] for y in data[t])
        assert disjoint==any(v>>t&1 for v in oracle)==(t!=27)
        xs,steps=solve([t])
        assert (xs is not None)==disjoint
        if xs is not None:
            assert coverage(xs)&coverage([x for x in P if x<=t and x not in xs])&(1<<t)
    for mask in range(1,16):
        targets=[q for j,q in enumerate(SMALL) if mask>>j&1]
        bits=sum(1<<x for x in targets)
        assert any(v&bits==bits for v in oracle)==(mask!=15)
        xs,steps=solve(targets)
        assert (xs is not None)==(mask!=15)
    oracle=all_splits(50)
    for lo,hi in ((36,49),(36,50),(37,50),(37,66),(37,70)):
        xs,steps=solve(range(lo,hi+1))
        live=prefixes(lo,hi)
        assert (xs in live if live else xs is None)
        if hi<=50:
            assert sum(width(v,lo)>hi-lo for v in oracle)==2*len(live)
        print(lo,hi,xs,len(live),steps)
    assert len(prefixes(36,49))==2 and not prefixes(36,50)

    core=[2,7,11,31,37,41,43,47,53,67]
    live=prefixes(37,70)
    assert sorted(live)==sorted(sorted(core+extra) for extra in ([],[59],[61],[59,61]))
    for xs in live:
        ys=[p for p in P if p<71 and p not in xs]
        for u,v in ((71,73),(73,71)):
            g=width(coverage(xs+[u]),37)
            h=width(coverage(ys+[v]),37)
            assert min(g,h)>=128
            assert min(g,h)+79>=2*83
            print(xs,ys,u,v,g,h)


if __name__=="__main__":
    verify()
