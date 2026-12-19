"""Common divisors of monomials, balanced products and a uniform SK root reader."""
import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import ceil, gcd, lcm, prod

from analyze import fmt
from clock_bit import abstract, leaves
from euclid import decode
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_steps import ZERO
from sk_engine import reduce_both


# Cell x t is a lazy pair, read with K or Zero. The gap between consecutive
# powers is computed by r updates, without subtraction or a list of powers.
CELL = abstract("xtf",app("f","x","t"))
TAIL = abstract("t",("t",ZERO))
SEED = app(CELL,I,ZERO)
STEP = abstract("jt",("t",abstract("ab",app(CELL,app(B,(NEXT,"j"),"a"),
                                              app(PLUS,"a",app(B,"j","b"))))))
GAP = abstract("rj",app("r",(STEP,"j"),SEED,ZERO))
RUN = abstract("grj",app(GAP,"r","j",(CELL,"j"),app("g","g","r",(NEXT,"j"))))
ROOT = abstract("rn",app("n",TAIL,app(RUN,RUN,"r",ZERO),K))
# h = r-1. Church application h a computes a**h.
MIX = abstract("hab",app(ROOT,(NEXT,"h"),app(B,("h","a"),"b")))


def terms():
    return {"root":fmt(ROOT).upper(),"mix":fmt(MIX).upper()}


def read(t,budget=500000):
    out,steps = reduce_both(app(t,"f","x"),budget)
    return decode(out),steps


TOWER = abstract("hab",app("h",app(MIX,I,"a"),"b"))


def dot(a,b):
    return sum(i*j for i,j in zip(a,b))


