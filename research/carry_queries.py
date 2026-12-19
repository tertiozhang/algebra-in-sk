"""Minimum fixed binomial valuation queries for a two-digit unknown."""
import argparse
from itertools import combinations
from math import comb

from analyze import fmt
from clock_bit import abstract
from proof_words import CONS
from kummer_blocks import DIGIT, STOP
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import P, ZERO
from sum_probes import minus, read


# n = ap+b, length = tp+l. Only the sum of carries reaches the decoder.
PROBE = abstract("pabtl",app(DIGIT,"p","b","l",app(DIGIT,"p","a","t",STOP),ZERO))

# Count initial and final ones with a right fold and a reversed fold.
STEP = abstract("dg",app("d",(K,app((P,"d"),(K,ZERO),(NEXT,"g"))),ZERO))
LEAD = abstract("w",app("w",STEP,ZERO))
BACK = abstract("dgx",("g",app(STEP,"d","x")))
TRAIL = abstract("w",app("w",BACK,I,ZERO))
HASZERO = abstract("w",app("w",abstract("dg",app("d",(K,"g"),K)),ZERO))

# Only cut h=0 increments the first response.
lift = abstract("dgf",app(CONS,("f","d"),("g",I)))
RAISE = abstract("w",app("w",lift,(K,ZERO),NEXT))
NORMAL = abstract("hw",app("h",(K,"w"),(RAISE,"w")))
JOIN = abstract("phac",app(PLUS,app(B,"p","a"),choose(V6,"h","c",(P,"c"),"c","c")))
take = abstract("phwuv",app((HASZERO,"w"),app(JOIN,"p","h","v","u"),
                            app(JOIN,"p","h",minus((P,"p"),"u"),minus("p","v"))))
unpack = abstract("phw",app(take,"p","h","w",(LEAD,"w"),(TRAIL,"w")))
DECODE = abstract("phw",app(unpack,"p","h",app(NORMAL,"h","w")))


def terms():
    return {name:fmt(t).upper() for name,t in
            (("decode",DECODE),("probe",PROBE),("cons",CONS))}


def lengths(p,h):
    return tuple((p-1)*j+(j>h) for j in range(1,p+1))


def probe(p,n,k):
    return app(PROBE,*map(numeral,(p,*divmod(n,p),*divmod(k,p))))


def composed(p,h,n):
    w = ZERO
    for k in reversed(lengths(p,h)):
        w = app(CONS,probe(p,n,k),w)
    return read(app(DECODE,numeral(p),numeral(h),w))

def carries(p,n,k):
    a,b = divmod(n,p)
    t,l = divmod(k,p)
    low = b+l >= p
    return low + (a+t+low >= p)


def valuation(p,n,k):
    x = comb(n+k,k)
    e = 0
    while x%p == 0:
        e += 1
        x //= p
    return e


def inverse(p,h,answers):
    w = list(answers)
    w[0] += h == 0
    outside = [j for j,d in enumerate(w,1) if d != 1]
    assert outside
    i,j = outside[0],outside[-1]
    assert w[i-1] in (0,2) and w[i-1:j] == [w[i-1]]*(j-i+1)
    a,c = (p-j,i-1) if w[i-1] == 0 else (p-i,j)
    assert c != h
    return a*p+c-(c>h)


def check_base(p):
    prime = all(p%d for d in range(2,p))
    for n in range(p*p):
        row = [carries(p,n,k) for k in range(p*p)]
        if prime:
            assert row == [valuation(p,n,k) for k in range(p*p)]
        for h in range(p+1):
            ks = lengths(p,h)
            assert 0 < min(ks) and max(ks) < p*p and len(set(ks)) == p
            assert inverse(p,h,[row[k] for k in ks]) == n


def enumerate_designs(p):
    # Independent of the decoder. Compare complete response columns.
    count = 0
    ks = range(1,p*p)
    answer = carries if p == 4 else valuation
    columns = {k:tuple(answer(p,n,k) for n in range(p*p)) for k in ks}
    for size in (p-1,p):
        found = set()
        for design in combinations(ks,size):
            count += 1
            if len(set(zip(*(columns[k] for k in design)))) == p*p:
                found.add(design)
        assert found == (set() if size < p else {lengths(p,h) for h in range(p+1)})
    return count


def main(full):
    for p in range(2,12):
        check_base(p)
    samples = [(2,0,0),(2,2,3),(3,1,3),(3,2,7),(5,5,6),(5,5,18),(5,0,24)]
    if full:
        print("Fixed designs tested:",sum(enumerate_designs(p) for p in range(2,6)))
        samples = [(p,h,n) for p in (2,3,5) for h in range(p+1) for n in range(p*p)]
    for p,h,n in samples:
        for k in lengths(p,h):
            assert read(probe(p,n,k))[0] == valuation(p,n,k)
        result,steps = composed(p,h,n)
        assert result == n
        if (p,h,n) == (5,5,18):
            print("Lengths",lengths(p,h),"recover",result,"in",steps,"SK steps")
    print("Composed SK recoveries:",len(samples))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    main(parser.parse_args().full)
