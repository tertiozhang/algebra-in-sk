"""Extra parity reports on the classical length-two Erdős–Woods family."""
from collections import Counter
from math import lcm, prod
from itertools import combinations

from clock_bit import abstract, leaves
from minimal_option import trees
from natural_numbers import S, K, app, numeral
from prime_colors import prime
from sk_engine import reduce_both
from prime_readings import factors


def pair(k):
    if k < 2:
        raise ValueError("the family starts at k = 2")
    x = (1 << k) - 2
    return x, x << k


def valuation(k, p):
    """v_p(2**k - 1) without expanding 2**k. p is an odd prime."""
    power = p
    v = 0
    while pow(2, k, power) == 1:
        power *= p
        v += 1
    return v


def blind(k, tests):
    """Each watched prime reports the exponent modulo its own positive modulus."""
    return all((k if p==2 else valuation(k,p)) % m == 0 for p,m in tests.items())


def least_even(tests):
    """The least *even* blind index divides every other even blind index."""
    if any(not prime(p) or type(m) is not int or m < 1 for p,m in tests.items()):
        raise ValueError("use primes with positive integer moduli")
    k = lcm(2, tests.get(2,1))
    for p,m in sorted(tests.items()):
        if p != 2:
            k *= p**((-valuation(k,p)) % m)
    return k


def selected(primes):
    """Sorted odd prime input. Implicitly ask about parity at 2."""
    fixed = set()
    for p in primes:
        # A is a product of DISTINCT, previously required odd primes.
        # gcd(A,p-1) is small, even when 2**(2*A) cannot be written out.
        g = prod(q for q,e in factors(p-1) if q in fixed)
        if valuation(2*g,p) % 2:
            fixed.add(p)
            yield p


def primes_to(limit):
    mark = bytearray([1])*(limit+1)
    for i in range(3,limit+1,2):
        if mark[i]:
            yield i
            for j in range(i*i,limit+1,2*i):
                mark[j] = 0


def offspring(p, bound):
    """Find small children by testing q = 1 mod 2p. Missing means beyond bound."""
    if not prime(p) or p<5:
        raise ValueError("use an odd prime at least 5")
    found = {}
    for q in range(2*p+1,bound+1,4*p):
        if prime(q) and valuation(2*p,q)%2:
            sign = pow(2,p,q)
            assert sign in (1, q-1)
            found.setdefault("-" if sign==1 else "+",q)
            if len(found)==2:
                break
    return found

RIGHT = S,K
J = app(S,S,K)
FLIP = app(S,app(S,S,(K,(K,K))),S)
ASK = abstract("e", app("e", FLIP, K))
FIRST = abstract("e", app("e", (K,RIGHT), K))


def blocked(t):
    """Applications of S, S K and S S K cannot reduce to bare K."""
    return t in (S,RIGHT,J) or (isinstance(t,tuple) and blocked(t[0]) and blocked(t[1]))


def search():
    # Require exact normal forms. A budget exception must stop the search.
    hits = []
    total = skipped = 0
    for size in range(1,8):
        for f in trees(size):
            total += 1
            if blocked(f):
                skipped += 1
            elif (reduce_both((f,K),64)[0] == RIGHT and
                  reduce_both((f,RIGHT),64)[0] == K):
                hits.append(f)
    assert hits == [FLIP]
    return total, skipped


BEST = (2,3,7,127,337)
PATH = (2, 3, 7, 43, 431, 863, 8258911)


def first_difference(k, path=BEST):
    """Given local valuations of k, read one separating prime of this path."""
    if k < 2:
        raise ValueError("use k >= 2")
    tail = "more"
    for p in reversed(path):
        e, remaining = 0,k
        while remaining%p == 0:
            e += 1
            remaining //= p
        tail = app(FIRST if p==2 else ASK,numeral(e),f"q{p}",tail)
    return reduce_both(tail)


def valid_edge(p,q):
    """Check a child without writing either giant integer."""
    return (prime(p) and p>=5 and prime(q) and q%4==3 and q>p
            and valuation(2*p,q)%2 == 1)

