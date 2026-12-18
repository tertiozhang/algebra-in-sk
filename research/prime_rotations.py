"""Compile periodic prime-support questions to closed SK rotations."""
import argparse
from functools import cache
from itertools import combinations, permutations, product
from math import gcd

from clock_bit import abstract, leaves
from natural_numbers import B, I, K, S, app, numeral
from observable_states import selector
from prime_orbits import minimize, pair
from prime_reverse import names
from sk_engine import reduce_both

C = abstract("fab", app("f","b","a"))
ZHANG = ((-4,0,1),3), ((-2,-3,0,1),4)


@cache
def turn(n):
    """Turn n f a b ... z ->* f b ... z a."""
    if n<1:
        raise ValueError("positive cycle length required")
    if n<=2:
        return I if n==1 else C
    return app(B,C,(B,turn(n-1)))


def flags(bits):
    return tuple(K if bit else (S,K) for bit in bits)


@cache
def advance(n):
    codes = [selector(n,i) for i in range(n)]
    return abstract("i", app("i", *codes[1:], codes[0]))


@cache
def wheel(bits, mode):
    n = len(bits)
    f = {"turn":turn, "table":advance}[mode](n)
    return abstract("t", app("t", f, selector(n,0), *flags(bits)))


def two_way():
    # Apply a forward turns and 3*b forward turns, then ask for position 2.
    r = turn(4)
    back = app(B,r,app(B,r,r))
    start = selector(4,0)
    return abstract("ab", app("a", r, app("b", back, start), *flags((0,0,1,0))))


def read(term, *args):
    result,cost = reduce_both(app(term,*(numeral(n) for n in args),"yes","no"))
    assert result in ("yes","no")
    return result=="yes", cost


def compile_test(bits, order):
    if not order:
        return (K,K)
    body = None
    for d,mode in reversed(order):
        mark = tuple(any(bits[i::d]) for i in range(d))
        part = (wheel(mark,mode),"t")
        body = part if body is None else app(part,body,(S,K))
    return abstract("t",body)


def covers(bits):
    """All irredundant conjunctions of single-divisor observations."""
    n = len(bits)
    false = {i for i,bit in enumerate(bits) if not bit}
    cuts = {}
    for d in range(1,n+1):
        if not n%d:
            excluded = {i for i in false if not any(bits[i%d::d])}
            if excluded:
                cuts[d] = excluded
    minimal = []
    for length in range(len(cuts)+1):
        for subset in combinations(cuts,length):
            if any(old.issubset(subset) for old in minimal):
                continue
            if set().union(*(cuts[d] for d in subset)) == false:
                minimal.append(set(subset))
                yield subset


def table():
    m = pair(*ZHANG)
    assert m.line is None and m.modulus==864
    n = len(set(minimize(m).values()))
    assert n == 36
    bits = tuple(i in m.finals for i in range(n))
    assert all((i in m.finals)==bits[i%n] for i in range(m.modulus))
    return bits


def readers(bits):
    for factors in covers(bits):
        for order in permutations(factors):
            for modes in product(("turn","table"),repeat=len(order)):
                strategy = tuple(zip(order,modes))
                yield strategy, compile_test(bits,strategy)


def benchmark(bits):
    costs = {}
    for key,term in readers(bits):
        results = [read(term,i) for i in range(len(bits))]
        assert tuple(b for b,_ in results)==bits
        costs[key] = (leaves(term),sum(n for _,n in results))
    for key,v in costs.items():
        if len(key)==1 or not any(x<=v[0] and y<=v[1] and (x,y)!=v
                                 for x,y in costs.values()):
            print(key,*v)
    print("Readers",len(costs))
    return costs


SHORT = ((4,"table"),(9,"turn"))
FAST = ((9,"table"),(4,"table"))


def divides_support(x, y):
    while x > 1:
        d = gcd(x, y)
        if d==1:
            return False
        x //= d
    return True


def audit(full=False):
    bits = table()
    assert sum(bits)==12
    assert set(covers(bits)) == {(36,), (4,9), (4,18), (9,12), (12,18)}
    costs = benchmark(bits)
    assert len(costs)==34
    assert min(costs,key=lambda k:costs[k][0]) == SHORT
    assert min(costs,key=lambda k:costs[k][1]) == FAST
    assert costs[SHORT]==(261,74826) and costs[FAST]==(277,27414)
    for n in (1,2,4,9,12,18,36):
        xs = [f"x{i}" for i in range(n)]
        assert reduce_both(app(turn(n),"f",*xs))[0] == app("f",*xs[1:],xs[0])
        for i in range(n):
            y,_ = reduce_both(app(advance(n),selector(n,i),*xs))
            assert y == xs[(i+1)%n]

    # Use actual products, independently of the root-based decision.
    bound = 20000 if full else 360
    winners = tuple(compile_test(bits,k) for k in (SHORT,FAST))
    checks = hits = 0
    for t in range(7,bound+1):
        m, r = divmod(t*t-4,3)
        n, s = divmod(t**3-3*t-2,4)
        expected = t%4 != 0 and t%9 in (1,2,7,8)
        assert expected == bits[t%36]
        if not (r or s):
            checks += 1
            x, y = m*(m+1), n*(n+1)
            same = divides_support(x,y) and divides_support(y,x)
            if t<=360:
                assert same == (names(m)|names(m+1) == names(n)|names(n+1))
            assert same == expected
            hits += same
        if t<=(864 if full else 72):
            for term in winners:
                assert read(term,t)[0] == expected
    print("Through",bound,"integral pairs",checks,"hits",hits)
    guard = two_way()
    for a,b in product(range(20 if full else 6),repeat=2):
        assert read(guard,a,b)[0] == ((a-b)%4==2)
    print("Two exponent inputs", leaves(guard),"leaves")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    audit(parser.parse_args().full)
