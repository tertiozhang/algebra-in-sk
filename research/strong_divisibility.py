"""Strong divisibility from two tests on a sampled positive recurrence."""
from itertools import combinations, product
from math import gcd

from analyze import fmt
from clock_bit import abstract, leaves
from euclid import EUCLID
from natural_numbers import B, I, K, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import P, ZERO
from partitions import number, reduce_both

# X(1)=c, X(2)=d and X(n+2)=a X(n+1)+b X(n).
STEP = abstract("abhxy", app("h","y",app(PLUS,app(B,"a","y"),app(B,"b","x"))))
AT = abstract("abcdn", app((P,"n"),app(STEP,"a","b"),K,"c","d"))
FIRST = abstract("duv", "d")
GCD = abstract("mn", app(EUCLID,"m","n",FIRST,FIRST))
EQUAL = abstract("xy", choose(V6,"x","y",ZERO,K,ZERO))
aligned = app(EQUAL,"d",app(B,"a","c"))
coprime = app(EQUAL,app(GCD,"a","b"),I)
CHECK = abstract("abcd", app(aligned,coprime,ZERO))
LIFT = abstract("umn", ("u",app(GCD,"m","n")))
value = app(LIFT,app(AT,"a","b","c","d"),"m","n")
GUARD = abstract("abcdmn", app(CHECK,"a","b","c","d",value))


def observe(t):
    out, steps = reduce_both(app(t,"f","x"))
    return number(out),steps


def row(params, length):
    a,b,c,d = params
    u = [None,c,d]
    for _ in range(length-2):
        u.append(a*u[-1]+b*u[-2])
    return u


def correct(params):
    a,b,c,d = params
    return d == a*c and gcd(a,b) == 1


def law(u,i,j):
    return gcd(u[i],u[j]) == u[gcd(i,j)]


def candidates(limit, side):
    """Two fixed equality probes. One adverse row rules out all pairs it passes."""
    probes = tuple(combinations(range(1,limit+1),2))
    alive = set(combinations(probes,2))
    cover = []
    for a,b,c,d in product(range(1,side+1),repeat=4):
        params = a,b,c,d
        if gcd(c,d) != 1 or correct(params):
            continue
        u = row(params,limit)
        passed = {p for pair in alive for p in pair if law(u,*p)}
        killed = {pair for pair in alive if passed.issuperset(pair)}
        if killed:
            cover.append((params,len(killed)))
            alive -= killed
        if not alive:
            break
    return alive,cover


def sampled(u,k):
    return law(u,2*k,3*k) and law(u,2*k,4*k)


def probe_audit():
    short,cover = candidates(7,12)
    assert not short and sum(n for _,n in cover) == 210
    long,_ = candidates(8,12)
    chosen = ((4,6),(4,8))
    tempting = ((4,5),(4,8))
    assert chosen in long and tempting in long
    trap = row((2,28,8,1),8)
    assert all(law(trap,*pair) for pair in tempting)
    assert not law(trap,4,6) and not law(trap,1,2)
    print("Through 7, excluded pairs:",cover)
    print("Through 8, finite survivors:",len(long),"false survivor:",trap[1:])

    # Counterexamples for every one-test proposal through 8, and for stride 1.
    one = set(combinations(range(1,9),2))
    for params in product(range(1,5),repeat=4):
        if not correct(params):
            u = row(params,8)
            one = {ij for ij in one if not law(u,*ij)}
    assert not one
    u = row((2,1,1,1),6)
    assert sampled(u,1) and not law(u,3,6)


EXAMPLES = ((1,1,1,1),(2,1,1,2),(1,2,2,2),(2,1,1,1),(2,2,1,2),(2,28,8,1))
INDICES = ((12,18),(72,78),(60,64),(21,34))


def build():
    terms = dict(at=AT,check=CHECK,guard=GUARD)
    return dict(terms={k:fmt(t).upper() for k,t in terms.items()},
                examples=EXAMPLES,indices=INDICES)


def audit():
    probe_audit()
    windows = cases = 0
    for params in product(range(1,13),repeat=4):
        a,b,c,d = params
        u = row(params,32)
        ok = correct(params)
        for k in range(2,9):
            assert sampled(u,k) == ok
            windows += 1
        if ok:
            assert all(law(u,i,j) for i,j in combinations(range(1,33),2))
            cases += 1
    print("Sampled windows and valid families checked through index 32:",windows,cases)

    assert [leaves(t) for t in (AT,CHECK,GUARD)] == [181,1116,2263]
    peak = 0
    for params in product(range(1,5),repeat=4):
        decision,steps = reduce_both(app(CHECK,*map(numeral,params),"yes","no"))
        assert decision == ("yes" if correct(params) else "no")
        peak = max(peak,steps)
    print("256 SK decisions, peak steps:",peak)
    peak = 0
    for params in EXAMPLES:
        args = tuple(map(numeral,params))
        u = row(params,78)
        if not correct(params):
            assert reduce_both(app(GUARD,*args,"m","n","skip"))[0] == "skip"
        for m,n in INDICES:
            term = app(GUARD,*args,numeral(m),numeral(n),"skip")
            out,cost = reduce_both(app(term,"f","x"))
            if correct(params):
                assert number(out) == gcd(u[m],u[n]) == u[gcd(m,n)]
            else:
                assert out == (("skip","f"),"x")
            peak = max(peak,cost)
    print("24 guarded queries and three open rejections, peak steps:",peak)
    for params in EXAMPLES[:5]:
        for j in (2,4,6,8):
            value,_ = observe(app(AT,*map(numeral,params),numeral(j)))
            assert value == row(params,8)[j]
    print("20 direct SK terms at stride 2")


if __name__ == "__main__":
    audit()