def integer_ratio(row):
    scale = lcm(*(x.denominator for x in row))
    data = tuple(int(x*scale) for x in row)
    g = gcd(*data)
    return tuple(x//g for x in data)


def solve_ones(matrix):
    """Exact square solve with right-hand side all ones. Ignore singular bases."""
    a = [list(row)+[Fraction(1)] for row in matrix]
    for i in range(len(a)):
        pivot = next((j for j in range(i,len(a)) if a[j][i]),None)
        if pivot is None:
            return None
        a[i],a[pivot] = a[pivot],a[i]
        a[i] = [x/a[i][i] for x in a[i]]
        for j,row in enumerate(a):
            if j!=i and row[i]:
                a[j] = [x-row[i]*y for x,y in zip(row,a[i])]
    return [row[-1] for row in a]


def vertices(matrix,packing):
    """Enumerate supports and tight constraints, never a denominator bound."""
    columns = list(zip(*matrix))
    for k in range(1,min(len(matrix),len(columns))+1):
        for support in combinations(range(len(matrix)),k):
            for tight in combinations(columns,k):
                sol = solve_ones([[col[i] for i in support] for col in tight])
                if not sol or min(sol)<=0:
                    continue
                v = [Fraction(0)]*len(matrix)
                for i,x in zip(support,sol):
                    v[i] = x
                if all(dot(v,col)<=1 if packing else dot(v,col)>=1 for col in columns):
                    yield v


@dataclass(frozen=True)
class Answer:
    threshold: Fraction | None
    pointwise: int | None
    formal: int | None
    copies: tuple
    weights: tuple


def solve(rows,target):
    """Nonnegative exponent vectors. Weights encode inputs 2**w."""
    if not rows or not target or any(len(a)!=len(target) for a in rows):
        raise ValueError("need nonempty vectors of a common width")
    if any(type(x) is not int or x<0 for a in (*rows,target) for x in a):
        raise ValueError("expected natural exponents")
    cols = [j for j,x in enumerate(target) if x]
    outside = tuple(int(x==0) for x in target)
    ids = [i for i,a in enumerate(rows) if dot(outside,a)==0]
    if not ids:
        return Answer(None,None,None,(),outside)
    for i in ids:
        if not any(rows[i]):
            return Answer(Fraction(0),1,1,tuple(int(i==j) for j in range(len(rows))),
                          (0,)*len(target))

    matrix = [[Fraction(rows[i][j],target[j]) for j in cols] for i in ids]
    formal = ceil(min(max(row) for row in matrix))
    u = max(vertices(matrix,True),key=sum)
    v = min(vertices(list(zip(*matrix)),False),key=sum)
    assert sum(u)==sum(v)
    t = 1/sum(u)
    counts = [0]*len(rows)
    for i,c in zip(ids,integer_ratio(u)):
        counts[i] = c
    w = [0]*len(target)
    for j,c in zip(cols,integer_ratio([x/target[j] for j,x in zip(cols,v)])):
        w[j] = c
    limit = ceil(t*dot(w,target))
    w = tuple(limit if missing else x for missing,x in zip(outside,w))
    assert min(dot(a,w) for a in rows)==t*dot(target,w)
    assert all(dot(counts,col)<=sum(counts)*t*b for col,b in zip(zip(*rows),target))
    return Answer(t,ceil(t),formal,tuple(counts),w)


def compile_quotient(rows,target):
    """Return the optimal pointwise power and a closed quotient program.

    Arguments are all premise quotients, then all input values. Zero powers
    are omitted so bracket abstraction can discard unused arguments.
    """
    ans = solve(rows,target)
    if ans.pointwise is None:
        raise ValueError("no positive power works")
    r = sum(ans.copies)
    slack = tuple(ans.pointwise*r*b-dot(ans.copies,col)
                  for b,col in zip(target,zip(*rows)))
    exponents = ans.copies+slack
    names = ["q"+str(i) for i in range(len(exponents))]
    terms = [(numeral(e),name) for e,name in zip(exponents,names) if e]
    value = terms[0]
    for term in terms[1:]:
        value = app(B,value,term)
    return ans.pointwise,abstract(names,app(ROOT,numeral(r),value))


def evaluate(row,xs):
    return prod(x**a for x,a in zip(xs,row))


def test_instance(rows,target,xs,d):
    premises = [evaluate(row,xs) for row in rows]
    assert d>0 and all(v%d==0 for v in premises)
    m,t = compile_quotient(rows,target)
    values = [v//d for v in premises]+list(xs)
    answer,steps = read(app(t,*map(numeral,values)))
    assert d*answer==evaluate(target,xs)**m
    return m,answer,steps


def grid(n,s,degree):
    """Contrast the exact solver with exhaustive gcd tests on a finite box."""
    pool = list(product(range(degree+1),repeat=n))
    points = list(product((0,1,2,4,8),repeat=n))
    values = {a:[evaluate(a,x) for x in points] for a in pool}
    powers = range(1,degree+1)
    total = accepted = gap = missed = 0
    for rows in combinations_with_replacement(pool,s):
        divisors = [gcd(*xs) for xs in zip(*(values[a] for a in rows))]
        for b in pool:
            total += 1
            ans = solve(rows,b)
            formal = next((k for k in powers if any(
                all(i<=k*j for i,j in zip(a,b)) for a in rows)),None)
            assert ans.formal==formal
            trial = next((k for k in powers if all(
                v**k%d==0 if d else v==0 for v,d in zip(values[b],divisors))),None)
            if trial!=ans.pointwise:
                assert trial is not None and trial<ans.pointwise
                missed += 1
            # Verify both certificates without repeating the linear program.
            x = tuple(2**w for w in ans.weights)
            d = gcd(*(evaluate(a,x) for a in rows))
            v = evaluate(b,x)
            if formal is None:
                assert d%2==0 and v%2 and trial is None
                continue
            accepted += 1
            k = ans.pointwise
            assert k<=formal<=min(s,n)*k and v**k%d==0
            if k>1:
                assert v**(k-1)%d
            r = sum(ans.copies)
            assert r>0 and min(ans.copies)>=0
            assert all(sum(a[j]*c for a,c in zip(rows,ans.copies))<=r*k*b[j]
                       for j in range(n))
            gap += formal>k
    print("grid n,s,degree,total,finite,strict,missed",n,s,degree,total,accepted,gap,missed)


def hidden(n):
    target = (2,)*n
    rows = [(3,)+target[1:]]+[target[:i]+(0,3)+target[i+2:] for i in range(n-1)]
    return rows,target


def check_hidden():
    tick = abstract("w",(NEXT,app(PLUS,"w","w")))
    for n in range(1,9):
        weight = app(numeral(n),tick,ZERO)
        x = (weight,numeral(2))
        assert read(weight)[0]==2**n-1
        if n<=3:
            assert read(x)[0]==2**(2**n-1)
        out,steps = reduce_both(app(x,(K,"u"),"v"))
        assert out=="u"
        if n>5:
            continue
        rows,b = hidden(n)
        ans = solve(rows,b)
        assert ans.weights==tuple(2**i-1 for i in range(1,n+1))
        assert ans.copies==ans.weights[::-1] and ans.pointwise==ans.formal==2
        assert all(dot(a,ans.weights)==dot(b,ans.weights)+1 for a in rows)
        print("hidden",n,ans.threshold,ans.weights,"nonzero probe",steps)
    for n in (2,3):
        rows,b = hidden(n)
        # Small exponents only. Compare the exact least height of the witness.
        height = min(max(w) for w in product(range(2**n),repeat=n)
                     if min(dot(a,w) for a in rows)>dot(b,w))
        assert height==2**n-1


def examples(full):
    print("leaves",leaves(ROOT),leaves(MIX),leaves(TOWER))
    for r in range(1,7):
        for j in range(3):
            assert read(app(GAP,numeral(r),numeral(j)))[0]==(j+1)**r-j**r
        for n in range(65 if full else 13):
            root,_ = read(app(ROOT,numeral(r),numeral(n)))
            assert root**r<=n<(root+1)**r
    for r in range(2,6):
        for y,d in [(4,2**(r-1)),(6,2**r)]:
            a,b = 2**r//d,y**r//d
            result,steps = read(app(MIX,*map(numeral,(r-1,a,b))))
            assert result*d==2**(r-1)*y
            print("Mix",r,a,b,result,steps)
    for r in range(2,15):
        ans = solve([(r,0),(0,r)],(r-1,1))
        assert (ans.pointwise,ans.formal,ans.copies)==(1,2,(r-1,1))
    for args in [
        ([(2,0),(0,2)],(1,1),(4,6),4),
        ([(2,0),(0,3)],(1,1),(2,2),4),
        ([(3,0,0),(0,3,0),(0,0,3)],(1,1,1),(2,2,4),8),
        ([(3,0),(0,3)],(1,1),(2,2),8),
        ([(0,0),(1,1)],(0,1),(0,3),1),
        ([(2,0),(0,2)],(1,1),(0,4),4),
    ]:
        print("compiled",test_instance(*args))
    for n in range(1,6):
        rows = [tuple(n*int(i==j) for j in range(n)) for i in range(n)]
        ans = solve(rows,(1,)*n)
        assert (ans.pointwise,ans.formal)==(1,n)
    # An off-domain test. Rounding an intermediate root need not be harmless.
    assert read(app(MIX,*map(numeral,(3,2,11))))[0]==3
    assert read(app(TOWER,*map(numeral,(2,2,11))))[0]==2
    if full:
        for a in (1,2):
            for t,i in [(MIX,7),(TOWER,3)]:
                result,steps = read(app(t,*map(numeral,(i,a,256*a))),5000000)
                assert result==2*a
                print("flat" if t==MIX else "tower",a,result,steps)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    full = parser.parse_args().full
    examples(full)
    check_hidden()
    grid(2,2,4 if full else 2)
    grid(3,3,2 if full else 1)
