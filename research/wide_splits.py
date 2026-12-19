"""How many distinct prime counts must a successful split mention?"""
import argparse
from fractions import Fraction as F

from analyze import fmt
from clock_bit import abstract
from deep_cuts import feasible
from euclid import decode
from natural_numbers import B, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import ZERO
from sk_engine import BudgetExhausted, reduce_both
from split_search import (candidates, close_grid, grid_basis, inverse, probes,
                          survivors)
from strict_means import columns, run


# The same Church range gives a symbolic list of indices or a sum of counts.
TWO = numeral(2)
step = abstract("pi",app("h","i",("p",(NEXT,"i"))))
RANGE = abstract("nhz",app("n",step,(K,"z"),TWO))
SUM = abstract("na",app(RANGE,"n",abstract("i",(PLUS,("a","i"))),ZERO))
BRANCH = abstract("nabcd",choose(V6,app(SUM,"n","a"),app(SUM,"n","b"),"d","c","c"))
BASE = abstract("i",app(B,TWO,(NEXT,"i")))
RAISE = abstract("ji",choose(V6,"i","j",(BASE,"i"),(NEXT,(BASE,"i")),(BASE,"i")))
EMIT = abstract(["tag","f","x","i"],("tag",app("i","f","x")))


def terms():
    return {k:fmt(t).upper() for k,t in (("range",RANGE),("sum",SUM),("branch",BRANCH),
                                        ("base",BASE),("raise",RAISE),("emit",EMIT))}


def indices(m,budget=2000000):
    t,_ = reduce_both(app(RANGE,numeral(m),app(EMIT,"tag","f","x"),"end"),budget)
    out = []
    while t!="end":
        (head,i),t = t
        assert head=="tag"
        out.append(decode(i))
    return out


def read(m,j,budget=2000000):
    def total(x):
        return decode(reduce_both(app(SUM,numeral(m),x,"f","x"),budget)[0])
    a,b = BASE,(RAISE,numeral(j))
    head,cost = reduce_both(app(BRANCH,numeral(m),a,b,"left","right"),budget)
    return total(a),total(b),head,cost


def family(m):
    if type(m) is not int or m<4:
        raise ValueError("at least four pairs")
    # One-based slots A2..A(m+1), B2..B(m+1), E, with dummy 0.
    def a(i):
        return i-1
    def b(i):
        return i+m-1
    d,e = 2*m,2*m+1
    rows = [(0,b(3)),(b(2),b(2))]+[(b(i-1),b(i)) for i in range(4,m+2)]
    rows += [(0,a(4)),(a(2),a(3))]+[(a(i-2),a(i+1)) for i in range(4,m+1)]
    rows += [(d,e),(a(m-1),a(m))]
    return tuple((r,) for r in rows)

def least_real(m):
    return (*range(2,m+2),F(5,2),*range(3,m+2),m)


def margins(rows,v):
    w = (0,*v)
    return tuple(2*w[i]-w[j]-w[k] for i,((j,k),) in enumerate(rows,1))


