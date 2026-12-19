"""Which lists of least Goldbach summands occur on arithmetic progressions?"""
import argparse
from itertools import product
from math import isqrt

from analyze import fmt
from clock_bit import abstract
from natural_numbers import I, K, PLUS, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from proof_words import CONS
from sk_engine import BudgetExhausted
from sum_probes import read


# Gate x g r y returns g if r divides x, otherwise y.
GATE = abstract("xgry",app(DIV,"x","r",abstract("qt",app("t",(K,"y"),"g"))))
diff = app("p",P,"n")
FOLLOW = abstract("rdpgn",app(GATE,diff,ZERO,"r",("g",app(PLUS,"n","d"))))
CLEAR = abstract("rud",app("u",app(FOLLOW,"r","d"),(K,I)))
hit = abstract("ag",app("f","a",(K,I),"g"))
ANY = abstract("wf",app("w",hit,ZERO))
row = abstract("d",app(ANY,"w",app(CLEAR,"r","u","d")))
LOCAL = abstract("ruvw",app(ANY,"v",row))

# Same gate, now try primes in order against a supplied list of divisors.
# Move repeated predecessor calls to the small bound b. Here n = target - b.
small = app(PLUS,"n",app("p",P,"b"))
TRY = abstract("bwnpg",app("w",app(GATE,small,"g"),"p"))
FIRST = abstract("bwun",app("u",app(TRY,"b","w","n"),ZERO))
BLOCKED = (3,3,3,7,5)
OPEN = (3,3,3,7,7)


def word(xs):
    out = ZERO
    for x in reversed(xs):
        out = app(CONS,numeral(x),out)
    return out


def local_term(ps,r):
    # Start above every p so truncated subtraction is ordinary subtraction.
    lo = max(ps)+1
    return app(LOCAL,numeral(r),word(ps),word(range(r)),word(range(lo,lo+r)))


def prime(n):
    return n>=2 and all(n%r for r in range(2,isqrt(n)+1))


def first(n):
    return next((p for p in range(2,n//2+1) if prime(p) and prime(n-p)),None)


def first_term(n,b):
    if n%2 or b<3 or n<=2*b or n-b<=isqrt(n):
        raise ValueError("need an even target with all complements above the trial divisors")
    primes = tuple(p for p in range(3,b+1,2) if prime(p))
    trial = tuple(r for r in range(3,isqrt(n)+1,2) if prime(r))
    return app(FIRST,numeral(b),word(trial),word(primes),numeral(n-b))


def cells(ps,r):
    # At fixed step each label rules out one start residue.
    for d in range(r):
        forbidden = {(p-i*d)%r for i,p in enumerate(ps)}
        for a in range(r):
            if a not in forbidden:
                yield a,d


def obstruction(ps):
    if not ps or not all(p>2 and prime(p) for p in ps):
        raise ValueError("expected a nonempty word of odd primes")
    return next((r for r in range(3,(len(ps)+1)//2+1,2)
                 if prime(r) and next(cells(ps,r),None) is None),None)

def examples():
    # Earliest possible last term for each five-letter word with start >= 16.
    out = {}
    labels = [first(n) for n in range(16,1541,2)]
    for j in range(len(labels)):
        for step in range(1,j//4+1):
            w = tuple(labels[j-i*step] for i in (4,3,2,1,0))
            if set(w)<={3,5,7}:
                out.setdefault(w,(16+2*(j-4*step),2*step))
    return out


def terms():
    return dict(local=fmt(LOCAL).upper(),cons=fmt(CONS).upper(),
                examples={"".join(map(str,w)):v for w,v in examples().items()})

def audit(full):
    assert list(cells(OPEN,3))==[(2,0)]
    assert not list(cells(BLOCKED,3))
    try:
        read(local_term(BLOCKED,3),1)
    except BudgetExhausted:
        pass
    else:
        raise AssertionError("a timeout must stay unknown")
    table = examples()
    assert table[OPEN]==(32,12) and table[3,7,7,7,7]==(722,204)
    for ps,(a,d) in table.items():
        assert d>0 and d%2==0 and a>=16 and a%2==0
        assert all(first(a+i*d)==p for i,p in enumerate(ps))
    assert len(table)==207
    for ps in product((3,5,7),repeat=5):
        assert (obstruction(ps) is None)==(ps in table)
        if full or ps in (OPEN,BLOCKED):
            assert read(local_term(ps,3))[0]==int(ps in table)
    for n in (32,44,56,68,80,220):
        p = first(n)
        assert p is not None
        assert read(first_term(n,7))[0]==(p if p<=7 else 0)
    # The small exceptional prime 3 itself can be a complementary summand.
    exceptional = tuple(first(n) for n in (6,12,18,24,30))
    assert exceptional==(3,5,5,5,7) and obstruction(exceptional)==3
    for r in (3,5,7,11,13):
        ps = [r]*r+[next(p for p in range(3,300,2) if prime(p) and p%r==i)
                     for i in range(1,r)]
        assert list(cells(ps[:-1],r))==[(r-1,0)]
        assert not list(cells(ps,r))
        if full and r<=7:
            assert read(local_term(ps,r))[0]==0
    if full:
        # Exhaust all residue words right below the sharp cutoff at 5.
        for ps in product(range(5),repeat=8):
            assert next(cells(ps,5),None) is not None
        peak = (0,0)
        for n in range(16,1541,2):
            p = first(n)
            assert p is not None
            out,cost = read(first_term(n,7))
            assert out==(p if p<=7 else 0)
            peak = max(peak,(cost,n))
        print("763 targets, peak steps and input",peak)
    print("243 lists, 207 realized, 36 blocked. SK local decisions and first summands verified.")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    audit(parser.parse_args().full)
