"""Separating the prime factors of a Carmichael number by exponent tests."""
from itertools import combinations, permutations
from math import gcd, isqrt, lcm, prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, app, numeral
from number_divisibility import TEST
from number_steps import ZERO
from partitions import CONS, FOLD, NIL, convert, number, reduce_both
from zeckendorf import encode

# An order t gives the predicate 'does the power return at exponent x?'.
BACK = abstract("tx",app(TEST,"x","t"))
BOTH = abstract("cdxyz",app("c","x",app("d","x","y","z"),"z"))
MARK = abstract("cxt",app(CONS,app("c","x",I,ZERO),"t"))
MASK = abstract("cl",app(FOLD,(MARK,"c"),NIL,"l"))
# Multipliers generate a divisibility chain starting at exponent 1.
STOP = abstract("cx",app("c","x",ZERO,I))
STEP = abstract("cbrx",app("c","x",ZERO,(NEXT,("r",app(B,"x","b")))))
WHEN = abstract("cl",app(FOLD,(STEP,"c"),(STOP,"c"),"l",I))


def build():
    terms = dict(back=BACK,both=BOTH,mask=MASK,when=WHEN)
    return {k:fmt(t).upper() for k,t in terms.items()}


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def divisors(m):
    return [i for i in range(1,m+1) if m%i==0]


def order(a,p):
    return next(d for d in divisors(p-1) if pow(a,d,p)==1)


def cuts(n,a,exponents):
    return [gcd(pow(a,e,n)-1,n) for e in exponents]