def response(m,j):
    """Column j of the inverse, in linear many exact arithmetic operations.

    Guess B2, then propagate the B equations upwards. Only D=E+s_D
    remains at the end. Use scaled integers until the last substitution.
    """
    def sweep(seed,force):
        s = [0]*(2*m+1)
        s[j] = force
        def a(i):
            return s[i-2]
        def b(i):
            return s[m+i-2]
        t = [0,0,seed]
        t.append((2*seed+a(2)+a(3)+2*b(3))//3)
        t.append(4*seed-t[3]-a(4)-2*b(2))
        def twice(i):
            if i==2:
                return t[3]+a(i)
            if i==3:
                return 2*t[2]+a(i)
            return t[i-1]+t[i]+a(i)
        for i in range(4,m+1):
            t.append(3*t[i]-twice(i-2)-a(i+1)-2*b(i))
        e4 = twice(m-1)+twice(m)+2*s[-1]
        v = [2*twice(i) for i in range(2,m+2)]+[4*x for x in t[2:]]+[e4]
        return v,4*t[-1]-e4-4*b(m+1)
    base,d = sweep(0,3)
    ray,r = sweep(3,0)
    return tuple(F(x*r-y*d,12*r) for x,y in zip(base,ray))


def contact(m,j):
    rows = family(m)
    v = response(m,j)
    assert min(v)>=0 and max(v)==v[j] and v[j]<=least_real(m)[j]
    assert margins(rows,v)==tuple(int(i==j) for i in range(len(v)))
    assert v[m-1]+v[-2]==1+int(j==2*m-1)
    return max(x/(m+2-y) for x,y in zip(v,least_real(m)))


def check_rows(m):
    rows = family(m)
    n = len(rows)
    l = least_real(m)
    assert margins(rows,l)==(1,)*n
    w = (*range(3,m+3),*range(3,m+3),m+1)
    assert feasible(rows,w) and max(w)==m+2
    assert close_grid(rows,1,[0]*n)==w
    if m<=5:
        assert run(2,rows)[1][-1]==w
    matrix = [columns(2,n,i,r) for i,(r,) in enumerate(rows,1)]
    u = (-1,)*m+(1,)*m+(0,)
    v = (1,)*m+(-1,)*(m-1)+(0,-1)
    for j,col in enumerate(zip(*matrix)):
        assert sum(col[:m])==int(j==2*m-1)-2*u[j]
        assert sum(col[m:2*m-1])+col[-1]==int(j==m-1)-2*v[j]
        assert col[-2]==u[j]+v[j]
    if m<=12:
        for i,col in enumerate(zip(*inverse(matrix))):
            assert response(m,i)==col
            contact(m,i)
    return w

def prefix(m,t):
    """Certify forced signs from cap contacts without listing split normals."""
    size = 3*t+4
    assert 1<=t and size<=m
    rows = family(m)
    incoming = [[] for _ in rows]
    for i,((j,k),) in enumerate(rows):
        for x in j,k:
            if x:
                incoming[x-1].append(i)
    def a(i):
        return i-2
    def b(i):
        return m+i-2
    delta = F(1,2**(6*t+6))
    assert all(contact(m,j)<=F(1,2)+delta for i in range(2,size+1) for j in (a(i),b(i)))
    assert 2*(size-3)==6*t+2
    assert incoming[b(2)]==[a(3)]*2
    assert [i for i,((j,k),) in enumerate(rows) if not j or not k]==[a(2),b(2)]
    # Each edge doubles the current error and adds at most delta.
    sign = {b(2):1,a(2):-1,a(3):-1}
    err = delta
    for i in range(3,size):
        source = a(max(2,i-2))
        prev = a(2 if i==3 else i)
        assert b(i) in incoming[source] and sign[source]==-1
        assert len(incoming[source])==2 and all(b(2)<=p<=b(size) for p in incoming[source])
        assert incoming[b(i)]==[prev,a(i+1)] and sign[prev]==-1
        err = 2*err+delta
        assert err<F(1,4)
        err = 2*err+delta
        assert err<F(1,4)
        sign[a(i+1)] = -1
    for i in range(4,size-2,3):
        j = b(2 if i==4 else i-1)
        assert incoming[a(i)]==[j,b(i+2)] and sign[j]==1
        assert sign[a(i)]==sign[a(i+2)]==sign[a(i+3)]==-1
        sign[b(i+2)] = 1
    assert sum(x==1 for x in sign.values())==t+1


def tail_bound(t):
    size = 3*t+4
    m = 144*(t+2)
    steps = 6*(7*t+14)
    assert size<=2**(t+2) and F(8,9)**6<F(1,2)
    assert size+3*steps+2*size+2<=m
    assert size*F(8,9)**steps<=F(1,2**(6*t+12))


def exact_four():
    rows = family(4)
    low,cap = probes(rows,6)
    points = grid_basis(rows,6)
    assert [max(x.denominator for x in p) for p in points]==[2]*2+[4]*8
    pool = list(candidates(rows,6,points))
    assert len(pool)==1620
    passed = survivors(pool,low,cap)
    u = (-1,)*4+(1,)*4+(0,)
    v = (1,)*4+(-1,)*3+(0,-1)
    expected = {(*w,0) for w in (u,v)}|{(*(-x for x in w),-1) for w in (u,v)}
    assert len(passed)==4 and set(passed)==expected


def check_sk(m,w):
    assert indices(m)==list(range(2,m+2))
    for j in (0,*indices(m)):
        v = [2*x for x in w]
        if j:
            v[m+j-2] += 1
        assert feasible(family(m),v)
        a,b,head,_ = read(m,j)
        assert a==sum(v[:m]) and b==sum(v[m:2*m])
        assert head==("right" if b>a else "left")
        assert v[2*m-1 if head=="right" else m-1]>=m+2


def main(full):
    try:
        indices(4,1)
    except BudgetExhausted:
        pass
    else:
        raise AssertionError("an unfinished list is unknown")
    for m in range(4,13 if full else 7):
        w = check_rows(m)
        if m<=10:
            check_sk(m,w)
    exact_four()
    print("Four pairs require eight counts. Two splits up to reversal.")
    for t in (1,2,4,8,16,32,64,128):
        tail_bound(t)
    for m,t in ([(30,1),(60,4),(100,8),(200,17),(432,37),(576,2)] if full else [(30,1),(60,4)]):
        prefix(m,t)
        print(m,"pairs require at least",t,"negative and",t+1,"positive entries after orientation")


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    main(parser.parse_args().full)
