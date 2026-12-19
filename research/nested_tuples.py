"""Grow admissible prime tuples by adding one point at a time."""
from itertools import combinations
from math import comb

from analyze import fmt
from clock_bit import abstract
from natural_numbers import I, K, S, app
from prime_cover import small_primes
from sk_engine import reduce_both


def covers(k,d):
    # Translate a chosen minimum to 0. All coordinates are now even.
    width = d//2
    pool = {(1<<(width+1))-1}
    for p in small_primes(k)[1:]:
        holes = [sum(1<<i for i in range(r,width+1,p)) for r in range(1,p)]
        fresh = set()
        for old in pool:
            if any(old&m==0 for m in holes):
                fresh.add(old)
                continue
            for m in holes:
                out = old&~m
                if out.bit_count()>=k:
                    fresh.add(out)
        pool = fresh
        if not pool:
            break
    return sorted(v for v in pool if v.bit_count()>=k)


def points(v):
    return tuple(i*2 for i in range(v.bit_length()) if v>>i&1)


def admissible(xs):
    return all(len({x%p for x in xs})<p for p in small_primes(len(xs)))


def widths(top):
    ds = [0,0]
    for k in range(2,top+1):
        d = ds[-1]+2
        while not covers(k,d):
            d += 2
        ds.append(d)
    return ds


def optimum(xs,ds):
    # Minimum possible maximum excess among consecutive blocks.
    row = [0]*len(xs)
    for j in range(2,len(ds)):
        row = [max(xs[i+j-1]-xs[i]-ds[j],min(a,b))
               for i,(a,b) in enumerate(zip(row,row[1:]))]
    return min(row)


BAD = abstract("lrzyf","f")
ONE = abstract("lrzyf",("y","z"))
right = app("b","l","r","z",abstract("p",("y",("r","p"))),"f")
FORK = abstract("ablrzyf",app("a","l","r","z",abstract("p",("y",("l","p"))),right))


def tree(xs,ds,extra):
    # The input tree takes one argument, the still-unknown branching operator.
    def build(i,j):
        if xs[j]-xs[i]>ds[j-i+1]+extra:
            return K,BAD
        if i==j:
            return K,ONE
        return app(S,app(S,I,build(i,j-1)),build(i+1,j))
    return build(0,len(xs)-1)


def solve(t):
    out,cost = reduce_both(app(t,FORK,"keepLeft","keepRight","end","ok","fail"),2000000)
    if out=="fail":
        return None,cost
    head,path = out
    assert head=="ok"
    choices = []
    while path!="end":
        c,path = path
        assert c in ("keepLeft","keepRight")
        choices.append("L" if c=="keepLeft" else "R")
    return "".join(choices),cost


def growth(xs,path):
    lo,hi = 0,len(xs)-1
    removed = []
    for c in path:
        if c=="L":
            removed.append(xs[hi])
            hi -= 1
        else:
            removed.append(xs[lo])
            lo += 1
    assert lo==hi
    return (xs[lo],*reversed(removed))


# Each row checks every surviving final set, including mirror images.
CASES = ((5,12,0),(6,16,0),(7,20,0),(19,78,2),(20,82,2),(26,118,4),(27,124,4),(50,246,6))


def terms():
    ds = widths(7)
    cases = []
    for k in (5,6,7):
        for v in covers(k,ds[k]):
            cases.append(dict(xs=points(v)))
    return dict(cases=cases,ds=ds,fork=fmt(FORK).upper(),one=fmt(ONE).upper(),
                bad=fmt(BAD).upper(),identity=fmt(I).upper())


def controls(ds):
    for k in range(2,9):
        for d in range(ds[k]-2,ds[k]+5,2):
            expected = {(0,*tail) for tail in combinations(range(2,d+1,2),k-1)
                        if admissible((0,*tail))}
            actual = {(0,*tail) for v in covers(k,d)
                      for tail in combinations(points(v)[1:],k-1)}
            assert actual==expected
    # Independent recursion permitting arbitrary deletions, including interior points.
    from functools import cache

    @cache
    def free(xs):
        if len(xs)==1:
            return 0
        return max(xs[-1]-xs[0]-ds[len(xs)],
                   min(free(xs[:j]+xs[j+1:]) for j in range(len(xs))))

    for j in range(1,10):
        for xs in combinations(range(0,20,2),j):
            assert free(xs)==optimum(xs,ds[:j+1])


def main():
    ds = widths(50)
    print("minimum diameters",ds[1:])
    controls(ds)
    assert ds[50]==246
    for k in range(2,51):
        assert not covers(k,ds[k]-2)
        assert all(admissible(points(v)) and v.bit_count()==k for v in covers(k,ds[k]))
    for k,d,s in CASES:
        vs = covers(k,d)
        wins = right_only = steps = 0
        for v in vs:
            xs = points(v)
            assert len(xs)==k and admissible(xs)
            path,cost = solve(tree(xs,ds,s))
            steps += cost
            assert (path is not None)==(optimum(xs,ds[:k+1])<=s)
            right_only += all(x<=ds[j]+s for j,x in enumerate(xs,1))
            if path is not None:
                wins += 1
                seq = growth(xs,path)
                assert sorted(seq)==list(xs)
                assert all(max(seq[:j])-min(seq[:j])<=ds[j]+s for j in range(1,k+1))
                if wins==1:
                    print("one order",seq)
        print(k,d,s,len(vs),wins,right_only,steps)
        assert (wins>0)==(k in (5,6,19,26,50))
        assert (right_only>0)==(k in (5,19,26,50))
    print("raw candidates at diameter 246",comb(123,49))


if __name__=="__main__":
    main()
