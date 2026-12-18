"""Which counts of multiples are indispensable for a bag of positive integers?"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import comb, prod

from analyze import fmt
from clock_bit import abstract, leaves
from divisor_levels import SUB
from full_multiples import CMP, MAX
from natural_numbers import PLUS, app, numeral
from partitions import number
from prime_readings import factors
from sk_engine import reduce_both


def count(bag,d):
    return sum(x%d==0 for x in bag)


def needed(n,d):
    if min(n,d)<1:
        raise ValueError("positive bag size and divisor required")
    return d!=1 and len(blocks(d))<=n.bit_length()


@cache
def blocks(d):
    return tuple(p**k for p,k in factors(d))


def witness(d):
    """Divide by each selected prime ONCE to isolate a single missing question."""
    if d<=1:
        raise ValueError("bag size is given")
    ps = [p for p,k in factors(d)]
    sides = [],[]
    for r in range(len(ps)+1):
        for selected in combinations(ps,r):
            sides[r%2].append(d//prod(selected))
    return tuple(tuple(sorted(row)) for row in sides)


def interval(d,known):
    """Sharp range using only proper products of full prime-power blocks."""
    powers = blocks(d)
    if not powers:
        raise ValueError("the count at one is given")
    # cells[B] represents the constant term of the number of cards
    # which miss exactly the blocks in B. The unknown has sign (-1)^|B|.
    width = len(powers)
    cells = [0]+[known[d//prod(u for j,u in enumerate(powers) if b>>j&1)]
                 for b in range(1,1<<width)]
    for j in range(width):
        bit = 1<<j
        for b in range(1<<width):
            if b&bit:
                cells[b] -= cells[b^bit]
    return (max(-v for b,v in enumerate(cells) if not b.bit_count()%2),
            min(v for b,v in enumerate(cells) if b.bit_count()%2))


def recover(n,height,reports):
    if min(n,height)<1:
        raise ValueError("positive size and height required")
    if set(reports)!={d for d in range(2,height+1) if needed(n,d)}:
        raise ValueError("unexpected question set")
    full = {1:n,**reports}
    for d in range(2,height+1):
        if d not in full:
            lo,hi = interval(d,full)
            if lo!=hi:
                raise ValueError("inconsistent reports")
            full[d] = lo
    copies = {}
    for d in range(height,0,-1):
        t = full[d]-sum(copies[j] for j in range(2*d,height+1,d))
        if type(t) is not int or t<0:
            raise ValueError("inconsistent reports")
        copies[d] = t
    return tuple(d for d in range(1,height+1) for _ in range(copies[d]))


# a,b,c count single events. u,v,w count ab,bc,ca respectively.
MIN = abstract("xy",app(CMP,"x","y","x","x","y"))
DIFFS = (app(SUB,"a","u"),app(SUB,"b","v"),app(SUB,"c","w"))
bounds = [app(SUB,p,d) for p,d in zip("wuv",DIFFS)]
LOW = abstract("abcuvw",app(MAX,bounds[0],app(MAX,bounds[1],bounds[2])))
other = app(SUB,"n",app(PLUS,DIFFS[0],app(PLUS,*DIFFS[1:])))
HIGH = abstract("nabcuvw",app(MIN,app(MIN,"u","v"),app(MIN,"w",other)))


def run(t,values):
    out,cost = reduce_both(app(t,*(numeral(x) for x in values),"f","x"),2000000)
    return number(out),cost


def terms():
    return {"low":fmt(LOW).upper(),"high":fmt(HIGH).upper()}


def check_sk():
    observations = defaultdict(set)
    for n in range(1,5):
        for bag in combinations_with_replacement((1,2,3,5,6,10,15,30),n):
            key = (n,)+tuple(count(bag,d) for d in (2,3,5,6,15,10))
            observations[key].add(count(bag,30))
    peak = 0
    for key,actual in observations.items():
        lo,s = run(LOW,key[1:])
        hi,t = run(HIGH,key)
        peak = max(peak,s,t)
        assert set(range(lo,hi+1))==actual,(key,lo,hi,actual)
        if lo!=hi:
            print("ambiguous",key,lo,hi)
    print(len(observations),"observations, peak",peak,"leaves",leaves(LOW),leaves(HIGH))


def histogram(n,height,d):
    """Number of different answer sheets with each possible fiber size."""
    m = 2**(len(blocks(d))-1)

    def bags(j):
        r = n-j*m
        return comb(height+r-1,r) if r>=0 else 0

    return Counter({k:bags(k-1)-2*bags(k)+bags(k+1) for k in range(1,2+n//m)})


def exhaustive(height,n,omit):
    answers = {d:Counter() for d in omit}
    questions = [d for d in range(2,height+1) if needed(n,d)]
    total = 0
    for bag in combinations_with_replacement(range(1,height+1),n):
        raw = tuple(count(bag,d) for d in range(2,height+1))
        assert bag==recover(n,height,{d:raw[d-2] for d in questions})
        for d in omit:
            answers[d][raw[:d-2]+raw[d-1:]] += 1
        total += 1
    for d,rows in answers.items():
        results = Counter(rows.values())
        assert results==histogram(n,height,d),(height,n,d,results)
        assert (max(results)>1)==needed(n,d)
    print(height,n,total,"bags",len(questions),"questions",len(omit),"omissions")


def audit():
    for d in range(2,241):
        a,b = witness(d)
        assert len(a)==len(b)==2**(len(blocks(d))-1)
        assert all(count(a,q)-count(b,q)==(q==d) for q in range(1,d+1))
    for n in range(1,7):
        exhaustive(12,n,range(2,13))
    for n in (3,4):
        exhaustive(30,n,(30,))
    # Multiple omitted counts can depend on earlier reconstructed counts.
    from random import Random
    rng = Random(20261218)
    for n in (1,2,3,4,5,7):
        for _ in range(20):
            bag = tuple(sorted([210]+rng.choices(range(1,241),k=n-1)))
            reports = {d:count(bag,d) for d in range(2,241) if needed(n,d)}
            assert recover(n,240,reports)==bag
    assert histogram(4,30,30)==Counter({1:40918,2:1})
    a,b = witness(30)
    assert (a,b)==((2,3,5,30),(1,6,10,15))
    for n,h,reports in ((1,2,{}),(1,2,{2:2}),(1,3,{2:1,3:1})):
        try:
            recover(n,h,reports)
        except ValueError:
            continue
        raise AssertionError("bad reports accepted")


if __name__=="__main__":
    check_sk()
    audit()
