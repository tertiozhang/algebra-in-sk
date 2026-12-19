"""Use a single permutation to query every complement-stable chain partition."""
from collections import Counter
from itertools import permutations,product
from math import factorial

from analyze import fmt
from clock_bit import abstract
from euclid import decode
from mirror_chains import add,audit,chains,dual,le,sub
from natural_numbers import I,K,NEXT,app,numeral
from number_steps import ZERO
from prime_coins import INC
from proof_words import CONS
from sk_engine import reduce_both


# A Church word can fold in either direction. Omit ticket zero on the V side.
BACK=abstract("xgu",app("g",app("x",(K,app(CONS,"x","u")),"u")))
VROW=abstract("l",app("l",BACK,I,ZERO))
CELL=abstract("xrn",app("n","x","r"))
STEP=abstract("axr",le("x","a",app(CELL,"x","r"),"r"))
LOOK=abstract("lay",app("l",(STEP,"a"),(K,ZERO),app("y",INC,K)))
# The selector b is K for x=0 and K I for x=1.
d=add("h","h")
a=add(add("y","z"),app("b",ZERO,I))
lower=app(LOOK,app("b","l",(VROW,"l")),"a","y")
upper=app(LOOK,app("b",(VROW,"l"),"l"),sub((NEXT,add("d","d")),"a"),sub("d","y"))
FOLD=abstract("lbyda",le("a","d",lower,upper))
LABEL=abstract("lhbyz",app(FOLD,"l","b","y",d,a))


def ticket(order):
    h=len(order)//2
    return order[:h]+(0,)+order[h:]


def code(order):
    l=ZERO
    for r in reversed(ticket(order)):
        l=app(CONS,numeral(r),l)
    return app(LABEL,l,numeral(len(order)//2))


def read(program,v):
    x,y,z=v
    out,steps=reduce_both(app(program,ZERO if x else K,numeral(y),numeral(z),"f","x"),500000)
    return decode(out),steps


def partition(order):
    b=len(order)
    h=b//2
    assert h>0 and b==2*h and sorted(order)==list(range(1,b+1))
    arms={(x,r):[] for x in (0,1) for r in range(x,b+1)}
    for k in range(b+1):
        for x,row in enumerate((ticket(order),order[::-1])):
            for y,r in enumerate(t for t in row if t<=k):
                arms[x,r].append((x,y,k-x-y))
    def join(u,v):
        return u+[dual(h,z) for z in reversed(v)]
    out={0:join(arms[0,0],arms[0,0])}
    for r in range(1,b+1):
        for x in (0,1):
            out[-r if x else r]=join(arms[x,r],arms[1-x,r])
    return out


def signature(paths):
    return tuple(sorted(tuple(p) for p in paths))


def enumerate_covers(h):
    """Independent exact cover by full path orbits. No middle-pair assumption."""
    b=2*h
    cap=1,b,b
    height=sum(cap)
    vertices=set(product(*(range(e+1) for e in cap)))
    index={x:[] for x in vertices}

    def extend(path,steps):
        if not steps:
            rev=tuple(dual(h,t) for t in reversed(path))
            if rev<path or rev!=path and set(rev)&set(path):
                return
            block=(path,) if rev==path else (path,rev)
            occupied=set(path)|set(rev)
            for v in occupied:
                index[v].append((occupied,block))
            return
        for i in range(3):
            v=list(path[-1])
            if v[i]<cap[i]:
                v[i]+=1
                extend(path+(tuple(v),),steps-1)

    for x in vertices:
        if sum(x)<=b:
            extend((x,),height-2*sum(x))

    def solve(todo,paths):
        if not todo:
            yield signature(paths)
            return
        v=min(todo,key=lambda x:len(index[x]))
        for used,block in index[v]:
            if used<=todo:
                yield from solve(todo-used,paths+block)

    return set(solve(vertices,()))


def terms():
    return dict(label=fmt(LABEL).upper(),one=fmt(I).upper(),next=fmt(NEXT).upper(),
                zero=fmt(ZERO).upper(),cons=fmt(CONS).upper())


def verify():
    for h in (1,2,3):
        b=2*h
        orders=permutations(range(1,b+1))
        bank=set()
        fixed=Counter()
        for order in orders:
            deck=partition(order)
            audit((1,b,b),list(deck.values()))
            bank.add(signature(deck.values()))
            fixed[tuple(deck[0])]+=1
            if h<=2 or order[0]==1 and order[1]==2:
                program=code(order)
                for r,path in deck.items():
                    for v in path:
                        assert read(program,v)[0]==abs(r)
                        assert r==0 or (r<0)==bool(v[0])
        assert len(bank)==factorial(b)
        assert set(fixed.values())=={factorial(h)**2}
        if h<=2:
            assert bank==enumerate_covers(h)
        print("h",h,"partitions",len(bank),"long chains",len(fixed))
    for h in range(1,21):
        order=tuple(range(h+1,2*h+1))+tuple(range(1,h+1))
        assert signature(partition(order).values())==signature(p for _,p in chains(h))


if __name__=="__main__":
    verify()
