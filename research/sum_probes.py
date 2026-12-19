"""Recover a residue by asking how many copies of a prime enter a sum."""
import argparse
from functools import lru_cache
from itertools import combinations, product

from analyze import fmt
from clock_bit import abstract
from euclid import decode
from natural_numbers import B, I, K, PLUS, app, numeral
from number_choice import V6, choose
from number_division import DIV
from number_steps import P, ZERO
from sk_engine import BudgetExhausted, reduce_both


# Return p^r for a first nonzero remainder at depth r, or zero at the cap.
digit = abstract("qd",app("d",(K,I),app(B,"p",("g","q"))))
lift = abstract("gn",app(DIV,"n","p",digit))
STRIDE = abstract("ph",app("h",lift,(K,ZERO)))
ASK = abstract("phxz",app(STRIDE,"p","h",app(PLUS,"x","z")))
JUMP = abstract("fz",app(PLUS,"z",("f","z")))
FIND = abstract("phf",app(B,"h",(P,"p"),(JUMP,"f"),ZERO))


# A separate closed SK term evaluates the optimum, for 1 <= r <= h.
def mul(x,y):
    return app(B,x,y)


def minus(x,y):
    return app(y,P,x)


d = (P,"p")
short = minus("r","j")
paired = choose(V6,"j",short,"j","j",short)
whole = mul(d,app(PLUS,"r",mul(d,"j")))
saving = mul((P,d),paired)
bill = abstract("ij",mul(((P,"i"),"p"),minus(whole,saving)))
COST = abstract("phr",app(DIV,"h","r",bill))


def optimum(p,k,r):
    if min(p-1,k,r)<1:
        raise ValueError("base >= 2, positive precision and batch count")
    r = min(r,k)
    h,s = divmod(k,r)
    return p**(h-1)*((p-1)*(r+(p-1)*s)-(p-2)*min(s,r-s))


@lru_cache(maxsize=None)
def plan(shape,rounds):
    """Worst total number, first digit with omissions (zero based), omitted count."""
    if not shape:
        return 0,None,None
    if shape[0]==1:
        cost,j,t = plan(shape[1:],rounds)
        return cost,None if j is None else j+1,t
    if rounds==0:
        return float("inf"),None,None
    options = []
    width = 1
    for j,b in enumerate(shape):
        for t in range(1,b):
            later = plan((t,*shape[j+1:]),rounds-1)[0]
            options.append((width*(b-t)+later,j,t))
        width *= b
    return min(options)


def questions(p,choices,rounds):
    shape = tuple(map(len,choices))
    active = [i for i,b in enumerate(shape) if b>1]
    if not active:
        return []
    first = active[0]
    _,j,t = plan(shape[first:],rounds)
    j += first
    pool = [*choices[:j],choices[j][:-t],*((row[0],) for row in choices[j+1:])]
    return sorted(sum(x*p**i for i,x in enumerate(v)) for v in product(*pool))


def code(p,k,n):
    for i in range(k):
        if n%p:
            return p**i
        n //= p
    return 0


