"""Exact decimal periods. Long division in SK and sparse inverse search."""
from functools import lru_cache
from math import gcd, lcm, prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, app, numeral
from number_division import DIV
from partitions import CONS, NIL, convert, number, reduce_both
from prime_readings import factors
from strong_divisibility import EQUAL, GCD

TEN = numeral(10)
EMIT = abstract("gmqr",app(CONS,"q",app(EQUAL,"r",I,NIL,app("g","g","m","r"))))
WALK = abstract("gmr",app(DIV,app(B,TEN,"r"),"m",app(EMIT,"g","m")))
CYCLE = abstract("m",app(WALK,WALK,"m",I))
JOIN = abstract("ab",app(DIV,app(B,"a","b"),app(GCD,"a","b"),K))
SAFE = abstract("mz",app(EQUAL,"m",I,"z",app(EQUAL,app(GCD,"m",TEN),I,(CYCLE,"m"),"z")))


def expansion(m):
    """Direct long division, returning the prefix and the shortest repeating tail."""
    assert m >= 2
    seen, digits, r = {}, [], 1
    while r and r not in seen:
        seen[r] = len(digits)
        q,r = divmod(10*r,m)
        digits.append(q)
    i = seen[r] if r else len(digits)
    return tuple(digits[:i]),tuple(digits[i:])


def below(n,limit):
    """Minimum denominator at most limit, or None. Count distinct modular tests."""
    assert n >= 1 and limit >= 1
    if n == 1:
        return ((3,) if limit >= 3 else None),0
    fs = tuple(factors(n))
    full = (1 << len(fs))-1
    tested = set()

    @lru_cache(None)
    def cover(m):
        tested.add(m)
        if pow(10,n,m) != 1:
            return 0
        return sum(1 << i for i,(p,_) in enumerate(fs) if pow(10,n//p,m) != 1)

    # An indispensable power of a prime dividing n may miss the progression.
    exceptions = set()
    for p,_ in fs:
        if p in (2,5):
            continue
        q = p
        while q <= limit:
            exceptions.add(q)
            q *= p

    @lru_cache(None)
    def price(s):
        size = prod(p**e for i,(p,e) in enumerate(fs) if s >> i & 1)
        cap = limit if s == full else limit//(n//size+1)
        best = min((m for m in exceptions if size < m <= cap and cover(m)&s == s),
                   default=cap+1)
        # For ordinary prime components, size divides the prime minus one.
        # Any composite passing the same tests is also a usable witness.
        for m in range(size+1,best,size):
            if gcd(m,10) == 1 and cover(m)&s == s:
                return m
        return best if best <= cap else None

    @lru_cache(None)
    def solve(mask):
        if not mask:
            return 1,()
        cost, parts = limit+1,None
        s = mask
        while s:
            if s & (mask & -mask):
                q = price(s)
                if q is not None and q < cost:
                    rest, tail = solve(mask ^ s)
                    if q*rest < cost:
                        cost, parts = q*rest,(q,)+tail
            s = (s-1)&mask
        return cost,parts

    cost,parts = solve(full)
    if parts is not None:
        assert prod(parts) == lcm(*parts) == cost and cover(cost) == full
    return parts,len(tested)


def prime_period(n,witness):
    """For prime n > 3, certify a prime repunit by a full-order element."""
    assert n > 3 and list(factors(n)) == [(n,1)]
    r = (10**n-1)//9
    if pow(witness,r-1,r) == 1 and all(pow(witness,(r-1)//p,r) != 1
                                       for p,_ in factors(r-1)):
        return r
    return None


def search(n,rounds):
    """Double a relative budget. A miss gives a lower bound only."""
    assert rounds >= 1
    tested = 0
    for i in range(1,rounds+1):
        limit = n*2**i
        parts,count = below(n,limit)
        tested += count
        if parts is not None:
            return parts,limit,tested
    return None,limit,tested


def build():
    terms = dict(cycle=CYCLE,safe=SAFE,join=JOIN)
    examples = []
    for n in (12,10,6,3,4,2,1,5,24):
        parts,_,_ = search(n,10)
        m = prod(parts)
        # The sparse search can return a composite witness such as 451.
        # Pass its individual prime powers to the SK long-division program.
        examples.append(dict(n=n,m=m,parts=tuple(p**e for p,e in factors(m))))
    return dict(terms={k:fmt(t).upper() for k,t in terms.items()},examples=examples)


def audit():
    # Independent oracle, including terminating decimals and preperiods.
    first = {}
    bound = 2000
    for m in range(2,bound+1):
        prefix,digits = expansion(m)
        if digits:
            first.setdefault(len(digits),m)
        if gcd(m,10) == 1:
            assert not prefix and digits
            assert (10**len(digits)-1)//m == int(''.join(map(str,digits)))
    for n in range(1,bound+1):
        parts,_ = below(n,bound)
        assert (prod(parts) if parts else None) == first.get(n)
        if parts:
            assert below(n,first[n]-1)[0] is None
    print("Direct denominators, distinct periods:",bound-1,len(first))
    for n in (3,6,10,12,42,105,420,840,2520,27720,360360):
        parts,limit,tests = search(n,12)
        print("Target, components, cap, summed tests:",n,parts,limit,tests)
        if parts:
            m = prod(parts)
            assert below(n,m-1)[0] is None
            if m <= 50000:
                assert len(expansion(m)[1]) == n
    big = 1530121
    assert prod(search(360360,12)[0]) == big
    assert below(360360,big-1) == (None,146)
    x = 1
    for i in range(1,360361):
        x = (10*x)%big
        assert (x == 1) == (i == 360360)
    assert search(19,12)[0] is None
    assert prime_period(19,3) == 1111111111111111111
    assert prime_period(19,1) is None and prime_period(5,3) is None
    assert search(12,10)[0] == (101,7)
    assert search(840,10)[0] is not None and prod(search(840,10)[0]) == 36281


def audit_sk():
    assert [leaves(t) for t in (CYCLE,JOIN)] == [707,1057]
    cases = build()["examples"]
    moduli = {m for row in cases for m in row["parts"]} | {9,13,17,37}
    peak = 0
    sizes = {}
    for m in sorted(moduli):
        digits,cost = convert(app(SAFE,numeral(m),"miss"))
        assert digits == expansion(m)[1]
        sizes[m] = len(digits)
        peak = max(peak,cost)
    for m in (0,1,2,5,6,10,12,25):
        out,cost = reduce_both(app(SAFE,numeral(m),"miss"))
        assert out == "miss"
        peak = max(peak,cost)
    for row in cases:
        a,*rest = row["parts"]
        term = numeral(sizes[a])
        for b in rest:
            term = app(JOIN,term,numeral(sizes[b]))
        out,cost = reduce_both(app(term,"f","x"))
        assert number(out) == row["n"] == len(expansion(row["m"])[1])
        peak = max(peak,cost)
    print("SK cycles, rejected inputs, targets and peak:",len(moduli),8,len(cases),peak)


if __name__ == "__main__":
    import sys
    # The two recursive reference reducers descend inside the numeral for 101.
    sys.setrecursionlimit(max(4500,sys.getrecursionlimit()))
    audit()
    audit_sk()
