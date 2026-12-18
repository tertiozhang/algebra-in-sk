"""Prime supports of b^n - 1 and a classification for shared-base partners."""
from itertools import product
from math import gcd

from clock_bit import abstract, leaves
from natural_numbers import I, K, NEXT, TWO, app, numeral
from number_remainder import REM
from partitions import CONS, FOLD, NIL, convert, encode
from perfect_divisors import OPEN
from prime_readings import factors
from prime_reverse import matches, names, reference
from sk_engine import reduce_both
from strong_divisibility import EQUAL

FALSE = K, I
# OPEN sends the 2-part and the odd part to a continuation. Inspect the latter.
EXCEPTION = abstract("b", app(OPEN, (NEXT,"b"), (K,(EQUAL,I)), FALSE))
DIVIDES = abstract("nm", app(REM,"m","n",(K,FALSE),K))
INCLUDED = abstract("bnm", app(DIVIDES,"n","m", K,
                               app(EQUAL,"n",TWO,(EXCEPTION,"b"),FALSE)))


def power_two(t):
    return t > 0 and t & (t-1) == 0


def predicts(b,n,m):
    return m%n == 0 or (n==2 and power_two(b+1))


def shared_base(k,u):
    """For k,u > 1 test proportionality of their prime exponent vectors."""
    if k<=1 or u<=1:
        return False
    a,b = dict(factors(k)), dict(factors(u))
    if a.keys() != b.keys():
        return False
    q = next(iter(a))
    return all(a[p]*b[q]==a[q]*b[p] for p in a)


def partner_audit():
    total = hits = regular = 0
    for b,a,c,s in product(range(2,11), range(1,5), range(1,5), (-1,1)):
        k,u = b**a, b**c
        x = (k-s)*u-1
        if x<2:
            continue
        assert shared_base(k,u)
        before = names(x) | names(x+1)
        after = names(k*x) | names(k*x+s)
        assert before <= after
        same = matches(x,k,s)
        assert same == (a==c and power_two(k+s))
        total += 1
        hits += same
    other = []
    for k,s,x,m in reference():
        u,r = divmod(x+1,k-s)
        if r or not shared_base(k,u):
            other.append((k,x))
            continue
        assert u==k and power_two(k+s) and matches(x,k,s)
        regular += 1
    assert regular==40 and len(other)==6
    print("shared-base tuples, hits",total,hits,"archived rows outside condition",other)


# For a union, the two exceptional indices may split or disappear.
def expand(b, row):
    for n in row:
        if b==2 and n==1:
            continue
        if b==2 and n==6:
            yield from (2,3)
        elif n==2 and power_two(b+1):
            yield 1
        else:
            yield n


def canonical(b, row):
    keep = set(expand(b,row))
    return tuple(sorted(n for n in keep if not any(m!=n and m%n==0 for m in keep)))


def shortest(b, row):
    keep = set(canonical(b,row))
    if b==2 and {2,3} <= keep:
        keep.difference_update((2,3))
        keep.add(6)
    return tuple(sorted(keep))


def union_audit():
    from itertools import combinations
    checks = classes = 0
    for b in range(2,11):
        # Increasing lengths make the first occurrence a minimum in this box.
        forward, backward = {}, {}
        for width in range(11):
            for row in combinations(range(1,11),width):
                support = frozenset().union(*(names(b**j-1) for j in row))
                rep = canonical(b,row)
                best = shortest(b,row)
                assert forward.setdefault(support,(rep,width)) == (rep,len(best))
                assert backward.setdefault(rep,support) == support
                assert frozenset().union(*(names(b**j-1) for j in best)) == support
                checks += 1
        classes += len(forward)
    print("unions and distinct classes summed over bases",checks,classes)


# Scott lists. Only the source needs to be expanded for the inclusion test.
as_is = app(CONS,"n","l")
base_two = app(EQUAL,"n",I,"l", app(EQUAL,"n",numeral(6),
                app(CONS,TWO,app(CONS,numeral(3),"l")),as_is))
other = app(EQUAL,"n",TWO,app(EXCEPTION,"b",app(CONS,I,"l"),as_is),as_is)
EXPAND = abstract("b",app(FOLD,abstract("nl",app(EQUAL,"b",TWO,base_two,other)),NIL))
ANY = abstract("nt",app(FOLD,abstract("mr",app(DIVIDES,"n","m",K,"r")),FALSE,"t"))
ALL = abstract("tu",app(FOLD,abstract("nr",app(ANY,"n","t","r",FALSE)),K,"u"))
COVER = abstract("but",app(ALL,"t",app(EXPAND,"b","u")))


def union_sk(full):
    examples = [(),(1,),(2,),(3,),(6,),(2,3),(4,9),(2,2,6)]
    pairs = list(product(examples,repeat=2)) if full else [
        ((1,),()), ((6,),(2,3)), ((2,3),(6,)), ((6,),(3,)), ((2,),(1,)), ((),())]
    count = steps = 0
    for b in (2,3,5,7):
        supports = {row:frozenset().union(*(names(b**n-1) for n in row)) for row in examples}
        for row in examples:
            assert convert(app(EXPAND,numeral(b),encode(row)))[0] == tuple(expand(b,row))
        for u,t in pairs:
            answer,cost = reduce_both(app(COVER,numeral(b),encode(u),encode(t)))
            assert answer==(K if supports[u]<=supports[t] else FALSE)
            count += 1
            steps += cost
    print("union SK leaves, comparisons, contractions",leaves(COVER),count,steps)


def audit():
    count = exceptional = 0
    for b in range(2,25):
        labels = {j:names(b**j-1) for j in range(1,13)}
        for n,m in product(labels,repeat=2):
            yes = labels[n] <= labels[m]
            assert yes == predicts(b,n,m)
            assert labels[n] & labels[m] == labels[gcd(n,m)]
            count += 1
            exceptional += yes and m%n!=0
    print("direct inclusion and intersection",count,"extra inclusions",exceptional)
    partner_audit()


def replay(full):
    cases = product(range(2,9), range(1,9), range(1,9)) if full else (
        (2,1,3),(2,6,3),(2,6,12),(3,2,1),(7,2,3),(5,2,3),(4,3,6),(3,4,1))
    count = total = 0
    for b,n,m in cases:
        t = app(INCLUDED,numeral(b),numeral(n),numeral(m))
        out, cost = reduce_both(t)
        assert out == (K if names(b**n-1)<=names(b**m-1) else FALSE)
        total += cost
        count += 1
    print("SK leaves, comparisons, contractions",leaves(INCLUDED),count,total)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    audit()
    full = parser.parse_args().full
    replay(full)
    union_audit()
    union_sk(full)
