"""Graph coloring as a counterexample to a divisibility clause."""
from itertools import combinations, product
from math import comb, prod

from clock_bit import abstract, leaves
from natural_numbers import I, K, TIMES, app, numeral
from number_remainder import REM
from prime_readings import factors
from sk_engine import reduce_both


def can_color(size, edges, colors):
    return any(all(c[i] != c[j] for i,j in edges)
               for c in product(range(colors),repeat=size))


def direct(size, n):
    """Every possible edge set of legal product tests on residue assignments."""
    edges = list(combinations(range(size),2))
    valid = [x for x in range(1,n+1) if x*x%n]
    masks = set()
    for row in product(valid,repeat=size):
        mask = sum(1 << k for k,(i,j) in enumerate(edges) if row[i]*row[j]%n == 0)
        masks.add(mask)
    return masks


def graphs():
    checks = 0
    for size in range(1,5):
        edges = list(combinations(range(size),2))
        for n in range(2,17):
            masks = direct(size,n)
            width = len(list(factors(n)))
            for goal in range(1 << len(edges)):
                graph = [e for i,e in enumerate(edges) if (goal >> i) & 1]
                coloring = can_color(size,graph,width)
                assert coloring == any(m&goal == goal for m in masks)
                checks += 1
    return checks


def squarefree_bound(v):
    """Middle-layer products require a different missing prime each."""
    return comb(v,v//2)


def middle(v, width):
    layer = list(combinations(range(v), (v+1)//2))
    assert 1 <= width <= len(layer) == squarefree_bound(v)
    # One fresh prime for each subset. Include it exactly outside that subset.
    primes = (2,3,5,7,11,13,17,19,23,29)[:width]
    assert len(primes) == width
    clauses = [set(row) for row in layer[:width]]
    xs = [prod(p for p,s in zip(primes,clauses) if j not in s) for j in range(v)]
    modulus = prod(primes)
    assert all(prod(xs[j] for j in s)%modulus for s in clauses)
    assert all(prod(xs[j] for j in s|t)%modulus == 0
               for s,t in combinations(clauses,2))
    return modulus, xs


FALSE = K,I
# Predicate for divisibility of a product, using raw Church numerals.
PRODUCT = abstract("mab",app(REM,app(TIMES,"a","b"),"m",(K,FALSE),K))
CYCLE = tuple((i,(i+1)%5) for i in range(5))


def refutation():
    tests = list("abcde")
    out = K
    for a in reversed(tests):
        out = app("h",a,a,FALSE,out)
    for i,j in reversed(CYCLE):
        out = app("h",tests[i],tests[j],out,FALSE)
    return abstract("habcde",out)


def replay(full):
    decide = refutation()
    print("product test and five-cycle",leaves(PRODUCT),leaves(decide))
    cases = steps = 0
    for n in (6,12,30):
        labels = tuple(n//(p**e) for p,e in factors(n))
        successes = 0
        for xs in product(labels,repeat=5):
            expected = all(xs[i] != xs[j] for i,j in CYCLE)
            if not full and xs not in (labels[:2]*2+labels[-1:], labels[:1]*5):
                continue
            term = app(decide, (PRODUCT,numeral(n)), *map(numeral,xs))
            answer,cost = reduce_both(term)
            assert answer == (K if expected else FALSE)
            successes += expected
            steps += cost
            cases += 1
        print(n, "refutations",successes)
        if full:
            assert successes == (30 if n==30 else 0)
    print("cases and contractions",cases,steps)


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    args = parser.parse_args()
    print("graph and divisor checks",graphs())
    for v in range(1,6):
        for k in range(1,squarefree_bound(v)+1):
            middle(v,k)
    print("four variables, six primes",middle(4,6))
    replay(args.full)
