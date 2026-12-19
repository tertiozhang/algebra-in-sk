"""Recover the position in a periodic sieve from consecutive yes/no answers."""
import argparse
from math import gcd, isqrt

from analyze import fmt
from clock_bit import abstract
from goldbach_words import CONS, GATE, prime, word
from natural_numbers import B, K, app, numeral
from number_choice import V6, choose
from number_division import DIV
from number_steps import P, ZERO
from prime_tables import truth
from sum_probes import read

MARK = abstract("wn",app("w",app(GATE,"n",ZERO),K))
SMALL = abstract("ab",choose(V6,"a","b","a","a","b"))
update = abstract("dg",app(DIV,app(B,"p","d"),"r",abstract("qt",app(SMALL,"t","g"))))
DELTA = abstract("rwp",app("w",update,"r"))
WINDOW = abstract("rjwp",app(DELTA,"r","w","p",P,app(B,"p","j")))


def run(r,j,ds,p):
    return read(app(WINDOW,numeral(r),numeral(j),word(ds),numeral(p)))


def squarefree(r):
    return r>=2 and all(r%(k*k) for k in range(2,isqrt(r)+1))


def gaps(r,xs):
    return [(x,y-x) for x,y in zip(xs,xs[1:]+[xs[0]+r])]


def base(r):
    units = [x for x in range(r) if gcd(x,r)==1]
    distances = gaps(r,units)
    j = max(d for x,d in distances)
    return j,[x for x,d in distances if d==j]


def geometry(r,p):
    if not squarefree(r) or not prime(p) or p<=r:
        raise ValueError("need a squarefree base >= 2 and a larger prime")
    j,heads = base(r)
    scaled = sorted((p*x%r,x) for x in heads)
    origins = dict(scaled)
    arcs = gaps(r,[x for x,h in scaled])
    delta,z = min((d,x) for x,d in arcs)
    a,b = origins[z],origins[(z+delta)%r]
    # These starts agree modulo r. Different p-classes go unseen.
    pair = [p*a+delta+1,p*b+1]
    ds = sorted({(b-a)%r for a in heads for b in heads if a!=b})
    return dict(r=r,p=p,j=j,heads=heads,ds=ds,arcs=[d for x,d in arcs],
                pair=pair,length=p*j-delta)


def threshold(r,p):
    data = geometry(r,p)
    if prime(r):
        return max(2*r-1,2*p-r)
    return data["length"]


def classes(data,length):
    r,p,j = (data[k] for k in ("r","p","j"))
    if length<max(2*r,p*(j-1)):
        raise ValueError("outside the last part of the window count")
    return r*p-sum(max(0,p*j-length-d) for d in data["arcs"])


def tape(r,p,width):
    period = r*p
    word = bytes(gcd(n,period)==1 for n in range(period))
    return (2+width//period)*word


def count(line,period,width):
    return len({line[i:i+width] for i in range(period)})


CASES = [(35,41),(35,43),(6,7),(6,11),(15,17),(15,19),(30,31),(30,37),(33,59),(33,61)]


def terms():
    return dict(window=fmt(WINDOW).upper(),mark=fmt(MARK).upper(),cons=fmt(CONS).upper(),
                cases=[geometry(*case) for case in CASES])

def audit(full):
    pairs = 0
    counts = 0
    for r in range(2,61 if full else 16):
        if not squarefree(r):
            continue
        for p in range(r+1,84 if full else 24):
            if not prime(p):
                continue
            data = geometry(r,p)
            l = threshold(r,p)
            period = r*p
            line = tape(r,p,p*data["j"])
            assert count(line,period,l)==period
            assert count(line,period,l-1)<period
            x,y = [s%period for s in data["pair"]]
            width = data["length"]
            assert line[x:x+width-1]==line[y:y+width-1]
            assert line[x+width-1]!=line[y+width-1]
            if l>width:
                assert prime(r) and l==2*r-1
            stop = p*data["j"]
            for w in range(max(2*r,stop-p),stop+1):
                assert count(line,period,w)==classes(data,w)
                counts += 1
            pairs += 1
    for r,p in CASES if full else [(6,7),(35,41)]:
        d = geometry(r,p)
        assert run(r,d["j"],d["ds"],p)[0]==threshold(r,p)
    for n in range(1,43 if full else 10):
        assert truth(app(MARK,word([2,3,7]),numeral(n)))[0]==(gcd(n,42)==1)
    assert threshold(5,7)==geometry(5,7)["length"]==9
    assert threshold(11,13)==21>geometry(11,13)["length"]==15
    assert threshold(35,41)==122 and threshold(35,43)==116
    assert classes(geometry(35,41),116)==1429
    assert classes(geometry(35,43),116)==1505
    print("thresholds",pairs,"window counts",counts,"reversal: 122 to 116")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    audit(parser.parse_args().full)
