"""Cross-check the C library against Python, including exact fuel boundaries."""
import random
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "research"))

from check_synthesis import nf
from clock_bit import abstract, normal
from cyclic_plane import READ, machine, tag
from natural_numbers import B, I, K, S, TIMES, app, numeral
from number_division import DIV
from sk_engine import BudgetExhausted, _deep_reference, native, reduce_both, reference
from transfer.terms import observe


def terms(symbols,limit):
    levels = [[], list(symbols)]
    for n in range(2,limit+1):
        levels.append([(a,b) for i in range(1,n) for a in levels[i] for b in levels[n-i]])
    for row in levels:
        yield from row


def outcome(f,t,budget):
    try:
        return f(t,budget)
    except BudgetExhausted as e:
        assert e.budget == budget
        return None


def cross13():
    c = machine(13,(0,1,3,9))["cross"]
    return app(c,app(c,tag(2),tag(5)),app(c,tag(2),tag(6)),READ,"nil")


def down(a,b):
    f = abstract("dx",app(TIMES,"d",app(DIV,"x","d",K)))
    op = app(B,(f,numeral(a)),(f,numeral(b)))
    return app(numeral(3),op,numeral(11),"f","x")


# Rebuild one entire term per observation and take ordinary tree steps.
# At a neutral/partial head the head observer stops without entering arguments.
def oracle(t, limit=64):
    from transfer.terms import BOOL, step
    from check_synthesis import upper

    label = ""
    cost = 0
    for a,b in BOOL:
        v = app(upper(t),a,b,"L","R")
        for n in range(limit+1):
            if v in ("L","R"):
                label += "1" if v=="L" else "0"
                break
            head,arity = v,0
            while isinstance(head,tuple):
                head = head[0]
                arity += 1
            if head not in ("S","K") or arity < (3 if head=="S" else 2):
                return "-",cost
            if n==limit:
                return "?",cost
            v = step(v)
            cost += 1
    return label,cost

def check_tables(use_metal=False):
    from sk_engine import boolean_tables
    candidates = list(terms("sk",8))
    # A deep spine overflows Metal's small private stack and reruns on CPU.
    large = K
    for _ in range(80):
        large = large,K
    candidates.append(large)
    want = [oracle(t) for t in candidates]
    assert boolean_tables(candidates,workers=1)==want
    assert boolean_tables(candidates,workers=6)==want
    assert boolean_tables([])==[]
    try:
        boolean_tables(["S"])
    except ValueError:
        pass
    else:
        raise AssertionError("Unexpected open term")
    if use_metal:
        assert boolean_tables(candidates,metal=True)==want
    print(len(want),"ordered table labels and costs, Metal =",use_metal)


def main():
    assert native is not None
    check_tables("--metal" in sys.argv)
    for symbols,limit,total,expected in [("sk",8,129958,76),("skx",6,34491,0)]:
        count = unknown = 0
        for t in terms(symbols,limit):
            a = outcome(reference,t,64)
            assert outcome(reduce_both,t,64) == a, t
            assert outcome(_deep_reference,t,64) == a, t
            if a is None:
                unknown += 1
            count += 1
        assert (count,unknown) == (total,expected)
        print(symbols,count,"terms,",unknown,"unknown")
    rng = random.Random(71523)
    pool = [S,K,I,"x","S","K","L","R","leaf",app(S,I,I)]
    for _ in range(4000):
        t = rng.choice(pool)
        for _ in range(rng.randrange(2,19)):
            u = rng.choice(pool)
            t = (t,u) if rng.randrange(3) else (u,t)
        fuel = rng.randrange(128)
        expected = outcome(reference,t,fuel)
        assert outcome(reduce_both,t,fuel) == outcome(_deep_reference,t,fuel) == expected, (t,fuel)

    assert reduce_both((K,I),0) == ((K,I),0)
    assert reduce_both(app(S,K,"x","z"),2) == ("z",2)
    assert outcome(reduce_both,app(S,K,"x","z"),1) is None
    assert observe("X","K","K",64) == "-"
    assert reduce_both(app("K","S","s"),0) == (app("K","S","s"),0)
    # I x occurs twice in the result and must cost two steps each time.
    assert reduce_both(app(S,"a","b",(I,"x")),5) == (app("a","x",("b","x")),5)
    omega = app(S,I,I)
    assert outcome(reduce_both,(omega,omega),10000) is None
    assert reduce_both(app(K,K,(omega,omega)),1) == (K,1)
    assert reduce_both(app(K,K,numeral(15000)),1) == (K,1)
    spine = "y"
    for _ in range(20000):
        spine = "f",spine
    v,n = reduce_both(spine,0)
    assert n == 0
    for _ in range(20000):
        assert v[0]=="f"
        v=v[1]
    assert v=="y"
    for obj in [None, 1, (), (K,), (K,S,K), [S,K]]:
        try:
            reduce_both(obj)
        except TypeError:
            continue
        raise AssertionError(obj)
    t = "K"
    for _ in range(100):
        t = ("K",t),"K"
    assert nf(t) == "K"
    t = K
    for _ in range(500):
        t = (K,K),t
    assert normal(t) == K
    assert reduce_both(cross13()) == ((("pair",("f",("f","x"))),"nil"),117042)
    for a,b,steps in [(3,4,916586),(4,3,1002421)]:
        t = down(a,b)
        assert outcome(reduce_both,t,500000) is None
        assert outcome(reduce_both,t,steps-1) is None
        assert reduce_both(t,steps) == ("x",steps)
    print("Random, shared, deep, malformed and million-step cases passed")


if __name__ == "__main__":
    main()
