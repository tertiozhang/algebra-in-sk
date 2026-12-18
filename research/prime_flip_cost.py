"""A longer SK switch avoids repeated evaluation of an exponent's parity."""
from itertools import product
from statistics import median
from time import perf_counter_ns

from clock_bit import leaves
from natural_numbers import I,K,S,app
from prime_branches import FLIP, RIGHT, blocked, trees, search as shortest
from prime_memory import ACTIONS, READ, SLOTS, STATES, consume, multiply, pack
from sk_engine import BudgetExhausted, reduce_both


LINEAR = app(S, app(S,S,(K,(K,K))), (K,RIGHT))
FAST = {p:multiply(p,LINEAR) for p in ACTIONS}


def term(f,e):
    t = K
    for _ in range(e):
        t = f,t
    return app(t,"left","right")


def measure(f,e):
    return reduce_both(term(f,e),12_000_000)


def standard(e):
    m = e//2
    return 22*(1<<m)-16 if e%2 else 11*(1<<m)-10


def inner(e):
    # This is a different legal order on the very same term.
    t,steps = K,0
    for _ in range(e):
        t,cost = reduce_both((FLIP,t))
        steps += cost
    answer,cost = reduce_both(app(t,"left","right"))
    return answer,steps+cost


def search(size):
    """Only rank candidates whose two literal laws and timing test all finish."""
    successful = []
    unresolved = []
    raw = 0
    for i in range(1,size):
        for f in product(trees(i),trees(size-i)):
            raw += 1
            if blocked(f):
                continue
            try:
                if reduce_both((f,K),64)[0]!=RIGHT or reduce_both((f,RIGHT),64)[0]!=K:
                    continue
                label,cost = reduce_both(term(f,12),1_000_000)
                assert label == "left"
                successful.append((cost,f))
            except BudgetExhausted:
                unresolved.append(f)
    best = min(successful,key=lambda item:item[0])
    print(size,raw,len(successful),len(unresolved),"best verified cost at 12",best[0])
    return successful,unresolved


def certify():
    # The score bound is part of the question. No inference about eventual
    # termination or literal laws follows from exceeding that bound.
    assert shortest() == (20134,933)
    verified = [(standard(12),FLIP)]
    unresolved = []
    for size in (8,9):
        rows,pending = search(size)
        verified.extend(rows)
        unresolved.extend(pending)
    cap = min(c for c,f in verified)
    assert [(c,f) for c,f in verified if c==cap] == [(73,LINEAR)]
    over = wrong = 0
    for f in unresolved:
        try:
            answer,cost = reduce_both(term(f,12),cap)
        except BudgetExhausted:
            over += 1
            continue
        assert answer!="left", ("unresolved contender",f,cost)
        wrong += 1
    print("unresolved in initial scan",len(unresolved),"over score limit",over,
          "wrong output",wrong)
    return cap


def reader(actions,e):
    return app(READ, consume([2]+[3]*e,actions=actions), *SLOTS)


def benchmark():
    # Identical inputs, tree strategies and checks. Exclude term construction.
    for name,actions in (("short",ACTIONS),("linear",FAST)):
        t = reader(actions,34)
        answer,expected = reduce_both(t,4_000_000)
        assert answer == "q3"
        samples = []
        for _ in range(9):
            begin = perf_counter_ns()
            result = reduce_both(t,4_000_000)
            samples.append(perf_counter_ns()-begin)
            assert result == (answer,expected)
        print(name, expected, "contractions, median",median(samples)/1000,"us")


def audit():
    assert leaves(LINEAR)==9
    for f in (FLIP,LINEAR):
        assert reduce_both((f,K))[0] == RIGHT and reduce_both((f,RIGHT))[0] == K
    assert reduce_both((LINEAR,I))[0] == I
    assert reduce_both((FLIP,I))[0] == app(S,I,K)
    for e in range(21):
        goal = "right" if e%2 else "left"
        assert measure(FLIP,e) == (goal,standard(e))
        assert measure(LINEAR,e) == (goal,1+6*e)
        assert inner(e) == (goal,11*(e//2)+(6 if e%2 else 1))
        slow = reduce_both(reader(ACTIONS,e))
        fast = reduce_both(reader(FAST,e))
        assert fast[0] == slow[0] == ("q7" if e%2 else "q3")
    for state in STATES:
        for p in ACTIONS:
            a = reduce_both(app(ACTIONS[p],pack(state),"tag"))[0]
            b = reduce_both(app(FAST[p],pack(state),"tag"))[0]
            assert a == b
    print("192 transition checks, both normal forms, costs at 0..20")
    print("20 flips",standard(20),measure(LINEAR,20)[1],inner(20)[1])


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--search",action="store_true")
    parser.add_argument("--benchmark",action="store_true")
    args = parser.parse_args()
    audit()
    if args.search:
        certify()
    if args.benchmark:
        benchmark()
