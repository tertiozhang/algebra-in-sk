"""Prime layers in fixed-weight necklaces with full rotation period."""
import argparse
from functools import cache
from itertools import combinations
from math import comb

from analyze import fmt
from clock_bit import abstract
from counting_cells import constant
from natural_numbers import I, K, NEXT, PLUS, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from partitions import number, reduce_both
from prime_readings import factors
from sk_matching import decide
from strong_divisibility import EQUAL

# Prime-power lengths p^e, black count 0 < x < p^e.
# Probe the black count by repeated division. A nonzero remainder stops.
take = abstract("qr",app("r",(K,ZERO),(NEXT,app("g","g","p","q"))))
LOOP = abstract("gpx",app(DIV,"x","p",take))
ORDER = LOOP,LOOP
two,three = numeral(2),numeral(3)
both = app(PLUS,"e","t")
binary = app(EQUAL,"t",I,ZERO,(P,(P,both)))
odd = app(EQUAL,"p",three,(P,both),both)
positive = app(EQUAL,"p",two,binary,odd)
WEIGHT = abstract("pet",app("t",(K,positive),ZERO))
LAYER = abstract("pex",app(WEIGHT,"p","e",app(ORDER,"p","x")))

# A certified prime header (a,b) gives two digits, low first. If both
# vanish, the observation is inconclusive whenever p divides the weight.
base = app(WEIGHT,"p","e","t")
extra = app("b",(K,("y",(NEXT,base))),"z")
known = app("a",(K,("y",base)),extra)
SELECT = abstract("petabyz",app("t",(K,known),("y",ZERO)))
EXACT = abstract("pex",app(SELECT,"p","e",app(ORDER,"p","x")))
SHOW = abstract("d",app("d","f","x"))  # observation only


def terms():
    return dict(order=fmt(ORDER).upper(),layer=fmt(LAYER).upper())


def read(term,*args):
    tree,steps = reduce_both(app(term,*map(numeral,args),"f","x"))
    return number(tree),steps


def valuation(x,p):
    if x<=0 or p<2:
        raise ValueError("need a positive integer and a base >= 2")
    t = 0
    while x%p==0:
        t += 1
        x //= p
    return t


def count(n,k,p):
    """Free orbits under the p-primary rotations of a binary row."""
    if not 0<k<n or n%p:
        raise ValueError("need two colors present and p dividing n")
    short = comb(n//p,k//p) if k%p==0 else 0
    value,rem = divmod(comb(n,k)-short,p**valuation(n,p))
    assert not rem
    return value

@cache
def prime_digits(p):
    """For prime p >= 7, H_2(p)/(2p) mod p^2. Special small-prime conventions."""
    if p in (2,3):
        return 1,0
    modulus = p**3
    h = sum(pow(i,-2,modulus) for i in range(1,p))*pow(2,-1,modulus)%modulus
    assert h%p==0
    return (h//p)%p,h//(p*p) if p>=7 else 0


def exact(p,e,k,digits,budget=500000):
    args = map(constant,(p,e,k,*digits))
    out,steps = reduce_both(app(EXACT,*args,SHOW,"unknown"),budget)
    return (None if out=="unknown" else number(out)),steps

def carry_count(x,y,p):
    total = carry = 0
    while x or y:
        carry = int(x%p+y%p+carry>=p)
        total += carry
        x,y = x//p,y//p
    return total


def check_arithmetic(limit):
    pairs = powers = 0
    for n in range(2,limit+1):
        for p,s in factors(n):
            for k in range(1,n):
                value = count(n,k,p)
                pairs += 1
                if k%p:
                    assert valuation(value,p)==carry_count(k,n-k,p)-s
                else:
                    x,y = k//p,(n-k)//p
                    t,u = sorted((valuation(k,p),valuation(n-k,p)))
                    b = carry_count(x,y,p)
                    if p==2:
                        v = b+u-s if t==1 else b+t+u-2
                        assert valuation(value,p)==v
                    else:
                        a,c = prime_digits(p)
                        m = p*p if p>=7 else p
                        v = b+t+u-int(p==3)
                        reduced = n*k*(n-k)//p**(s+t+u)
                        small = comb(x+y,x)//p**b
                        assert value%p**v==0
                        assert (value//p**v+small*reduced*(a+p*c))%m==0
                if n==p**s:
                    powers += 1
                    check_digit(p,s,k,value)
    print("Primary rotation counts and prime-power cases",pairs,powers)


def check_digit(p,s,k,value):
    t = valuation(k,p)
    if p==2:
        v = 0 if t<2 else s+t-2
        digit = 1
    elif not t:
        v,digit = 0,pow(k,-1,p)
    else:
        a,c = prime_digits(p)
        v = s+t-int(p==3)+int(a==0)
        digit = (a or c)*(k//p**t)
        if not digit:
            assert value%p**(s+t+2)==0
            return
    assert value%p**v==0
    assert value//p**v%p==(-1)**(k-1)*digit%p


def check_orbits(limit):
    tested = 0
    for n in range(2,limit+1):
        for p,s in factors(n):
            size = p**s
            for k in range(1,n):
                free = set()
                for marks in combinations(range(n),k):
                    orbit = {tuple(sorted((x+j)%n for x in marks))
                             for j in range(0,n,n//size)}
                    if len(orbit)==size:
                        free.add(min(orbit))
                assert count(n,k,p)==len(free)
                tested += 1
    print("Explicit rotation checks",tested)


def check_sk(full):
    total = peak = 0
    for p,e in [(2,3),(3,2),(2,4),(5,2),(3,3),(2,5),(7,2)]+(
            [(2,8),(3,5),(5,3)] if full else []):
        for k in range(1,p**e):
            target = valuation(count(p**e,k,p),p)
            assert read(ORDER,p,k)[0]==valuation(k,p)
            predicted,s = read(LAYER,p,e,k)
            certified,t = exact(p,e,k,prime_digits(p))
            assert predicted==certified==target
            total += 1
            peak = max(peak,s,t)
    print("SK weights and peak",total,peak)
    # Synthetic missing information must not turn a bound into an answer.
    assert exact(7,2,7,(0,0))[0] is None
    assert exact(7,2,1,(0,0))[0]==0
    lhs = "(i-n)*(k-i-n)-i*(k-i)"
    ok,cost = decide(lhs,"n*(n-k)",with_proof=True)
    assert ok and not decide(lhs,"n*(n+k)",with_proof=True)[0]
    print("SK pairing identity",cost)


def exceptional():
    p = 16843
    assert list(factors(p))==[(p,1)]
    digits = prime_digits(p)
    assert digits==(0,6760)
    result,steps = exact(p,2,p,digits,3000000)
    value = count(p*p,p,p)
    check_digit(p,2,p,value)
    assert result==valuation(value,p)==4
    print("Exceptional prime, digits, exponent, bits, SK steps",p,digits,result,
          value.bit_length(),steps)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    full = parser.parse_args().full
    check_arithmetic(512 if full else 120)
    check_orbits(14 if full else 10)
    check_sk(full)
    if full:
        exceptional()
