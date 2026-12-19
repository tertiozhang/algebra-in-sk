"""Decide linear implications by returning either multipliers or a separating point."""
import argparse
from fractions import Fraction
from itertools import product
from math import lcm

from analyze import fmt
from clock_bit import abstract
from euclid import decode
from linear_check import DIFF, GOAL, PAIR, ROWS, form, nat, weights
from natural_numbers import K, app
from number_choice import V6, choose
from number_steps import ZERO
from prime_cover import PUT
from proof_words import CONS
from sk_engine import reduce_both

# Probe data: positive and negative forms, scale (0 for a free direction),
# then the point and its opposite. The goal is supplied at run time.
PROBE = abstract("abdvwf",app("f","a","b","d","v","w"))
prepend = abstract("l",app("y",app(CONS,app(PAIR,app(DIFF,"p","q"),"d"),"l")))
keep = app("r",prepend,"n")
tie = app("d",(K,keep),app("r","y","n"))
greater = app("d",(K,keep),("n","w"))
compare = abstract("pq",choose(V6,"p","q",("n","v"),tie,greater))
take = abstract("abdvw",app(compare,("g","a"),("g","b")))
step = abstract("iryn",("i",take))
base = abstract("yn",("y",ZERO))
SOLVER = abstract("lg",app("l",step,base))
show = abstract("a",("a",app(PUT,"c","f","x")))
REPORT = abstract("tcefxl",app("t",app("l",show,"e")))


def dot(x,y):
    assert len(x)==len(y)
    return sum(i*j for i,j in zip(x,y))


def unit(n,i):
    return tuple(int(i==j) for j in range(n))


def neg(v):
    return tuple(-x for x in v)


def basis(rows):
    """Complete independent rows with coordinate forms and clear denominators."""
    if not rows or not rows[0] or any(len(r)!=len(rows[0]) for r in rows):
        raise ValueError("expected a nonempty rectangular system")
    if any(type(x) is not int for r in rows for x in r):
        raise ValueError("clear rational denominators first")
    m,n = len(rows),len(rows[0])
    if m>n:
        raise ValueError("dependent rows")
    a = [list(map(Fraction,(*r,*unit(n,i)))) for i,r in enumerate(rows)]
    added = 0
    for j in range(n):
        p = next((i for i in range(j,len(a)) if a[i][j]),None)
        if p is None:
            if len(a)==n:
                raise ValueError("dependent rows")
            # The new unit row has zero entries in earlier pivot columns.
            p = len(a)
            a.append(list(map(Fraction,(*unit(n,j),*unit(n,p)))))
            added += 1
        a[p],a[j] = a[j],a[p]
        pivot = a[j][j]
        a[j] = [v/pivot for v in a[j]]
        for i in range(len(a)):
            if i!=j:
                a[i] = [u-a[i][j]*v for u,v in zip(a[i],a[j])]
    assert added==n-m
    result = []
    for i,col in enumerate(list(zip(*a))[n:]):
        d = lcm(*(x.denominator for x in col))
        v = tuple(int(d*x) for x in col)
        assert all(dot(r,v)==(d if j==i else 0) for j,r in enumerate(rows))
        result.append((d if i<m else 0,v))
    return result


def word(terms):
    out = ZERO
    for t in reversed(terms):
        out = app(CONS,t,out)
    return out


def signed(v):
    return word([app(PAIR,nat(max(0,x)),nat(max(0,-x))) for x in v])


def compile_system(rows):
    probes = []
    for d,v in basis(rows):
        a = form(v+neg(v)+(0,))
        b = form(neg(v)+v+(0,))
        probes.append(app(PROBE,a,b,nat(d),signed(v),signed(neg(v))))
    return word(probes)


def query(goal):
    return weights([max(0,i) for i in (*goal,*neg(goal))])


def replay(rows,goal,kind,pairs):
    """Verify directly against the original system without its compiled basis."""
    if kind=="proof":
        assert len(pairs)==len(rows)
        assert all(p>=0 and q>0 for p,q in pairs)
        ws = [Fraction(p,q) for p,q in pairs]
        assert tuple(dot(ws,column) for column in zip(*rows))==goal
        return ws
    assert kind=="point"
    xs = tuple(p-q for p,q in pairs)
    assert all(dot(r,xs)>=0 for r in rows) and dot(goal,xs)<0
    return xs


def decide(rows,system,goal):
    if len(goal)!=len(rows[0]) or any(type(i) is not int for i in goal):
        raise ValueError("expected integer goal with one entry per variable")
    def observe(tag):
        return app(REPORT,tag,"cell","end","f","x")
    term = app(SOLVER,system,query(goal),observe("proof"),observe("point"))
    (kind,ls),steps = reduce_both(term,5000000)
    pairs = []
    while ls!="end":
        ((cell,x),y),ls = ls
        assert cell=="cell"
        pairs.append((decode(x),decode(y)))
    return kind,replay(rows,goal,kind,pairs),steps


EXTRA = ROWS+(unit(9,8),)
SMALL = ((-2,1,0),(0,-3,1))


def terms():
    return dict(solver=fmt(SOLVER).upper(),report=fmt(REPORT).upper(),
                cases=[dict(rows=rows,system=fmt(compile_system(rows)).upper())
                       for rows in (ROWS,EXTRA)])


def controls():
    # Exhaust all one- and two-row independent systems on two variables
    # over {-1,0,1}. This small square grid contains every required ray.
    vecs = list(product(range(-1,2),repeat=2))
    total = rejected = 0
    for m in (1,2):
        for rows in product(vecs,repeat=m):
            independent = (rows[0]!=(0,0) if m==1 else
                           rows[0][0]*rows[1][1]!=rows[1][0]*rows[0][1])
            try:
                system = compile_system(rows)
            except ValueError:
                assert not independent
                rejected += 1
                continue
            assert independent
            points = [v for v in vecs if all(dot(r,v)>=0 for r in rows)]
            for goal in product(range(-2,3),repeat=2):
                kind,_,_ = decide(rows,system,goal)
                assert (kind=="proof")==all(dot(goal,v)>=0 for v in points)
                total += 1
    return total,rejected


def main(full):
    for rows in (SMALL,SMALL+(unit(3,0),)):
        system = compile_system(rows)
        for k in (5,6,7):
            kind,_,_ = decide(rows,system,(-k,0,1))
            assert (kind=="proof")== (k==6 or (len(rows)==3 and k<6))
    for rows in (ROWS,EXTRA):
        system = compile_system(rows)
        for k in (105,315,316):
            kind,result,cost = decide(rows,system,GOAL[:-1]+(k,))
            assert (kind=="proof")== (k==315 or (rows==EXTRA and k>315))
            print(len(rows),k,kind,*result,cost)
    if full:
        print("two-variable goals, dependent systems refused",controls())


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    main(parser.parse_args().full)
