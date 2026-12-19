"""Find a single comparison proving a strict-average height bound."""
import argparse
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd

from analyze import fmt
from clock_bit import abstract
from deep_cuts import feasible, least, rules
from natural_numbers import app, K, numeral
from number_choice import choose, V6
from number_steps import ZERO
from sk_engine import BudgetExhausted, reduce_both
from strict_means import columns, eliminate, run, validate


def pick(x,y,l,e,g):
    return choose(V6,x,y,l,e,g)


# One open comparison and two closed boundary tests.
LE = pick("e","f",K,K,ZERO)
GE = pick("c","d",ZERO,LE,LE)
FILTER = abstract("abcdef",pick("a","b",ZERO,ZERO,GE))


def inverse(matrix):
    n = len(matrix)
    a = [list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(matrix)]
    for i in range(n):
        p = next((j for j in range(i,n) if a[j][i]),None)
        if p is None:
            return None
        a[p],a[i] = a[i],a[p]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in range(n):
            if i!=j and a[j][i]:
                a[j] = [x-a[j][i]*y for x,y in zip(a[j],a[i])]
    return [row[n:] for row in a]


def probes(rows,height):
    """Return least point and n cap contacts, or None if already proved."""
    validate(2,rows)
    if any(len(group)!=1 for group in rows) or eliminate(rows)[0]:
        raise ValueError("need one rule per head and no closed trap")
    if type(height) is not int or height<1:
        raise ValueError("expected a positive integer bound")
    n = len(rows)
    r = inverse([columns(2,n,i,row) for i,(row,) in enumerate(rows,1)])
    low = tuple(map(sum,r))
    if max(low)>=height:
        return None
    cap = []
    for i,col in enumerate(zip(*r)):
        assert col[i]==max(col)>0 and min(col)>=0
        t = min((height-x)/c for x,c in zip(low,col) if c)
        cap.append(tuple(x+t*c for x,c in zip(low,col)))
    return low,cap


def pack(a,b):
    x,y = a.numerator*b.denominator,b.numerator*a.denominator
    g = gcd(x,y) or 1
    return (x//g,y//g)


def questions(low,cap):
    for i,j in permutations(range(len(low)),2):
        u,v = int(low[i]),int(low[j])
        a = pack(low[i]-u,low[j]-v)
        b = pack(cap[j][i]-u,cap[j][j]-v)
        c = pack(cap[i][i]-u,1+cap[i][j]-v)
        yield i,j,u-v,a+b+c


@lru_cache(maxsize=8192)
def test(args,budget=2000000):
    t = app(FILTER,*map(numeral,args),"yes","no")
    answer,_ = reduce_both(t,budget)
    assert answer in ("yes","no")
    return answer=="yes"


def search(rows,height,budget=2000000):
    graph = probes(rows,height)
    if graph is None:
        return None
    return [(i,j,q) for i,j,q,args in questions(*graph) if test(args,budget)]


def terms():
    examples = []
    for m in (2,3,4):
        height = max(least(m))
        data = list(questions(*probes(rules(m),height)))
        examples.append(dict(m=m,height=height,questions=data))
    return {"filter":fmt(FILTER).upper(),"examples":examples,"five":five_tests()}

def witnesses(m):
    """Half-grid tests, one integral contact and a quarter-grid test."""
    w = list(least(m))
    p = w.copy()
    p[0] -= F(1,2)
    p[-1] -= F(1,2)
    yield p
    for i in range(1,m):
        for j,delta in [(i,-1),(i+m,1)]:
            v = p.copy()
            v[j] += F(delta,2)
            yield v
    v = w.copy()
    v[0] -= 1
    v[-1] -= 1
    for i in range(1,m+1):
        v[i] -= F(1,2)
    yield v
    yield w
    v = w.copy()
    v[0] -= F(3,4)
    v[-1] -= F(1,4)
    for i in range(1,m):
        v[i] -= F(1,2)
    yield v


def candidates(rows,height,points):
    """Solve for all integral affine forms meeting these necessary tests."""
    assert len(points)==len(rows)+1
    values = []
    for p in points:
        assert feasible(rows,p) and max(p)<=height
        if max(p)==height:
            assert all(int(x)==x for x in p)
            values.append((0,1))
        else:
            den = max(x.denominator for x in p)
            assert den in (2,4,8) and all((den*x)%1==0 for x in p)
            values.append(tuple(F(i,den) for i in range(1,den)))
    r = inverse([(*p,-1) for p in points])
    assert r is not None
    for rhs in product(*values):
        eq = tuple(sum(a*b for a,b in zip(row,rhs)) for row in r)
        if all(int(x)==x for x in eq):
            yield tuple(map(int,eq))


def check_chain(m):
    rows = rules(m)
    height = max(least(m))
    assert search(rows,height)==[(m,0,0),(m,2*m,-1)]
    if m==1:
        return
    expect = set()
    for j in (0,2*m):
        c = [0]*(2*m+1)
        c[m],c[j] = 1,-1
        q = 0 if j==0 else -1
        expect.add((*c,q))
        expect.add((*(-x for x in c),-1-q))
    assert set(candidates(rows,height,list(witnesses(m))))==expect


def det(a):
    if len(a)==1:
        return a[0][0]
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in a[1:]]) for i,x in enumerate(a[0]))


