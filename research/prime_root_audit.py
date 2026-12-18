"""Search for counterexamples to the one-extra-root classification."""
import argparse
from collections import Counter
from itertools import product

from prime_polynomials import (ONE, common, formulas, missing, plus, scale,
                               squarefree, times, value)


def signed(degree, den):
    for x,d in formulas(2,degree,den):
        yield x,d
        yield scale(x,-1),d


def masks(f, primes, multiplier):
    p,d = f
    out = []
    for q in primes:
        assert p[-1]%q and d%q
        inv = pow(d,-1,q)
        zero = both = code = 0
        for i in range(q):
            v = value(p,i)*inv%q
            if multiplier:
                if not v:
                    zero += 1
                if v in (0,1):
                    both |= 1<<i
                if v:
                    code |= 1<<(i*q+(-pow(v,-1,q))%q)
            else:
                zero += v==q-1
                if v==q-1:
                    both |= 1<<i
                code |= 1<<(i*q+v)
        out.append((zero,both,code))
    return out


def plausible(xs,ls):
    # Compare X+1 with L(LX+1) at every residue in each small field.
    for (a,am,ac),(b,bm,bc) in zip(xs,ls):
        if a+b+(ac&bc).bit_count()-2*(am&bm).bit_count() > 1:
            return False
    return True


def exact(f,g):
    x,h = f
    l,j = g
    left = plus(x,(h,))
    right = times(l,plus(times(l,x),(h*j,)))
    if len(missing(left,right))>2:
        return None
    # This test takes place before consulting any of the candidate forms.
    if common(x,l)!=ONE:
        return "not coprime"
    if scale(left,j*j) == scale(times(l,plus(l,(-j,))),h):
        family = "quadratic"
        extra = plus(l,(j,))
    elif scale(x,j) == scale(plus(l,(-2*j,)),h):
        family = "linear"
        extra = l
    elif scale(left,4*j) == scale(l,h):
        family = "double"
        extra = plus(scale(x,2),(h,))
    else:
        raise AssertionError(("unexplained",f,g))
    assert len(squarefree(extra)) == 2
    return family


def scan(degree,den,primes,*,compare=False):
    pool = tuple(signed(degree,den))
    right = [(g,masks(g,primes,True)) for g in pool]
    stats = Counter()
    for f in pool:
        xs = masks(f,primes,False)
        for g,ls in right:
            if not plausible(xs,ls):
                if compare:
                    assert exact(f,g) is None
                continue
            stats["exact"] += 1
            family = exact(f,g)
            if family:
                stats[family] += 1
    print(len(pool),"signed inputs,",len(pool)**2,"pairs,",dict(stats),flush=True)
    return stats


def audit():
    primes = (5,7,11,13,17)
    pool = tuple(signed(1,2))
    for f,g in product(pool,repeat=2):
        for q in primes:
            def one(h,t):
                return value(h[0],t)*pow(h[1],-1,q)%q
            count = 0
            for t in range(q):
                x,l = one(f,t),one(g,t)
                count += ((x+1)%q==0) != (l*(l*x+1)%q==0)
            assert plausible(masks(f,(q,),False),masks(g,(q,),True)) == (count<=1)
    stats = scan(1,2,primes,compare=True)
    assert stats==dict(exact=18,linear=14,double=4)
    for h in range(1,9):
        # An arbitrary degree with a shifted extra root.
        t = ONE
        for _ in range(h):
            t = times(t,(3,-2))
        l = plus(t,(-1,))
        x = plus(times(l,plus(l,(-1,))),(-1,))
        assert exact((x,1),(l,1))=="quadratic"
        assert exact((plus(t,(-2,)),1),(t,1))=="linear"
        assert exact((plus(t,(-1,)),2),(scale(plus(t,ONE),2),1))=="double"


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--box",nargs=2,type=int,metavar=("DEGREE","DEN"))
    options = parser.parse_args()
    if options.box:
        degree,den = options.box
        if degree<1 or den not in range(1,5):
            parser.error("positive degree and denominator bound 1 through 4 required")
        scan(degree,den,(5,7,11,13,17,19,23,29,31,37,41,43,47))
    else:
        audit()