def play(p,k,rounds,ask,unit=False):
    # Retain just the prefix through the partially covered level.
    choices = [tuple(range(p)) for _ in range(k)]
    if unit:
        choices[0] = choices[0][1:]
    log = []
    while any(len(row)>1 for row in choices):
        assert rounds
        queries = questions(p,choices,rounds)
        replies = [ask(z) for z in queries]
        log.append((queries,replies))
        if 0 in replies:
            return queries[replies.index(0)],log
        _,j,t = plan(tuple(map(len,choices)),rounds)
        best = queries[replies.index(max(replies))]
        for i in range(j):
            choices[i] = (best//p**i%p,)
        if max(replies)==p**j:
            choices[j] = choices[j][-t:]
        else:
            choices[j] = (best//p**j%p,)
        rounds -= 1
    return sum(row[0]*p**i for i,row in enumerate(choices)),log


CASES = ((2,3),(2,4),(2,5),(3,2),(3,3),(5,2))


def terms():
    data = {name:fmt(t).upper() for name,t in (("ask",ASK),("jump",JUMP),("find",FIND),("cost",COST))}
    data["cases"] = [dict(p=p,k=k,first=questions(p,[tuple(range(p))]*k,2),
                          costs=[plan((p,)*k,r)[0] for r in (1,2,k)]) for p,k in CASES]
    return data


def read(t,budget=2000000):
    out,cost = reduce_both(app(t,"f","x"),budget)
    return decode(out),cost


def oracle(p,k,x):
    return app(ASK,*map(numeral,(p,k,x)))


def recover(p,k,x,budget=2000000):
    return read(app(FIND,numeral(p),numeral(k),oracle(p,k,x)),budget)

def brute(p,k,unit=False):
    """Independent control. Search arbitrary sets of probes and every reply class."""
    domain = tuple(range(1,p**k+1))
    menus = tuple(z for z in range(p**k) if not unit or z%p)
    table = {x:{z:code(p,k,x+z) for z in menus} for x in domain if not unit or x%p}

    @lru_cache(maxsize=None)
    def solve(pool,r):
        if len(pool)<=1:
            return 0
        if not r:
            return float("inf")
        best = len(pool)  # Querying all but one complement always suffices.
        for n in range(1,len(pool)):
            if n>=best:
                break
            for batch in combinations(menus,n):
                groups = {}
                for x in pool:
                    key = tuple(table[x][z] for z in batch)
                    groups.setdefault(key,[]).append(x)
                if len(groups)>1:
                    best = min(best,n+max(solve(tuple(g),r-1) for g in groups.values()))
        return best
    return [solve(tuple(table),r) for r in range(1,k+1)]


def check_potential(p,h):
    # One edge can end partway through a digit. Counts a,b record
    # remaining children at its two ends. Include idle edges.
    scale = p**(h-1)
    for a,b in product(range(1,p),repeat=2):
        for gap in range(h+4):
            if gap==0 and b>a:
                continue
            fee = a-b if gap==0 else a*p**(gap-1)*(p-b)
            first = (p-1)+(gap-h)*(p*p-3*p+3)
            second = p*(p-1)+(gap-h-1)*(p*p-p-1)
            assert fee>=scale*(first+(p-1)*(a-b))
            assert fee>=scale*(second+p*(a-b))


def check_dialogues(p,k,unit,sk):
    size = p**k
    shape = (p-int(unit),)+(p,)*(k-1)
    worst = [0]*k
    for x in range(1,size+1):
        if unit and x%p==0:
            continue
        f = oracle(p,k,x)

        @lru_cache(maxsize=None)
        def ask(z):
            step = code(p,k,x+z)
            if sk:
                assert read((f,numeral(z)))[0]==step
            return step

        for r in range(1,k+1):
            w,log = play(p,k,r,ask,unit)
            assert w==size-x and len(log)<=r
            worst[r-1] = max(worst[r-1],sum(len(q) for q,_ in log))
        start = int(unit)
        w = start
        for _ in range(k*(p-1)-start):
            w += ask(w)
        assert w==size-x
        if sk and not unit:
            assert recover(p,k,x)[0]==w
    assert worst==[plan(shape,r)[0] for r in range(1,k+1)]
    if size<=9:
        assert worst==brute(p,k,unit)
    if not unit:
        for r,fee in enumerate(worst,1):
            term = app(COST,*map(numeral,(p,k,r)))
            assert read(term)[0]==fee==optimum(p,k,r)
    return worst


def main(full):
    for p in range(2,13 if full else 6):
        for k in range(1,21 if full else 9):
            check_potential(p,k)
            for r in range(1,k+1):
                assert optimum(p,k,r)==plan((p,)*k,r)[0]
    try:
        recover(3,3,10,1)
    except BudgetExhausted:
        pass
    else:
        raise AssertionError("unfinished reduction is unknown")
    for p,k in ((2,1),(3,1),*CASES):
        use_sk = full or p**k<=9
        counts = check_dialogues(p,k,False,use_sk)
        units = check_dialogues(p,k,True,use_sk)
        print(p,k,counts,"units",units)
    assert play(3,3,2,lambda z:code(3,3,10+z))==(
        17,[([0,1,2],[1,1,3]),([5,8,14,17],[3,9,3,0])])
    for p in (2,3,5,7):
        for x,y in product(range(1,25),repeat=2):
            # Multiplying both inputs by p shifts each visible level by one.
            for k in range(1,5):
                assert code(p,k+1,p*x+p*y)==p*code(p,k,x+y)
    assert recover(3,3,10)[0]==recover(3,3,37)[0]==17
    assert [read((oracle(3,3,x),numeral(1)))[0] for x in (2,8,26)]==[3,9,0]


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    main(parser.parse_args().full)
