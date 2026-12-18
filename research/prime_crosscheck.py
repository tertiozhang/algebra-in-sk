"""Second route to exact prime partner lists. No first-entry indices or 4d periods."""
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod


def strip(x, primes):
    assert x > 0
    for p in primes:
        while x % p == 0:
            x //= p
    return x == 1


def start(d, primes):
    """First period for sqrt(d), possibly norm -1 or odd second coefficient."""
    a0 = isqrt(d)
    R = prod(primes)
    M = R**5
    while True:
        P,Q,A = 0,1,a0
        prev, curr = 1,0
        large, sign = False,1
        while True:
            prev,curr = curr, A*curr + prev
            if curr >= M:
                curr %= M
                large = True
            P = A*Q - P
            Q = (d-P*P)//Q
            sign = -sign
            if Q == 1:
                break
            A = (a0+P)//Q
        if not large:
            break
        if gcd(M//gcd(M, curr), R) == R:
            return None
        M *= M
    if not strip(curr, primes):
        return None
    x = isqrt(d*curr*curr+sign)
    assert x*x - d*curr*curr == sign
    if sign == -1 or curr%2:
        if not strip(x, primes):
            return None
        x,curr = x*x+d*curr*curr,2*x*curr
    assert x*x - d*curr*curr == 1 and curr%2 == 0
    return x, curr//2


def lucas(x, k, mod):
    """Compute U_k for trace 2x. Fast doubling uses two consecutive U values."""
    a,b = 0,1
    for bit in bin(k)[2:]:
        a,b = 2*a*(b-x*a), b*b-a*a
        if bit == "1":
            a,b = b,2*x*b-a
        if mod:
            a,b = a%mod,b%mod
    return a


def smooth_multiplier(x, ell, primes, M):
    # U_ell >= 2**(ell-1). If too large, test valuations by modular doubling.
    while ell > M.bit_length():
        y = lucas(x, ell, M)
        if gcd(M//gcd(M,y), prod(primes)) == prod(primes):
            return None
        M *= M
    exact = lucas(x, ell, None)
    return exact if strip(exact, primes) else None


def factors(n):
    p = 2
    while p*p<=n:
        if n%p == 0:
            yield p
            while n%p == 0:
                n //= p
        p = 3 if p==2 else p+2
    if n>1:
        yield n


def partners(primes, *, reject=None):
    R = prod(primes)
    M = R**5

    @cache
    def possible(p):
        return set(factors((p+1)//2)) | set(factors((p-1)//2))

    def walk(d,x,y,lo):
        missing = [p for p in primes if d*y%p]
        if not missing:
            assert x*x-4*d*y*y == 1
            yield (x-1)//2
            return
        for ell in sorted(set().union(*(possible(p) for p in missing))):
            if ell < lo:
                continue
            u = smooth_multiplier(x,ell,primes,M)
            if u is not None:
                assert any(u%p==0 for p in missing)
                z = y*u
                yield from walk(d,isqrt(1+4*d*z*z),z,ell)

    for length in range(1,len(primes)+1):
        for sel in combinations(primes,length):
            d = prod(sel)
            if reject is not None and reject(d):
                continue
            root = start(d,primes)
            if root:
                yield from walk(d,*root,2)


def sieve(top):
    flags = bytearray([1])*(top+1)
    for p in range(2,top+1):
        if flags[p]:
            yield p
            for j in range(p*p,top+1,p):
                flags[j] = 0


def scan(top, lo=3):
    count = 0
    for p in sieve(top):
        if p<lo or p==2:
            continue
        support = (*factors(p+1),p)
        choices = sorted(partners(support))
        assert choices.count(p) == 1 and len(set(choices)) == len(choices)
        count += 1
        if len(choices)>1:
            print(p,choices,flush=True)
        if count%2000 == 0:
            print("through",p,count,flush=True)
    print("completed",top,count,flush=True)

def audit():
    from prime_questions import PRIMES, classify, neighbors, seed
    for d in range(2,5001):
        if isqrt(d)**2 != d:
            assert start(d,PRIMES[:7]) == seed(d,PRIMES[:7])
    for x in range(2,12):
        a,b = 0,1
        for k in range(100):
            assert a == lucas(x,k,None)
            assert a%77 == lucas(x,k,77)
            a,b = b,2*x*b-a
    groups = classify(neighbors(PRIMES[:11]))
    for s,g in groups.items():
        assert sorted(partners(s)) == [n for n,d in g]
    print("checked both searches on",len(groups),"supports")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int)
    parser.add_argument("--from-prime", type=int, default=3)
    args = parser.parse_args()
    if args.through is None:
        audit()
    else:
        scan(args.through, args.from_prime)
