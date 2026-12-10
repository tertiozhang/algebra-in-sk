"""Rank the diagrams of one diagonal hook type. Transposition reverses the ranks."""
from collections import defaultdict
from math import prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_division import DIV
from number_steps import P, ZERO
from partitions import CONS, NIL, FOLD, convert, encode, number, partitions, reduce_both

# Strip the first row and one cell from every remaining nonempty row.
INC = abstract("xt",(NEXT,"t"))
LEN = app(FOLD,INC,ZERO)
DOWN = abstract("xt",app((P,"x"),(K,app(CONS,(P,"x"),"t")),"t"))
TRIM = app(FOLD,DOWN,NIL)
SHELL = abstract("gxt",app(CONS,app(PLUS,"x",(LEN,"t")),app("g","g",(TRIM,"t"))))
PEEL = abstract("gl",app("l",(SHELL,"g"),NIL))
HOOKS = PEEL,PEEL

# The outer digit is the least significant one.
GAP = abstract("xyt",app((NEXT,"y"),P,"x"))
BASE = abstract("xt",app("t",(GAP,"x"),"x"))
MUL = abstract("gxt",app(B,app(BASE,"x","t"),app("g","g","t")))
TOTAL = abstract("gl",app("l",(MUL,"g"),I))
WAYS = TOTAL,TOTAL

# Add a top row of width w and a left column of length x-w below it.
GROW = abstract("gxt",app(CONS,(NEXT,"x"),("g","t")))
PAD = abstract("gl",app("l",(GROW,"g"),app(CONS,I,("g",NIL))))
EDGE = abstract("xwl",app(CONS,"w",app("w",P,"x",PAD,(K,NIL),"l")))
FRAME = abstract("xrl",app(EDGE,"x",(NEXT,app(PLUS,"r",app("l",K,ZERO))),"l"))
PUT = abstract("gxtqr",app(FRAME,"x","r",app("g","g","t","q")))
CUT = abstract("gnxt",app(DIV,"n",app(BASE,"x","t"),app(PUT,"g","x","t")))
MAKE = abstract("gln",app("l",app(CUT,"g","n"),NIL))
DRAW = MAKE,MAKE

# Extra cells at the right and bottom of an enclosing hook.
OFFSET = abstract("xt",app("t",K,I,P,"x"))
HEIGHT = abstract("tl",app((LEN,"l"),P,(LEN,"t")))
RANKED = abstract("grvl",app(PLUS,"r",app(B,(NEXT,app(PLUS,"r","v")),app("g","g","l"))))
MEASURE = abstract("gxt",app(RANKED,"g",app(OFFSET,"x","t"),app(HEIGHT,"t",(TRIM,"t")),(TRIM,"t")))
INDEX_STEP = abstract("gl",app("l",(MEASURE,"g"),ZERO))
INDEX = INDEX_STEP,INDEX_STEP
HALF = abstract("hqr",app("r",(K,app(DRAW,"h","q"))))
MIDDLE = abstract("h",app(DIV,(WAYS,"h"),numeral(2),(HALF,"h")))

SAFE = abstract("hnz",choose(V6,"n",(WAYS,"h"),app(DRAW,"h","n"),"z","z"))
FLIP = abstract("wn",app("n",P,(P,"w")))


def transpose(rows):
    return tuple(sum(w > j for w in rows) for j in range(rows[0] if rows else 0))


def hooks(rows):
    cols = transpose(rows)
    return tuple(x+y-2*i-1 for i,(x,y) in enumerate(zip(rows,cols)) if x > i)


def bases(h):
    return tuple(x-y-1 for x,y in zip(h,h[1:])) + h[-1:]


def draw(h,n):
    # Compute arm and leg lengths from independent digits. Then fill cells.
    digits = []
    for b in bases(h):
        n,r = divmod(n,b)
        digits.append((r,b-1-r))
    assert n == 0
    cells = set()
    arm = leg = -1
    for i in reversed(range(len(h))):
        r,s = digits[i]
        arm += r+1
        leg += s+1
        cells.update((i,i+j) for j in range(arm+1))
        cells.update((i+j,i) for j in range(1,leg+1))
    rows = tuple(sum(x == i for x,y in cells) for i in range(leg+1))
    assert cells == {(i,j) for i,x in enumerate(rows) for j in range(x)}
    return rows


