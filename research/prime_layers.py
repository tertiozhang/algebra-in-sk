"""Use several copies of Chebyshev's filter to bound a shorter interval."""
from fractions import Fraction as F
from math import gcd, isqrt

from prime_cover import U, bit, isprime, small_primes, synthesize


BASE = ((7,1),(8,-1))
STOP = 1776


def table(c):
    return [sum(t*bit(j//i,5,30) for i,t in c) for j in range(STOP)]


def layers(c,z):
    # At STOP charge every positive summand forever, regardless of its bit.
    for k in range(1,1+sum(t for i,t in c if t>0)):
        rows = [j for j in range(8,STOP) if z[j]>=k]+[STOP]
        yield rows[0],[(a+1,b-a-1) for a,b in zip(rows,rows[1:]) if b>a+1]


def saving(b,w):
    return F(56,b)-56*U/(b+w)


def score(c):
    s = sum(t*F(56,i) for i,t in c)
    for start,gs in layers(c,table(c)):
        s -= 56*U/start
        s += sum(max(0,saving(*g)) for g in gs)
    return s


def search():
    c = BASE
    for _ in range(4):
        z = table(c)
        # Try cancelling a jump in the current table. Never touch the target.
        moves = [c+((j,1 if z[j]<z[j-1] else -1),) for j in range(9,210)
                 if z[j]!=z[j-1] and all(j!=i for i,_ in c)]
        s,c = max((score(m),m) for m in moves)
        print(len(moves),c[-1],round(float(s),8))
    return c

def reduce_gap(g):
    b,w = g
    d = gcd(b,w)
    return (b//d,w//d)


def choose_gaps(gs):
    # 7w < b implies 77w < 13b. Share homogeneous comparisons across layers.
    eligible = [g for g in gs if 7*g[1]>=g[0]]
    queries = sorted(set(map(reduce_gap,eligible)))
    selected,cost = synthesize(queries)
    cuts = [g for g in eligible if reduce_gap(g) in selected]
    assert cuts==[g for g in gs if saving(*g)>0]
    print("gaps, candidates, distinct SK comparisons, steps",
          len(gs),len(eligible),len(queries),cost)
    return cuts


def certificate(c,starts,cuts):
    # Verify the proposed step function directly, without the search or layers.
    ones = {1,2,3,4,5,7,8,9,11,13,14,17,19,23,29}
    assert all(i>0 and t in (-1,1) for i,t in c)
    assert all(8<=s<=STOP for s in starts)
    assert all(8<=b<b+w<=STOP for b,w in cuts)
    assert len(starts)==sum(t>0 for i,t in c)
    for j in range(STOP):
        value = sum(t for i,t in c if (j//i)%30 in ones)
        cover = (j==7)+sum(j>=s for s in starts)-sum(b<=j<b+w for b,w in cuts)
        assert value<=cover,(j,value,cover)
    main = sum(F(56*t,i) for i,t in c)
    cost = sum(56*U/s for s in starts)
    return main-cost+sum(saving(*g) for g in cuts)


def finite():
    # For real x a prime p covers (7p/8,p). Require strict overlap.
    stop = 7*2**32
    ps = small_primes(isqrt(8*2**32))
    assert not any(isprime(q,ps) for q in range(33,37))
    assert not any(isprime(q,ps) for n in (1,2) for q in range(7*n+1,8*n))
    assert 21<23<24 and 28<29<32
    witnesses = [37]
    while witnesses[-1]<=stop:
        p = witnesses[-1]
        witnesses.append(next(q for q in range((8*p-1)//7,p,-1) if isprime(q,ps)))
    # Verify primality by plain trial division, independently of the sieve.
    for p in [23,29,*witnesses]:
        assert p>1 and all(p%d for d in range(2,isqrt(p)+1))
    assert 7*witnesses[0]==259 and witnesses[-1]>stop
    assert all(7*q<8*p and p<q for p,q in zip(witnesses,witnesses[1:]))
    print("witnesses, final right endpoint",len(witnesses),witnesses[-1])
    return witnesses


def main():
    c = search()
    parts = list(layers(c,table(c)))
    starts = [s for s,gs in parts]
    cuts = choose_gaps([g for _,gs in parts for g in gs])
    m = certificate(c,starts,cuts)
    print(c,starts,cuts,m)
    assert c==BASE+((56,1),(49,-1),(104,1),(80,-1))
    assert starts==[120,480,1776] and len(cuts)==7
    assert score(BASE)<0<score(c[:-1])
    assert m==score(c) and m>F(27,1000)
    assert certificate(c,starts,[])<0
    top = sorted(cuts,key=lambda g:saving(*g),reverse=True)
    assert certificate(c,starts,top[:1])<0<certificate(c,starts,top[:2])
    assert 13*5*(2+35)+35<2**16
    assert m-F(600+105+1,2**16)>F(1,64)
    finite()


if __name__=="__main__":
    main()
