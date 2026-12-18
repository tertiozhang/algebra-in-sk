"""Independent finite controls for unit propagation and head-loop rejection."""
from collections import Counter
from itertools import product
from statistics import median
from time import perf_counter

from equation_terms import Free, atoms, parse
from equation_units import head_loop, identities
from minimal_option import head, trees
from natural_numbers import I, K, S, app
from synthesize import candidates, solve, trace

OVERLAP = ("A(B(C(x)))=x","B(C(D(x)))=x")
RING = ("A(B(C(x)))=x","B(C(A(x)))=x","C(A(B(x)))=x")
CHAIN = ("A(B(x))=x","B(C(x))=x")


def propagation():
    def fixed(*laws):
        return identities([parse(law,set("ABCDk"),{}) for law in laws])
    assert fixed(*OVERLAP)==set("AD")
    assert fixed(*RING)==fixed(*CHAIN)==set("ABC")
    assert fixed("A(B(x))=x","A(C(x))=x")==set()
    assert fixed("k(k(x))=x")=={"k"}
    assert fixed("A(A(x))=y","B(B(K))=K","C(D(x,y))=x")==set()
    assert fixed("x=A(B(A(x)))")==set("AB")
    assert fixed("A(B(C(D(x))))=x","B(C(x))=x")==set()
    assert fixed("A(B(x))=C(x)","C(C(x))=x","B(A(x))=C(x)")==set("ABC")
    # Acting as identity on one argument never authorizes replacement
    # as a bare value. S K S and S K K are distinct normal forms.
    for strategy in ("enumerate","holes","adaptive"):
        opts = dict(strategy=strategy,limit=None,bound=3)
        laws = ("k(k(x))=x","k=S(K,S)")
        ans,st,_ = solve(["k"],laws,infer_units=True,**opts)
        assert ans==[{"k":app(S,K,S)}] and not st["unresolved"]
        _,st,_ = solve(["k"],["k(k(x))=x"],fuel=0,infer_units=True,**opts)
        assert st["unit_unknown"] and st["unresolved"]
        assert not st["solutions"] and not st["unvisited"]
    print("Forced names, input roles, bare names and zero budget verified")


def loops():
    x = Free("x")
    assert head_loop(app(I,I,I),64) is None
    omega = app(S,I,I)
    assert head_loop((omega,omega),64)
    assert not head_loop(app(K,x,(omega,omega)),64)
    # Compare with an independent head machine. No terminating head may
    # be rejected even when a prefix recurs after consuming an argument.
    cases = Counter()
    for size in range(1,8):
        for a in trees(size):
            for t in (a,(a,x),app(a,I,I,I)):
                h,_ = head(t,128)
                loop = head_loop(t,64)
                if h is not None:
                    assert not loop
                cases["settled" if h is not None else "loop" if loop else "unknown"] += 1
    print("Head comparison:",cases)


def control():
    """Classify all B,C directly. Do not run the hole search here."""
    x = Free("x")
    choices = candidates(1,3,1)
    units = [f for f in choices if head((f,x))==(x,[])]
    assert len(units)==5
    good = []
    counts = Counter()
    for b,c in product(choices,repeat=2):
        t = b,(c,x)
        h,args = head(t,64)
        if h==x and not args:
            good.append((b,c))
        elif h is not None:
            counts["clash"] += 1
        elif x not in atoms(trace((c,x),64)[-1]):
            counts["erased"] += 1
        else:
            assert head_loop(t,64)
            counts["loop"] += 1
    assert len(good)==123 and counts == dict(clash=37854,erased=41,loop=7)
    print("All middle pairs:",len(good),counts)
    return {(a,b,c,d) for a,(b,c),d in product(units,good,units)}


def solve_case(names,laws,on,bound=3,limit=None):
    trace.cache_clear()
    start = perf_counter()
    ans,stats,_ = solve(names,laws,bound=bound,limit=limit,infer_units=on)
    elapsed = perf_counter()-start
    return elapsed,{tuple(row[n] for n in names) for row in ans},stats


def audit():
    propagation()
    loops()
    expected = control()
    for on in (False,True):
        _,ans,st = solve_case("ABCD",OVERLAP,on)
        assert ans==expected and st["solutions"]==3075 and not st["unvisited"]
        assert st["unresolved"]==(0 if on else 35490)
        if on:
            assert st["word_probes"]==st["word_loops"]==7
        print("Inferred, candidates, partial, checks, unresolved:",
              on,st["product"],st["partial"],st["tested"],st["unresolved"])


def bench(rounds=9):
    for names,laws,cap,limit in (("ABCD",OVERLAP,3,None),("ABC",RING,3,None),
                                 ("ABC",CHAIN,3,None),("ABC",RING,4,1)):
        times = {False:[],True:[]}
        _,expected,_ = solve_case(names,laws,False,cap,limit)
        solve_case(names,laws,True,cap,limit)
        for i in range(rounds):
            for on in (bool(i%2),not bool(i%2)):
                t,result,st = solve_case(names,laws,on,cap,limit)
                assert result==expected
                times[on].append(1000*t)
        old,new = map(median,times.values())
        print(names,laws[0],cap,limit,len(expected),f"{old:.4f} {new:.4f} ms {old/new:.2f}x")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bench",action="store_true")
    args = parser.parse_args()
    audit()
    if args.bench:
        bench()
