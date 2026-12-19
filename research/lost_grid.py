"""Recover three side lengths from a one-vertex-deleted degree histogram."""
from collections import Counter
from itertools import combinations,combinations_with_replacement,product
from math import prod

from analyze import fmt
from clock_bit import abstract
from euclid import decode
from natural_numbers import I,K,PLUS,app,numeral
from divisor_levels import SUB
from sk_engine import reduce_both

# x,y,z are surviving counts at degrees 4,5,6. K selects degree 6.
inner=app("out","x",app(SUB,"y",numeral(6)),app(PLUS,"z",numeral(7)))
face=app("out",app(SUB,"x",numeral(4)),app(PLUS,"y",numeral(4)),app(PLUS,"z",I))
REPAIR=abstract(("b","x","y","z","out"),app("b",inner,face))
SHOW=abstract(("triple","f","x","a","b","c"),app("triple",*(app(c,"f","x") for c in "abc")))


def terms():
    return dict(repair=fmt(REPAIR).upper(),show=fmt(SHOW).upper())


def read(flag,counts):
    term=app(REPAIR,K if flag else (K,I),*map(numeral,counts),app(SHOW,"triple","f","x"))
    (((tag,x),y),z),steps=reduce_both(term,2000000)
    assert tag=="triple"
    return (decode(x),decode(y),decode(z)),steps


def intact(sides):
    row=[1]
    for m in sides:
        row=[2*a+(m-2)*b for a,b in zip(row+[0],[0]+row)]
    return (0,0,0,*row)


def signatures(sides):
    # Endpoint, near endpoint, or at least two steps from either end.
    states={(3,0,0)}
    for m in sides:
        choices=[(0,0,int(m>2))]
        if m>=3:choices.append((1,1+int(m==3),0))
        if m>=5:choices.append((1,0,0))
        states={(t+i,a+j,c+k) for t,a,c in states for i,j,k in choices}
    return states


def change(sig):
    t,a,c=sig
    row=[0]*7
    row[t]-=1
    for k,h in ((t-1,a),(t,t-a-c),(t+1,c)):
        if h:
            row[k]-=h
            row[k-1]+=h
    return tuple(row)


def combine(x,y,sign=1):
    return tuple(a+sign*b for a,b in zip(x,y))


def damaged(sides,sig):
    assert sig in signatures(sides)
    return combine(intact(sides),change(sig))


SIGS=sorted(set().union(*(signatures(s) for s in combinations_with_replacement(range(2,6),3))))


def recover(row,six=None):
    # The input is an anonymous seven-bin degree histogram.
    solutions=[]
    for sig in SIGS:
        if six is not None and (sig[0]==6)!=six:continue
        p=combine(row,change(sig),-1)
        if min(p)<0 or p[:4]!=(0,0,0,8) or p[4]%4 or p[5]%2:continue
        poly=list(p[3:])
        sides=[]
        # Divide the intact polynomial by each candidate 2+(m-2)X, including constant 2.
        for m in range(2,3+p[4]//4):
            while len(poly)>1:
                q=[]
                for coeff in poly[:-1]:
                    v=coeff-(m-2)*(q[-1] if q else 0)
                    if v%2:break
                    q.append(v//2)
                if len(q)!=len(poly)-1 or poly[-1]!=(m-2)*q[-1]:break
                sides.append(m)
                poly=q
            if len(poly)==1:break
        if poly==[1] and sig in signatures(sides):
            solutions.append((tuple(sides),sig))
    return sorted(solutions)


def candidates():
    sigs=SIGS
    for u,v in combinations(sigs,2):
        diff=combine(change(u),change(v),-1)
        if not any(diff[:4]) and diff[4]%4==0 and diff[5]%2==0:
            yield u,v,diff[4:]


def direct(sides):
    vertices=list(product(*(range(m) for m in sides)))
    adj={v:[] for v in vertices}
    for v in vertices:
        for i,t in enumerate(v):
            if t:
                w=v[:i]+(t-1,)+v[i+1:]
                adj[v].append(w)
                adj[w].append(v)
    observed=set()
    for v in vertices:
        t=len(adj[v])
        neighbours=Counter(len(adj[w]) for w in adj[v])
        sig=(t,neighbours[t-1],neighbours[t+1])
        counts=Counter(len(adj[w])-(v in adj[w]) for w in vertices if w!=v)
        assert tuple(counts[i] for i in range(7))==damaged(sides,sig)
        observed.add(sig)
    assert observed==signatures(sides)
    return len(vertices)


FACE=(5,0,1)
INNER=(6,0,0)


def family(u):
    assert u>=5 and u%4 in (1,2)
    a=(u*(u+1)-6)//4
    return (a,2*a+2,2*a+3),(a+1,2*a+2-u,2*a+3+u)


def verify():
    rows=list(candidates())
    assert len(rows)==8 and (FACE,INNER,(4,-10,6)) in rows
    print("local pairs",rows)
    print("individual deletions",sum(direct(s) for s in combinations_with_replacement(range(2,9),3)))
    seen={}
    collisions=[]
    for a in range(2,11):
        for b in range(a,1261):
            if a*b*b>1260:break
            for c in range(b,1260//(a*b)+1):
                sides=(a,b,c)
                for sig in sorted(signatures(sides)):
                    row=damaged(sides,sig)
                    if row in seen:
                        collisions.append((seen[row],(sides,sig)))
                    seen[row]=sides,sig
    assert collisions==[((family(5)[0],FACE),(family(5)[1],INNER))]
    for row,(s,sig) in seen.items():
        if sum(row)<150:assert recover(row)==[(s,sig)]
    print("through 1260 vertices",len(seen),collisions)
    for u in range(5,405):
        if u%4 not in (1,2):continue
        A,B=family(u)
        assert prod(A)==prod(B) and damaged(A,FACE)==damaged(B,INNER)
        if u in (5,6):
            row=damaged(A,FACE)
            assert recover(row)==[(A,FACE),(B,INNER)]
            for flag,s in enumerate((A,B)):
                assert recover(row,bool(flag))==[(s,INNER if flag else FACE)]
                result,steps=read(flag,row[4:])
                assert result==intact(s)[4:]
                print("SK",s,result,steps)


if __name__=="__main__":
    verify()
