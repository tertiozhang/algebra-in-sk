"""How far from the middle can a relabelling symmetry survive?"""
from collections import deque
from itertools import product

from analyze import fmt
from clock_bit import abstract
from mirror_chains import audit
from natural_numbers import app
from sk_engine import reduce_both

CAP=(7,)+(2,)*8
K0=sum(CAP)//2


def turn(x):
    return x[:2]+x[-1:]+x[2:-1]


def orbit(x):
    yield x
    v=turn(x)
    while v!=x:
        yield v
        v=turn(v)


def dual(x):
    return tuple(a-b for a,b in zip(CAP,x))


def neighbours(x,step):
    for i,e in enumerate(CAP):
        if 0<=x[i]+step<=e:
            yield x[:i]+(x[i]+step,)+x[i+1:]


def matching(adj):
    # Search for simple alternating paths. Only positive witnesses are used.
    order=sorted(adj,key=lambda x:len(adj[x]))
    for mode in range(4):
        match={}
        for start in order:
            if start in match:continue
            prev={start:None}
            queue=deque([start])
            while queue:
                x=queue.popleft()
                for y in (reversed(adj[x]) if mode%2 else adj[x]):
                    if y in prev:continue
                    prev[y]=x
                    if y not in match:
                        while y is not None:
                            x=prev[y]
                            match[x]=y
                            match[y]=x
                            y=prev[x]
                        queue.clear()
                        break
                    z=match[y]
                    prev[z]=y
                    if mode<2:queue.append(z)
                    else:queue.appendleft(z)
        if len(match)==len(adj):
            assert all(match[v]==u and v in adj[u] for u,v in match.items())
            return match
    raise RuntimeError("matching unknown")


def quotient(vertices,edges,rotate):
    if not rotate:
        return matching({x:tuple(edges(x)) for x in vertices})
    # Match orbits of equal size, remembering one edge to lift each choice.
    rep={}
    for x in vertices:
        if x not in rep:
            for y in orbit(x):rep[y]=x
    adj={x:{} for x in vertices if rep[x]==x}
    for x,options in adj.items():
        for y in edges(x):
            if y not in rep or rep[y]==x:continue
            if (turn(x)==x)!=(turn(y)==y):continue
            options[rep[y]]=y
    pairs=matching({x:tuple(a) for x,a in adj.items()})
    full={}
    for x,r in pairs.items():
        if x in full:continue
        y=adj[x][r]
        for a,b in zip(orbit(x),orbit(y),strict=True):
            full[a]=b
            full[b]=a
    assert len(full)==len(vertices)
    return full


def construct():
    levels=[[] for _ in range(K0+1)]
    for x in product(*(range(e+1) for e in CAP)):
        if sum(x)<=K0:levels[sum(x)].append(x)
    fixed=tuple(e//2 for e in CAP)
    central=quotient([x for x in levels[-1] if x!=fixed],
                     lambda x:(dual(y) for y in neighbours(x,1)),True)
    central[fixed]=fixed
    partner=central
    paths={x:[x] for x in central}
    arms=paths
    for k in range(K0,0,-1):
        def edges(x):
            if sum(x)==k:
                if partner[x]!=x:yield partner[x]
                yield from neighbours(x,-1)
            else:
                yield from neighbours(x,1)
        match=quotient(levels[k]+levels[k-1],edges,k==K0)
        partner={v:match[partner[match[v]]] for v in levels[k-1]}
        active={v:arms[match[v]] for v in levels[k-1]}
        for v,path in active.items():
            path.insert(0,v)
        arms=active
    return [a+[dual(v) for v in reversed(paths[central[x]])] for x,a in paths.items()]


def gap(d,b,p,t):
    # Prime order p, t disjoint p-cycles, d >= 4 a power of two.
    r=d-p*t
    if t%2 and p>r*(b+1):
        return (p-r*(b+1))//2
    return 0


def direct_gap(d,b,p,t):
    # Find the first missing edge by counting fixed vertices in each fibre.
    r=d-p*t
    row=[1]*d
    for _ in range(r):
        nxt=[0]*(len(row)+b)
        for i,v in enumerate(row):
            for j in range(b+1):
                nxt[i+j]+=v
        row=nxt

    def width(j):
        return row[j] if 0<=j<len(row) else 0

    mid=d*(b+1)//2-1
    for offset in range(mid+1):
        for n in range(t*b+1):
            k=mid-offset-p*n
            if width(k)>width(k+1):return offset
    raise AssertionError("no obstruction")


NAMES="abcdefghi"
SHIFT=abstract("p"+NAMES,app("p",*"abdefghic"))
PICKS=[abstract(NAMES,x) for x in NAMES]


def terms():
    return dict(shift=fmt(SHIFT).upper(),picks=[fmt(x).upper() for x in PICKS])


def verify():
    count=0
    for d in (4,8,16,32,64):
        for b in range(2,13,2):
            for p in range(2,d+1):
                if any(p%i==0 for i in range(2,p)):continue
                for t in range(1,d//p+1):
                    assert direct_gap(d,b,p,t)==gap(d,b,p,t)
                    count+=1
    print("fixed-vertex tests",count)
    paths=construct()
    audit(CAP,paths)
    edge={x:y for path in paths for x,y in zip(path,path[1:])}
    for j in (10,11,12):
        assert all(edge.get(turn(x))==turn(y) for x,y in edge.items() if sum(x)==j)
    blocked=(7,2)+(0,)*7
    assert turn(blocked)==blocked and turn(edge[blocked])!=edge[blocked]
    assert len(paths)==5981
    print("chains",len(paths),"vertices",sum(map(len,paths)))
    for i,pick in enumerate(PICKS):
        unit=tuple(int(j==i) for j in range(9))
        for n in range(8):
            v,_=reduce_both(app(pick,*NAMES),20000)
            assert v==NAMES[unit.index(1)]
            assert (v==NAMES[i])==(i<2 or n%7==0)
            pick=app(SHIFT,pick)
            unit=turn(unit)
    print("selector checks",len(PICKS)*8)


if __name__=="__main__":
    verify()
