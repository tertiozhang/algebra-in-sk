"""Recover missing diagonal laws from off-diagonal product cards."""
from math import isqrt
from clock_bit import abstract
from natural_numbers import TIMES, app, numeral
from sk_engine import reduce_both

# The residual of (a,b) is w(a)+w(b)-w(ab). Emit a signed proof tree.
CERT = abstract("xqram", app("m",
    app("a", app("r","x",app(TIMES,"x","q")), app("r","x","q")),
    app("r",app(TIMES,"x","x"),"q")))
READ = abstract("n",app("n","f","z"))
CARD = abstract("ij",app("card",("read","i"),("read","j")))
# Bind the numeral observer too. The remaining constructors are inert.
SHOW = abstract(("read",),CARD), READ


def threshold(p):
    return p*p*(3 if p==2 else 2)


def cards(n):
    return [(a,b) for a in range(2,isqrt(n)+1) for b in range(a+1,n//a+1)]


def basis(n):
    chosen = {}
    for a,b in cards(n):
        chosen.setdefault(a*b,(a,b))
    extra = []
    for p in primes(n):
        t = threshold(p)
        if t<=n:
            q = t//(p*p)
            chosen[t] = (p,p*q)
            extra.append((q,p*p))
    return list(chosen.values())+extra


def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]


def rank(rows):
    pivots = {}
    for a,b in rows:
        v = (1<<a) ^ (1<<b) ^ (1<<(a*b))
        while v:
            k = v.bit_length()
            if k not in pivots:
                pivots[k] = v
                break
            v ^= pivots[k]
    return len(pivots)


def read(t):
    n = 0
    while t!="z":
        f,t = t
        assert f=="f"
        n += 1
    return n


def residual(n,a,b):
    assert a!=b and 2<=min(a,b) and a*b<=n
    return [int(i==a)+int(i==b)-int(i==a*b) for i in range(n+1)]


def evaluate(n,t):
    (op,u),v = t
    if op=="card":
        return residual(n,read(u),read(v))
    assert op in ("plus","minus")
    return [a+b if op=="plus" else a-b
            for a,b in zip(evaluate(n,u),evaluate(n,v))]


def check():
    for n in range(2,257):
        ps = primes(n)
        loose = [p*p for p in ps if p*p<=n<threshold(p)]
        rows = cards(n)
        chosen = basis(n)
        assert {tuple(sorted(pair)) for pair in chosen}<=set(rows)
        assert rank(rows)==rank(chosen)==len(chosen)==n-1-len(ps)-len(loose)
        for square in loose:
            def label(i):
                return int(i==square or (square==4 and i==8))
            assert all(label(a)+label(b)==label(a*b) for a,b in rows)
    peak = 0
    for p in primes(100):
        q = 3 if p==2 else 2
        tree,cost = reduce_both(app(CERT,numeral(p),numeral(q),SHOW,"plus","minus"))
        n = threshold(p)
        assert evaluate(n,tree)==[2*int(i==p)-int(i==p*p) for i in range(n+1)]
        peak = max(peak,cost)
    print("prefixes, proof trees, peak",255,len(primes(100)),peak)


if __name__=="__main__":
    check()
