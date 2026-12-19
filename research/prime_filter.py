"""Chebyshev's periodic factorial filter and SK boundaries for (5n,6n)."""
import argparse
from fractions import Fraction as F

from interval_carries import prime
from analyze import fmt
from clock_bit import abstract
from natural_numbers import K, NEXT, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from prime_clocks import call


Q = abstract("nd",app(DIV,"n","d",K))
FLIP = abstract("byw",app("b","w","y"))

# b selects which sign to seek. A hit gives c the index and a suspended
# scan for the opposite sign. MORE asks that scan for the next boundary.
advance = ("r",(NEXT,"i"))
visit = abstract("ribc",app("b",app("g","i"),(FLIP,("g","i")),
                            app("c","i",app(advance,(FLIP,"b"))),
                            app(advance,"b","c")))
end = abstract("ibc",ZERO)
WALK = abstract("ghj",app("h",visit,end,"j",K))
MORE = abstract("cjr",("r","c"))


def filters():
    """Balance forces 2,3 and leaves only 4 or 5 for the third divisor."""
    for c in (4,5):
        z = 1/(F(1,2)+F(1,3)+F(1,c)-1)
        if z.denominator==1 and z>c:
            yield c,int(z)


def bit(j,c,z):
    return j-j//2-j//3-j//c+j//z


def programs(c,z):
    # Parity suffices after the one-period range check.
    assert all(bit(i,c,z) in (0,1) for i in range(z))
    mask = ZERO
    for a in (z,c,3,2):
        mask = app(Q,"j",numeral(a),FLIP,mask)
    mask = abstract("j",app("j",FLIP,mask))
    pos = abstract("djyw",app(mask,app(Q,"j",(P,"d")),
                              app(mask,app(Q,"j","d"),"w","y"),"w"))
    edge = abstract("dht",app(WALK,(pos,"d"),"h","d",app("t",MORE,K)))
    return mask,pos,edge


def terms():
    return [dict(c=c,z=z,edge=fmt(programs(c,z)[2]).upper()) for c,z in filters()]


def boundaries(c,z,d):
    wanted = True
    for j in range(d,d+d*(d-1)*z):
        if (bit(j//(d-1),c,z)>bit(j//d,c,z))==wanted:
            yield j
            wanted = not wanted


def margin(c,z,d,edges):
    h = next(i for i in range(1,z) if not bit(i,c,z))
    a,b,e = edges
    return 1-d*(d-1)*(F(h,h-1)*(F(1,a)+F(1,e))-F(1,b))


def certificate():
    n = 2
    while n<2**20:
        p = 6*n-1
        while p>5*n and not prime(p):
            p -= 2
        assert 5*n<p<6*n and prime(p)
        yield p
        n = (p-1)//5+1


def verify(ps):
    first = 2
    for p in ps:
        assert 5*first<p<6*first and prime(p)
        first = (p-1)//5+1
    assert first>=2**20


def check(full):
    assert list(filters())==[(4,12),(5,30)]
    for c,z in filters():
        mask,pos,edge = programs(c,z)
        for j in range(z):
            assert call(mask,j,1,0)[0]==bit(j,c,z)
        for d in (6,7):
            it = boundaries(c,z,d)
            edges = tuple(next(it) for _ in range(3))
            gap = margin(c,z,d,edges)
            assert (gap>0)==(c==5 and d==6)
            if gap>0:
                assert gap==F(73,455)
            print("period, d, edges, margin",z,d,edges,gap)
            if full:
                for t,j in enumerate(edges):
                    actual,cost = call(edge,d,70,t)
                    assert actual==j
                    print("edge",t,actual,cost)
                assert call(edge,d,edges[0]-d,0)[0]==0
            else:
                assert call(pos,d,edges[0],1,0)[0]==1
        # A short scan to the first edge of the d=2 case.
        assert call(edge,2,16,0)[0]==next(boundaries(c,z,2))
    ps = list(certificate())
    verify(ps)
    print("prime witnesses",len(ps))
    if full:
        print(*ps)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    check(parser.parse_args().full)