def vertices(rows,height):
    # Independent small control by tight constraints and Cramer's rule.
    n = len(rows)
    eye = [[int(i==j) for j in range(n)] for i in range(n)]
    planes = [(r,height) for r in eye]
    for i,((j,k),) in enumerate(rows):
        planes.append(([2*x-int(j==a)-int(k==a) for a,x in enumerate(eye[i],1)],1))
    for chosen in combinations(planes,n):
        matrix = [r for r,_ in chosen]
        d = det(matrix)
        if d:
            p = tuple(F(det([r[:i]+[b]+r[i+1:] for r,b in chosen]),d) for i in range(n))
            if feasible(rows,p) and max(p)<=height:
                yield p


def close_grid(rows,d,start):
    # Scaled counts. Enforce all rows by monotone propagation.
    v = (0,*start)
    while True:
        w = (0,*(max(v[i],(d+1+v[j]+v[k])//2) for i,((j,k),) in enumerate(rows,1)))
        if w==v:
            return v[1:]
        v = w


def grid_basis(rows,height):
    """Find n+1 independent tests without scanning a dH-wide box."""
    n = len(rows)
    basis,points = [],[]
    for d in (2,4,8):
        p = close_grid(rows,d,[0]*n)
        for i in range(n):
            for y in range(p[i],d*height):
                w = close_grid(rows,d,(*p[:i],y,*p[i+1:]))
                if max(w)>=d*height:
                    break
                z = [*w,-d]
                for row in basis:
                    j = next(k for k,t in enumerate(row) if t)
                    z = [x*row[j]-t*z[j] for x,t in zip(z,row)]
                if any(z):
                    basis.append(z)
                    points.append([F(x,d) for x in w])
                    if len(points)==n+1:
                        return points
    return None


FIVE = (((0,2),),((0,3),),((2,4),),((4,5),),((1,1),))


def balance(x,y):
    offset = min(x,y,0)
    return pack(x-offset,y-offset)


def form_tests(equations,low,points):
    for eq in equations:
        def value(p):
            return sum(a*x for a,x in zip(eq,p))-eq[-1]
        z = value(low)
        values = list(map(value,points))
        args = balance(min(z,1-z),F(0))
        args += balance(min(values),F(0))+balance(max(values),F(1))
        yield eq,args


def survivors(equations,low,points):
    return [e for e,args in form_tests(equations,low,points) if test(args)]


def classify_forms(rows,height,low,cap):
    points = grid_basis(rows,height)
    if points is None:
        return "unknown"
    left = survivors(candidates(rows,height,points),low,cap)
    if left:
        hull = set(vertices(rows,height))
        assert low in hull
        answers = survivors(left,low,hull)
        if answers:
            # A further finite observation for this census.
            assert all(sorted(e[:-1])==[-1,-1,0,1,1] for e in answers)
            assert len(answers) in (2,4)
            return "one sum" if len(answers)==2 else "two sums"
    return {2:"halves",4:"quarters",8:"eighths"}[max(x.denominator for p in points for x in p)]


def five_tests():
    low,_ = probes(FIVE,4)
    eqs = candidates(FIVE,4,grid_basis(FIVE,4))
    # Reverse the branches if necessary to make the first nonzero entry positive.
    oriented = [e for e in eqs if next(x for x in e if x)>0]
    return list(form_tests(oriented,low,set(vertices(FIVE,4))))


def orbits(n):
    # Relabel heads and slots together. Keep dummy 0 fixed.
    pairs = list(combinations_with_replacement(range(n+1),2))
    ids = {p:i for i,p in enumerate(pairs)}
    seen = bytearray(len(pairs)**n)
    for index,rr in enumerate(product(pairs,repeat=n)):
        if seen[index]:
            continue
        orbit = set()
        for names in permutations(range(1,n+1)):
            change = (0,*names)
            perm = [None]*n
            for i,(j,k) in enumerate(rr):
                perm[names[i]-1] = tuple(sorted((change[j],change[k])))
            key = 0
            for pair in perm:
                key = key*len(pairs)+ids[pair]
            orbit.add(key)
        assert index in orbit
        for key in orbit:
            assert not seen[key]
            seen[key] = 1
        yield tuple((r,) for r in rr),len(orbit)
    assert all(seen)


def classify(rows):
    if eliminate(rows)[0]:
        return "trap"
    n = len(rows)
    height = max(close_grid(rows,1,[0]*n))
    group = probes(rows,height)
    if group is None:
        return "linear"
    low,cap = group
    assert feasible(rows,low) and max(low)<height
    assert all(feasible(rows,p) and max(p)==height for p in cap)
    points = set(vertices(rows,height)) if n<=3 else None
    pair = False
    for i,j,q,args in questions(low,cap):
        upper = cap[i][i]-cap[i][j]
        lower = cap[j][i]-cap[j][j]
        if points is not None:
            assert low in points
            assert upper==max(p[i]-p[j] for p in points)
            assert lower==min(p[i]-p[j] for p in points)
        answer = test(args)
        assert answer==(q<low[i]-low[j]<q+1 and q<=lower and upper<=q+1)
        pair |= answer
    single = False
    for i,x in enumerate(low):
        if points is not None:
            assert x==min(p[i] for p in points) and cap[i][i]==max(p[i] for p in points)
        # Same open strip test against the constant zero.
        args = pack(x-int(x),F(0))*2+pack(cap[i][i]-int(x),F(1))
        answer = test(args)
        assert answer==(int(x)<x and cap[i][i]<=int(x)+1)
        single |= answer
    if single:
        return "both" if pair else "single"
    return "pair" if pair else classify_forms(rows,height,low,cap)


def controls(n):
    stats = dict.fromkeys(["trap","linear","both","single","pair","halves","quarters",
                           "eighths","one sum","two sums","unknown"],0)
    count = 0
    for rows,weight in orbits(n):
        count += 1
        stats[classify(rows)] += weight
    print(n,count,stats)
    assert not stats["unknown"]
    if n==5:
        assert (count,tuple(stats.values()))==(36796,(1833075,464840,578390,221551,380930,
                                                     495915,107840,480,480,600,0))
    else:
        assert stats["one sum"]==stats["two sums"]==0


def main(full):
    for args in product(range(3 if full else 2),repeat=6):
        a,b,c,d,e,f = args
        assert test(args)==(a>b and c>=d and e<=f)
    try:
        test((1,0,1,1,1,1),1)
    except BudgetExhausted:
        pass
    else:
        raise AssertionError("an unfinished comparison must remain unknown")
    for rows in [(((1,1),),),(((0,0),(0,1)),)]:
        try:
            probes(rows,1)
        except ValueError:
            pass
        else:
            raise AssertionError("unsupported input")
    assert search((((0,1),),),1) is None
    fork = (((0,0),),((0,0),),((1,2),))
    assert run(2,fork)[1][-1]==(1,1,2)
    assert search(fork,2)==[]
    half = [[F(x,2) for x in p] for p in [(1,1,3),(2,1,3),(1,2,3),(1,1,2)]]
    assert not list(candidates(fork,2,half))
    assert run(2,FIVE)[1][-1]==(2,3,4,4,3)
    assert search(FIVE,4)==[] and classify(FIVE)=="two sums"
    data = five_tests()
    hull = set(vertices(FIVE,4))
    assert len(hull)==12 and len(data)==18
    for a,b,c,d,e in hull:
        u,v = b+d-a-c,a+c-b-e
        assert u+v>=1 and 2*u<=d-2 and 2*v<=c-2
    for eq,args in data:
        values = [sum(x*y for x,y in zip(p,eq))-eq[-1] for p in hull]
        assert test(args)==(0<=min(values) and max(values)<=1)
    assert len(list(candidates(FIVE,4,grid_basis(FIVE,4))))==36
    assert {e for e,args in data if test(args)}=={(1,-1,1,-1,0,-1),(1,-1,1,0,-1,0)}
    for m in range(1,6 if full else 5):
        check_chain(m)
        if m<=3:
            assert run(2,rules(m))[1][-1]==least(m)
    for m in (8,16) if full else (8,):
        assert len(list(candidates(rules(m),max(least(m)),list(witnesses(m)))))==4
    for n in range(1,5 if full else 4):
        controls(n)
    print("two chain splits, no split for the fork, two comparisons of sums on five counts")


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--census",action="store_true")
    options = parser.parse_args()
    main(options.full or options.census)
    if options.census:
        controls(5)
