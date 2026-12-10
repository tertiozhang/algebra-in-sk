"""What periods can the same three-step zero pattern conceal?"""
from math import gcd, lcm, isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, app, numeral
from number_division import DIV
from partitions import number, reduce_both
from strong_divisibility import EQUAL, GCD

# DivMod hands the new residue r to the next iteration. The quotient is unused.
AGAIN = abstract("gmuqr", app(EQUAL,"r",I,I,(NEXT,app("g","g","m","u","r"))))
LOOP = abstract("gmux",app(DIV,app(B,"x","u"),"m",app(AGAIN,"g","m","u")))
ORDER = abstract("mu",app(LOOP,LOOP,"m","u",I))

# lcm(3,d) is d when 3 divides d and 3d otherwise.
PICK = abstract("dqr",app("r",(K,app(B,numeral(3),"d")),"d"))
JOIN = abstract("d",app(DIV,"d",numeral(3),(PICK,"d")))
PERIOD = abstract("mu",app(EQUAL,app(GCD,"m","u"),I,(JOIN,app(ORDER,"m","u"))))


def observe(m,u):
    term = app(PERIOD,numeral(m),numeral(u),"no","f","x")
    v,n = reduce_both(term)
    return (None if v == (("no","f"),"x") else number(v)),n


def orbit(m,a,b):
    """Direct reference. Detect a preperiod without assuming invertibility."""
    i = 0
    seen = {}
    x,y = 0,1
    while (x,y) not in seen:
        seen[x,y] = i
        i += 1
        x,y = y,(a*y+b*x)%m
    return list(seen),seen[x,y]


def order(m,u):
    assert gcd(m,u) == 1
    r = 1
    for d in range(1,m):
        r = r*u%m
        if r == 1:
            return d
    raise AssertionError("No return in the units")


def construct(periods):
    assert periods and all(t > 0 and t%3 == 0 for t in periods)
    k = lcm(*periods)
    return 2**k-1,[2**(k//t) for t in periods]


def audit():
    total = rank_three = nonunits = 0
    for m in range(2,65):
        periods = set()
        orders = set()
        for u in range(m):
            # U(3)=0 fixes b once a=-u is known. No search over b.
            pairs,start = orbit(m,-u,-u*u)
            total += 1
            for i,(x,y) in enumerate(pairs):
                j,r = divmod(i,3)
                v = pow(u,3*j,m)
                assert (x,y) == ((0,v),(v,-u*v%m),(-u*v%m,0))[r]
            if gcd(m,u) > 1:
                nonunits += 1
                assert start > 0
                continue
            rank_three += 1
            assert start == 0
            d = order(m,u)
            assert len(pairs) == lcm(3,d) == 3*order(m,pow(u,3,m))
            assert [i for i,p in enumerate(pairs) if p[0] == 0] == list(range(0,len(pairs),3))
            periods.add(len(pairs))
            orders.add(d)
        exponent = lcm(*orders)
        assert exponent in orders
        assert periods == {3*t for t in range(1,m) if exponent//gcd(3,exponent)%t == 0}
        if m in (7,11):
            print("Modulus, exponent, periods:",m,exponent,sorted(periods))
    print("Forced pairs, pure cycles, rejected:",total,rank_three,nonunits)

    # Independently scan all residue coefficients, including noninvertible b.
    scanned = matched = 0
    for m in range(2,25):
        for a in range(m):
            for b in range(m):
                pairs,start = orbit(m,a,b)
                scanned += 1
                z = next((i for i in range(1,len(pairs)) if not pairs[i][0]),len(pairs))
                if start == 0:
                    scale = pairs[z%len(pairs)][1]
                    assert len(pairs) == z*order(m,scale)
                    assert all((x == 0) == (i%z == 0) for i,(x,y) in enumerate(pairs))
                assert (start == 0 and z == 3) == (gcd(a,m) == 1 and (a*a+b)%m == 0)
                matched += start == 0 and z == 3
    print("All coefficients through modulus 24, rank-three cycles:",scanned,matched)
    trap,start = orbit(6,4,2)
    assert start > 0 and all((x == 0) == (i%3 == 0) for i,(x,y) in enumerate(trap))
    assert (len(trap)-start)%3 == 0
    print("Transient:",trap,"cycle starts at",start)
    for targets in ((3,6,15,30),(3,9,12,18,27),(21,33,39)):
        m,units = construct(targets)
        for t,u in zip(targets,units):
            pairs,start = orbit(m,-u,-u*u)
            assert start == 0 and len(pairs) == t
            assert all((x == 0) == (i%3 == 0) for i,(x,y) in enumerate(pairs))
        print("Requested periods and modulus bit length:",targets,m.bit_length())


def marked_period(pairs,c):
    trace = "".join("1" if x == c else "." for x,y in pairs)
    return (trace+trace).find(trace,1)


def marker_audit():
    by_rank = {}
    first = None
    for m in range(2,25):
        for a in range(m):
            for b in range(m):
                if gcd(m,b) != 1:
                    continue
                pairs,start = orbit(m,a,b)
                assert start == 0
                t = len(pairs)
                z = next((i for i in range(1,t) if not pairs[i][0]),t)
                assert marked_period(pairs,0) == z
                w = marked_period(pairs,1)
                prime = all(z%p for p in range(2,isqrt(z)+1))
                if prime:
                    assert z >= 2 and w == t
                    for c in {x for x,y in pairs if gcd(m,x) == 1}:
                        assert marked_period(pairs,c) == t
                if w != t and first is None:
                    first = m,a,b,z,t,w
                by_rank[prime] = by_rank.get(prime,0)+1
    assert first == (4,2,1,4,4,2)
    print("Prime/composite ranks, first failure for marking 1:",by_rank,first)


def build():
    return dict(terms={k:fmt(t).upper() for k,t in dict(mark=EQUAL,order=ORDER,join=JOIN,period=PERIOD).items()},
                examples=[(11,2),(11,3),(11,10),(11,1),(7,2),(7,3),(6,2)])


def audit_sk():
    assert [leaves(t) for t in (ORDER,JOIN,PERIOD)] == [611,197,1796]
    peak = count = misses = 0
    for m in range(2,13):
        for u in range(m):
            pairs,start = orbit(m,-u,-u*u)
            v,cost = observe(m,u)
            assert v == (None if start else len(pairs))
            count += 1
            misses += v is None
            peak = max(peak,cost)
    # Read the order separately on units and test an open fallback otherwise.
    for m,u in build()["examples"]:
        if gcd(m,u) == 1:
            t = app(ORDER,numeral(m),numeral(u),"f","x")
            assert number(reduce_both(t)[0]) == order(m,u)
        else:
            assert reduce_both(app(PERIOD,numeral(m),numeral(u),"z"))[0] == "z"
    print("SK classifications, no return, peak steps:",count,misses,peak)


if __name__ == "__main__":
    audit()
    marker_audit()
    audit_sk()
