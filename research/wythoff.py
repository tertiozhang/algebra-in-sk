"""Wythoff pairs and the exact point tests for a Fibonacci shift."""
from itertools import combinations
from math import isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, app, numeral
from number_steps import P, ZERO
from partitions import CONS, NIL, FOLD, convert
from strong_divisibility import EQUAL
from zeckendorf import PUT, canonical, encode, weights

# Canonical positions are listed from small to large. The empty list denotes 0.
RAISE = abstract("it",app(CONS,(NEXT,"i"),"t"))
LOWER = abstract("it",app(CONS,(P,"i"),"t"))
UP = app(FOLD,RAISE,NIL)
DOWN = app(FOLD,LOWER,NIL)
LEFT = abstract("l",app(PUT,ZERO,(UP,"l")))
RIGHT = app(B,UP,LEFT)
FLIP = abstract("bxy",app("b","y","x"))
EVEN = abstract("it",app("i",FLIP,K))
SIDE = abstract("l",app("l",EVEN,ZERO))
MATE = abstract("l",app(SIDE,"l",UP,DOWN,"l"))
TEST = abstract("l",app(CONS,ZERO,(UP,(UP,"l"))))

# A nonempty input [0] ++ t with nonempty t is Test(z).
# Ask the predicate h about z before shifting the first position.
CHECK = abstract("htju",app("h",(DOWN,(DOWN,"t")),ZERO,I))
HEAD = abstract("hit",app(CONS,app("i",(K,(NEXT,"i")),app("t",app(CHECK,"h","t"),I)),(UP,"t")))
EDIT = abstract("hl",app("l",(HEAD,"h"),NIL))
ALL = K,K
EVENS = EDIT,SIDE
BAD = EDIT,ALL

# A finite singleton predicate on canonical lists, synthesized by folding the target.
EMPTY = abstract("l",app("l",(K,(K,ZERO)),K))
COMPARE = abstract("igjt",app(EQUAL,"i","j",("g","t"),ZERO))
MORE = abstract("igl",app("l",app(COMPARE,"i","g"),ZERO))
SINGLE = app(FOLD,MORE,EMPTY)


def shift(x):
    """Independent exact arithmetic for floor((x+1) phi) - 1."""
    n = x+1
    return (n+isqrt(5*n*n))//2-1


def probe(z):
    return shift(shift(z))+1


def used_pairs(count):
    seen = set()
    x = 1
    for n in range(1,count+1):
        while x in seen:
            x += 1
        assert x+n not in seen
        seen.update((x,x+n))
        yield x,x+n


def prefixes(bound):
    """Direct finite constraints, without using the canonical shift to branch."""
    prefix = [0,2]
    due = {2:3}

    def visit(i):
        if i > bound:
            yield tuple(prefix)
            return
        for v in (prefix[-1]+1,prefix[-1]+2):
            if i in due and due[i] != v:
                continue
            prefix.append(v)
            due[v] = v+i
            yield from visit(i+1)
            del due[v]
            prefix.pop()
    yield from visit(2)


def audit():
    w = weights(10**6)
    for i,(a,b) in enumerate(used_pairs(50000)):
        z = canonical(i,w)
        assert sum(w[j+1] for j in z) == shift(i)
        assert a == shift(i)+1 and b == probe(i)+1 == shift(a)
        assert canonical(b,w) == tuple(j+1 for j in canonical(a,w))
        assert canonical(a,w)[0]%2 == 0
        assert canonical(probe(i),w) == (0,)+tuple(j+2 for j in z)
    print("Greedy rows and canonical representations:",i+1)

    for m in (5,8,13,21,34):
        ref = tuple(map(shift,range(m+1)))
        tests = {probe(z) for z in range(1,m) if probe(z) <= m}
        singles = set()
        count = 0
        for row in prefixes(m):
            count += 1
            diff = {i for i,(a,b) in enumerate(zip(ref,row)) if a!=b}
            assert not diff or diff & tests
            if len(diff) == 1:
                singles.update(diff)
        assert tests == singles and count == 2**len(tests)
        print("Endpoint, prefixes, forced tests:",m,count,len(tests))
    # Exhaust every set of permitted edits in a small box.
    zmax = 12
    ok = 0
    for size in range(zmax+1):
        for chosen in combinations(range(1,zmax+1),size):
            marked = {probe(z) for z in chosen}
            def f(x):
                return shift(x)-int(x in marked)
            assert all(f(x)<f(x+1) for x in range(probe(zmax)+1))
            failures = {x for x in range(probe(zmax)+1) if f(f(x)) != x+f(x)}
            assert failures == {probe(z) for z in chosen if shift(z) in chosen}
            ok += not failures
    print("Edit sets, compatible:",2**zmax,ok)


def build():
    ops = dict(up=UP,left=LEFT,right=RIGHT,mate=MATE,test=TEST,edit=EDIT,
               single=SINGLE,side=SIDE,all=ALL)
    return dict(terms={k:fmt(v).upper() for k,v in ops.items()})


def audit_sk():
    w = weights(100000)
    def code(x):
        return encode(canonical(x,w))
    peak = cases = 0
    def check(t,x):
        nonlocal peak,cases
        value,steps = convert(t)
        assert value == canonical(x,w),(value,x)
        peak = max(peak,steps)
        cases += 1
    for i in (*range(32),54,88,143,999,12345):
        l = code(i)
        a,b = shift(i)+1,probe(i)+1
        check((LEFT,l),a)
        check((RIGHT,l),b)
        check((MATE,code(a)),b)
        check((MATE,code(b)),a)
        check((TEST,l),b-1)
        if i < 12:
            check((MATE,(LEFT,l)),b)
            check((MATE,(MATE,code(b))),b)
    for z in range(1,9):
        t = probe(z)
        edited = app(EDIT,(SINGLE,code(z)))
        for x in (t-1,t,t+1,probe(shift(z))):
            check((edited,code(x)),shift(x)-int(x == t))
        check((edited,(edited,code(t))),t+shift(t)-1)
    for x in range(19):
        low = canonical(x,w)
        mark = len(low)>1 and low[0]==0 and low[1]%2==0
        y = shift(x)-int(mark)
        check((EVENS,code(x)),y)
        check((EVENS,(EVENS,code(x))),x+y)
    check((BAD,code(4)),6)
    check((BAD,(BAD,code(4))),9)
    print("SK observations and peak:",cases,peak)
    print("Leaves:",[leaves(t) for t in (UP,LEFT,RIGHT,MATE,TEST,EDIT,SINGLE)])


if __name__ == "__main__":
    audit()
    audit_sk()
