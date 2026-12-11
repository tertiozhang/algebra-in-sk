"""Catalan objects as SK folds and recovery from three active leaves."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb

from analyze import fmt
from clock_bit import abstract, leaves
from factorial_marks import vector
from natural_numbers import I, K, NEXT, app
from number_steps import ZERO
from partitions import CONS, NIL, FOLD, convert, number, reduce_both
from rational_paths import PAIR
from square_brackets import trees, rotations

# An ordered full tree takes a binary instruction and a leaf value.
LEAF = ZERO
FORK = abstract("xybz",app("b",app("x","b","z"),app("y","b","z")))
WRAP = abstract("xyt",app(CONS,I,("x",app(CONS,ZERO,("y","t")))))
WORD = abstract("t",app("t",WRAP,I,NIL))

# Read the word from its right end. A close pushes a leaf, an open joins two tops.
PUSH = PAIR,LEAF
GLUE = abstract("xyu",app(PAIR,app(FORK,"x","y"),"u"))
POP = abstract("xt",("t",(GLUE,"x")))
STEP = abstract("iv",app("i",(K,("v",POP)),(PUSH,"v")))
PARSE = abstract("w",app(FOLD,STEP,(PUSH,NIL),"w",K))

# Count triangles by least vertex. The last two vertex counts are implicit zeros.
BUMP = abstract("xt",app(CONS,(NEXT,"x"),"t"))
MARK = abstract("il",app("i",(K,app("l",BUMP,NIL)),app(CONS,ZERO,"l")))
FANS = app(FOLD,MARK,NIL)
EXPAND = abstract("xt",app("x",(CONS,I),app(CONS,ZERO,"t")))
UNFANS = app(FOLD,EXPAND,NIL)

# A blank is a unit for NAND. Active values carry Church zero or one.
BLANK = ZERO
LIT = abstract("xhe",("h","x"))
NAND = abstract("xy",("x",("y",ZERO)))
right = abstract("b",(LIT,app(NAND,"a","b")))
left = abstract("a",app("y",right,"x"))
JOIN = abstract("xy",app("x",left,"y"))
READ = abstract("vh",app("v","h",NIL))
done = abstract("yu",app("h",app(JOIN,"x","y"),"u"))
take = abstract("xt",app("g","t",done))
BOTH = abstract("fgvh",app("f","v",take))
ASK = abstract("tw",app("t",BOTH,READ,"w",K))


def term(t):
    return LEAF if isinstance(t,int) else app(FORK,term(t[0]),term(t[1]))


def word(t):
    return () if isinstance(t,int) else (1,)+word(t[0])+(0,)+word(t[1])


def last(t):
    return t if isinstance(t,int) else last(t[1])


def first(t):
    return t if isinstance(t,int) else first(t[0])


def triangles(t):
    if isinstance(t,int):
        return set()
    l,r = t
    return triangles(l) | triangles(r) | {(first(l),first(r),last(r)+1)}


def fans(t,n):
    counts = Counter(a for a,b,c in triangles(t))
    return tuple(counts[i] for i in range(n-1))


def labels(n,i,j,k):
    return vector([(LIT,ZERO) if v in (i,j) else (LIT,I) if v==k else BLANK
                   for v in range(n)])


def active(t,i,j,k):
    # The split of the smallest subtree spanning i and k.
    while True:
        l,r = t
        if last(l) < i:
            t = r
        elif first(r) > k:
            t = l
        else:
            return int(j >= first(r))


def recover(n,ask):
    # Stack holds the left children along the right spine of the current prefix.
    stack = []
    t = 0
    for k in range(1,n):
        while stack:
            i,left = stack[-1]
            if ask(i,i+1,k):
                break
            stack.pop()
            t = (left,t)
        stack.append((k-1,t))
        t = k
    while stack:
        t = (stack.pop()[1],t)
    return t


def moves(row):
    # Heights just after the closes. Each new low above the start is one flip.
    height = [0]
    for x in row:
        height.append(height[-1]+x-1)
    for i,x in enumerate(row):
        low = height[i]+x
        for j in range(i+1,len(row)):
            if height[j] <= height[i]:
                break
            if height[j] < low:
                low = height[j]
                out = list(row)
                out[i] -= 1
                out[j] += 1
                yield tuple(out)


def optimum(n):
    """Exact adaptive decision depth for small n. A bit marks a possible tree."""
    ts = trees(0,n)
    masks = [sum(active(t,*q)<<j for j,t in enumerate(ts))
             for q in combinations(range(n),3)]

    @lru_cache(None)
    def fits(pool,d):
        if pool.bit_count() <= 1:
            return True
        cap = 1 << (d-1)
        options = set()
        for mask in masks:
            a = pool & mask
            b = pool ^ a
            if a and b and max(a.bit_count(),b.bit_count()) <= cap:
                if a.bit_count() < b.bit_count():
                    a,b = b,a
                options.add((a.bit_count(),a,b))
        return any(fits(a,d-1) and fits(b,d-1) for _,a,b in sorted(options))

    for d in range((len(ts)-1).bit_length(),2*n-4):
        if fits((1<<len(ts))-1,d):
            return d, fits.cache_info().currsize
    raise AssertionError("No tree within the stack bound")


def build():
    ops = dict(leaf=LEAF,fork=FORK,word=WORD,parse=PARSE,fans=FANS,
               unfans=UNFANS,blank=BLANK,lit=LIT,join=JOIN,ask=ASK)
    return {k:fmt(t).upper() for k,t in ops.items()}


def audit():
    from itertools import product
    for n in range(2,11):
        ts = trees(0,n)
        assert len(ts)==comb(2*n-2,n-1)//n
        rows = set()
        probes = 0
        flips = 0
        for t in ts:
            v = fans(t,n)
            assert v not in rows and sum(v)==n-1
            rows.add(v)
            assert tuple(b for x in v for b in [1]*x+[0])==word(t)
            us = list(rotations(t))
            assert set(moves(v))=={fans(u,n) for u in us}
            assert all(len(triangles(t)^triangles(u))==4 for u in us)
            flips += len(us)
            asked = []
            assert recover(n,lambda *q: asked.append(q) or active(t,*q))==t
            probes = max(probes,len(asked))
        assert flips*2==len(ts)*(n-2) and probes==max(0,2*n-5)
        print("Leaves, shapes, flips, stack worst:",n,len(ts),flips,probes)
        if n <= 6:
            options = [[(i,j,k) for j in range(i+1,k)]
                       for i in range(n) for k in range(i+2,n)]
            families = 0
            for family in product(*options):
                assert len({tuple(active(t,*q) for q in family) for t in ts})==len(ts)
                families += 1
            print("Minimum fixed families:",families)

    for n in range(3,9):
        triples = tuple(combinations(range(n),3))
        for i in range(n):
            for k in range(i+2,n):
                middle = trees(i+1,k)[0]
                def plug(t):
                    for a in reversed(range(i)):
                        t = (a,t)
                    for b in range(k+1,n):
                        t = (t,b)
                    return t
                a,b = plug(((i,middle),k)),plug((i,(middle,k)))
                assert {q for q in triples if active(a,*q)!=active(b,*q)}=={
                    (i,j,k) for j in range(i+1,k)}
        best,states = optimum(n)
        assert best == (1,3,4,6,8,10)[n-3]
        print("Leaves, optimal adaptive depth, cached subproblems:",n,best,states)
    # A unit transfer between valid vectors need not be one rotation.
    assert (1,1,1) not in set(moves((2,1,0)))


def audit_sk():
    shapes = tests = peak = 0
    for n in range(1,7):
        for t in trees(0,n):
            u = term(t)
            w = WORD,u
            v = FANS,w
            back = PARSE,(UNFANS,v)
            for expr,target in [(w,word(t)),(v,fans(t,n)),((WORD,back),word(t))]:
                row,cost = convert(expr)
                assert row==target
                peak = max(peak,cost)
            shapes += 1
            for q in combinations(range(n),3):
                result,cost = reduce_both(app(ASK,u,labels(n,*q),I,"empty","f","x"))
                assert number(result)==active(t,*q)
                peak = max(peak,cost)
                tests += 1
    print("SK shapes, three-leaf probes, peak:",shapes,tests,peak)
    print("Leaves:",[leaves(t) for t in (LEAF,FORK,WORD,PARSE,FANS,UNFANS,JOIN,ASK)])


if __name__ == "__main__":
    audit()
    audit_sk()
