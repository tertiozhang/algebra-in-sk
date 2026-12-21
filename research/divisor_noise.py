"""Identify one of 81 divisor operations despite one arbitrary wrong reply."""
from functools import cache
from itertools import combinations
from clock_bit import abstract
from paradox import app,T,F
from sk_engine import reduce_both


def operations(n=5):
    mask=(1<<n)-1
    xs=[sum(1<<j for j in range(mask+1) if j>>i&1) for i in range(n)]
    cost=dict.fromkeys(xs,0)
    M=abstract("xyz",app("x",app("y","y","z"),app("y","z","y")))
    code={x:i for i,x in enumerate(xs)}
    while True:
        old=cost.copy()
        for a,b,c in combinations(old,3):
            f=(a&b)|(b&c)|(a&c)
            w=1+old[a]+old[b]+old[c]
            if w<cost.get(f,999):
                cost[f]=w
                code[f]=tuple(code[i] for i in (a,b,c))
        if cost==old:break
    return M,code


M,code=operations()
def query(t,j):
    if isinstance(t,int):return T if j>>t&1 else F
    return app(M,*(query(z,j) for z in t))

ring=[((1<<i)|(1<<((i+1)%5)), (1<<((i+2)%5))|(1<<((i+4)%5))) for i in range(5)]


def plan(ask):
    for turn,(a,b) in enumerate(ring,1):
        x,y=ask(a,b)
        if x or y:break
    else:return
    w=a if x else b
    i,j=[1<<u for u in range(5) if w>>u&1]
    if turn==1:
        rest=[1<<u for u in range(5) if not w>>u&1]
        I=J=True
        for u,v in zip(rest,rest[1:]+rest[:1]):
            x,y=ask(i|u,j|v)
            I&=x; J&=y
        if I or J:ask(i,j)
    elif turn==2:
        prev=ring[0][0]|ring[0][1]
        if w&prev==w:
            for a,b in ring[turn:]:ask(a,b)
            return
        if i&prev:i,j=j,i
        assert not i&prev
        earlier=next(z for z in ring[0] if z&j)
        u=earlier^j
        v,w=[1<<k for k in range(5) if not (i|j|u)>>k&1]
        ask(i|v,j|w);ask(i|w,j|v);ask(i,i|u)
    else:
        for a,b in ring[turn:]:ask(a,b)
    return


# A reply is a selector on three continuations. Agreement retains credit.
REPLY = [abstract("xyz",i) for i in "xyz"]
rows = [app("b",*(app("keep",REPLY[i]) if i==j else "retry" for j in range(3)))
        for i in range(3)]
PAIR = abstract(("a","b","keep","retry"),app("a",*rows))
KEEP = abstract("x",app("x","k0","k1","k2"))
READ = abstract("x",app("x","r0","r1","r2"))


def thresholds(a,b):
    assert a&b in (0,a)
    return (b if a&b else 31^b),a


def expected(f,a,b):
    low,high = thresholds(a,b)
    return ((f>>low)&1)+((f>>high)&1)


@cache
def raw(f,a,b):
    lo,hi = thresholds(a,b)
    t = code[f]
    # Both threshold tests stay inside this unreduced expression.
    return app(query(t,lo),app(query(t,hi),REPLY[2],REPLY[1]),REPLY[0])


def run(f,bad,offset):
    trace = []
    clean = []
    peak = 0
    credit = True

    def ask(a,b):
        nonlocal peak,credit
        truth = expected(f,a,b)
        def receive():
            if len(trace)==bad:
                answer = (truth+offset)%3
                term = REPLY[answer]
            else:
                answer = truth
                term = raw(f,a,b)
            trace.append((a,b,answer))
            return term

        if credit:
            term = app(PAIR,receive(),receive(),KEEP,"retry")
            answer,steps = reduce_both(term)
            peak = max(peak,steps)
            if answer=="retry":
                credit = False
                answer,steps = reduce_both((READ,receive()))
                peak = max(peak,steps)
        else:
            answer,steps = reduce_both((READ,receive()))
            peak = max(peak,steps)
        assert answer==("k" if credit else "r")+str(truth)
        e = int(answer[1])
        clean.append(e)
        return e==2,(e>=1 if a&b else e==0)

    plan(ask)
    assert credit==(bad is None)
    return tuple(clean),trace,peak


def fixed(t):
    singles = [1<<i for i in range(5)]
    slots = singles*(2*t+1)
    slots.append(1)
    return ring*(2*t+1)+list(zip(slots[::2],slots[1::2]))


def check():
    assert len(code)==81
    for t in range(4):
        schedule = fixed(t)
        words = [[expected(f,*q) for q in schedule] for f in code]
        assert len(schedule)==(15*(2*t+1)+1)//2
        assert min(sum(x!=y for x,y in zip(a,b)) for a,b in combinations(words,2))==2*t+1
    book = {}
    runs = calls = peak = worst = 0
    for f in code:
        path,trace,cost = run(f,None,0)
        assert path not in book
        book[path] = f
        trials = [(path,trace,cost)]
        # Until the first corruption, the clean execution determines every call.
        trials.extend(run(f,i,j) for i in range(len(trace)) for j in (1,2))
        for result,noisy,cost in trials:
            assert result==path
            # Independent decoder allowing a mismatch anywhere, using actual calls.
            survivors = [g for g in code if sum(expected(g,a,b)!=e for a,b,e in noisy)<=1]
            assert survivors==[f]
            runs += 1
            calls += len(noisy)
            worst = max(worst,len(noisy))
            peak = max(peak,cost)
    assert worst==11
    print("runs, calls, worst, peak per reduction",runs,calls,worst,peak)


if __name__=="__main__":
    check()
