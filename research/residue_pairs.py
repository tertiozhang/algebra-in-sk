"""Distinguish unordered residue pairs by symmetric observations."""
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from math import factorial, prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, PLUS, app, numeral
from number_choice import V6, choose
from number_division import DIV
from number_remainder import REM
from symmetric_card import read

# Each comparison produces a selector. Only equal digits force the next one.
TIE = abstract("ab", K)
right_digit = abstract("tv", choose(V6, "r", "v", K, app("g","q","t"), (K,I)))
left_digit = abstract("qr", app(DIV,"b","p",right_digit))
LOOK = abstract("pgab", app(DIV,"a","p",left_digit))
PICK = abstract("pexy", app("e",(LOOK,"p"),TIE,"x","y","x","y"))
MINIMUM = abstract("xy", choose(V6,"x","y","x","x","y"))
SUM = abstract("mxy", app(REM,app(PLUS,"x","y"),"m"))
MUL = abstract("mxy", app(REM,app(B,"x","y"),"m"))


def factors(m):
    p = 2
    while p*p <= m:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if e:
            yield p,e
        p += 1
    if m > 1:
        yield m,1


def pick(p,e,x,y):
    for i in range(1,e+1):
        a,b = x % (p**i), y % (p**i)
        if a != b:
            return x if a < b else y
    return x


def run(term,*args):
    return read(app(term,*map(numeral,args)))


def build():
    terms = dict(pick=PICK,minimum=MINIMUM,add=SUM,mul=MUL)
    return {k:fmt(t).upper() for k,t in terms.items()}


def audit_classes(limit):
    total = 0
    for m in range(2,limit+1):
        fs = list(factors(m))
        powers = [p**e for p,e in fs]
        basic, full, refined = set(), set(), Counter()
        for x,y in combinations_with_replacement(range(m),2):
            total += 1
            s = (x+y)%m
            basic.add((s,x*y % m))
            full.add((s,x))
            selected = []
            distinct = 0
            for p,e in fs:
                q = p**e
                a,b = x%q,y%q
                distinct += a != b
                z = pick(p,e,a,b)
                assert z == pick(p,e,b,a)
                assert sorted((z,(s-z)%q)) == sorted((a,b))
                for j in range(1,e):
                    r = p**j
                    assert z%r == pick(p,j,a%r,b%r)
                selected.append(z)
            key = s,tuple(selected)
            refined[key] += 1
            assert refined[key] <= 2**max(0,distinct-1)
        assert len(full) == m*(m+1)//2
        assert (len(basic) == len(full)) == (powers == [m] and fs[0][1] == 1)
        assert (len(refined) == len(full)) == (len(fs) == 1)
        assert (len(basic) == len(refined)) == all(e == 1 for _,e in fs)
        assert len(refined) == prod(q*(q+1)//2 for q in powers)
        for (s,zs),count in refined.items():
            r = sum((s-2*z)%q != 0 for q,z in zip(powers,zs))
            assert count == 2**max(0,r-1)
        if m in (5,6,8,12,18,24,30):
            print(m, "sum/product, compatible, all:", len(basic),len(refined),len(full))
    print("Unordered pairs checked:",total)


def audit_orders():
    # An independent small oracle checks convexity in each raw permutation.
    for m in range(2,9):
        divisors = [d for d in range(2,m) if m%d == 0]
        total = 0
        for order in permutations(range(m)):
            # A partition into d nonempty intervals has exactly d-1 changes.
            if all(sum(a%d != b%d for a,b in zip(order,order[1:])) == d-1
                   for d in divisors):
                total += 1
        fs = list(factors(m))
        p,e = fs[0]
        predicted = factorial(p)**((m-1)//(p-1)) if len(fs) == 1 else 0
        assert total == predicted
        print("Compatible orders mod",m,":", total, "of",factorial(m))


def audit_terms():
    # Check both orders, including ties, at each small prime power.
    cases = 0
    for p,e in [(2,1),(3,1),(5,1),(2,2),(2,3),(3,2)]:
        for x,y in product(range(p**e),repeat=2):
            assert run(PICK,p,e,x,y) == pick(p,e,x,y)
            cases += 1
    examples = [(4,2,1),(5,1,4),(6,0,5),(6,2,3),(8,1,3),(8,5,7),
                (8,2,4),(8,0,6),(9,4,7),(12,0,7),(12,3,4),
                (18,0,3),(18,6,15),(18,9,12)]
    for m,x,y in examples:
        assert run(SUM,m,x,y) == (x+y)%m
        assert run(MUL,m,x,y) == x*y%m
        assert run(MINIMUM,x,y) == run(PICK,m,1,x,y) == min(x,y)
    print(cases, "ordered SK choices,",len(examples),"sum/product/minimum triples")
    print("SK leaves (look, pick):",leaves(LOOK),leaves(PICK))


if __name__ == "__main__":
    audit_classes(96)
    audit_orders()
    audit_terms()
