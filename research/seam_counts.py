"""Count collisions of distinct-prime sums at the overlap of two intervals."""
from collections import Counter
from itertools import product

from thin_palettes import A,B,coverage,width,grow,prime
from analyze import fmt
from clock_bit import abstract
from natural_numbers import I,K,NEXT,PLUS,app,numeral
from number_steps import ZERO
from proof_words import CONS
from sk_engine import reduce_both
from euclid import decode

PUSH=abstract("xuh",app("h","x","u"))
BACK=abstract("xgu",("g",app(PUSH,"x","u")))
ZIP=abstract("xgu",("u",abstract("yr",app(CONS,app(PLUS,"x","y"),("g","r")))))
MIRROR=abstract("l",app("l",ZIP,(K,ZERO),app("l",BACK,I,ZERO)))
READ=abstract("cfxaz",app("c",app("a","f","x"),"z"))

def mirror(row):
    word=ZERO
    for x in reversed(row):
        word=app(CONS,numeral(x),word)
    out,steps=reduce_both(app(MIRROR,word,app(READ,"cell","f","x"),"end"),2_000_000)
    result=[]
    while out!="end":
        (tag,t),out=out
        assert tag=="cell"
        result.append(decode(t))
    return result,steps

def cards(xs,rounds,slack):
    w=width(coverage(xs),37)
    for j in range(rounds):
        cap=w
        if slack and j>=13:
            cap-=(w+16*j*j-1)//(16*j*j)
        p=next(q for q in range(cap,1,-1) if prime(q))
        yield p
        w+=p


def counts(xs,bound):
    values=[1]+[0]*bound
    for p in xs:
        for n in range(bound,p-1,-1):
            values[n]+=values[n-p]
    return values


def records(xs,rounds,slack):
    more=list(cards(xs,rounds,slack))
    total=sum(xs)
    ds=[]
    for p in more:
        ds.append(total-p)
        total+=p
    v=counts(xs,max(sum(xs),max(ds)))
    best=max(v)
    target=v.index(best)
    for j,(p,d) in enumerate(zip(more,ds)):
        assert 0<=d<p
        row=v[:d+1]
        oracle=[a+b for a,b in zip(row,reversed(row))]
        if d<2500:
            overlap,steps=mirror(row)
            assert overlap==oracle
        else:
            overlap,steps=oracle,None
        high=max(overlap)
        if high>best:
            best=high
            target=p+overlap.index(high)
        yield j,p,d,high,best,target,steps,row
        for n in range(len(v)-1,p-1,-1):
            v[n]+=v[n-p]


def recount(xs,target):
    # Split the cards, ignoring the overlap formula.
    def half(ys):
        sums=[0]
        for p in ys:
            sums+=[s+p for s in sums]
        return Counter(sums)
    k=len(xs)//2
    left,right=half(xs[:k]),half(xs[k:])
    return sum(n*right[target-x] for x,n in left.items())


def terms():
    data={name:fmt(t).upper() for name,t in (
        ("mirror",MIRROR),("cons",CONS),("read",READ),("one",I),("next",NEXT),("zero",ZERO))}
    cases=[]
    for side,xs in zip("AB",(A,B)):
        for slack in (False,True):
            events=list(records(xs,14,slack))
            for j in ((13,) if slack else (0,13)):
                _,p,d,high,best,target,steps,row=events[j]
                cases.append(dict(side=side,slack=slack,j=j,p=p,row=row,steps=steps,
                                  before=events[j-1][4] if j else max(counts(xs,sum(xs)))))
    data["cases"]=cases
    return data


def verify():
    for n in range(5):
        for row in product(range(3),repeat=n):
            assert mirror(row)[0]==[a+b for a,b in zip(row,reversed(row))]
    for xs,lo,hi in ((A,257,266),(B,118,128)):
        for slack in (False,True):
            deck=list(xs)
            ordinary=list(grow(xs,21))
            margin=sum(xs)-width(coverage(xs),37)
            events=list(records(xs,21,slack))
            for j,p,d,high,best,target,steps,row in events:
                assert lo<<j<=p<=hi<<j
                if not slack or j<13:
                    assert p==ordinary[j]
                else:
                    assert 16*j*j*(d-margin)>=sum(deck)-margin
                deck.append(p)
                if j<9:
                    direct=counts(deck,sum(deck))
                    assert max(direct)==best and direct[target]==best
                    assert direct[p:p+d+1]==mirror(row)[0]
                if j in (0,13,20) or j and best>events[j-1][4]:
                    assert recount(deck,target)==best
                    print(xs[0],slack,j,p,d,high,best,target,steps)
            expected={(2,False):9,(2,True):18,(3,False):5,(3,True):8}
            assert events[-1][4]==expected[xs[0],slack]


if __name__=="__main__":
    verify()
