"""When must an optimal unique-sum progression use exterior marks?"""
from collections import Counter
from itertools import combinations_with_replacement, count

from unique_sums import DATA, construction, prime, scan, tri


def explore():
    """At an unfilled index i only an old x or x=i can be the smaller end."""
    states=set()
    complete=set()
    calls=attempts=0

    def visit(xs,start):
        nonlocal calls,attempts
        assert xs not in states
        states.add(xs)
        cache={}

        def occupied(t):
            nonlocal calls
            if t not in cache:
                result,_=scan(xs,2*t)
                calls+=1
                assert result!="many"
                cache[t]=result!="absent"
            return cache[t]

        i=next(t for t in count(start) if not occupied(t))
        if i>xs[-1]:
            complete.add(xs)  # Still try extending this solution.
        for x in (*xs,i):
            if x>i:
                continue
            attempts+=1
            y=2*i-x
            assert y not in xs
            # Check the loop and every new integer mean against all old pairs.
            if occupied(y) or any(occupied((a+y)//2) for a in xs if (a+y)%2==0):
                continue
            visit(tuple(sorted((*xs,y))),i+1)

    visit((0,),0)
    print("states, attempts, SK queries",len(states),attempts,calls)
    return states,complete


def audit():
    """Rebuild all means. Try both endpoints from scratch at every gap."""
    states=set()
    complete=set()
    todo=[frozenset((0,))]
    while todo:
        xs=todo.pop()
        key=tuple(sorted(xs))
        if key in states:
            continue
        mids=[(x+y)//2 for x,y in combinations_with_replacement(xs,2) if (x+y)%2==0]
        if len(mids)!=len(set(mids)):
            continue
        states.add(key)
        i=min(set(range(max(xs)+2))-set(mids))
        if len(mids)==1+max(xs):
            complete.add(key)
        for x in range(i+1):
            todo.append(xs|{x,2*i-x})
    return states,complete


def check_marks(ps,start,step,m):
    assert len(set(ps))==len(ps) and all(prime(p) for p in ps)
    assert all(start<=2*p<=start+step*(m-1) for p in ps)
    hits=Counter(x+y for x,y in combinations_with_replacement(ps,2))
    assert all(hits[start+i*step]==1 for i in range(m))


def verify():
    states,complete=explore()
    assert (states,complete)==audit()
    assert len(states)==103 and len(complete)==15
    assert max(map(len,states))==12
    assert Counter((len(xs),xs[-1]+1) for xs in complete)=={
        (1,1):1,(2,2):1,(2,3):1,(3,4):2,(4,6):2,(4,7):2,(6,12):3,(8,20):3}
    for xs in sorted(complete,key=lambda xs:(len(xs),xs)):
        print(len(xs),xs[-1]+1,xs)

    # The upper bound for r >= 2 uses two necessary inequalities.
    # Cross-check the algebra on a finite range, separately from the proof.
    for k in range(3,201):
        for r in range(2,k-1):
            c=k-r
            for a in range((c+1)//2,c+1):
                b=c-a
                cap=tri(a)+tri(b)+r*r//4
                if a*(a-1)+1<=cap and 4*cap>k*k:
                    assert (a,b,r,cap)==(3,0,2,7)
    for k in range(6,201):
        s=(k+2)//4
        xs,start,m=construction(s,k-2*s)
        assert len(xs)==k and 4*m>=k*k+8 and 2*min(xs)<start

    odd={
        3:([7,11,13],14,4,4),
        5:([7,31,61,73,79],14,24,7),
        7:([31,41,71,131,151,211,251],62,40,12),
        9:([89,97,149,239,269,479,509,599,659],178,60,20)}
    for k in range(1,10):
        if k in odd:
            ps,start,step,m=odd[k]
        else:
            m,a,d,zs=DATA[k-1]
            ps,start,step=[a+d*z for z in zs],2*a,2*d
        assert len(ps)==k
        check_marks(ps,start,step,m)
        best=max(xs[-1]+1 for xs in complete if len(xs) in (k,k-1))
        if k>=4:
            best=max(best,7 if k==5 else k*k//4)
        assert best==m


if __name__=="__main__":
    verify()
