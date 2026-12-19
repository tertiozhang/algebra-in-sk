"""Which middle pairings of the (3,2,2,2,2) divisor grid extend?"""
from collections import Counter
from functools import lru_cache
from itertools import permutations,product
from math import comb

from mirror_chains import attempt
from natural_numbers import I,K,app
from require_idempotence import demand
from sk_engine import reduce_both


CAP=(3,2,2,2,2)


def bits(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask-=bit


def grid(cap):
    levels=[[] for _ in range(sum(cap)//2+1)]
    for x in product(*(range(e+1) for e in cap)):
        if sum(x)<len(levels):
            levels[sum(x)].append(x)
    return levels


def inside(x,y):
    return all(a<=b for a,b in zip(x,y))


def complement(x):
    return tuple(a-b for a,b in zip(CAP,x))


def centers(top):
    fixed=top.index(tuple(e//2 for e in CAP))
    edges=[sum(1<<j for j,y in enumerate(top) if i!=j and inside(x,complement(y)))
           for i,x in enumerate(top)]
    free=((1<<len(top))-1)^(1<<fixed)

    @lru_cache(None)
    def split(mask):
        i=min(bits(mask),key=lambda i:(edges[i]&mask).bit_count())
        return i,tuple(bits(edges[i]&mask))

    mate=bytearray(range(len(top)))

    def visit(mask):
        if not mask:
            yield bytes(mate)
            return
        i,options=split(mask)
        for j in options:
            mate[i],mate[j]=j,i
            yield from visit(mask^(1<<i)^(1<<j))

    yield from visit(free)
    split.cache_clear()


def representatives(top):
    index={v:i for i,v in enumerate(top)}
    maps=[tuple(index[(v[0],)+tuple(v[i] for i in p)] for v in top)
          for p in permutations(range(1,5))]
    seen=set()
    total=0
    for pairing in centers(top):
        total+=1
        if pairing in seen:continue
        orbit=set()
        for perm in maps:
            u=bytearray(len(top))
            for i,j in enumerate(pairing):
                u[perm[i]]=perm[j]
            orbit.add(bytes(u))
        assert seen.isdisjoint(orbit)
        seen.update(orbit)
        yield pairing,len(orbit)
    assert len(seen)==total==716160


def incidence(lower,upper):
    n=len(upper)
    graph=[0]*(n+len(lower))
    for i,x in enumerate(upper):
        for j,y in enumerate(lower,n):
            if inside(y,x):
                graph[i]|=1<<j
                graph[j]|=1<<i
    return graph


def descend(graph,pairing):
    n=len(pairing)
    edges=graph.copy()
    for i,j in enumerate(pairing):
        if i!=j:edges[i]|=1<<j
    for mode in range(8):
        match=attempt(edges,mode)
        if match is None:continue
        nxt=[-1]*n
        for i,j in match:
            if j>=n:nxt[i]=j-n
        return nxt
    raise RuntimeError("no witness found, extension unknown")


def certify(levels,graphs,pairing):
    # Check each matching certificate without relying on the search procedure.
    top=levels[-1]
    assert sum(i==j for i,j in enumerate(pairing))==1
    for i,j in enumerate(pairing):
        assert pairing[j]==i and inside(top[i],complement(top[j]))
    for k in range(len(levels)-1,0,-1):
        nxt=descend(graphs[k],pairing)
        mate=[-1]*len(levels[k-1])
        for i,j in enumerate(nxt):
            other=nxt[pairing[i]]
            if j<0:
                assert pairing[i]!=i and other<0
            else:
                assert mate[j]<0 and other>=0
                assert inside(levels[k-1][j],levels[k][i])
                mate[j]=other
        assert min(mate)>=0
        pairing=mate
    assert pairing==[0]


def corners(levels):
    top=levels[-1]
    triples=[]
    for x in levels[-2]:
        if x[0]==0 and x.count(2)==2:
            triples.append(tuple(i for i,y in enumerate(top) if inside(x,y)))
    assert len(triples)==6 and all(len(t)==3 for t in triples)
    return triples


def obstruction(triples,pairing):
    rules=[frozenset(min(i,pairing[i]) for i in t) for t in triples]
    assert all(len(t)==3 for t in rules)
    assert all(pairing[i]!=i for t in triples for i in t)
    r=18-len(set.union(*map(set,rules)))
    assert 0<=r<=3
    return r,rules


def excluded(r):
    # Count six-pair stop sets violating at least one corner constraint.
    return 6*comb(27,3)-r*25-(15-r)


def independent_count(rules):
    # Direct inclusion-exclusion over the actual unions of pairs.
    result=0
    for mask in range(1,64):
        used=set.union(*(set(rules[i]) for i in bits(mask)))
        result+=(-1)**(mask.bit_count()+1)*comb(30-len(used),24)
    return result


def check_sk():
    # K continues to the next test, K I tries the next possible cover.
    # Each triple with no live choice rejects even an unfinished suffix.
    for flags in product((0,1),repeat=3):
        def clause(yes,identity,more):
            out="reject"
            for live in flags:
                out=app(yes if live else (yes,identity),more,out)
            return out
        assert reduce_both(clause(K,I,"x"),32)[0]==("x" if any(flags) else "reject")
        test=clause("K",app("S","K","K"),"?rest")
        assert demand(test,"accept",[32],{})==("?rest" if any(flags) else False)
        assert demand(test,"accept",[0],{}) is None


def symbolic_count(rules):
    # All occurrences of a pair share one still unknown selector.
    chosen={}
    nodes=0

    def visit(stops):
        nonlocal nodes
        nodes+=1
        term="accept"
        for triple in reversed(rules):
            rest,term=term,"reject"
            for i in sorted(triple,reverse=True):
                name="?p"+str(i)
                term=app(chosen.get(name,name),rest,term)
        required=demand(term,"accept",[100],{})
        if required is None:
            raise RuntimeError("symbolic budget exhausted, count unknown")
        if required is False:
            return comb(30-len(chosen),6-stops)
        if required is True:
            return 0
        assert required not in chosen
        chosen[required]="K"
        total=visit(stops)
        if stops<6:
            chosen[required]=("K",app("S","K","K"))
            total+=visit(stops+1)
        del chosen[required]
        return total

    return visit(0),nodes


def verify():
    check_sk()
    levels=grid(CAP)
    assert list(map(len,levels))==[1,5,15,31,49,61]
    graphs={k:incidence(levels[k-1],levels[k]) for k in range(1,len(levels))}
    triples=corners(levels)
    counts=Counter()
    for pairing,size in representatives(levels[-1]):
        assert size==24
        certify(levels,graphs,pairing)
        r,rules=obstruction(triples,pairing)
        if not counts[r]:
            rejected,nodes=symbolic_count(rules)
            assert independent_count(rules)==excluded(r)==rejected
            print("shared selectors",r,"symbolic nodes",nodes,"rejected",rejected)
        counts[r]+=size
    assert counts=={0:35712,1:218496,2:337728,3:124224}
    print("central pairings by overlap",sorted(counts.items()))
    print("rejected stop choices",sum(v*excluded(r) for r,v in counts.items()),"of",sum(counts.values())*comb(30,6))


if __name__=="__main__":
    verify()
