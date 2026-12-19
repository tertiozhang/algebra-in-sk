"""Smallest sets of prime denominations preserving the last unreachable amount."""
from functools import reduce
from operator import and_, or_

from prime_cover import small_primes
from analyze import fmt
from clock_bit import abstract
from natural_numbers import K,I,NEXT,app,numeral
from number_steps import ZERO
from sk_engine import reduce_both

def window(p):
    assert p>=2 and p in small_primes(p)
    cap=5*p
    while True:
        primes = [q for q in small_primes(cap) if q>=p]
        reach = [False]*(cap+1)
        reach[0] = True
        for n in range(1,cap+1):
            reach[n] = any(reach[n-q] for q in primes if q<=n)
        f = max(i for i,z in enumerate(reach) if not z)
        if f+p<=cap:
            return f,[q for q in primes if q<=f+p]
        cap*=2

def covers(p):
    # Each bit means a denomination was used at least once. Bit 0 is mandatory.
    f,qs=window(p)
    rows = [set() for i in range(f+p+1)]
    rows[0].add(0)
    for i,q in enumerate(qs):
        for n in range(q,f+p+1):
            rows[n].update(mask | 1<<i for mask in rows[n-q])
    assert not rows[f]
    def prune(options):
        result=[]
        for m in sorted(set(options),key=lambda m:(m.bit_count(),m)):
            if not any(v&m==v for v in result):
                result.append(m)
        return tuple(result)
    return f,qs,[prune(m&~1 for m in row) for row in rows[f+1:]]

def solve(rows):
    seen=set()
    best=float('inf')
    wins=set()
    # Branch only on a representation of an as-yet uncovered amount.
    def visit(mask):
        nonlocal best,wins
        k=mask.bit_count()
        if k>best or mask in seen:
            return
        seen.add(mask)
        need=[]
        for row in rows:
            if any(not(v&~mask) for v in row):
                continue
            opts=[v&~mask for v in row if (v&~mask).bit_count()<=best-k]
            if not opts:return
            need.append(opts)
        if not need:
            if k<best:
                best=k
                wins=set()
            wins.add(mask)
            return
        options=min(need,key=lambda opts:(len(opts),-min(v.bit_count() for v in opts)))
        for v in sorted(options,key=lambda v:(v.bit_count(),v)):
            visit(mask|v)
    visit(1)
    return best,wins,len(seen)


def residual(p):
    f,q,rows=covers(p)
    force=reduce(or_,(reduce(and_,r) for r in rows),1)
    def names(m):
        return ["q"+str(v) for i,v in enumerate(q) if m>>i&1]
    todo=[(x,[names(v&~force) for v in r]) for x,r in enumerate(rows,f+1) if not any(v&~force==0 for v in r)]
    slots=sorted({v for _,r in todo for a in r for v in a},key=lambda x:int(x[1:]))
    return names(force),slots,todo


# Church booleans steer an omission-first search. Scott fuel only pays for inclusions.
T,F=K,ZERO
INC=abstract("uzv",("v","u"))
def push(b):
    return abstract("u",app("y",app("pair",b,"u")))

take=abstract("u",app("r",("p",T),"u",push(T),"z"))
branch=abstract("rpbyz",app("r",("p",F),"b",push(F),app("b","z",take)))
leaf=abstract("pbyz",app("p",("y","end"),"z"))
FIND=abstract(["pair","end","n","p","b","y","z"],app("n",branch,leaf,"p",app("b",INC,K),"y","z"))
SHOW=abstract(["yes","no","b","u"],app("b",("yes","u"),("no","u")))

def predicate(names,rows):
    def require(chosen,ok,fail):
        for name in reversed(chosen):
            ok=app(name,ok,fail)
        return ok
    out=T
    for options in reversed(rows):
        alt=F
        for chosen in reversed(options):
            alt=require(chosen,T,alt)
        out=app(alt,out,F)
    return abstract(names,out)

def solve_sk(names,rows,b):
    pred=predicate(names,rows)
    term=app(FIND,app(SHOW,"yes","no"),"end",numeral(len(names)),pred,numeral(b),I,"fail")
    out,steps=reduce_both(term,5_000_000)
    if out=="fail":return None,steps
    ans=[]
    for n in names:
        tag,out=out
        assert tag in ("yes","no")
        if tag=="yes":ans.append(n)
    assert out=="end"
    return ans,steps


def terms():
    cases=[]
    for p in (17,19,23,29):
        core,slots,todo=residual(p)
        f,_=window(p)
        cases.append(dict(p=p,f=f,core=[int(x[1:]) for x in core],
                          slots=[int(x[1:]) for x in slots],targets=[x for x,_ in todo],
                          pred=fmt(predicate(slots,[r for _,r in todo])).upper()))
    return dict(cases=cases,**{label:fmt(t).upper() for label,t in
                (("find",FIND),("show",SHOW),("one",I),("next",NEXT),("zero",ZERO))})


def check_set(f,coins):
    # Independent membership test, without any support lists.
    r={0}
    for n in range(1,f+min(coins)+1):
        if any(n-q in r for q in coins):
            r.add(n)
    assert f not in r
    return all(n in r for n in range(f+1,f+min(coins)+1))


def verify():
    primes=small_primes(83)
    for p,next_p in zip(primes,primes[1:]):
        f,q,rows=covers(p)
        assert f<window(next_p)[0]  # removing p rules out all subsets
        k,wins,n=solve(rows)
        def unpack(mask):
            return [v for i,v in enumerate(q) if mask>>i&1]
        assert all(check_set(f,unpack(w)) for w in wins)
        if p<=17:
            assert {m for m in range(1,1<<len(q),2) if m.bit_count()<=k
                    and check_set(f,unpack(m))}==wins
        if p in (17,19,23,29):
            core,slots,todo=residual(p)
            for b in range(k-len(core)+1):
                ans,steps=solve_sk(slots,[r for _,r in todo],b)
                if b<k-len(core):
                    assert ans is None
                else:
                    assert sum(1<<q.index(int(x[1:])) for x in core+ans) in wins
                    print("SK",p,ans,steps)
        print(p,f,len(q),k,len(wins),n)
        if p==79:
            assert (f,len(q),k,len(wins))==(253,46,16,357)
            assert unpack(reduce(and_,wins))==[79,83]
            assert all(check_set(f,q[:i]+q[i+1:]) for i in range(1,len(q)))
            cost,without,_=solve([tuple(m for m in row if not (m&2)) for row in rows])
            assert (cost,len(without))==(17,65)
            assert all(check_set(f,unpack(w)) for w in without)
            print("examples",unpack(min(wins)),unpack(min(without)))


if __name__ == "__main__":
    verify()
