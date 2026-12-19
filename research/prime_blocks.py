"""Count consecutive prime blocks without enumerating all their sums."""
from argparse import ArgumentParser
from bisect import bisect_right
from collections import Counter
from itertools import accumulate
from math import isqrt, log

from circle_order import LE
from natural_numbers import PLUS, I, app, numeral
from number_steps import ZERO
from partitions import number, reduce_both
from prime_steps import sieve


def quotient_counts(x):
    """The sieve in prime_census.pi, retaining all floor quotients."""
    root = isqrt(x)
    grid = sorted(set(range(1, root+1)) | {x//r for r in range(1, root+1)},
                  reverse=True)
    counts = {v:v-1 for v in grid}
    for p in range(2,root+1):
        before = counts[p-1]
        if counts[p] == before:
            continue
        for v in grid:
            if v < p*p:
                break
            counts[v] -= counts[v//p]-before
    return counts


def segment(lo, hi, divisors):
    """Sieve [lo,hi] inside [2,x] with primes through sqrt(x)."""
    flags = bytearray([1])*(hi-lo+1)
    for p in divisors:
        if p*p > hi:
            break
        first = max(p*p, lo+(-lo)%p)
        if first <= hi:
            flags[first-lo::p] = bytes(1+(hi-first)//p)
    return [lo+i for i,b in enumerate(flags) if b]


def near_cut(x, r, count, divisors):
    """Only blocks straddling x/r require actual addition."""
    if r == 1:
        return count
    t = x//r
    radius = r*t.bit_length()
    need = min(count,r-1)
    while True:
        lo, hi = max(2,t-radius), min(x,t+radius)
        local = segment(lo,hi,divisors)
        split = bisect_right(local,t)
        if split >= need and (len(local)-split >= r-1 or hi == x):
            break
        if lo == 2 and hi == x:
            raise AssertionError("quotient count disagrees with sieve")
        radius *= 2
    prefix = list(accumulate(local, initial=0))
    total = count-need
    for i in range(split-need,split):
        if i+r > len(local) or prefix[i+r]-prefix[i] > x:
            break
        total += 1
    return total


def profile(x):
    if x < 1:
        raise ValueError("positive endpoint required")
    counts = quotient_counts(x)
    h = max(1, int(x**(1/3)))
    # For r > h the last r primes here must already cost more than x.
    end = min(x, max(2*x//h, isqrt(x)))
    while True:
        primes = [i for i,b in enumerate(sieve(end)) if b]
        if end == x or (len(primes)>h and sum(primes[-h-1:]) > x):
            break
        end = min(x,2*end)
    divisors = primes[:bisect_right(primes,isqrt(x))]
    prefix = list(accumulate(primes, initial=0))
    k = bisect_right(prefix,x)-1
    rows, upper = [], []
    for r in range(1,k+1):
        q = counts[x//r]
        if r <= h:
            value = near_cut(x,r,q,divisors)
        else:
            low, high = 0, min(q,len(primes)-r+1)
            while low < high:
                m = (low+high)//2
                if prefix[m+r]-prefix[m] <= x:
                    low = m+1
                else:
                    high = m
            value = low
        assert 1 <= value <= q and q-value < r
        rows.append(value)
        upper.append(q)
    assert all(a>=b for a,b in zip(rows,rows[1:]))
    return rows, upper


def bias(rows):
    return sum(rows[::2])-sum(rows[1::2])-2*(len(rows)%2)

def direct(block, x):
    rows, hits = Counter(), Counter()
    for i in range(len(block)):
        s = 0
        for j in range(i,len(block)):
            s += block[j]
            if s > x:
                break
            hits[s] += 1
            rows[j-i+1] += 1
    return [rows[i] for i in range(1,len(rows)+1)], hits


def add(terms):
    out = ZERO
    for t in reversed(terms):
        out = app(PLUS,t,out)
    return out


def sk_rows(block, x):
    # All nonempty slices are compiled. No sums or tests are precomputed.
    values = [numeral(p) for p in block]
    terms = []
    for r in range(1,len(values)+1):
        terms.append(add([app(LE,add(values[i:i+r]),numeral(x),I,ZERO)
                          for i in range(len(values)-r+1)]))
    rows = []
    for term in terms+[add(terms)]:
        normal, cost = reduce_both(app(term,"f","x"),500000)
        rows.append((number(normal),cost))
    return rows


def compare(x):
    primes = [n for n,b in enumerate(sieve(x)) if b]
    rows, upper = profile(x)
    ref, hits = direct(primes,x)
    assert rows == ref
    assert upper == [bisect_right(primes,x//r) for r in range(1,len(rows)+1)]
    assert bias(rows) == sum((1 if n%2 else -1)*v for n,v in hits.items())
    if x <= 20:
        read = sk_rows(primes,x)
        assert [v for v,_ in read[:-1]] == rows+[0]*(len(primes)-len(rows))
        assert read[-1][0] == sum(hits.values())
    return sum(rows),len(hits),sum(v==1 for v in hits.values())


def endpoint():
    # Direct verification independent of the window counts.
    q = [i for i,b in enumerate(sieve(524123)) if i >= 139303 and b]
    assert (len(q),q[0],q[-1],sum(q)) == (30430,139303,524123,10**10)


def main():
    parser = ArgumentParser()
    parser.add_argument("--full",action="store_true",help="extend the profile to ten billion")
    parser.add_argument("--oracle",help="path to the independent compiled C check")
    args = parser.parse_args()
    for x in range(1,301):
        compare(x)
    for x in (1000,10000,100000,1000000):
        print("endpoint, total, covered, unique",x,*compare(x))
    for block, expected in [([2,3,5,7,11],(7,6)),([2,3,5,7,8],(6,4))]:
        rows, hits = direct(block,11)
        assert rows == [5,2,1] and (len(hits),sum(v==1 for v in hits.values())) == expected
        run = sk_rows(block,11)
        assert [n for n,_ in run] == [5,2,1,0,0,8]
        print("SK",block,run)
    endpoint()
    for e in range(2,11 if args.full else 7):
        x = 10**e
        rows,upper = profile(x)
        if args.oracle:
            from subprocess import check_output
            assert rows == list(map(int,check_output([args.oracle,str(x)]).split()))
        if e==10:
            assert (len(rows),sum(rows),bias(rows)) == (41709,6450334707,312035795)
            if args.oracle:
                before = list(map(int,check_output([args.oracle,str(x-1)]).split()))
                assert before == [n-int(r==30430) for r,n in enumerate(rows,1)]
        ell = log(x)
        scaled = (sum(rows)/x-log(2))*ell+log(ell)
        print(x,len(rows),sum(rows),sum(upper)-sum(rows),bias(rows),round(scaled,6))


if __name__ == "__main__":
    main()
