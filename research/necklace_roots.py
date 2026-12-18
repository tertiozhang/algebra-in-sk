"""Cancellation in full-period necklaces of length 2*m*p**s and weight 2*p**s."""
import argparse
from functools import cache
from math import comb

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from necklace_layers import prime_digits, valuation
from number_division import DIV
from number_steps import ZERO
from partitions import number, reduce_both
from strong_divisibility import EQUAL


def count(p,s,m):
    """All four inclusion-exclusion terms, no modular shortcuts."""
    assert m>1 and s>=1
    k = 2*p**s
    def rows(d):
        return comb(m*(k//d),k//d)
    answer,remainder = divmod(rows(1)-rows(2)-rows(p)+rows(2*p),m*k)
    assert not remainder and answer>0
    return answer


@cache
def header(p):
    """Caller supplies a prime >= 5. Extract the first known nonzero digit."""
    if p<5:
        raise ValueError("need a prime >= 5")
    a,b = prime_digits(p)
    if a:
        return 0,a
    if b:
        return 1,b
    raise ValueError("two zero digits do not determine the slope")


def reduced(p,s,m,depth):
    """G_s(m) modulo p**depth, also at m=1. Never divide by m or m-1."""
    assert s>=1 and depth>0
    mod = p**depth
    scale = p**(3*s)
    wide = scale*mod
    x = m*(m-1)

    def difference(j):
        k = j*p**s
        # A_j = binom(m*k/p,k/p)/m, with all p factors cancelled first.
        a = 1
        for i in range(1,k//p):
            w = p**valuation(i,p)
            a = a*((k//p//w)*m*pow(i//w,-1,mod)-1)%mod
        # H = (product(1+x*c)-1)/x, evaluated without dividing by x.
        h = 0
        for i in range(1,(k+1)//2):
            if i%p:
                c = k*k*pow(i*(k-i),-1,wide)%wide
                h = (h*(1+x*c)+c)%wide
        assert h%scale==0
        return a*(h//scale)

    return (difference(2)-difference(1))*pow(2,-1,mod)%mod


def root_digits(p,s,depth):
    """Low first. Each correction reads one residual digit, not p trials."""
    assert s>=1 and depth>0
    offset,h = header(p)
    inverse = pow(8*h,-1,p)
    root = 9*pow(16,-1,p)%p
    yield root
    for i in range(1,depth):
        g = reduced(p,s,root,i+1+offset)
        r,rem = divmod(g,p**(i+offset))
        assert not rem
        digit = r*inverse%p
        root += p**i*digit
        yield digit

# Scott streams, least significant digit first. K ends an available prefix.
CONS = abstract("atzc",app("c","a","t"))
advance = app("g","g","t","r",app(B,"y",NEXT),"z")
right = abstract("br",app(EQUAL,"a","b",advance,("y",ZERO)))
left = abstract("at",app("v","z",right))
LOOP = abstract("guvyz",app("u","z",left))
MATCH = LOOP,LOOP
total = app(PLUS,"e",app(PLUS,"a",app(PLUS,"b","c")))
last = app(MATCH,"m","w",abstract("c",("y",total)),"z")
second = app(MATCH,"m","v",abstract("b",last),"z")
DEPTH = abstract("euvwmyz",app(MATCH,"m","u",abstract("a",second),"z"))
LIFT = abstract("pcr",app(DIV,app(B,"c","r"),"p",ZERO))
SHOW = abstract("d",app("d","f","x"))


def terms():
    return dict(cons=fmt(CONS).upper(),depth=fmt(DEPTH).upper(),
                roots={p:list(root_digits(p,1,6)) for p in (5,7,11)})


def digits(m,p,size):
    return [m//p**i%p for i in range(size)]


def stream(ds):
    t = K
    for d in reversed(ds):
        t = app(CONS,numeral(d),t)
    return t


def observe(p,s,m,ds):
    offset,_ = header(p)
    streams = (digits(i,p,len(ds)) for i in (0,1,m))
    u,v,x = map(stream,streams)
    t = app(DEPTH,numeral(2*s+offset),u,v,stream(ds),x,SHOW,"unknown")
    out,steps = reduce_both(t)
    return (None if out=="unknown" else number(out)),steps

def check_root(p,s,size):
    offset,h = header(p)
    ds = list(root_digits(p,s,size))
    assert len(ds)==size
    c = pow(8*h,-1,p)
    for i in range(1,size):
        start = sum(d*p**j for j,d in enumerate(ds[:i]))
        g = reduced(p,s,start,i+1+offset)
        r = g//p**(i+offset)
        term = app(LIFT,numeral(p),numeral(c),numeral(r),"f","x")
        assert number(reduce_both(term)[0])==ds[i]
        assert [j for j in range(p) if not reduced(
            p,s,start+p**i*j,i+1+offset)]==[ds[i]]
    return ds


def check_stability():
    """Check the first possible change in the lifted reference across scales."""
    comparisons = 0
    for p,limit in [(5,5),(7,4),(11,3),(13,3),(17,3),(19,3),(23,3),
                    (29,3),(31,2),(37,2),(193,2)]:
        eps = int(p>5)
        mod = p**(1+eps)
        fourth = sum(pow(i,-4,mod) for i in range(1,p))%mod
        u,rem = divmod(fourth,p**eps)
        assert not rem
        offset,h = header(p)
        assert not offset
        shift = 3*193*u*pow(256*64*h,-1,p)%p
        ds = list(root_digits(p,1,10))
        for s in range(1,limit):
            old,ds = ds,list(root_digits(p,s+1,10))
            e = 2*s-1+eps
            assert old[:e]==ds[:e] and (ds[e]-old[e])%p==shift
            comparisons += 1
        if p in (37,193):
            assert not shift and old[3]!=ds[3]
            print("Extra common digit",p,u,old[:4],ds[:4])
    print("Scale comparisons",comparisons)


def check(full):
    cases = [(5,1),(7,1),(11,1),(5,2)]
    if full:
        cases += [(13,1),(17,1),(19,1),(7,2),(11,2),(5,3),(7,3)]
    n = peak = 0
    for p,s in cases:
        size = 12 if full else 6
        ds = check_root(p,s,size)
        print("Prime, scale, low digits",p,s,ds)
        offset,h = header(p)
        assert offset==0
        for m in range(2,301 if full else 42):
            val = count(p,s,m)
            g = reduced(p,s,m,size)
            assert (2*g+h*(16*m-9))%p==0
            assert (val-m*(m-1)*p**(2*s)*g)%p**(2*s+size)==0
            answer,steps = observe(p,s,m,ds)
            assert answer==valuation(val,p),(p,s,m)
            if p==7 and m%7==1:
                assert answer>=2*s+2
            peak = max(peak,steps)
            n += 1
    assert observe(5,1,14,[4,2,0])[0] is None
    assert observe(5,1,14,[4,2,0,4])[0]==5
    assert count(5,1,4)==21191125
    assert list(root_digits(5,1,5))==[4,2,0,4,2]
    assert list(root_digits(5,2,2))==[4,4]
    print("Counts, SK peak",n,peak)
    # Compare deliberately long matches against direct integers.
    ds = check_root(5,1,31 if full else 7)
    for i in range(1,len(ds)):
        low = sum(d*5**j for j,d in enumerate(ds[:i]))
        m = low + ((ds[i]+1)%5)*5**i
        assert observe(5,1,m,ds)[0]==valuation(count(5,1,m),5)==2+i
    print("Last prescribed depth",2+i,"at",m)
    if full:
        check_stability()
        p = 16843
        assert header(p)==(1,6760)
        assert reduced(p,1,2,2)%p**2==(-6760*23*p*pow(2,-1,p*p))%(p*p)
        assert valuation(count(p,1,2),p)==3
        print("Exceptional prime",p,"at multiplier 2")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    check(parser.parse_args().full)