def types(n,limit=None):
    # Adjacent hooks differ by at least two. The empty diagram is allowed.
    if n == 0:
        yield ()
    else:
        for x in range(min(n,limit if limit is not None else n),0,-1):
            for t in types(n-x,x-2):
                yield (x,)+t


def audit():
    total = groups = fixed = 0
    for n in range(25):
        by_hooks = defaultdict(set)
        for p in partitions(n):
            rows = p[::-1]
            by_hooks[hooks(rows)].add(rows)
        assert set(types(n)) == set(by_hooks)
        for h,rows in by_hooks.items():
            count = prod(bases(h))
            assert count == len(rows)
            decoded = [draw(h,i) for i in range(count)]
            assert set(decoded) == rows
            assert [transpose(x) for x in decoded] == decoded[::-1]
            sym = [x for x in rows if x == transpose(x)]
            assert len(sym) == count%2 == int(all(v%2 for v in h))
            if sym:
                assert sym[0] == decoded[count//2]
            fixed += len(sym)
            groups += 1
            total += count
    print("Through 24, diagrams, hook types and fixed points:",total,groups,fixed)


def build():
    terms = dict(hooks=HOOKS,ways=WAYS,draw=SAFE,index=INDEX,flip=FLIP,middle=MIDDLE)
    return dict(terms={k:fmt(t).upper() for k,t in terms.items()},
                examples=[(7,3),(8,3),(9,5,1),(5,3,1),(5,1),(4,)])


def read(t):
    out,cost = reduce_both(app(t,"f","x"))
    return number(out),cost


def audit_sk():
    print("SK leaves:",[leaves(t) for t in (HOOKS,WAYS,SAFE,INDEX,FLIP,MIDDLE)])
    count = cases = centers = peak = 0
    samples = {h for n in range(10) for h in types(n)} | set(build()["examples"])
    for h in sorted(samples):
        t = encode(h)
        w,c = read((WAYS,t))
        assert w == prod(bases(h))
        peak = max(peak,c)
        cases += 1
        for i in range(w):
            rows = draw(h,i)
            entry = app(SAFE,t,numeral(i),"outside")
            out,c = convert(entry)
            assert out == rows
            back,d = convert((HOOKS,encode(rows)))
            rank,e = read((INDEX,encode(rows)))
            j,f = read(app(FLIP,numeral(w),numeral(i)))
            assert back == h and rank == i and draw(h,j) == transpose(rows)
            peak = max(peak,c,d,e,f)
            count += 1
        for i in (w,w+1):
            out,c = reduce_both(app(SAFE,t,numeral(i),"outside"))
            assert out == "outside"
            peak = max(peak,c)
        if w%2:
            out,c = convert(app(MIDDLE,t,"none"))
            assert out == draw(h,w//2) == transpose(out)
            centers += 1
        else:
            out,c = reduce_both(app(MIDDLE,t,"none"))
            assert out == "none"
        peak = max(peak,c)
    print("SK types, diagrams, symmetric centers, peak:",cases,count,centers,peak)
    for h in ((2,1),(3,3),(1,3),(7,4,3)):
        t = encode(h)
        assert read((WAYS,t))[0] == 0
        assert reduce_both(app(SAFE,t,ZERO,"no"))[0] == "no"
        assert reduce_both(app(MIDDLE,t,"no"))[0] == "no"
    # Compose before observation. No decoding between the two operators.
    for h,i in (((7,3),2),((7,3),4),((8,3),6),((9,5,1),4)):
        t = app(SAFE,encode(h),numeral(i),"outside")
        rank,c = read((INDEX,t))
        out,d = convert((HOOKS,t))
        assert rank == i and out == h
        print("Round trip:",h,i,c,d)


if __name__ == "__main__":
    audit()
    audit_sk()