def best_five():
    # Without 2 one needs at least pi(10**6) questions. With 2, k=2 and
    # k=6 force 3 and 7 respectively. Which fourth question can see k=42?
    assert list(factors(2**6-1)) == [(3,2),(7,1)]
    options = [q for q,e in factors(2**42-1) if e%2]
    assert options == [43,127,337,5419]
    for q in options:
        assert least_even(dict.fromkeys((2,3,7,q),2)) == 42*q < 10**6
    small = [2, *primes_to(336)]
    assert least_even(dict.fromkeys(small,2)) == 229362
    assert blind(229362,dict.fromkeys(small,2))
    for k,p in zip((173,2,6,608622,229362), BEST):
        assert [q for q in (*small,337) if not blind(k,{q:2})] == [p]
    pairs = combinations((q for q in primes_to(337) if q not in (3,7)),2)
    answers = []
    for a,b in pairs:
        probes = (2,3,7,a,b)
        if least_even(dict.fromkeys(probes,2)) > 10**6:
            answers.append(probes)
    assert answers == [BEST]
    assert least_even(dict.fromkeys(BEST,2)) == prod(BEST) == 1797558
    return answers[0]


def verify_inputs(bound):
    # Independently read the change of exponent by modular powers.
    counts = Counter()
    steps = 0
    for k in range(2,bound+1):
        p = next((q for q in BEST if not blind(k,{q:2})),None)
        result, cost = first_difference(k)
        assert result == ("more" if p is None else f"q{p}")
        counts[p] += 1
        steps += cost
    print(bound,counts,steps,"SK contractions")
    return counts


def build():
    from analyze import fmt
    return dict(probes=BEST, terms={k: fmt(t).upper() for k,t in
                (("flip",FLIP),("first",FIRST),("ask",ASK))})


def audit():
    assert search() == (20134,933)
    assert leaves(FLIP) == 7 and leaves(ASK) == 15 and leaves(FIRST) == 11
    # Direct integer checks on the actual pair, independently of the formula.
    for k in range(2,18):
        x,y = pair(k)
        for a,b in ((x,y),(x+1,y+1)):
            assert set(dict(factors(a))) == set(dict(factors(b)))
        for p in (2,3,5,7,11,13,43,127,337):
            def count(n):
                return sum(dict(factors(n+i)).get(p,0) for i in (0,1))
            assert count(y)-count(x) == (k if p==2 else valuation(k,p))
    for tests in ({2:9,3:4,5:2,7:3}, {2:3,3:3,11:2,31:4}):
        t = least_even(tests)
        assert blind(t,tests)
        assert not any(blind(t//p,tests) for p,e in factors(t) if t//p%2==0)
    for primes in ((),(2,3),(2,5,7),(3,7,11,13),(2,3,7,43)):
        for m in (1,2,3,4):
            test = dict.fromkeys(primes,m)
            t = least_even(test)
            assert blind(t,test)
            assert all(i%t==0 or not blind(i,test) for i in range(2,250,2))
    for i,p in enumerate(PATH):
        k = 5 if not i else prod(PATH[:i])
        assert first_difference(k,PATH)[0] == f"q{p}"
        assert [q for q in PATH if not blind(k,{q:2})] == [p]
    assert all(valid_edge(p,q) for p,q in zip(PATH[2:], PATH[3:]))
    assert offspring(7,127) == {"+":43, "-":127}
    assert offspring(43,430) == {}  # search limit, not absence
    assert valid_edge(43,2932031007403)
    print("five",best_five())
    limit = 10**6
    all_odd = list(primes_to(limit))
    assert len(all_odd)==78497
    chosen = list(selected(all_odd))
    assert len(chosen)==68
    assert list(selected(primes_to(1000))) == [3,7,43,127,337,431,863]
    assert 2*prod(selected(primes_to(10000))) == least_even(
        dict.fromkeys(primes_to(10000),2))
    print("through",limit,len(chosen),"forced odd primes",
          len(str(2*prod(chosen))),"digits in the least blind index")
    for k in (2,5,6,42,1806,5334,14154,229362,608622,1797558):
        print(k,first_difference(k))
    assert None not in verify_inputs(1000)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--million",action="store_true")
    if parser.parse_args().million:
        counts = verify_inputs(10**6)
        assert counts == {2:499999, 3:375000, 7:109375, 127:15503, 337:122}
    else:
        audit()
