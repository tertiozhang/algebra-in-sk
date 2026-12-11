"""Target-product pairings on units, their fixed points and changes of labels."""
from math import gcd, isqrt, prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, app, numeral
from number_remainder import REM
from number_steps import ZERO
from partitions import CONS, NIL, convert, number, reduce_both
from strong_divisibility import EQUAL

# Scan 1 through n. For unit targets, n itself can never match.
HIT = abstract("naxy",app(EQUAL,app(REM,app(B,"x","y"),"n"),"a"))
TRY = abstract("hry",app("h","y","y",("r",(NEXT,"y"))))
FIRST = abstract("nh",app("n",(TRY,"h"),(K,ZERO),I))
MATE = abstract("nax",app(FIRST,"n",app(HIT,"n","a","x")))
KEEP = abstract("hry",app("h","y",app(CONS,"y",("r",(NEXT,"y"))),("r",(NEXT,"y"))))
ALL = abstract("nh",app("n",(KEEP,"h"),(K,NIL),I))
MOVE = abstract("nabu",app(HIT,"n","b","a",app(B,"u","u")))
MOVES = abstract("nab",app(ALL,"n",app(MOVE,"n","a","b")))
ROOTS = abstract("nb",app(MOVES,"n",I,"b"))
# Composition of pairings with the inverse pairing in the middle.
JOIN = abstract("jfgx",("f",("j",("g","x"))))


def build():
    return {k:fmt(t).upper() for k,t in
            dict(mate=MATE,moves=MOVES,roots=ROOTS,join=JOIN).items()}


def call(t,*args):
    return app(t,*map(numeral,args))


def scalar(t):
    out,steps = reduce_both(app(t,"f","x"))
    return number(out),steps


def units(n):
    return tuple(x for x in range(1,n) if gcd(x,n)==1)


def mate(n,a,x):
    return a*pow(x,-1,n)%n


def order(n,u):
    v = u
    for k in range(1,n):
        if v==1:
            return k
        v = v*u%n
    raise AssertionError("not a unit")


def clash(n):
    """Find two nonsquare targets relative to the same nonsquare anchor.
    Search by order of the ratio and square class, without trying bijections.
    """
    us = units(n)
    sq = {x*x%n for x in us}
    bins = {}
    for u in us:
        bins.setdefault(order(n,u),{}).setdefault(u in sq,[]).append(u)
    for d,parts in sorted(bins.items()):
        if len(parts)<2:
            continue
        for a in us:
            if a in sq:
                continue
            for u in parts[False]:
                if a*u%n not in sq:
                    return a,a*parts[True][0]%n,a*u%n,d


def relabel(n,a,b,c):
    """Follow both edge colors from each new seed. Equal cycles are required."""
    us = units(n)
    pi = {}
    for r in us:
        if r in pi:
            continue
        todo = [(r,next(y for y in us if y not in pi.values()))]
        while todo:
            x,y = todo.pop()
            if x in pi:
                assert pi[x]==y
                continue
            pi[x] = y
            todo.extend((mate(n,f,x),mate(n,g,y)) for f,g in ((a,a),(b,c)))
    assert set(pi.values())==set(us)
    return pi


def distinguish(alphabet):
    """Minimum total length of an identity separating the two structures.
    Words list moves in execution order. Each letter is an involution.
    """
    us = units(15)
    letters = {"R":(1,1),"A":(2,2),"B":(8,7)}
    start = (us,us)
    paths = {start:""}
    queue = [start]
    for state in queue:
        left,right = state
        if (left==us)!=(right==us):
            return paths[state],len(paths)
        for ch in alphabet:
            pair = tuple(tuple(mate(15,a,x) for x in row)
                         for a,row in zip(letters[ch],state))
            if pair not in paths:
                paths[pair] = paths[state]+ch
                queue.append(pair)
    return None,len(paths)


