"""Read the divisibility of two central binomials by applying digits to digits."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, isqrt

from analyze import fmt, parse
from clock_bit import abstract, app, leaves
from require_idempotence import demand
from sk_engine import reduce_both
from transfer.terms import forms, show, size


def column(r, p, d):
    # -1 is the absorbing rejection state. Other states are the even cells / 2.
    return tuple(k//2 if k < 2*r and k%2 == 0 else -1
                 for k in ((4*r*d+2*j)//p for j in range(r)))


def counts(r, p):
    if r < 1 or p < 4*r-1:
        raise ValueError("need r positive and p at least 4r-1")
    cuts = set()
    for k in range(1, 2*r):
        t = k*p % (4*r)
        if 1 <= t <= 2*r-2:
            cuts.add(((t+1)//2, k%2))
    return 2+len({j for j,_ in cuts}), 2+len(cuts)


def minimize(table, start, final):
    """Reachable deterministic states and refinement by all future words."""
    seen = {start}
    while True:
        more = seen.union(*(table[s] for s in seen))
        if seen == more:
            break
        seen = more
    labels = {s:int(s in final) for s in seen}
    while True:
        keys = {}
        new = {}
        for s in seen:
            sig = labels[s], tuple(labels[t] for t in table[s])
            new[s] = keys.setdefault(sig,len(keys))
        if len(keys) == len(set(labels.values())):
            return len(keys)
        labels = new


def machines(r, p):
    # Track the carry in multiplication by 2r independently of the cell proof.
    # A carry in either doubling ends a potentially successful run.
    low = {-1: [-1]*p}
    for j in range(2*r):
        low[j] = []
        for d in range(p):
            a,b = divmod(2*r*d+j,p)
            low[j].append(a if 2*d < p and 2*b < p else -1)
    for d in range(p):
        assert tuple(low[j][d] for j in range(r)) == column(r,p,d)
    live = frozenset(range(r))
    high = {}
    pending = [live]
    while pending:
        s = pending.pop()
        if s not in high:
            high[s] = [frozenset(j for j in live if low[j][d] in s) for d in range(p)]
            pending.extend(high[s])
    return minimize(low,0,live),minimize(high,live,{s for s in high if 0 in s})


def check_ranks(r, p):
    """Verify the fixed per-digit labelling for both exceptional residues."""
    m = 4*r
    plus = p%m==1
    q = (p+1)//m
    for j in range(r):
        labels = []
        for d in range(p):
            i = column(r,p,d)[j]
            if i < 0:
                continue
            label = d-q*(d//(2*q))
            labels.append(label)
            assert i==d//(2*q)
            k = label//q
            if plus and label%q==0 and k>j:
                k -= 1
            assert label+q*k==d
        assert labels==list(range(q*r+int(plus)))


def suffixes(bound):
    yield ()
    if bound:
        for a in forms(bound):
            for rest in suffixes(bound-size(a)):
                yield (a,)+rest


def synthesize():
    # Six distinct rows. Higher digits 0 and 5 use the same test.
    goals = ["xxxy","xyyy","yxxy","xxyy","yyxy","yyyy"]
    stats = Counter()

    @lru_cache(None)
    def probe(tag, args):
        t = app(tag,*args,"x","y")
        stats["calls"] += 1
        for answer in "xy":
            result = demand(t,answer,[32],{})
            if result is True:
                return answer
            if result is None:
                stats["unknown"] += 1
                return "?"
        return "-"

    def visit(tags, options):
        if len(tags) == 4:
            yield tags, [o[0] for o in options]
            return
        for tag in pool:
            if tag in tags:
                continue
            remaining = []
            for goal, opts in zip(goals, options):
                row = [args for args in opts if probe(tag,args)==goal[len(tags)]]
                if not row:
                    stats["unresolved_or_empty"] += 1
                    break
                remaining.append(row)
            else:
                yield from visit(tags+[tag],remaining)

    pool = forms(4)
    args = list(suffixes(5))
    tags, tests = next(visit([], [args]*len(goals)))
    return tags,tests[:5]+[tests[0],tests[5]],stats


def lower(t):
    return parse(show(t).lower())


def pack(tag, args):
    u = abstract("gvt",app("v",*map(lower,args)))
    return abstract("f",app("f",u,lower(tag)))


LINK = abstract("dfe",app("d","e",("f","d"),("s","k")))
DONE = "k","k"


@lru_cache(None)
def alphabet():
    tags,tests,_ = synthesize()
    return tuple(pack(tags[i//2],args) for i,args in enumerate(tests))


def code(p, d):
    if p==13:
        return min(6,d)
    if p==11:
        return 0 if d in (0,2,4) else 6
    raise ValueError(p)


def terms():
    def write(t):
        return fmt(t).upper()
    return dict(digits=list(map(write,alphabet())),link=write(LINK),done=write(DONE),
                codes={p:[code(p,d) for d in range(p)] for p in (11,13)})


def run(p, word):
    ds = alphabet()
    t = DONE
    for d in reversed(word):
        t = app(LINK,ds[code(p,d)],t)
    result, steps = reduce_both(app(t,ds[0],"ok","bad"),5000)
    assert result in ("ok","bad")
    return result=="ok",steps


def main():
    tags,tests,stats = synthesize()
    print("tags",list(map(show,tags)),stats)
    print("tests",[[show(t) for t in row] for row in tests])
    ds = alphabet()
    print("leaves",list(map(leaves,ds)),leaves(LINK))
    # Replay arbitrary branches. Include the rejected digit class as an input.
    for i,j in product(range(7),repeat=2):
        got,_ = reduce_both(app(ds[i],ds[j],"x","y"),5000)
        assert got==("x" if j<6 and column(3,13,i)[j//2]>=0 else "y")

    checks = ranks = 0
    for r in range(1,21):
        for p in range(4*r-1,200):
            if any(p%d==0 for d in range(2,isqrt(p)+1)):
                continue
            result = machines(r,p)
            assert result==counts(r,p)
            left,right = result
            a = pow(p,-1,4*r)
            assert 4*left-2*right-3==min(a,4*r-a)
            degrees = [sum(i>=0 for i in row) for row in
                       zip(*(column(r,p,d) for d in range(p)))]
            assert (len(set(degrees))==1)==(p%(4*r) in (1,4*r-1))
            if p%(4*r) in (1,4*r-1):
                check_ranks(r,p)
                ranks += 1
            if p%(4*r)==1:
                assert result==(r+1,2*r)
            if p%(4*r)==4*r-1:
                assert result==(2,2)
            if r==3 and p<=23:
                print("prime and sizes",p,result)
            checks += 1
    print("machines and rank maps",checks,ranks)

    for p in (11,13):
        largest = calls = 0
        good = Counter()
        for length in range(4):
            for word in product(range(p),repeat=length):
                n = sum(d*p**i for i,d in enumerate(word))
                # Legendre's sums, including every prime power.
                power = p
                order = 0
                while power<=12*n:
                    order += 12*n//power - 2*(6*n//power) + 2*n//power - 2*(n//power)
                    power *= p
                if length<=2:
                    assert (comb(12*n,6*n)*comb(2*n,n)%p==0)==(order>0)
                ok,cost = run(p,word)
                assert ok==(order==0)
                good[length] += int(ok)
                largest = max(largest,cost)
                calls += 1
        assert list(good.values())==[(3 if p==11 else 4)**i for i in range(4)]
        print("prime, words, max steps, accepted",p,calls,largest,list(good.values()))


if __name__=="__main__":
    main()
