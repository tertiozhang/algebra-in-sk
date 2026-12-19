"""Divisor chains preserved as a family by d -> N/d."""
from itertools import product, combinations_with_replacement
from analyze import fmt
from clock_bit import abstract
from divisor_levels import SUB
from natural_numbers import I,K,NEXT,PLUS,app,numeral
from number_choice import V6,choose
from number_steps import ZERO
from sk_engine import reduce_both


def add(a,b):
    return app(PLUS,a,b)


def sub(a,b):
    return app(SUB,a,b)


def le(a,b,u,v):
    return choose(V6,a,b,u,u,v)


# A lower vertex is on the path U for x=0 and V for x=1.
MIN=abstract("ab",le("a","b","a","b"))
U=abstract("hyz",le("z","h",app(MIN,"y",sub("h","z")),(NEXT,add("h","y"))))
V=abstract("hyz",le("h","y",(NEXT,add("h","z")),
                    app(MIN,(NEXT,"z"),sub("h","y"))))
D=add("h","h")
low=app("b",U,V,"h","y","z")
high=app("b",V,U,"h",sub(D,"y"),sub(D,"z"))
RANK=abstract("hbyz",le(add(add("y","z"),app("b",ZERO,I)),D,low,high))


def locate(h,x,y,z):
    term=app(RANK,numeral(h),ZERO if x else K,numeral(y),numeral(z),"f","u")
    out,cost=reduce_both(term,2_000_000)
    r=0
    while out!="u":
        tag,out=out
        assert tag=="f"
        r+=1
    return r,cost


def chain(h,r):
    # Coordinates (exponent of p, exponent of q, exponent of s).
    if r==0:
        start=(0,0,0)
        steps="z"*h+"y"*h+"x"+"y"*h+"z"*h
    elif r<=h:
        start=(0,r,0)
        steps="z"*(h-r)+"y"*h+"z"*(h+1)+"y"*(h-r)
    else:
        t=r-h
        start=(0,t-1,h+1)
        steps="z"*(h-t)+"y"*(h-t+1)
    pos=list(start)
    result=[start]
    for letter in steps:
        pos["xyz".index(letter)]+=1
        result.append(tuple(pos))
    return result


def dual(h,v):
    x,y,z=v
    return 1-x,2*h-y,2*h-z


def chains(h):
    for r in range(2*h+1):
        path=chain(h,r)
        yield r,path
        if r:
            yield r,[dual(h,x) for x in reversed(path)]


def mate(adj):
    # Seek a simple alternating path. Success is checked, failure is unknown.
    for mode in range(8):
        result=attempt(adj,mode)
        if result is not None:return result
    raise RuntimeError("matching unknown")


def attempt(adj,mode):
    partner={}
    def flip(i,seen):
        bits=adj[i]
        left=[]
        while bits:
            bit=bits&-bits
            bits-=bit
            j=bit.bit_length()-1
            if j not in seen:
                if j not in partner:
                    partner[i],partner[j]=j,i
                    return True
                left.append(j)
        for j in (reversed(left) if mode&1 else left):
            if j in seen or partner[j] in seen:continue
            seen.update((j,partner[j]))
            if flip(partner[j],seen):
                partner[i],partner[j]=j,i
                return True
        return False
    for i in sorted(range(len(adj)),key=lambda x:(adj[x].bit_count(),(x*(1+mode*31))%max(1,len(adj)))):
        if i not in partner:flip(i,{i})
    for i in range(len(adj)):
        if i not in partner:flip(i,{i})
    if len(partner)!=len(adj):
        return None
    assert all(partner[j]==i and (adj[i]>>j)&1 for i,j in partner.items())
    return [(i,j) for i,j in partner.items() if i<j]


def construct(E):
    # Choose the central edges, then extend both arms together or stop.
    m=sum(E)//2
    assert sum(e%2 for e in E)==1
    levels=[[] for i in range(m+1)]
    for x in product(*(range(e+1) for e in E)):
        if sum(x)<=m:levels[sum(x)].append(x)
    def flip(x):return tuple(e-t for e,t in zip(E,x))
    def le(x,y):return all(a<=b for a,b in zip(x,y))
    fixed=tuple(e//2 for e in E)
    mid=[x for x in levels[m] if x!=fixed]
    edges=[sum(1<<j for j,y in enumerate(mid) if i!=j and le(x,flip(y))) for i,x in enumerate(mid)]
    pairs=[([fixed],[fixed])]+[([mid[i]],[mid[j]]) for i,j in mate(edges)]
    done=[]
    for level in reversed(levels[:m]):
        top=[pairs[0][0]]+[path for pair in pairs[1:] for path in pair]
        n=len(top)
        edges=[0]*(n+len(level))
        for i,path in enumerate(top):
            if i:edges[i]|=1<<(i+1 if i%2 else i-1)
            for j,x in enumerate(level,n):
                if le(x,path[0]):
                    edges[i]|=1<<j
                    edges[j]|=1<<i
        prev={min(i,j):level[max(i,j)-n] for i,j in mate(edges) if max(i,j)>=n}
        live=[]
        for i,(u,v) in enumerate(pairs):
            a,b=(2*i-1,2*i) if i else (0,0)
            if a not in prev:
                done.append((u,v))
            else:
                live.append(([prev[a]]+u,[prev[b]]+v))
        pairs=live
    return [u+[flip(x) for x in reversed(v)] for pair in pairs+done
            for u,v in ([pair] if pair[0]==pair[1] else [pair,pair[::-1]])]

def audit(E,paths):
    from math import prod
    seen=set()
    for path in paths:
        assert sum(path[0])+sum(path[-1])==sum(E)
        for x in path:
            assert len(x)==len(E) and x not in seen and all(0<=a<=e for a,e in zip(x,E))
            seen.add(x)
        for x,y in zip(path,path[1:]):
            assert sum(y)==sum(x)+1 and all(a<=b for a,b in zip(x,y))
    assert len(seen)==prod(e+1 for e in E)
    bank={tuple(path) for path in paths}
    for path in paths:
        rev=tuple(tuple(e-t for e,t in zip(E,x)) for x in reversed(path))
        assert rev in bank


def candidate(E):
    if len(E)<=1:return True
    m=len(E)-1
    if m<2 or m&(m-1) or E.count(m-1)!=1:return False
    rest={e for e in E if e!=m-1}
    return len(rest)==1 and all(e%2==0 for e in rest)


def odd_levels(E):
    # Coefficients modulo two, with carries suppressed.
    row=1
    for e in E:
        old,row=row,0
        for i in range(e+1):row^=old<<i
    return row==(1<<(1+sum(E)))-1


def terms():
    return dict(rank=fmt(RANK).upper(),yes=fmt(K).upper(),no=fmt(ZERO).upper(),
                one=fmt(I).upper(),next=fmt(NEXT).upper())


def verify():
    checked=0
    for n in range(10):
        for E in combinations_with_replacement(range(1,10),n):
            assert candidate(E)==(sum(e%2 for e in E)<=1 and odd_levels(E))
            checked+=1
    print("exponent multisets",checked)
    for h in range(1,21):
        paths=list(chains(h))
        audit((1,2*h,2*h),[path for _,path in paths])
        assert len(paths)==4*h+1
        if h<=8:
            for r,path in paths:
                for x,y,z in path:
                    result,_=locate(h,x,y,z)
                    assert result==r
                    assert r==0 or path[0][0]==x
    for b in (2,4,6):
        E=(3,b,b,b,b)
        paths=construct(E)
        audit(E,paths)
        print(E,len(paths),sum(map(len,paths)))


if __name__=="__main__":
    verify()
