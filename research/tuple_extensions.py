"""When do two admissible patterns admit different common additions?"""
from itertools import combinations
from math import comb, isqrt, prod

from analyze import fmt
from clock_bit import abstract
from euclid import decode
from natural_numbers import I, K, NEXT, app, numeral
from nested_tuples import admissible, covers, points
from number_choice import V6, choose
from number_steps import ZERO
from prime_cover import small_primes
from proof_words import CONS
from sk_engine import reduce_both


CELL = abstract("iabf",app("f","i","a","b"))
ROW = abstract("pwf",app("f","p","w"))
# Read occupied flags a,b and index i. Remember whether A has a private residue,
# count A's holes and collect their indices in reverse order.
keep = app("r",app("b","m",K),"c","l")
hole = app("r","m",(NEXT,"c"),app(CONS,"i","l"))
cell = abstract("iab",app("a",keep,hole))
SCAN = abstract("vrmcl",("v",cell))
# The current best is a continuation taking cost, prime and list of holes.
improve = abstract("mcl",app("m",choose(V6,"c","d",
                   app("r","c","p","l"),app("r","d","q","u"),app("r","d","q","u")),
                   app("r","d","q","u")))
row = abstract("pw",app("w",SCAN,improve,ZERO,ZERO,ZERO))
VISIT = abstract("vrdqu",("v",row))
SEARCH = abstract("whf",app("w",VISIT,"f","h",ZERO,ZERO))
REPORT = abstract("fxbzecpl",app("b",app("c","f","x"),app("p","f","x"),
                    app("l",abstract("it",app("z",app("i","f","x"),"t")),"e")))


def word(items):
    out = ZERO
    for t in reversed(items):
        out = app(CONS,t,out)
    return out


def occupied(a,p):
    return {x%p for x in a}


def encode(a,b,ps):
    rows = []
    for p in ps:
        aa,bb = occupied(a,p),occupied(b,p)
        flags = [app(CELL,numeral(i),K if i in aa else ZERO,K if i in bb else ZERO)
                 for i in range(p)]
        rows.append(app(ROW,numeral(p),word(flags)))
    return word(rows)


def sk(a,b,ps):
    high = 1+max(ps)
    term = app(SEARCH,encode(a,b,ps),numeral(high),app(REPORT,"f","x","out","cell","end"))
    (((tag,c),p),ls),cost = reduce_both(term,3000000)
    assert tag=="out"
    holes = []
    while ls!="end":
        ((cell,i),ls) = ls
        assert cell=="cell"
        holes.append(decode(i))
    return decode(c),decode(p),holes[::-1],cost


def bound(a,b):
    private = set(a)-set(b)
    if not private:
        return 0
    x = min(private)
    n = prod(abs(x-y) for y in b)
    p = 2
    while n%p==0 or any(p%q==0 for q in range(2,isqrt(p)+1)):
        p += 1
    return p+len(a)-1


def answer(a,b):
    limit = bound(a,b)
    if not limit:
        return None
    return min((p-len(occupied(a,p)),p) for p in small_primes(limit)
               if occupied(a,p)-occupied(b,p))


def signature(a,r):
    keys = []
    for p in small_primes(len(a)+r):
        s = occupied(a,p)
        if p-len(s)<=r:
            keys.append((p,tuple(sorted(s))))
    return tuple(keys)


def extend(a,b,p,holes):
    # Match b[0] away from the target prime. Rotate through all residues at p.
    stride = prod(q for q in small_primes(len(b)+len(holes)) if q!=p)
    end = max(*a,*b)
    start = b[0]+((end-b[0])//stride+1)*stride
    by_residue = {(start+i*stride)%p:start+i*stride for i in range(p)}
    return sorted(by_residue[h] for h in holes)


def separate(a,b,limit=None):
    assert a and b and len(set(a))==len(a) and len(set(b))==len(b)
    assert admissible(a) and admissible(b)
    if limit is None:
        limit = bound(a,b)
    if not limit:
        assert set(a)<=set(b)
        return None
    ps = small_primes(limit)
    c,p,holes,cost = sk(a,b,ps)
    expected = answer(a,b)
    if p==0:
        assert c==ps[-1]+1 and not holes and expected is None
        return None
    assert (c,p)==expected
    assert holes==sorted(set(range(p))-occupied(a,p)) and len(holes)==c
    xs = extend(a,b,p,holes)
    assert min(xs)>max(*a,*b) and len(set(xs))==c
    assert not admissible((*a,*xs)) and admissible((*b,*xs))
    return p,holes,xs,cost


def classes(k,r):
    return prod(int(p-r>1)+sum(comb(p,i) for i in range(max(1,p-r),min(p,k+1)))
                for p in small_primes(k+r))


CASES = [((0,2,12),(0,6,12))]+[((0,d,4*d),(0,2*d,4*d)) for d in (6,30,210)]


def terms():
    records = []
    for pair in CASES:
        records.append([dict(a=a,b=b,ps=small_primes(bound(a,b)))
                        for a,b in (pair,pair[::-1])])
    return dict(cases=records,**{key:fmt(t).upper() for key,t in
                (("cell",CELL),("row",ROW),("cons",CONS),("empty",ZERO),
                 ("next",NEXT),("identity",I),("search",SEARCH),("report",REPORT))})


def main():
    for pair in CASES:
        for a,b in (pair,pair[::-1]):
            print(a,b,separate(a,b))
    assert separate((0,),(1,))[0]==2
    assert separate((0,6),(0,))[0]==5
    assert separate((0,2),(0,2,6),7) is None
    assert separate((0,2,6),(0,2,6)) is None
    for k in range(1,5):
        print("classes",k,[classes(k,r) for r in range(5)])
    # Compare one-point behavior on a full period, and all two-point trials
    # when k=3. Distinct positions can have the same residue modulo 30.
    from itertools import combinations_with_replacement
    triples = [tuple(x+30*i for i,x in enumerate(xs))
               for xs in combinations_with_replacement(range(30),3) if admissible(xs)]
    for r in (1,2):
        seen = {}
        probes = [tuple(x+30*(i+3) for i,x in enumerate(extra))
                  for j in range(1,r+1)
                  for extra in combinations_with_replacement(range(30),j)]
        for a in triples:
            key = signature(a,r)
            behavior = tuple(admissible((*a,*trial)) for trial in probes)
            assert seen.setdefault(key,behavior)==behavior
        assert len(seen)==len(set(seen.values()))==classes(3,r)
    for a in combinations(range(0,18,2),3):
        if a[0]!=0 or not admissible(a):
            continue
        for b in combinations(range(0,18,2),3):
            if b[0]!=0 or not admissible(b) or a==b:
                continue
            p,holes,xs,cost = separate(a,b)
            one = any(not admissible((*a,n)) and admissible((*b,n)) for n in range(30,60))
            assert (len(xs)==1)==one
    targets = list(map(points,covers(50,246)))
    assert len(targets)==len({signature(a,1) for a in targets})==22
    costs = []
    for a in targets:
        for b in targets:
            if a!=b:
                p,holes,xs,cost = separate(a,b,51)
                assert len(xs)==1
                costs.append(cost)
    print("directed distinctions and steps",len(costs),sum(costs))


if __name__=="__main__":
    main()
