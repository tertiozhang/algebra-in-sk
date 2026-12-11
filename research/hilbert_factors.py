"""Factorizations in Hilbert monoids, with an SK enumerator on two prime generators."""
from collections import Counter
from functools import cache
from math import isqrt, prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import I, K, NEXT, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from partitions import CONS, FOLD, NIL, number, reduce_both
from prime_readings import factors
from strong_divisibility import EQUAL
from zero_returns import ORDER


# Each factorization is itself an action. The three handlers represent p^h, q^h, pq.
PACK = abstract("xyzabcu", app("x", "a", app("y", "b", app("z", "c", "u"))))
more = app("g", "g", "h", (P,"x"), (P,"y"), app("h",NEXT,"z"))
tail = app("x", (K, app("y", (K,more), NIL)), NIL)
WALK = abstract("ghxyz", app(CONS, app(PACK,"x","y","z"), tail))
ROWS = WALK, WALK
both = abstract("yv", app(EQUAL,"r","v",app(ROWS,"h","x","y","r"),NIL))
second = abstract("xr", app(DIV,"b","h",both))
WAYS = abstract("hab", app(DIV,"a","h",second))
SOLVE = abstract("mp", (WAYS,app(ORDER,"m","p")))
emit = abstract("vt", app("m",app("v","a","b","c","x"),"t"))
READ = abstract("mabcxe", app(FOLD,emit,"e"))


def observe(term, actions=("left","right","mixed"), numeric=False):
    base = ZERO if numeric else "base"
    mark = (abstract("nt", app("mark",app("n","f","x"),"t")) if numeric else "mark")
    reader = app(READ,mark,*actions,base,"end")
    out, steps = reduce_both((reader, term))
    rows = []
    while out != "end":
        (tag, value), out = out
        assert tag == "mark"
        if numeric:
            rows.append(number(value))
        else:
            word = []
            while value != "base":
                symbol,value = value
                word.append(actions.index(symbol))
            assert word == sorted(word)
            rows.append(tuple(word.count(i) for i in range(3)))
    return rows, steps


@cache
def factorizations(m, n):
    """Direct unordered multiplicative partitions, retaining only internal atoms."""
    if n % m != 1:
        return ()
    if n == 1:
        return ((),)
    all_rows = set()
    for d in range(m+1, isqrt(n)+1, m):
        if n % d or (n//d) % m != 1:
            continue
        for left in factorizations(m, d):
            for right in factorizations(m, n//d):
                all_rows.add(tuple(sorted(left+right)))
    return tuple(sorted(all_rows)) if all_rows else ((n,),)


def counts(h, a, b):
    if a % h != b % h:
        return []
    return [((a-z)//h, (b-z)//h, z) for z in range(a % h, min(a,b)+1, h)]


def audit():
    split4 = split5 = None
    for m in (4,5):
        for n in range(1, 5001, m):
            rows = factorizations(m, n)
            sizes = sorted(map(len,rows))
            assert all(prod(row)==n for row in rows)
            if m == 4:
                primes = list(factors(n))
                ones = sum(e for p,e in primes if p%4 == 1)
                others = {p:e for p,e in primes if p%4 == 3}
                count = sum(others.values())
                assert set(sizes) == {ones+count//2}
                unique = count <= 2 or count-max(others.values(),default=0) <= 1
                assert (len(rows)==1) == unique
                if len(rows)>1 and split4 is None:
                    split4 = n
            else:
                colors = Counter()
                for p,e in factors(n):
                    colors[p%5] += e
                four_weight = 4*colors[1]+colors[2]+colors[3]+2*colors[4]
                for row in rows:
                    cross = 0
                    for atom in row:
                        residues = tuple(sorted(p%5 for p,e in factors(atom) for _ in range(e)))
                        assert residues in ((1,),(2,3),(4,4),(2,2,4),(3,3,4),(2,2,2,2),(3,3,3,3))
                        cross += residues == (2,3)
                    assert 4*len(row) == four_weight+2*cross
                assert sizes[-1] <= 2*sizes[0]
                if sizes[0]!=sizes[-1] and split5 is None:
                    split5 = n
    assert (split4, split5) == (441, 1296)
    assert factorizations(4,441) == ((9,49),(21,21))
    assert factorizations(5,1296) == ((6,6,6,6),(16,81))
    print("first nonunique mod 4 / first unequal lengths mod 5:", split4,split5)

    for m,p,q,h in ((4,3,7,2),(5,2,3,4),(7,2,11,3)):
        assert pow(p,h,m)==1 and (p*q)%m==1
        assert all(pow(p,k,m)!=1 for k in range(1,h))
        for a in range(6):
            for b in range(6):
                atoms = p**h, q**h, p*q
                expected = {tuple(sorted(t for t,k in zip(atoms,row) for _ in range(k)))
                            for row in counts(h,a,b)}
                assert expected == set(factorizations(m,p**a*q**b))
    steps = []
    for h in (2,3,4):
        exps = [(a,b) for a in range(5) for b in range(5)]
        for a,b in exps + [(2*h,2*h),(h+1,2*h+1)]:
            term = app(WAYS,numeral(h),numeral(a),numeral(b))
            rows,cost = observe(term)
            assert rows == counts(h,a,b)
            steps.append(cost)
        a,b = h+1,2*h+1
        term = app(WAYS,numeral(h),numeral(a),numeral(b))
        heavy = numeral(h),NEXT
        for actions,values in (((NEXT,NEXT,NEXT),[sum(row) for row in counts(h,a,b)]),
                              ((heavy,I,NEXT),[a]*2), ((I,heavy,NEXT),[b]*2)):
            items,cost = observe(term,actions,numeric=True)
            assert items == values
            steps.append(cost)
    for m,p,h in ((4,3,2),(5,2,4),(7,2,3)):
        term = app(SOLVE,numeral(m),numeral(p),numeral(h),numeral(h))
        rows,cost = observe(term)
        assert rows == counts(h,h,h)
        steps.append(cost)
    print("two-reducer observations and peak steps:",len(steps),max(steps))


def build():
    return dict(ways=fmt(WAYS).upper(), order=fmt(ORDER).upper(), read=fmt(READ).upper())


if __name__ == "__main__":
    audit()
