"""Choose gaps in a bound on prime powers, then verify the interval proof."""
import argparse
from fractions import Fraction as F
from itertools import groupby
from math import isqrt

from analyze import fmt
from clock_bit import abstract
from euclid import decode
from proof_words import CONS
from natural_numbers import app, numeral
from number_choice import V6, choose
from number_steps import ZERO
from prime_filter import bit
from sk_engine import reduce_both
from sum_probes import mul


U = F(90,77)
SPLIT = abstract("bwyz",choose(V6,mul(numeral(13),"b"),mul(numeral(77),"w"),"y","z","z"))
ITEM = abstract("bwh",app("h","b","w"))
visit = abstract("cr",("c",abstract("bw",app(SPLIT,"b","w",app("p","b","w","r"),"r"))))
PLAN = abstract("lpn",app("l",visit,"n"))
# Observe the resulting list with three rigid names and numeral probes.
PUT = abstract("tfxbwr",app("t",app("b","f","x"),app("w","f","x"),"r"))


def synthesize(gs):
    xs = ZERO
    for b,w in reversed(gs):
        xs = app(CONS,app(ITEM,numeral(b),numeral(w)),xs)
    out,steps = reduce_both(app(PLAN,xs,app(PUT,"tag","f","x"),"nil"),4000000)
    result = []
    while out!="nil":
        ((tag,b),w),out = out
        assert tag=="tag"
        result.append((decode(b),decode(w)))
    return result,steps


def pattern(d):
    """Start after the target. Include its next periodic occurrence."""
    def selected(j):
        return bit(j//(d-1),5,30)>bit(j//d,5,30)
    period = 30*d*(d-1)
    runs = []
    for hit,rows in groupby(range(d,d+2*period),key=selected):
        if hit:
            block = list(rows)
            runs.append((block[0],block[-1]+1))
    gaps = [(b,a-b) for (_,b),(a,_) in zip(runs,runs[1:]) if b<=d+period]
    return runs[0][0],gaps


def prune(gs):
    widest = max(w for _,w in gs)
    return [(b,w) for b,w in gs if 13*b<77*widest]


def margin(d,start,cuts,u=U):
    return 1-d*(d-1)*(u/start-sum(F(1,b)-u/(b+w) for b,w in cuts))


def check(d,start,cuts):
    """Independent periodic row table. Scan from positive row to positive row."""
    ones = {1,2,3,4,5,7,8,9,11,13,14,17,19,23,29}
    period = 30*d*(d-1)
    positive = [j for j in range(d-1,d-1+period)
                if (j//(d-1))%30 in ones and (j//d)%30 not in ones]
    assert positive[:2]==[d-1,start]
    all_gaps = [(i+1,j-i-1) for i,j in zip(positive,positive[1:]+[positive[0]+period])
                if i+1<j]
    expected = []
    for b,w in all_gaps:
        if b==d:
            b += period
        assert F(1,b+period)<=U/(b+period+w)
        if F(1,b)>U/(b+w):
            expected.append((b,w))
    assert sorted(expected)==cuts,(d,expected,cuts)
    return margin(d,start,cuts)


def terms():
    cases = []
    for d in (6,7,8):
        start,gs = pattern(d)
        cases.append(dict(d=d,start=start,gaps=prune(gs),total=len(gs)))
    code = {name:fmt(t).upper() for name,t in
            (("plan",PLAN),("put",PUT),("item",ITEM),("cons",CONS))}
    return dict(code=code,cases=cases)


def small_primes(limit):
    flags = bytearray([1])*(limit+1)
    flags[:2] = bytes(2)
    for i in range(2,isqrt(limit)+1):
        if flags[i]:
            flags[i*i::i] = bytes((limit-i*i)//i+1)
    return [i for i,x in enumerate(flags) if x]


def isprime(p,primes):
    for q in primes:
        if q*q>p:
            break
        if p%q==0:
            return False
    return p>=2


def witnesses(primes):
    n = 5
    while n<2**36:
        p = 7*n-1
        if p%2==0:
            p -= 1
        while p>6*n and not isprime(p,primes):
            p -= 2
        assert 6*n<p<7*n
        yield p
        n = (p-1)//6+1


def finite(primes,ws):
    for n in range(1,5):
        assert any(isprime(p,primes) for p in range(6*n+1,7*n))==(n in (2,3))
    n = 5
    for p in ws:
        assert 6*n<p<7*n and isprime(p,primes)
        n = (p-1)//6+1
    assert n>=2**36


def main(full):
    assert U==1-F(1,7)+U*(F(1,6)+F(1,10))
    assert F(16,15)*F(3,1000)-F(617,2**18)>F(1,2000)
    for d in (6,7,8):
        start,gs = pattern(d)
        small = prune(gs)
        cuts,steps = synthesize(small)
        gap = check(d,start,cuts)
        print(d,start,len(gs),len(small),cuts,gap,steps)
        assert (gap>0)==(d in (6,7))
        if d==7:
            assert gap>F(3,1000) and margin(d,start,cuts[:-1])<0
            # Rank the savings. Three cuts suffice for positive slope, four maximize it.
            ranked = sorted(cuts,key=lambda x:F(1,x[0])-U/sum(x),reverse=True)
            assert margin(d,start,ranked[:2])<0<margin(d,start,ranked[:3])
            assert margin(d,start,ranked[:3])==F(451,628488)
        if full:
            unpruned,cost = synthesize(gs)
            assert unpruned==cuts
            print("all rows",cost)
    primes = small_primes(isqrt(7*2**36))
    ws = list(witnesses(primes))
    finite(primes,ws)
    print("witnesses",len(ws),"through",(ws[-1]-1)//6)
    if full:
        print(*ws)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    main(parser.parse_args().full)
