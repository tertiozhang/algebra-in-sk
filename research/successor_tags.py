"""Two successor observations pin a prescribed finite set of prime names."""
from itertools import combinations
from math import isqrt, lcm
from clock_bit import abstract
from natural_numbers import TIMES, app, numeral
from number_divisibility import TEST
from sk_engine import reduce_both


def parameters(targets):
    # Odd primes, in descending order so the larger powers use smaller bases.
    k,t = 2,2
    for j,p in enumerate(sorted(targets,reverse=True),2):
        assert p>2 and all(p%d for d in range(2,isqrt(p)+1))
        k,t = lcm(k,p-1), t*p**j
    return k,t


def valuation(n,p):
    assert n>0
    v = 0
    while n%p==0:
        n //= p
        v += 1
    return v


def factors(n):
    result = {}
    p = 2
    while p*p<=n:
        while n%p==0:
            result[p] = result.get(p,0)+1
            n //= p
        p += 1
    if n>1:
        result[n] = 1
    return result


# A sufficient one-row anchor for 2, followed by exact column comparison.
def pins(rows,targets):
    if not any(k%2==0 and max(f.values(),default=0)<valuation(k,2)+2
               for k,f in rows):
        return False
    support = set().union(*(f for _,f in rows))
    def column(p):
        return tuple(f.get(p,0) for _,f in rows)
    return all(p in support and sum(column(p)==column(q) for q in support)==1
               for p in targets)


def search(targets,limit):
    rows = []
    for k in range(2,limit+1):
        row = (k,factors(2**k-1))
        for pair in [(row,)]+[(other,row) for other in rows]:
            if pins(pair,targets):
                return tuple(i for i,_ in pair)
        rows.append(row)
    return None


# Church j applied to Church p represents p^j.
TAG = abstract("tpj",app(TIMES,"t",("j","p")))
QUERY = abstract("tpjxy",app(TEST,"t",("j","p"),"x","y"))


def check():
    ps = (3,5,7,11,13,17,19,23)
    count = 0
    for size in range(5):
        for group in combinations(ps,size):
            k,t = parameters(group)
            for j,p in enumerate(sorted(group,reverse=True),2):
                assert pow(2,k,p)==1 and valuation(t,p)==j
            assert valuation(t,2)==1
            count += 1
    trials = 0
    for k in range(2,17,2):
        for a in range(2,13):
            f = factors(a**k-1)
            for t in (2,6,10,18,30,50,90):
                y = a**(k*t)-1
                for q,v in f.items():
                    assert valuation(y,q)-v==valuation(t,q)
                    trials += 1
    assert search((3,5),12)==(2,4)
    assert search((3,5,7),24)==(4,6)
    peak = calls = 0
    for group in [(),(3,),(5,),(3,5)]:
        k,t = parameters(group)
        first,second = 2**k-1,2**(k*t)-1
        term = numeral(2)
        for j,p in enumerate(sorted(group,reverse=True),2):
            term = app(TAG,term,numeral(p),numeral(j))
        for p in (2,3,5,7):
            if first%p==0:
                assert valuation(second,p)-valuation(first,p)==valuation(t,p)
            for j in range(1,valuation(t,p)+2):
                result,cost = reduce_both(app(QUERY,term,numeral(p),numeral(j),"on","off"))
                assert result==("on" if t%p**j==0 else "off")
                peak = max(cost,peak)
                calls += 1
    print("target sets, lift checks, SK calls, peak",count,trials,calls,peak)


if __name__=="__main__":
    check()
