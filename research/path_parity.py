"""Area parity of lattice paths and a classification of first-swap schedules."""
from itertools import combinations, permutations, product
from math import comb, factorial

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import I, K, NEXT, PLUS, app, numeral
from number_steps import ZERO
from partitions import CONS, NIL, FOLD, convert, encode, number, reduce_both
from strong_divisibility import EQUAL

# Scott lists of Church numerals. East = 1, north = 2.
E, N = 1, 2
ADD = abstract("xgn",app(EQUAL,"x",I,app(PLUS,"n",("g","n")),("g",(NEXT,"n"))))
AREA = abstract("l",app(FOLD,ADD,(K,ZERO),"l",ZERO))
SAME = app(CONS,"x",app(CONS,"y",app("g","g","t")))
SWAP = app(CONS,"y",app(CONS,"x","t"))
TEST = abstract("gxyt",app(EQUAL,"x","y",SAME,SWAP))
ONE = abstract("gxt",app("t",app(TEST,"g","x"),app(CONS,"x",NIL)))
WALK = abstract("gl",app("l",(ONE,"g"),NIL))
MATCH = WALK,WALK

# Half l h z passes a short list and a separate final fragment to h, or returns z.
PUSH = abstract("hxl",app("h",app(CONS,"x","l")))
TAKE = abstract("ghzxyt",app(EQUAL,"x","y",app("g","g","t",app(PUSH,"h","x"),"z"),"z"))
ODD = abstract("ghzxt",app("t",app(TAKE,"g","h","z","x"),app("h",NIL,app(CONS,"x",NIL))))
CUT = abstract("glhz",app("l",app(ODD,"g","h","z"),app("h",NIL,NIL)))
HALF = CUT,CUT
DUP = abstract("xt",app(CONS,"x",app(CONS,"x","t")))
EXPAND = abstract("lr",app(FOLD,DUP,"r","l"))

# Exchange positions 2 and 4. Only used on four-letter inputs.
FOUR = abstract("abcdt",app(CONS,"a",app(CONS,"d",app(CONS,"c",app(CONS,"b","t")))))
THREE = abstract("abct",app("t",app(FOUR,"a","b","c"),NIL))
TWO = abstract("abt",app("t",app(THREE,"a","b"),NIL))
FIRST = abstract("at",app("t",(TWO,"a"),NIL))
PERM = abstract("t",app("t",FIRST,NIL))
CARRY = abstract("pfx",("p",("f",("p","x"))))
NEST = app(CARRY,PERM,MATCH)


def area(w):
    return sum(x == N and y == E for x,y in combinations(w,2))


def move(w,plan):
    for i,j in plan:
        if w[i] != w[j]:
            v = list(w)
            v[i],v[j] = v[j],v[i]
            return tuple(v)
    return w


def counterexample(length,plan):
    """Return a word refuting involutivity or sign reversal, or None."""
    mate = {}
    for i,j in plan:
        if mate.get(i) == j:
            continue
        if i in mate or j in mate or (i-j)%2 == 0:
            return tuple(N if p in (i,mate.get(i)) else E for p in range(length))
        mate[i],mate[j] = j,i
    return None


def fails(w,plan):
    v = move(w,plan)
    return move(v,plan) != w or (v != w and (area(w)-area(v))%2 == 0)


