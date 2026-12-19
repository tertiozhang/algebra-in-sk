"""Two scaled copies of a carry test certify primes in four interval families."""
import argparse
from math import isqrt

from analyze import fmt
from clock_bit import abstract
from natural_numbers import K, NEXT, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from prime_clocks import call


REM = abstract("nd",app(DIV,"n","d",ZERO))
OUT = abstract("majyw",app(REM,"a","m",P,app(REM,"j","m"),(K,"y"),"w"))
both = app(OUT,numeral(2),"a","j",app(OUT,numeral(3),"a","j","y","w"),"w")
OPEN = abstract("djyw",app(DIV,"j","d",abstract("ar",app("r",(K,both),"w"))))
SEEK = abstract("dgj",app(OPEN,"d","j","j",("g",(NEXT,"j"))))
LIMIT = abstract("dh",app("h",(SEEK,"d"),(K,ZERO),numeral(2)))


def terms():
    return dict(limit=fmt(LIMIT).upper(),open=fmt(OPEN).upper())


def active(d,j):
    return j%d!=0


def covers(d,j,m):
    return j%m<=(j//d)%m


def first(d,ms):
    # The tests repeat with period d times any common multiple of ms.
    period = d
    for m in ms:
        period *= m
    return next(j for j in range(2,period+2)
                if active(d,j) and not any(covers(d,j,m) for m in ms))


def forced(d,stop):
    """Meet earlier uncovered rows, without listing candidate families."""
    ms = []
    while (j:=first(d,ms))<stop:
        options = [m for m in range(2,j+1) if covers(d,j,m)]
        if len(options)!=1:
            break
        ms.extend(options)
    return ms


def grid(d,stop):
    # Check every constant piece of the floor expressions, including boundaries.
    unit = d-1
    def carry(i,m):
        return i//(m*unit)-i//(m*unit*d)-i//(m*d)
    for j in range(1,stop+1):
        hits = [i for i in range(j*unit,(j+1)*unit) if carry(i,1)]
        assert bool(hits)==active(d,j)
        for m in range(2,stop+1):
            assert all(carry(i,m)==covers(d,j,m) for i in hits),(d,j,m)


def prime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))


def witnesses(d):
    """Each prime covers all n from ceil(p/d) through floor((p-1)/(d-1))."""
    n = 3
    while d*n<2**24:
        p = d*n
        while p>(d-1)*n and not prime(p):
            p -= 1
        assert (d-1)*n<p<=d*n and prime(p)
        yield p
        n = (p-1)//(d-1)+1


def check_list(d,ps):
    # Independent left-to-right check. The next interval may overlap the last.
    last = 2
    for p in ps:
        assert prime(p) and (p+d-1)//d<=last+1
        assert (p-1)//(d-1)>last
        last = (p-1)//(d-1)
    assert d*(last+1)>=2**24


def margin(d,j):
    # H_2(1/d)/6 - 2/j > 1/80. Cross multiply before taking integer powers.
    a,b = d**d,(d-1)**(d-1)
    return a**(80*j)>b**(80*j)*2**(6*d*(j+160))


def check(full):
    assert forced(5,4)==[2,3]
    assert forced(6,6)==[2,3,5]
    for d in range(2,7):
        j = first(d,[2,3])
        grid(d,6*d+1)
        assert margin(d,j)==(d<=5)
        result,cost = call(LIMIT,d,24)
        assert result==j and call(LIMIT,d,j-2)[0]==0
        if full:
            for i in range(2,6*d+2):
                decision = call(OPEN,d,i,1,0)[0]
                assert decision==int(active(d,i) and all(not covers(d,i,m) for m in (2,3)))
        ps = list(witnesses(d)) if d<=5 else []
        print("d, first, SK steps, witnesses",d,j,cost,len(ps))
        if d<=5:
            check_list(d,ps)
            if full:
                print(*ps)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    check(parser.parse_args().full)
