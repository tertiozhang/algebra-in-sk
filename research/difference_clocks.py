"""From periodic signals to the least degree in the binomial basis."""
from collections import Counter
from itertools import product
from math import comb

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, PLUS, app, numeral
from number_remainder import REM, ZERO
from number_steps import P
from partitions import CONS, NIL, convert
from zeckendorf import encode

# Supply a right boundary and combine each entry with its old neighbor.
FIRST = abstract("zl",app("l",K,"z"))
CELL = abstract("ozgxt",app(CONS,app("o","x",app(FIRST,"z","t")),("g","t")))
WALK = abstract("gozl",app("l",app(CELL,"o","z",app("g","g","o","z")),NIL))
SWEEP = WALK,WALK
TICK = app(SWEEP,PLUS,ZERO)
AT = abstract("ln",app(FIRST,ZERO,app("n",TICK,"l")))
SUM = abstract("mxy",app(REM,app(PLUS,"x","y"),"m"))
SUB = abstract("mxy",app(REM,app(PLUS,"y",app(B,(P,"m"),"x")),"m"))
CLOCK = abstract("m",app(SWEEP,(SUM,"m"),ZERO))
DIFF = abstract("ml",app(SWEEP,(SUB,"m"),app(FIRST,ZERO,"l"),"l"))


EMIT = abstract("mgw",app(CONS,app(FIRST,ZERO,"w"),("g",app(DIFF,"m","w"))))
TAKE = abstract("mrw",app("r",(EMIT,"m"),(K,NIL),"w"))


def build():
    ops = dict(first=FIRST, tick=TICK, at=AT, clock=CLOCK, diff=DIFF, take=TAKE)
    return {k:fmt(t).upper() for k,t in ops.items()}


def delta(row,m):
    return tuple((b-a)%m for a,b in zip(row,row[1:]+row[:1]))


def tick(row,m):
    return tuple((a+b)%m for a,b in zip(row,row[1:]+(0,)))


def coeffs(word,m,limit):
    row = word
    out = []
    while any(row):
        assert len(out) < limit
        out.append(row[0])
        row = delta(row,m)
    return tuple(out)


def predict(word,p,a):
    """The caller supplies a binary word of least period q = p**s > 1."""
    h = len(word)//p
    counts = tuple(sum(word[i::h])%p for i in range(h))
    assert any(counts)
    return a*(len(word)-h)+len(coeffs(counts,p,h))-1


def design(p,s,t):
    """Realize the requested excess degree t without enumerating words."""
    h = p**(s-1)
    assert 0 <= t < h
    return tuple(int(j < comb(i,t)%p) for j in range(p) for i in range(h))


def audit():
    checked = 0
    for p,s in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(7,1)]:
        q = p**s
        h = q//p
        hist = Counter()
        for w in product(range(2),repeat=q):
            if w[:h]*p == w:
                continue
            for a in (1,2,3):
                m = p**a
                c = coeffs(w,m,a*q)
                assert len(c)-1 == predict(w,p,a)
                # Check all phases and then the entire state after one lap.
                row = c
                for n,b in enumerate(w):
                    assert row[0] == b == sum(v*comb(n,i) for i,v in enumerate(c))%m
                    row = tick(row,m)
                assert row == c
                hist[len(c)-1-a*(q-h)] += 1
                checked += 1
        assert hist[0] == 3*sum(comb(p,k)**h for k in range(1,p))
        if p == 2:
            assert hist == {t:3*2**(h+t) for t in range(h)}
        print("Period, counts by excess degree:",q,[hist[t]//3 for t in range(h)])
    print("Words at three precisions:",checked)
    designs = 0
    for p,s in [(2,6),(3,4),(5,3),(7,2)]:
        q = p**s
        h = q//p
        for t in range(h):
            w = design(p,s,t)
            assert w[:h]*p != w
            for a in (1,2,4):
                assert len(coeffs(w,p**a,a*q))-1 == a*(q-h)+t
                designs += 1
    print("Constructed degree targets:",designs)


def audit_sk():
    from partitions import number, reduce_both
    peak = cases = 0

    def check(t,target):
        nonlocal peak, cases
        result,cost = convert(t)
        assert result == target,(result,target)
        cases += 1
        peak = max(peak,cost)

    for n in range(9):
        for seed,target in [((0,0,1),comb(n,2)),((0,1,2),n*n)]:
            out,cost = reduce_both(app(AT,encode(seed),numeral(n),"f","x"))
            assert number(out) == target
            cases += 1
            peak = max(peak,cost)
    examples = [("01",2),("01",4),("0011",2),("0011",4),("0001",2),
                ("00001111",2),("00011011",2),("00010111",2),
                ("00010111",4),("000000111",9),("000001011",3)]
    for bits,m in examples:
        word = tuple(map(int,bits))
        c = coeffs(word,m,50)
        mod = numeral(m)
        if len(c) <= 5:
            check(app(TAKE,mod,numeral(len(c)),encode(word)),c)
        row = word
        for v in c:
            assert row[0] == v
            new = delta(row,m)
            check(app(DIFF,mod,encode(row)),new)
            row = new
        assert not any(row)
        row = c
        for v in word:
            assert row[0] == v
            new = tick(row,m)
            check(app(CLOCK,mod,encode(row)),new)
            row = new
        assert row == c
    row = (0,1)
    for target in [(1,5),(4,2),(4,2)]:
        check(app(DIFF,numeral(6),encode(row)),target)
        row = target
    print("SK observations and peak:",cases,peak)
    print("Leaves:",[leaves(t) for t in (SWEEP,TICK,AT,CLOCK,DIFF,TAKE)])


if __name__ == "__main__":
    audit()
    audit_sk()
