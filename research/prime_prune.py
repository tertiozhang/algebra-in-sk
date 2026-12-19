"""SK search by monotone completion and exact negative query certificates."""
from itertools import combinations

from prime_coins import covers, solve
from prime_coins import (INC, K, I, T, F, app, numeral, abstract, SHOW, FIND,
                         predicate, residual, fmt, push, leaf)
from sk_engine import reduce_both

def pair(x,y):
    return abstract("h",app("h",x,y))

# For each suffix, keep both a probe applying all remaining yeses and a solver.
take=abstract("v",app("r",("p",T),"v",push(T),"z"))
fallback=app("b","z",take)
skip=app("r",("p",F),"b",push(F),fallback)
solve_one=abstract("pbyz",app("g",("p",F),skip,fallback))
layer=abstract("gr",pair(abstract("p",("g",("p",T))),solve_one))
step=abstract("u",("u",layer))
base=pair(I,leaf)
PRUNE=abstract(["pair","end","n","p","b","y","z"],app("n",step,base,F,"p",app("b",INC,K),"y","z"))


def run(op,pred,n,b):
    term=app(op,app(SHOW,"yes","no"),"end",numeral(n),pred,numeral(b),I,"fail")
    out,steps=reduce_both(term,5_000_000)
    if out=="fail":
        return None,steps
    ans=[]
    for i in range(n):
        tag,out=out
        assert tag in ("yes","no")
        if tag=="yes":
            ans.append(i)
    assert out=="end"
    return ans,steps


def minimal_masks(options):
    result=[]
    for m in sorted(set(options),key=lambda m:(m.bit_count(),m)):
        if not any(m&v==v for v in result):
            result.append(m)
    return result


def blockers(row):
    # A failure omits at least one coin from every support of this total.
    hits=[0]
    for option in row:
        hits=minimal_masks(h|bit for h in hits for bit in bits(option))
    return hits


def bits(mask):
    while mask:
        yield mask&-mask
        mask &= mask-1


def family(p):
    core,names,todo=residual(p)
    rows=[tuple(sum(1<<names.index(q) for q in s) for s in opts) for x,opts in todo]
    n=len(names)
    budget=solve(covers(p)[2])[0]-len(core)-1
    forbidden=minimal_masks(h for row in rows for h in blockers(row))
    bad=sorted(((1<<n)-1)^h for h in forbidden)
    goals=[sum(1<<i for i in xs) for xs in combinations(range(n),budget)]
    return names,rows,budget,bad,goals

def certificates(bad, goals):
    rows={sum(1<<i for i,m in enumerate(bad) if m&g==g):g for g in goals}
    assert 0 not in rows
    minimal=minimal_masks(rows)
    best=len(bad)+1
    opt=[]
    seen=set()
    def visit(m):
        nonlocal best,opt
        size=m.bit_count()
        if size>best or m in seen:
            return
        seen.add(m)
        r=next((r for r in minimal if not r&m),0)
        if not r:
            if size<best:
                best,opt=size,[]
            opt.append(m)
        while r:
            visit(m|(r&-r))
            r &= r-1
    visit(0)
    return [[m for i,m in enumerate(bad) if w>>i&1] for w in opt]

def packing(bad,goals):
    # A pair can share a negative answer exactly when their union can fail.
    traces={sum(1<<i for i,m in enumerate(bad) if g&m==g):g for g in goals}
    minimal=minimal_masks(traces)
    def rec(todo):
        if not todo:return []
        r,*rest=todo
        with_r=[traces[r]]+rec([t for t in rest if not t&r])
        if all(not t&r for t in rest):return with_r
        return max(with_r,rec(rest),key=len)
    return rec(minimal)


def compile_case(p):
    _,names,todo=residual(p)
    return predicate(names,[r for _,r in todo])


def query(pred,n,m):
    switches=[T if m>>i&1 else F for i in range(n)]
    tag,steps=reduce_both(app(pred,*switches,"ok","bad"))
    assert tag in ("ok","bad")
    return tag=="ok",steps


def terms():
    names,rows,b,bad,goals=family(29)
    blocks=[]
    todo=residual(29)[2]
    for m in certificates(bad,goals)[0]:
        x=next(x for (x,_),row in zip(todo,rows) if all(v&~m for v in row))
        blocks.append(dict(target=x,omit=[i for i in range(len(names)) if not m>>i&1]))
    return dict(prune=fmt(PRUNE).upper(),blocks=blocks)


def test_boolean():
    # All monotone functions with four inputs, as upward closures.
    n=4
    tables=set()
    for truth in range(1<<(1<<n)):
        if all(not truth>>m&1 or truth>>(m|1<<i)&1 for m in range(1<<n) for i in range(n)):
            tables.add(truth)
    assert len(tables)==168
    for truth in tables:
        names=list("abcd")
        minima=minimal_masks(m for m in range(1<<n) if truth>>m&1)
        pred=predicate(names,[[[names[i] for i in range(n) if m>>i&1] for m in minima]])
        order=sorted((m for m in range(1<<n) if truth>>m&1),
                     key=lambda m:tuple((m>>i)&1 for i in range(n)))
        for b in range(n+1):
            first=next((m for m in order if m.bit_count()<=b),None)
            expected=None if first is None else [i for i in range(n) if first>>i&1]
            assert run(PRUNE,pred,n,b)[0]==expected
    # Outside the contract, the all-yes suffix can erase a valid solution.
    negative=abstract("ab",app("b",F,T))
    assert run(FIND,negative,2,0)[0]==[]
    assert run(PRUNE,negative,2,0)[0] is None


def verify():
    test_boolean()
    for p,expected in zip((17,19,23,29,31,37,41),(1,1,2,5,10,9,8)):
        names,rows,b,bad,goals=family(p)
        def valid(m):
            return all(any(m&v==v for v in row) for row in rows)
        n=len(names)
        # Independent truth-table check of the incremental blockers.
        assert bad==[m for m in range(1<<n) if not valid(m) and
                     all(m>>i&1 or valid(m|1<<i) for i in range(n))]
        covers_found=certificates(bad,goals)
        packed=packing(bad,goals)
        assert len(covers_found[0])==expected
        assert len(packed)==expected-(p==37)
        assert all(valid(x|y) for x,y in combinations(packed,2))
        pred=compile_case(p)
        for cover in covers_found:
            assert all(any(g&m==g for m in cover) for g in goals)
        assert all(not query(pred,n,m)[0] for m in covers_found[0])
        print(p,b,len(goals),len(bad),expected,len(covers_found),len(packed))
        if p<=31:
            for budget in (b,b+1):
                old,c1=run(FIND,pred,n,budget)
                new,c2=run(PRUNE,pred,n,budget)
                assert old==new and (new is None)==(budget==b)
                if new is not None:
                    assert len(new)<=budget and valid(sum(1<<i for i in new))
                print("SK",p,budget,c1,c2)
    print(terms()["blocks"])


if __name__=="__main__":
    verify()
