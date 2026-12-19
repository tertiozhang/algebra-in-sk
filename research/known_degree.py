"""Deletion of a known degree. The only ambiguous dimension is four."""
from collections import Counter
from itertools import combinations_with_replacement,product
from math import prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import I,K,app
from sk_engine import reduce_both


def intact(sides):
    r=len(sides)
    row=[1]
    for m in sides:
        row=[2*a+(m-2)*b for a,b in zip(row+[0],[0]+row)]
    return [0]*r+row


def signatures(sides):
    states={(len(sides),0,0)}
    for m in sides:
        moves=[(0,0,int(m>2))]
        if m>=3:moves.append((1,1+int(m==3),0))
        if m>=5:moves.append((1,0,0))
        states={(t+i,a+j,c+k) for t,a,c in states for i,j,k in moves}
    return states


def damaged(sides,sig):
    t,a,c=sig
    row=intact(sides)
    row[t]-=1
    for k,h in ((t-1,a),(t,t-a-c),(t+1,c)):
        if h:
            row[k]-=h
            row[k-1]+=h
    assert min(row)>=0
    while row and row[-1]==0:row.pop()
    return tuple(row)


def dimension(row,t):
    if not row:return 0
    if t==1 or row[0]:return 1
    j=next(i for i,n in enumerate(row) if n)
    return j+(row[j]<=j+1)


def direct(sides,point):
    # Recount every surviving vertex directly from its permitted moves.
    counts=Counter()
    t=0
    for v in product(*map(range,sides)):
        degree=0
        for i,m in enumerate(sides):
            for u in (v[i]-1,v[i]+1):
                if 0<=u<m and v[:i]+(u,)+v[i+1:]!=point:
                    degree+=1
        if v==point:t=degree
        else:counts[degree]+=1
    return t,tuple(counts[i] for i in range(max(counts,default=-1)+1))


def family():
    x,w=7,5
    while True:
        assert x*x+1==2*w*w
        u=(x-1)//2
        v=u*(u+1)
        yield (u*u,u*u,(u+1)**2,(u+1)**2),(v+1-w,v,v,v+1+w)
        x,w=3*x+4*w,2*x+3*w


def search(bound):
    # Find products attained by pairs at three consecutive sums.
    pairs={}
    for a,b in combinations_with_replacement(range(5,bound+1),2):
        pairs[a*b,a+b]=a,b
    for (v,s),p in pairs.items():
        if (v,s-1) in pairs and (v,s+1) in pairs:
            yield tuple(sorted(2*p)),tuple(sorted(pairs[v,s-1]+pairs[v,s+1]))


# A flag K means the neighbour originally had degree 7. K I means 8.
def probe(n):
    flags=tuple("v"+str(i) for i in range(n))
    t=(K,I)
    for x in reversed(flags):
        t=app(x,K,t)
    return abstract(flags,t)


FIVE=probe(5)


def terms():
    return dict(five=fmt(FIVE).upper())


def test_probes():
    patterns=[flags for flags in product((0,1),repeat=8) if sum(flags) in (0,4)]
    for n in range(1,6):
        program=probe(n)
        errors=0
        for flags in patterns:
            args=[K if v else (K,I) for v in flags[:n]]
            result,_=reduce_both(app(program,*args,"four","none"),500)
            errors+=result!=("four" if any(flags) else "none")
        assert (errors==0)==(n==5)
        print("probes",n,"errors",errors)
    for i in range(5):
        args=[(K,I)]*i+[K]+["hole"]*(4-i)
        assert reduce_both(app(FIVE,*args,"four","none"),500)[0]=="four"


def verify():
    A,B=next(family())
    assert next(search(18))==(A,B)
    small=(8,0,0)
    large=(8,4,0)
    row=damaged(A,small)
    assert row[4:]==(16,336,2548,8240,9595)
    for sides,pos in ((A,(2,)*4),(B,(1,)*4)):
        assert direct(sides,pos)==(8,row)
    print("witness",A,B,row)
    examples=family()
    for _ in range(20):
        a,b=next(examples)
        assert prod(a)==prod(b) and min(b)>=5
        assert damaged(a,small)==damaged(b,large)
    seen={}
    cases=0
    for r in range(9):
        for sides in combinations_with_replacement(range(2,10),r):
            for sig in signatures(sides):
                cases+=1
                t=sig[0]
                obs=damaged(sides,sig)
                assert dimension(obs,t)==r
                key=t,obs
                prev=seen.setdefault(key,(sides,sig))
                if prev!=(sides,sig):
                    assert r==4 and {prev[1],sig}=={small,large}
    print("bounded signatures",cases,"distinct observations",len(seen))
    test_probes()


if __name__=="__main__":
    verify()
