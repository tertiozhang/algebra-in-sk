"""A single prime progression tests every Boolean function of three arguments."""
import argparse
from itertools import product
from math import isqrt, prod

from analyze import fmt
from clock_bit import abstract
from goldbach_words import CONS, GATE, prime
from natural_numbers import B, K, PLUS, app, numeral
from number_steps import ZERO
from prime_tables import truth

STEP = 210
END = 10961
DIVISORS = tuple(p for p in range(2,isqrt(END)+1) if prime(p))
LOW = isqrt(END)+1

CELL = abstract("rndf",app("f","r","n","d"))
total = app(PLUS,"n",app(B,"i","d"))
CHECK = abstract("icg",("c",abstract("rnd",app(GATE,total,ZERO,"r","g"))))
READ = abstract("wi",app("w",(CHECK,"i"),K))
index = app(PLUS,app("a",numeral(4),ZERO),
            app(PLUS,app("b",numeral(2),ZERO),app("c",numeral(1),ZERO)))
LOGIC3 = abstract("wabc",app(READ,"w",index))


def encode(n):
    if not LOW<=n<=END-7*STEP:
        raise ValueError("all eight sums must be above the trial primes and within the bound")
    w = ZERO
    for r in reversed(DIVISORS):
        cell = app(CELL,numeral(r),numeral(n%r),numeral(STEP%r))
        w = app(CONS,cell,w)
    return w


def replay(n):
    gate = (LOGIC3,encode(n))
    return [truth(app(gate,*args)) for args in product((ZERO,K),repeat=3)]

def sieve(limit):
    flags = bytearray([1])*(limit+1)
    flags[:2] = bytes(2)
    for p in range(2,isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p] = bytes((limit-p*p)//p+1)
    return flags


def coverage(flags,d,lower=3):
    first = {}
    for n in range(lower|1,len(flags)-7*d,2):
        pattern = bytes(flags[n:n+8*d:d])
        first.setdefault(pattern,n)
        if len(first)==256:
            break
    return first


def wheel(m):
    # A fixed step must admit two different starts with a prime prefix
    # of length p for each prime p < m. See the proof for small exceptions.
    return prod(p for p in range(2,m) if prime(p))


def search(limit):
    flags = sieve(limit)
    base = wheel(8)
    return {d:coverage(flags,d) for d in range(base,(limit-3)//7+1,base)}


def starts():
    rows = coverage(sieve(END),STEP,LOW)
    return [rows[bytes(w)] for w in product((0,1),repeat=8)]


def terms():
    return dict(step=STEP,end=END,primes=list(DIVISORS),starts=starts(),
                logic=fmt(LOGIC3).upper(),cell=fmt(CELL).upper(),cons=fmt(CONS).upper())

def independent(limit):
    # No wheel or sieve. Form all eight-place words, including repeated words.
    flags = [prime(n) for n in range(limit+1)]
    winners = {}
    for d in range(2,(limit-3)//7+1,2):
        rows = set()
        for n in range(3,limit-7*d+1,2):
            rows.add(tuple(flags[n:n+8*d:d]))
        if len(rows)==256:
            winners[d] = len(rows)
    return winners


def local_test(m,r):
    # For a nonzero step parameter modulo r, count allowed starts directly.
    w = prod(p for p in range(2,m+1) if prime(p))
    for pattern in product((0,1),repeat=m):
        wanted = [i for i,v in enumerate(pattern) if v]
        counts = [sum(all((a+i*w*q)%r for i in wanted) for a in range(r))
                  for q in range(1,r)]
        expected = r if not wanted else (r-1 if r<=m else r-len(wanted))
        assert counts==[expected]*(r-1)


def audit(full):
    assert wheel(8)==STEP
    assert [len(w) for w in search(END).values()]==[256,255,253,250,236,204,109]
    assert all(len(w)<256 for w in search(END-2).values())
    ns = starts()
    assert len(set(ns))==256 and ns[136]+7*STEP==END
    assert (ns[1],ns[23],ns[105],ns[127])==(3053,3827,3091,671)
    for n in (LOW-1,END-7*STEP+1):
        try:
            encode(n)
        except ValueError:
            continue
        raise AssertionError("outside the sieve range")
    peak = 0
    for j,n in enumerate(ns):
        values = [prime(n+i*STEP) for i in range(8)]
        assert sum(v<<(7-i) for i,v in enumerate(values))==j
        if full or j in (0,23,105):
            answers,costs = zip(*replay(n))
            assert list(answers)==values
            peak = max(peak,max(costs))
    if full:
        assert not independent(END-2)
        assert independent(END)=={STEP:256}
        for m in range(2,9):
            for r in (2,3,5,7,11,13,17):
                local_test(m,r)
    print("256 tables, step",STEP,"minimum ceiling",END,"peak sampled SK cost",peak)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    audit(parser.parse_args().full)
