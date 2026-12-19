"""Completion under common admissibility tests. Prime queries use Church numerals."""
from itertools import combinations, product
from math import prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import I, K, NEXT, PLUS, TIMES, app, layers, numeral
from number_steps import ZERO
from prime_cover import small_primes
from sk_engine import reduce_both
from tuple_extensions import signature


FLIP = abstract("b", app("b", ZERO, K))
PICK = abstract("p", app("p", FLIP, K))
E = abstract("p", app(PICK, "p", I, ZERO))
F = abstract("p", app(PICK, "p", ZERO, I))
ADD = abstract("abp", app(PLUS, ("a","p"), ("b","p")))
MUL = abstract("abp", app(TIMES, ("a","p"), ("b","p")))


def terms():
    return {name: fmt(t).upper() for name,t in (
        ("next", NEXT), ("one", I), ("e", E), ("f", F), ("add", ADD), ("mul", MUL))}


def query(op, p, n):
    tree, steps = reduce_both(app(op, numeral(p), "f", "x"))
    assert tree == layers(n), (p,n)
    return steps


def realize(visible, r):
    """Construct the smallest number of marks realizing a finite signature."""
    k = max((len(row) for row in visible.values()), default=1)
    xs, period = [0]*k, 1
    for p in small_primes(k+r):
        row = visible.get(p, (0,))
        assert (1 <= len(row) < p and len(set(row)) == len(row)
                and all(0 <= v < p for v in row))
        assert (p-len(row) <= r) == (p in visible)
        # Combine one new coordinate per slot. No search across integer sets.
        step = period * pow(period, -1, p)
        xs = [(x + (row[i % len(row)]-x)*step) % (period*p)
              for i,x in enumerate(xs)]
        period *= p
    assert len(set(xs)) == k
    assert signature(xs,r) == tuple(sorted(visible.items()))
    return tuple(sorted(xs))


def verify():
    for b,other in [(K,ZERO),(ZERO,K)]:
        assert reduce_both((FLIP,b))[0] == other
    primes = small_primes(101)
    for p in primes:
        e, f = int(p==2), int(p!=2)
        for op,n in [(E,e),(F,f),(app(ADD,E,F),1),(app(MUL,E,F),0),
                     (app(MUL,E,E),e),(app(MUL,F,F),f)]:
            query(op,p,n)
    print("prime queries:",6*len(primes))
    for r in range(1,101):
        ps = small_primes(r+1)
        d = prod(ps[1:])
        for n,even_prime in [(d,True),(d+1,False)]:
            sig = signature((n,),r)
            assert sig == tuple((p,(int((p==2)==even_prime),)) for p in ps)
        assert signature((d*d,),r) == signature((d,),r)
        assert signature((d*(d+1),),r) == signature((0,),r)
        assert signature((2*d,),r) == signature((0,),r)
        assert signature((d,),1) != signature((0,),1)
    # All local choices through k <= 4 and r <= 3, including the blank.
    count = 0
    for r in range(4):
        ps = small_primes(4+r)
        options = [[row for i in range(1,min(p,5)) if p-i<=r
                    for row in combinations(range(p),i)]
                   + ([()] if p-1>r else []) for p in ps]
        for rows in product(*options):
            visible = {p:s for p,s in zip(ps,rows) if s}
            xs = realize(visible,r)
            assert len(xs) == max([1]+list(map(len,rows)))
            count += 1
    print("finite signatures:",count)


if __name__ == "__main__":
    verify()
