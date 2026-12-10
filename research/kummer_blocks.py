"""Kummer's carries as composable SK operations, reconstructed from two totals."""
from itertools import product
from math import comb

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import P, ZERO
from partitions import number, reduce_both

# A block takes the price of the outgoing carry and an incoming carry (0 or 1).
KILL = abstract("gc",("g",ZERO))
PASS = abstract("gc",app(PLUS,"c",("g","c")))
MAKE = abstract("gc",(NEXT,("g",I)))
DIGIT = abstract("pxy",choose(V6,app(PLUS,"x","y"),(P,"p"),KILL,PASS,MAKE))
STOP = K,ZERO
LEFT = abstract("rf",app("f",(B,(P,"r")),ZERO))
RIGHT = abstract("f",app("f",STOP,I))

# Reconstruct the action, including its response to either input carry.
PACK = abstract("xyabgc",app(PLUS,app("c",(K,"y"),"x"),("g",app("c",(K,"b"),"a"))))
LOW = abstract("ruv",app(PACK,"u","v",ZERO,choose(V6,"v","r",ZERO,I,I)))
HIGH = abstract("ruv",app(PACK,app((P,"r"),P,"u"),"v",I,I))
HI = app(HIGH,"r","u","v")
RESTORE = abstract("ruv",choose(V6,"u","r",app(LOW,"r","u","v"),HI,HI))
CLONE = abstract("rf",app(RESTORE,"r",app(LEFT,"r","f"),(RIGHT,"f")))


def digits(x,y,p,r):
    assert p >= 2 and r >= 1 and 0 <= x < p**r and 0 <= y < p**r
    for _ in range(r):
        yield x%p,y%p
        x,y = x//p,y//p


def actions(x,y,p,r):
    return ''.join('KPG'[(a+b >= p-1)+(a+b >= p)] for a,b in digits(x,y,p,r))


def block(x,y,p,r):
    ops = [app(DIGIT,numeral(p),numeral(a),numeral(b)) for a,b in digits(x,y,p,r)]
    t = ops[-1]
    for op in reversed(ops[:-1]):
        t = app(B,op,t)
    return t


def run(word,c):
    n = 0
    for op in word:
        c = {'K':0,'P':c,'G':1}[op]
        n += c
    return n,c


def signature(word):
    return run(word,0),run(word,1)


def probe(sig,c,d):
    n,b = sig[c]
    return n+d*b


def recover(r,u,v):
    if u < r:
        return (u,0),(v,int(v == r))
    return (u-r+1,1),(v,1)


def representatives(r):
    yield 'P'*r
    for h in range(r):
        for t in range(r-h):
            yield 'P'*h+'G'*t+'K'*(r-h-t)
            yield 'P'*h+'K'*t+'G'*(r-h-t)


def order(n,p):
    assert n > 0
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e


def audit():
    count = 0
    for p in (2,3,5,7,11,13):
        for n in range(201):
            for x in range(n+1):
                y = n-x
                a,b,c,total = x,y,0,0
                while a or b:
                    c = (a%p+b%p+c)//p
                    total += c
                    a,b = a//p,b//p
                assert total == order(comb(n,x),p)
                count += 1
    assert run(actions(2,2,4,1),0)[0] == 1 and order(comb(4,2),4) == 0
    print("Prime and binomial checks:",count)
    for r in range(1,41):
        forms = {signature(w) for w in representatives(r)}
        assert len(forms) == r*(r+1)+1
        if r <= 10:
            assert forms == {signature(w) for w in product('KPG',repeat=r)}
        for sig in forms:
            assert recover(r,probe(sig,0,r-1),probe(sig,1,0)) == sig
        if r >= 2:
            # Asking for the same input carry twice cannot separate these.
            assert {((1,1),(1,1)),((1,1),(2,1)),((0,0),(r-1,0)),((1,0),(r-1,0))} <= forms
            # Even when the second query depends on the first, the same
            # all-short first answer leaves an ambiguous pair for every follow-up.
            for d0,d1 in product(range(r-1),repeat=2):
                a = ((1+d0,0),(r-1,0))
                b = ((1,1),(r-1-d1,1))
                assert a in forms and b in forms and a != b
                assert probe(a,0,d0) == probe(b,0,d0) == 1+d0
                assert probe(a,1,d1) == probe(b,1,d1) == r-1
    print("All words through width 10, representative and lower-bound checks through 40")


def build():
    terms = dict(digit=DIGIT,stop=STOP,left=LEFT,right=RIGHT,restore=RESTORE)
    return dict(terms={k:fmt(t).upper() for k,t in terms.items()},
                examples=[(3,3,2,1),(3,3,18,9),(3,3,8,1),(3,3,26,0),
                          (2,4,7,1),(5,2,9,6),(2,1,1,1)])


def read(term):
    out,c = reduce_both(app(term,"f","x"))
    return number(out),c


def audit_sk():
    assert [leaves(t) for t in (DIGIT,LEFT,RIGHT,RESTORE,CLONE)] == [177,63,15,771,861]
    cases = set(build()["examples"])
    for p in (2,3,5):
        cases.update((p,1,x,y) for x,y in product(range(p),repeat=2))
    for r in range(2,5):
        for w in representatives(r):
            x = sum(2**i for i,s in enumerate(w) if s != 'K')
            y = sum(2**i for i,s in enumerate(w) if s == 'G')
            cases.add((2,r,x,y))
    peak = 0
    for p,r,x,y in sorted(cases):
        f = block(x,y,p,r)
        sig = signature(actions(x,y,p,r))
        u,v = probe(sig,0,r-1),probe(sig,1,0)
        assert u == order(comb(x+y+(p**(r-1)-1)*p**r,y),p)
        assert v+1 == order(comb(p*(x+y+1),p*y+1),p)
        assert sig[0][0] == order(comb(x+y,x),p)
        for expr,expected in ((app(LEFT,numeral(r),f),u),((RIGHT,f),v)):
            n,cost = read(expr)
            assert n == expected
            peak = max(peak,cost)
        clone = app(RESTORE,numeral(r),numeral(u),numeral(v))
        for c,k in product(range(2),(STOP,I)):
            expected = probe(sig,c,int(k == I))
            for op in (f,clone):
                n,cost = read(app(op,k,numeral(c)))
                assert n == expected
                peak = max(peak,cost)
        if (p,r,x,y) in build()["examples"]:
            for c in range(2):
                n,cost = read(app(CLONE,numeral(r),f,(B,numeral(3)),numeral(c)))
                assert n == probe(sig,c,3)
                peak = max(peak,cost)
    print("SK blocks and peak:",len(cases),peak)


if __name__ == "__main__":
    audit()
    audit_sk()