def surplus(a,b):
    return 0 if a%2 and b%2 else comb((a+b)//2,a//2)


def audit():
    for length in range(15):
        plan = tuple(zip(range(0,length,2),range(1,length,2)))
        counts = [[0,0,0] for _ in range(length+1)]
        for w in product((E,N),repeat=length):
            v = move(w,plan)
            a = w.count(E)
            row = counts[a]
            row[area(w)%2] += 1
            assert move(v,plan) == w and v.count(E) == a
            if v != w:
                assert abs(area(v)-area(w)) == 1
                continue
            row[2] += 1
            half = w[:length//2*2:2]
            assert area(w) == 4*area(half)+2*(a%2)*half.count(N)
        for a,(even,odd,fixed) in enumerate(counts):
            assert even-odd == fixed == surplus(a,length-a)
        if length == 8:
            print("4 by 4, even, odd, fixed:",counts[4])
    # All single-N inputs miss the overlapping third comparison.
    trap = ((0,1),(2,3),(0,3))
    assert not any(fails(w,trap) for w in product((E,N),repeat=4) if w.count(N) <= 1)
    assert fails((N,N,E,E),trap)
    total = valid = 0
    for length in range(2,7):
        edges = tuple(combinations(range(length),2))
        words = tuple(product((E,N),repeat=length))
        for size in range(5):
            for plan in permutations(edges,size):
                total += 1
                bad = counterexample(length,plan)
                assert (bad is None) == (not any(fails(w,plan) for w in words))
                if bad is not None:
                    assert 1 <= bad.count(N) <= 2 and fails(bad,plan)
                else:
                    valid += 1
                    assert counterexample(length,plan+plan[::-1]) is None
                    assert all(move(w,plan) == move(w,plan+plan[::-1]) for w in words)
    print("Schedules checked, universally valid:",total,valid)
    for length in range(1,10):
        # Generate optimal schedules directly by assigning odd and even slots.
        count = 0
        words = tuple(product((E,N),repeat=length))
        for odds in permutations(range(0,length,2)):
            for evens in permutations(range(1,length,2)):
                plan = tuple(zip(odds,evens))
                assert counterexample(length,plan) is None
                count += 1
                fixed = [0]*(length+1)
                for w in words:
                    v = move(w,plan)
                    assert move(v,plan) == w
                    if v == w:
                        assert area(w)%2 == 0
                        fixed[w.count(E)] += 1
                    else:
                        assert (area(w)-area(v))%2
                assert all(f == surplus(a,length-a) for a,f in enumerate(fixed))
        assert count == factorial(length//2)*factorial((length+1)//2)
        if length == 8:
            print("Optimal ordered schedules at length 8:",count)


def build():
    terms = dict(area=AREA,match=MATCH,half=HALF,expand=EXPAND,perm=PERM,nest=NEST)
    return dict(terms={k:fmt(t).upper() for k,t in terms.items()},
                examples=[(1,1,2,2),(1,2,2,1),(2,1,2,1),(2,2,1,1,1),
                          (1,1,2,2,1,1,2,2),(2,2,1,2,1,1),(2,2,2,2,1,1,1,1)])


def audit_sk():
    assert [leaves(t) for t in (AREA,MATCH,HALF,EXPAND,PERM,NEST)] == [278,672,804,203,258,949]
    samples = {w for n in range(7) for w in product((E,N),repeat=n)}
    samples.update(build()["examples"])
    peak = 0
    for w in sorted(samples):
        t = encode(w)
        plan = tuple(zip(range(0,len(w),2),range(1,len(w),2)))
        v = move(w,plan)
        out,c = reduce_both(app(AREA,t,"f","x"))
        assert number(out) == area(w)
        peak = max(peak,c)
        checks = [((MATCH,t),v),((MATCH,(MATCH,t)),w)]
        if len(w) == 4:
            checks.extend([((PERM,t),(w[0],w[3],w[2],w[1])),
                           ((NEST,t),move(w,((0,3),(2,1)))),((NEST,(NEST,t)),w)])
        if v == w:
            k = len(w)//2*2
            checks.extend([(app(HALF,t,K,"miss"),w[:k:2]),
                           (app(HALF,t,ZERO,"miss"),w[k:]),
                           (app(HALF,t,EXPAND,"miss"),w)])
        else:
            out,c = reduce_both(app(HALF,t,"h","miss"))
            assert out == "miss"
            peak = max(peak,c)
        for term,expected in checks:
            actual,c = convert(term)
            assert actual == expected
            peak = max(peak,c)
    prefix = app(CONS,I,app(CONS,numeral(2),"tail"))
    assert reduce_both(app(HALF,prefix,"h","miss"))[0] == "miss"
    print("SK paths and peak:",len(samples),peak)


if __name__ == "__main__":
    audit()
    audit_sk()