def audit():
    for n in range(2,301):
        us = units(n)
        prime = all(n%d for d in range(2,isqrt(n)+1))
        assert (prod(range(1,n))%n==n-1)==prime
        sq = {x*x%n for x in us}
        h = sum(x*x%n==1 for x in us)
        assert len(sq)*h==len(us)
        if n>2:
            assert prod(us)%n==(n-1 if h==2 else 1)
        for a in us:
            row = [mate(n,a,x) for x in us]
            roots = [x for x,y in zip(us,row) if x==y]
            assert len(roots)==(h if a in sq else 0)
            assert all(mate(n,a,y)==x for x,y in zip(us,row))
            if prime and n>2:
                assert pow(a,len(us)//2,n)==(1 if roots else n-1)
        # The 2-parts of the cyclic factors can also be recovered from
        # successive kernels of raising to 2,4,8,... on the unit group.
        sizes = [1]
        while True:
            k = sum(pow(x,2**len(sizes),n)==1 for x in us)
            if k==sizes[-1]:
                break
            sizes.append(k)
        widths = {y//x for x,y in zip(sizes,sizes[1:])}
        assert bool(clash(n))==(len(widths)>1)
    witnesses = [(n,clash(n)) for n in range(2,16) if clash(n)]
    print("First clash:",witnesses)
    assert witnesses==[(15,(2,8,7,2))]
    pi = relabel(15,2,8,7)
    print("Relabeling:",[pi[x] for x in units(15)])
    print("Wilson and group checks: 2 through 300")
    print("Shortest word before and after:",distinguish("AB"),distinguish("RAB"))
    assert distinguish("AB")==(None,4)
    assert distinguish("RAB")[0]=="RARB"


def audit_sk():
    count = peak = 0

    def check(t,expected):
        nonlocal count,peak
        if isinstance(expected,tuple):
            result,cost = convert(t)
        elif isinstance(expected,str):
            result,cost = reduce_both(t)
        else:
            result,cost = scalar(t)
        assert result==expected,(result,expected)
        peak = max(peak,cost)
        count += 1

    for n in (3,4,5,6,7,8,15):
        us = units(n)
        for a in (us if n!=15 else (1,2,7,8)):
            for x in us:
                check(call(MATE,n,a,x),mate(n,a,x))
            check(call(ROOTS,n,a),tuple(x for x in us if x*x%n==a))
    check(call(MATE,6,1,2),0)
    for a,b in ((2,8),(2,7)):
        check(call(MOVES,15,a,b),tuple(x for x in units(15) if a*x*x%15==b))
    check(app(JOIN,call(MATE,5,1),call(MATE,5,2),call(MATE,5,3),numeral(2)),3)
    print("Arithmetic SK observations and peak:",count,peak)

    # Second representation. Each residue selects its position among eight.
    us = units(15)
    names = "abcdefgh"
    codes = {x:abstract(names,s) for x,s in zip(us,names)}
    def lift(f):
        return abstract("x",app("x",*(codes[f(x)] for x in us)))
    def at(f,x):
        return app(f,codes[x],*names)
    def label(y):
        return names[us.index(y)]

    tables = {a:lift(lambda x:mate(15,a,x)) for a in us}
    inv = tables[1]
    pi = relabel(15,2,8,7)
    change = lift(pi.__getitem__)
    before = count
    for x in us:
        for a,b in ((2,2),(8,7)):
            want = label(pi[mate(15,a,x)])
            check(app(change,(tables[a],codes[x]),*names),want)
            check(app(tables[b],(change,codes[x]),*names),want)
        for a in us:
            for b in us:
                combined = app(JOIN,inv,tables[a],tables[b])
                check(at(combined,x),label(mate(15,a*b%15,x)))
        square = app(JOIN,inv,tables[2],tables[2])
        cube = app(JOIN,inv,square,tables[2])
        check(at(cube,x),label(mate(15,8,x)))
        assert mate(15,8,x)!=mate(15,7,x)
        short = app(JOIN,tables[2],inv,inv)
        check(at(short,x),label(mate(15,8,x)))
    print("Selector observations:",count-before)
    print("SK total and peak:",count,peak)
    print("Leaves:",[leaves(t) for t in (MATE,ROOTS,MOVES,JOIN)])


if __name__ == "__main__":
    import sys
    sys.setrecursionlimit(6000)
    audit()
    audit_sk()
