"""Prime implications for affine forms, and one iterator in two proof roles."""
import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, lcm

from analyze import fmt
from clock_bit import abstract, leaves
from euclid import decode
from natural_numbers import B, app, numeral
from prime_bridge import CANCEL
from prime_iterator import E, Q, finite
from prime_elimination import accumulate, monomials, multiply, show
from prime_readings import factors
from prime_witness import WORD, MINUS
from sk_engine import reduce_both
from sk_matching import decide


# F = A*x + b**m, H = A*y, G = b*y. Supply a=F/p and d=H/p.
# The same h iterates multiplication by y and the descent through a power.
CROSS = abstract("xyad", app(CANCEL, app(MINUS, (WORD,app(B,"y","a")),
                                         (WORD,app(B,"x","d")))))
BRIDGE = abstract("hbxyad", app(E, (Q,app(B,"b","y")), "h",
                    app("h",app(CROSS,"x","y","a","d"),(B,"y"))))


def terms():
    return dict(bridge=fmt(BRIDGE).upper(),
                **{"n"+str(m):fmt(finite(m)).upper() for m in range(1,4)})


def run(m,b,x,y,a,d,budget=500000):
    t = app(BRIDGE,finite(m),*map(numeral,(b,x,y,a,d)),"f","x")
    out,steps = reduce_both(t,budget)
    return decode(out),steps


def dot(row,point):
    return row[-1]+sum(a*x for a,x in zip(row,point))


def diagonal(forms,target):
    """Diagonalize variable coefficients. Last entries are constants.

    Column operations change coordinates in all forms including the target.
    Row operations change only the premises. Return the map to original inputs.
    No divisibility chain on the resulting diagonal is needed.
    """
    n = len(target)-1
    if n<1 or not forms or any(len(f)!=n+1 for f in forms):
        raise ValueError("supply nonempty rows of a common width >= 2")
    if any(type(a) is not int for row in (*forms,target) for a in row):
        raise ValueError("expected integer coefficients")
    matrix = [list(row) for row in forms]
    goal = list(target)
    transform = [[int(i==j) for j in range(n)]+[0] for i in range(n)]
    rows = [*matrix,goal,*transform]
    rank = 0
    for k in range(min(len(forms),n)):
        while True:
            pivot = min(((abs(matrix[i][j]),i,j)
                         for i in range(k,len(forms)) for j in range(k,n)
                         if matrix[i][j]),default=None)
            if pivot is None:
                return matrix,goal,transform,rank
            _,i,j = pivot
            matrix[i],matrix[k] = matrix[k],matrix[i]
            for row in rows:
                row[k],row[j] = row[j],row[k]
            top = matrix[k]
            if top[k]<0:
                top[:] = [-a for a in top]
            for row in matrix[k+1:]:
                q = row[k]//top[k]
                row[:] = [a-q*b for a,b in zip(row,top)]
            for j in range(k+1,n):
                q = top[j]//top[k]
                for row in rows:
                    row[j] -= q*row[k]
            if not any(top[k+1:n]) and not any(row[k] for row in matrix[k+1:]):
                break
            # Any nonzero remainder strictly decreases the next pivot.
        rank += 1
    return matrix,goal,transform,rank


@dataclass(frozen=True)
class Result:
    # On rejection, divisor is a prime. For m>1 it refutes exponent m-1.
    exponent: int | None
    divisor: int | None
    point: tuple | None
    probes: int


def residue(x,mod):
    return x.numerator*pow(x.denominator,-1,mod)%mod


def solve(forms,target):
    """Rows are coefficients followed by the constant. Inputs range over N."""
    a,g,back,rank = diagonal(forms,target)
    n = len(g)-1
    roots = [Fraction(-a[i][-1],a[i][i]) for i in range(rank)]
    constant = gcd(*(row[-1] for row in a[rank:]))
    if not constant:
        # Test the origin and the free directions of the rational solution set.
        center = roots+[0]*(n-rank)
        j = next((j for j in range(rank,n) if g[j]),None)
        if not dot(g,center) and j is not None:
            center[j] = 1
        z = dot(g,center)
        if z:
            avoid = lcm(z.numerator,*(x.denominator for x in center))
            p = 2
            while gcd(p,avoid)>1:
                p += 1
            point = tuple(residue(dot(row,center),p) for row in back)
            return Result(None,p,point,1)
        constant = lcm(*(a[i][i] for i in range(rank)))

    best,divisor,point,probes = 1,None,None,0
    for p,d in factors(constant):
        mod = p**d
        base = [residue(x,mod) if x.denominator%p else 0 for x in roots]+[0]*(n-rank)
        for i in range(-1,n):
            t = base.copy()
            if i>=0:
                t[i] += 1
            original = tuple(dot(row,t)%mod for row in back)
            probes += 1
            common = gcd(mod,*(dot(row,original) for row in forms))
            if common==1:
                continue
            val = dot(target,original)
            if val%p:
                return Result(None,p,original,probes)
            # Each copy of the target cancels at least one p in common.
            left,k = common,0
            while left>1:
                left //= gcd(left,val)
                k += 1
            if k>best:
                best,divisor,point = k,common,original
    return Result(best,divisor,point,probes)


def affine(row):
    out = {(i,):c for i,c in enumerate(row[:-1]) if c}
    if row[-1]:
        out[()] = row[-1]
    return out