def split(blocks,g):
    out = []
    for b in blocks:
        d = gcd(b,g)
        out.extend(v for v in (d,b//d) if v>1)
    return tuple(sorted(out))


def omega(m):
    count = 0
    for p in range(2,m+1):
        while m%p==0:
            m //= p
            count += 1
        if m==1:
            break
    return count


def construct(limit):
    """Seek more factors than any chain can split. Never enumerate candidate n."""
    for m in range(2,limit+1,2):
        ps = [d+1 for d in divisors(m) if prime(d+1) and gcd(m,d+1)==1]
        cap = omega(m)+1
        if len(ps)<=cap:
            continue
        states = {(1,0):()}
        for p in ps:
            for (r,k),seq in list(states.items()):
                key = (r*p%m,k+1)
                if key not in states or prod(states[key])>prod(seq)*p:
                    states[key] = seq+(p,)
        hits = [seq for (r,k),seq in states.items() if r==1 and k>cap]
        if hits:
            yield m,min(hits,key=prod)


def plans(n,a,m,k):
    """Find all k observations giving 2**k nonempty blocks, using gcd only."""
    data = [(e,cuts(n,a,[e])[0]) for e in divisors(m) if e<m]

    def visit(start,blocks,chosen):
        if len(chosen)==k:
            yield chosen,blocks
            return
        for i in range(start,len(data)):
            e,g = data[i]
            refined = split(blocks,g)
            if len(refined)==2*len(blocks):
                yield from visit(i+1,refined,chosen+(e,))

    return list(visit(0,(n,),()))


def slots(p):
    return {d for d in divisors(p-1) if d==1 or
            sum(1 for x in divisors(d) if prime(x))==1}


def match(ps):
    """Assign distinct prime-power orders (or order 1) by augmenting paths."""
    owner = {}

    def add(p,seen):
        for d in sorted(slots(p)):
            if d in seen:
                continue
            seen.add(d)
            if d not in owner or add(owner[d],seen):
                owner[d] = p
                return True
        return False

    if all(add(p,set()) for p in ps):
        return {p:d for d,p in owner.items()}
    return None


def chain(factors):
    out = [1]
    for b in factors:
        out.append(out[-1]*b)
    return out


SMALL = [(561,(3,11,17),(2,2,2,2,5)), (8911,(7,19,67),(2,3,3,11))]
BIG = (7,13,19,31,61,109,271,541)
TARGET = (36,60,270)


def audit():
    assert list(construct(540))==[(540,BIG)]
    n = prod(BIG)
    assert n==52249191673861
    assert lcm(*(p-1 for p in BIG))==540 and (n-1)%540==0
    assert match(BIG) is None and len(set().union(*map(slots,BIG)))==7
    hits = plans(n,2,540,3)
    assert hits==[(TARGET,BIG),((60,108,270),BIG)]
    assert cuts(n,2,TARGET)==[188461,172081,1117333]
    print("Perfect three-test plans:",len(hits),hits[:3])
    print("GCDs:",cuts(n,2,TARGET))
    # Any divisibility chain projects to divisors of 540 and can be refined.
    paths = set(permutations((2,2,3,3,3,5)))
    best = 0
    for path in paths:
        blocks = (n,)
        for g in cuts(n,2,chain(path)):
            blocks = split(blocks,g)
        best = max(best,len(blocks))
    assert (len(paths),best)==(60,5)
    blocks = (n,)
    for g in cuts(n,2,chain((5,3,3,3,2,2))):
        blocks = split(blocks,g)
    assert len(blocks)==best
    print("Saturated chains, most blocks at base 2:",len(paths),best)
    # Two bases on the same chain do suffice. Both are units.
    blocks = (n,)
    for a in (5,6):
        for g in cuts(n,a,chain((2,2,3,3,3,5))):
            blocks = split(blocks,g)
    assert blocks==BIG
    for x,ps,steps in SMALL:
        assert prod(ps)==x and all(prime(p) and (x-1)%(p-1)==0 for p in ps)
        assert all(pow(a,x,x)==a for a in range(x))
        assert match(ps)
        blocks = (x,)
        for g in cuts(x,2,chain(steps)):
            blocks = split(blocks,g)
        assert blocks==ps
        print(x,"base 2 cuts:",cuts(x,2,chain(steps)))
    assert cuts(8911,2,(4455,8910))==[7,8911]
    assert cuts(561,2,(35,70,140,280,560))==[1,33,33,561,561]
    # Check matching independently against all subset inequalities.
    pool = (3,5,7,11,13,17,19,31,37,61)
    for k in range(1,len(pool)+1):
        for ps in combinations(pool,k):
            ok = all(len(set().union(*map(slots,sub)))>=r
                     for r in range(1,k+1) for sub in combinations(ps,r))
            assert (match(ps) is not None)==ok
    print("Hall checks:",2**len(pool)-1)


def audit_sk():
    peak = count = 0
    def verify(expr,expected):
        nonlocal peak,count
        if isinstance(expected,tuple):
            got,cost = convert(expr)
        else:
            out,cost = reduce_both(app(expr,"f","x"))
            got = number(out)
        assert got==expected,(got,expected)
        peak = max(peak,cost)
        count += 1

    for x,ps,steps in SMALL+[(prod(BIG),BIG,(2,2,3,3,3,5))]:
        es = chain(steps)
        tests = TARGET if ps==BIG else es
        for p in ps:
            t = order(2,p)
            c = BACK,numeral(t)
            expected = tuple(int(pow(2,e,p)==1) for e in tests)
            verify(app(MASK,c,encode(tests)),expected)
            if ps!=BIG or p in (7,541):
                first = next(i for i,e in enumerate(es) if pow(2,e,p)==1)
                verify(app(WHEN,c,encode(steps)),first)
    for u,v in [(2,3),(2,4),(3,6),(3,4),(5,6),(6,10)]:
        pair = app(BOTH,(BACK,numeral(u)),(BACK,numeral(v)))
        tests = (1,2,4,6,12,30)
        verify(app(MASK,pair,encode(tests)),tuple(int(e%lcm(u,v)==0) for e in tests))
    verify(app(WHEN,(BACK,numeral(5)),encode((2,2,2))),4)
    verify(app(WHEN,(BACK,I),NIL),0)
    print("SK observations and peak:",count,peak)
    print("Leaves:",[leaves(t) for t in (BACK,BOTH,MASK,WHEN)])


if __name__ == "__main__":
    import sys
    sys.setrecursionlimit(5500)
    audit()
    audit_sk()
