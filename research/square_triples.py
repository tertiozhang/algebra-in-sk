"""Cross-check short proofs without prescribing their shapes or coefficients."""
from itertools import combinations
from math import isqrt
from missing_squares import CERT, SHOW, cards, evaluate, primes, read
from natural_numbers import app, numeral
from sk_engine import reduce_both


def insert(pivots, row):
    # Integer elimination over Q, without modular tests or rounding.
    while row:
        i = max(row)
        if i not in pivots:
            pivots[i] = row
            return True
        v = pivots[i]
        row = {k:c for k in row.keys() | v.keys()
               if (c:=v[i]*row.get(k,0)-row[i]*v.get(k,0))}
    return False


def leaves(tree):
    (op,u),v = tree
    if op=="card":
        return {tuple(sorted((read(u),read(v))))}
    return leaves(u) | leaves(v)


def check(n=60):
    deck = cards(n)
    targets = primes(isqrt(n))
    found = {p:set() for p in targets}
    tested = 0
    for size in range(1,4):
        for group in combinations(deck,size):
            tested += 1
            pivots = {}
            for a,b in group:
                insert(pivots,{a:1,b:1,a*b:-1})
            for p in targets:
                if not insert(pivots.copy(),{p:2,p*p:-1}):
                    found[p].add(frozenset(group))
    for p in targets:
        predicted = set()
        for q in range(2,n//(p*p)+1):
            if q in (p,p*p):
                continue
            term = app(CERT,numeral(p),numeral(q),SHOW,"plus","minus")
            tree,_ = reduce_both(term)
            assert evaluate(n,tree)==[2*int(i==p)-int(i==p*p) for i in range(n+1)]
            predicted.add(frozenset(leaves(tree)))
        assert predicted==found[p]
    print(len(deck),tested,{p:len(v) for p,v in found.items()})


if __name__=="__main__":
    check()
