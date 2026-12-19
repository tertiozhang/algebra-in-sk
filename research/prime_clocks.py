"""When can two rational counting programs share a single floor?"""
import argparse
from math import gcd, isqrt

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, K, PLUS, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from sum_probes import minus, mul, read


RATE = abstract("dphn",app(DIV,app(PLUS,mul("d","n"),"h"),"p",K))
finish = abstract("cr",app("r",(K,ZERO),minus("d",mul((P,"b"),"c"))))
COUNT = abstract("pdb",app(DIV,minus("p","d"),"b",finish))
slow = app(B,app(RATE,"b","d",(P,"b")),app(RATE,"d","p",ZERO))
fast = app(RATE,"b","p",(P,"b"))
CHAIN = abstract("pdb",slow)
COMPILE = abstract("pdb",app(COUNT,"p","d","b",(K,fast),slow))


def terms():
    return {key:fmt(term).upper() for key,term in
            (("rate",RATE),("count",COUNT),("chain",CHAIN),("compile",COMPILE))}


def call(term,*xs):
    return read(app(term,*map(numeral,xs)))


def sparse(p,d,b):
    """All (outer phase, one-stage phase) for p >= 2d."""
    c,r = divmod(p-d,b)
    if r:
        return set()
    if (b-1)*c>=d:
        return set()
    inv = pow(c,-1,p)
    result = set()
    for s in range((b-1)*c,d):
        h = s*inv%p
        result.add(((b*s+d*h)//p,h))
    return result


def records(p,d,b,containment=False):
    """Walk the b final ticks. This also handles dense first stages."""
    step = d*pow(b,-1,p)%p
    offset = -b*pow(d,-1,p)%p
    pairs = set()
    for s0 in range(d):
        h = s0*offset%p
        small,large = d,-1
        for r in range(b):
            s = (s0+step*r)%p
            if s>=d:
                break
            error = (b*s+d*h-d*r)//p
            small,large = min(small,error),max(large,error)
            if not containment and large-small>=b:
                break
        else:
            pairs.add((large,h))
    return pairs


def direct(p,d,b):
    """Independent finite comparison with a single floor, by intersecting bounds."""
    pairs = set()
    for e in range(d):
        lo,hi = 0,p-1
        for n in range(1,p):
            y = (b*(d*n//p)+e)//d
            lo = max(lo,p*y-b*n)
            hi = min(hi,p*(y+1)-1-b*n)
            if lo>hi:
                break
        else:
            pairs.update((e,h) for h in range(lo,hi+1))
    return pairs


def check(limit):
    stats = [0,0,0,0]
    for p in range(5,limit+1):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):
            continue
        for d in range(3,p):
            for b in range(2,d):
                if gcd(b,d)>1:
                    continue
                pairs = records(p,d,b)
                assert pairs==direct(p,d,b),(p,d,b,pairs,direct(p,d,b))
                assert all(e>0 for e,h in pairs)
                stats[0]+=1
                stats[1]+=len(pairs)
                if p>=2*d:
                    assert pairs==sparse(p,d,b)
                    assert ((b-1,b-1) in pairs)==bool(pairs)
                    assert not pairs or p<=3*d-2
                    stats[2]+=1
                    stats[3]+=len(pairs)
    return stats


def sk_check(p,d,b):
    count = call(COUNT,p,d,b)[0]
    assert count==len(direct(p,d,b))
    differences = []
    for n in range(p+1):
        expected = (b*(d*n//p)+b-1)//d
        single = (b*n+b-1)//p
        assert call(CHAIN,p,d,b,n)[0]==expected
        assert call(COMPILE,p,d,b,n)[0]==expected
        assert call(RATE,b,p,b-1,n)[0]==single
        if expected!=single:
            differences.append(n)
    assert bool(count)==(not differences)
    return differences


def main(full):
    print("All triples, pairs, sparse triples, pairs:",check(101 if full else 23))
    assert direct(11,5,2)=={(1,1),(3,5)}
    assert not direct(17,13,8)
    assert {h for _,h in records(17,13,8,True)}=={6,7,8}
    for args in [(7,3,2),(11,5,2),(13,5,2),(17,7,3),(19,7,2),(31,13,3)]:
        print(args,"canonical disagreements",sk_check(*args))
    if full:
        assert len(direct(101,37,2))==5
        sk_check(101,37,2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    main(parser.parse_args().full)
