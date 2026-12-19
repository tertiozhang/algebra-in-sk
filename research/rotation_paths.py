"""Rotation-closed sets of answers along a divisor chain."""
from itertools import product
from math import factorial,gcd

from analyze import fmt
from clock_bit import abstract
from euclid import decode
from natural_numbers import K,NEXT,PLUS,TIMES,app,numeral
from number_steps import ZERO
from sk_engine import reduce_both


# Emit p runs of the previous word with x replaced by p*x+i, i=0,...,p-1.
SEED=abstract("fz",app("f",ZERO,"z"))
emit=abstract("x",("f",app(PLUS,app(TIMES,"p","x"),"i")))
step=abstract("gi",app("w",emit,("g",(NEXT,"i"))))
GROW=abstract("pwfz",app("p",step,(K,"z"),ZERO))
PLAN=abstract("pe",app("e",(GROW,"p"),SEED))
READ=abstract(("cell","f","x","end","w"),app("w",abstract("ut",app("cell",app("u","f","x"),"t")),"end"))


def order(p,e):
    term=app(READ,"cell","f","x","end",app(PLAN,numeral(p),numeral(e)))
    word,cost=reduce_both(term,1000000)
    result=[]
    while word!="end":
        (head,value),word=word
        assert head=="cell"
        result.append(decode(value))
    return result,cost


def terms():
    return dict(plan=fmt(PLAN).upper(),read=fmt(READ).upper(),zero=fmt(ZERO).upper(),
                one=fmt(numeral(1)).upper(),next=fmt(NEXT).upper())


def orbit(v):
    return {v[i:]+v[:i] for i in range(len(v))}


def catalogue(n,b,images=orbit):
    # Enumerate each orbit once. Keep the number of labelled histories ending
    # at a particular vertex distinct from the count of paths of vertex orbits.
    levels=[[] for _ in range(n*b+1)]
    rep={}
    size={}
    for v in product(range(b+1),repeat=n):
        if v in rep:continue
        block=images(v)
        rep.update((u,v) for u in block)
        levels[sum(v)].append(v)
        size[v]=len(block)
    paths={(0,)*n:(1,1)}
    for level in levels[1:]:
        best=min(map(size.get,level))
        assert best==n//gcd(n,sum(level[0]))
        current={}
        for x in level:
            if size[x]!=best:continue
            parents=[rep[x[:i]+(a-1,)+x[i+1:]] for i,a in enumerate(x) if a]
            ways=sum(paths[y][0] for y in parents if y in paths)
            families=sum(paths[y][1] for y in set(parents) if y in paths)
            if ways:current[x]=ways,families
        paths=current
    return paths.get((b,)*n,(0,0))


def regular_polygon(m):
    # Regular action of the 2m symmetries of a regular m-gon on themselves.
    elements=list(product(range(m),range(2)))
    maps=[[elements.index(((r+(-1)**s*i)%m,(s+j)%2)) for i,j in elements]
          for r,s in elements]
    def images(v):
        return {tuple(v[i] for i in perm) for perm in maps}
    return catalogue(2*m,1,images)


def power(n):
    p=next(i for i in range(2,n+1) if n%i==0)
    e=0
    while n%p==0:
        e+=1
        n//=p
    return (p,e) if n==1 else None


def counts(p,e,local):
    m=p**(e-1)
    return (factorial(p)**((m*p-1)//(p-1)),
            factorial(p-1)**((m-1)//(p-1))*local**m)


def verify():
    assert regular_polygon(3)==regular_polygon(5)==(0,0)
    assert min(regular_polygon(4))>0
    local={}
    for n in range(2,17):
        pe=power(n)
        single=catalogue(n,1)
        if pe:
            p,e=pe
            if e==1:local[p]=single[1]
            assert single==counts(p,e,local[p])
        else:
            assert single==(0,0)
        print(n,single)
        if n<=9:
            assert catalogue(n,2)==tuple(x*x for x in single)
        if n<=6:
            assert catalogue(n,3)==tuple(x**3 for x in single)
    assert local[2]==local[3]==1 and local[5]==4
    assert counts(3,2,1)==(1296,2)
    for p,e in ((2,0),(2,1),(2,2),(2,3),(2,4),(2,5),(3,1),(3,2),(3,3),(5,2),(7,1)):
        xs,cost=order(p,e)
        n=p**e
        assert sorted(xs)==list(range(n))
        v=[0]*n
        for i,x in enumerate(xs,1):
            v[x]+=1
            assert len(orbit(tuple(v)))==n//gcd(n,i)
        print("SK",p,e,cost)


if __name__=="__main__":
    verify()