def integer_solution(rows):
    """The same diagonalizer now solves affine equalities over the integers."""
    a,_,back,r = diagonal(rows,(0,)*len(rows[0]))
    if any(row[-1] for row in a[r:]) or any(a[i][-1]%a[i][i] for i in range(r)):
        return None
    z = [-a[i][-1]//a[i][i] for i in range(r)]+[0]*(len(back)-r)
    solution = [dot(row,z) for row in back]
    assert all(dot(row,solution)==0 for row in rows)
    return solution


def certificate(forms,target):
    """Materialize the lowest-degree integer multipliers at the least power.

    The proof gives a finite stopping bound. Only use this dense construction
    on small examples. The implication test itself builds no coefficient grid.
    """
    ans = solve(forms,target)
    if ans.exponent is None:
        raise ValueError("false implication")
    a,_,_,rank = diagonal(forms,target)
    c = gcd(*(row[-1] for row in a[rank:]))
    d = c or lcm(*(a[i][i] for i in range(rank)))
    bound = ans.exponent+max((e for _,e in factors(d)),default=0)-(0 if c else 1)
    goal = {():1}
    for _ in range(ans.exponent):
        goal = multiply(goal,affine(target))
    polys = list(map(affine,forms))
    for degree in range(bound+1):
        basis = list(monomials(range(len(target)-1),degree))
        columns = [multiply({term:1},f) for f in polys for term in basis]
        support = sorted(set(goal).union(*columns))
        if not support:
            return degree,[{} for f in forms]
        rows = [[col.get(t,0) for col in columns]+[-goal.get(t,0)] for t in support]
        solution = integer_solution(rows)
        if solution is None:
            continue
        size = len(basis)
        coeffs = []
        total = {}
        for i,f in enumerate(polys):
            u = {t:v for t,v in zip(basis,solution[i*size:(i+1)*size]) if v}
            coeffs.append(u)
            accumulate(total,multiply(u,f))
        assert total==goal
        return degree,coeffs
    raise AssertionError("proved degree bound exhausted")


def replay(forms,target,m,coeffs):
    """SK checks a small computed polynomial identity over formal variables."""
    def render(poly):
        return show({tuple("v"+str(i) for i in term):c for term,c in poly.items()})
    lhs = "+".join(render(u)+"*"+render(affine(f)) for f,u in zip(forms,coeffs))
    rhs = "*".join([render(affine(target))]*m)
    yes,steps = decide(lhs,rhs,with_proof=True)
    assert yes and not decide(lhs+"+1",rhs,with_proof=True)[0]
    return steps


def examples():
    print("Cross and bridge leaves",leaves(CROSS),leaves(BRIDGE))
    for m in (1,2,3):
        forms,target = [(8,0,2**m),(0,8,0)],(0,2,0)
        assert solve(forms,target).exponent==m
        degree,coeffs = certificate(forms,target)
        assert degree==(1,2,2)[m-1]
        lhs = "(y*(a*x+"+"*".join(["b"]*m)+")-x*(a*y))"+"*y"*(m-1)
        rhs = "*".join(["(b*y)"]*m)
        ok,steps = decide(lhs,rhs,with_proof=True)
        assert ok and not decide(lhs+"+1",rhs,with_proof=True)[0]
        print("power, degree, SK steps (uniform, synthesized)",m,degree,steps,
              replay(forms,target,m,coeffs))
        for p in (2,3):
            x,y = (1 if p==2 or m==2 else 2),3
            a,d = (dot(f,(x,y))//p for f in forms)
            result,steps = run(m,2,x,y,a,d)
            assert p*result==2*y
            print("quotient",m,p,x,y,a,d,result,steps)
    for d in range(1,7):
        for i,row in enumerate([(0,2**d,0),(0,0,2**d)]):
            forms,target = [(2,0,1),row],(0,1,0)
            assert solve(forms,target).exponent==1
            degree,coeffs = certificate(forms,target)
            assert degree==d+i
            if d<=2:
                print("sharp replay",d,i,replay(forms,target,1,coeffs))
    assert solve([(1,0,0),(0,2**20,0)],(0,2,0))==Result(20,2**20,(0,1),3)


def exhaustive(forms,targets,moduli):
    """Direct residue grids in the original coordinates, independent of diagonal."""
    n = len(targets[0])-1
    tests = []
    for mod in moduli:
        for x in product(range(mod),repeat=n):
            if all(dot(f,x)%mod==0 for f in forms):
                tests.append((mod,x))
    for g in targets:
        yield next((m for m in range(1,4)
                    if all(pow(dot(g,x),m,mod)==0 for mod,x in tests)),None)


def audit(pool,count,moduli):
    counts = {}
    for forms in combinations_with_replacement(pool,count):
        for g,m in zip(pool,exhaustive(forms,pool,moduli)):
            result = solve(forms,g)
            assert m==result.exponent,(forms,g,m,result)
            counts[m] = counts.get(m,0)+1
            if m is None or m>1:
                x,d = result.point,result.divisor
                assert all(t>=0 for t in x) and all(dot(f,x)%d==0 for f in forms)
                if m is None:
                    assert list(factors(d))==[(d,1)] and dot(g,x)%d
                else:
                    assert pow(dot(g,x),m-1,d)
            else:
                assert result.point is result.divisor is None
            if m:
                certificate(forms,g)
    print("grid",len(pool),count,sum(counts.values()),counts)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    full = parser.parse_args().full
    examples()
    pool = list(product((-1,0,2),repeat=3))
    audit(pool if full else pool[::4],2,(2,3,4,5,8,9,53))
    if full:
        audit(list(product((0,1),repeat=4)),3,(2,3,4,5,7))
