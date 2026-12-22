"""Product exponent lists without consistent prime names across readings."""
from itertools import combinations, combinations_with_replacement, product
from clock_bit import abstract
from natural_numbers import I, K, NEXT, PLUS, app, numeral
from number_steps import P, ZERO
from partitions import CONS, FOLD, NIL, number
from sk_engine import reduce_both


def runs(mask):
    return (mask & ~(mask<<1)).bit_count()


def reading(row,mask):
    # Each column is a nonempty support mask of one prime.
    return tuple(sorted(x for col in row if (x:=(col&mask).bit_count())))


def witness(r):
    # Mandatory positions alternate with pairs from which exactly one is used.
    sides = [],[]
    for selected in product(range(2),repeat=r):
        base = sum(1<<(3*i+1+j) for i,j in enumerate(selected))
        for flags in product(range(2),repeat=r+1):
            col = base+sum(b<<(3*i) for i,b in enumerate(flags))
            sides[(sum(selected)+sum(flags))%2].append(col)
    return sides


def check_collisions():
    total = 0
    for r in range(1,5):
        n = 3*r+1
        a,b = witness(r)
        assert len(a)==len(b)==4**r and not set(a)&set(b)
        for mask in range(1<<n):
            expected = all(mask>>(3*i)&1 for i in range(r+1)) and all(
                (mask>>(3*i+1)&3) in (1,2) for i in range(r))
            assert (reading(a,mask)!=reading(b,mask))==expected
            assert not expected or runs(mask)>r
            total += 1
    return total


# Bin(k+1,n) = sum over i<n of Bin(k,i), with Bin(0,n)=1.
step = abstract("gi",app(PLUS,("b","i"),("g",(NEXT,"i"))))
LIFT = abstract("bn",app("n",step,(K,ZERO),ZERO))
SUM = abstract("bxv",app(PLUS,("b","x"),"v"))
MOMENT = abstract("h",app(FOLD,(SUM,app("h",LIFT,(K,I))),ZERO))
# Both signs are accumulated before taking a truncated difference.
DIFF = abstract("pn",app("n",P,"p"))


def encode(xs):
    t = NIL
    for x in reversed(xs):
        t = app(CONS,numeral(x),t)
    return t


def common(row,positions):
    base = 0
    for i in range(0,len(positions),2):
        left,right = positions[i],positions[min(i+1,len(positions)-1)]
        base |= (1<<(right+1))-(1<<left)
    k = len(positions)
    sums = [ZERO,ZERO]
    for m in range(k+1):
        for removed in combinations(positions,m):
            mask = base-sum(1<<i for i in removed)
            assert 2*runs(mask)<=k+1
            term = app(MOMENT,numeral(k),encode(reading(row,mask)))
            sums[m%2] = app(PLUS,sums[m%2],term)
    out,cost = reduce_both(app(DIFF,*sums,"f","x"))
    target = sum(1<<i for i in positions)
    assert number(out)==sum(col&target==target for col in row)
    return cost


def search_small():
    # Quotient by global prime renaming before grouping by observations.
    masks = [m for m in range(1,16) if runs(m)==1]
    seen,collisions = {},[]
    for count in range(1,5):
        for row in combinations_with_replacement(range(1,16),count):
            key = tuple(reading(row,m) for m in masks)
            if key in seen:
                collisions.append((seen[key],row))
            seen[key] = row
    assert collisions==[tuple(tuple(sorted(x)) for x in witness(1))]
    return len(seen),collisions


def check():
    print("distinct readings, collisions",search_small())
    costs = []
    for r in (1,2):
        for row in witness(r):
            for k in range(1,2*r+1):
                for pos in combinations(range(3*r+1),k):
                    costs.append(common(row,pos))
    print("SK calls, peak",len(costs),max(costs))
    print("all masks",check_collisions())


if __name__=="__main__":
    check()
