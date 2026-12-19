"""Pair consecutive equal sums, and certify isolation without listing competitors."""
from collections import defaultdict
from itertools import accumulate, combinations, product
from math import comb, gcd, log

from analyze import fmt
from clock_bit import leaves
from natural_numbers import B, app
from prime_blocks import profile
from prime_rotations import C
from prime_steps import sieve
from sk_engine import reduce_both


# Apply this to an arbitrary reader, keeping its first argument fixed.
TURN = B, C


def flip(q):
    a,b,c,d = q
    return a,c,b,d


def read(q, times):
    reader = "read"
    for _ in range(times):
        reader = TURN, reader
    word, cost = reduce_both(app(reader, *map(str,q)), 2000)
    out = []
    for _ in q:
        word,x = word
        out.append(int(x))
    assert word == "read"
    return tuple(reversed(out)),cost


def collisions(seq, x):
    starts = defaultdict(list)
    for i in range(len(seq)):
        s = 0
        for j in range(i,len(seq)):
            s += seq[j]
            if s > x:
                break
            starts[s].append((i,j+1))
    return {a+b:n for n,v in starts.items() for a,b in combinations(v,2)}, starts


def audit_pairs(seq, x):
    pairs, starts = collisions(seq,x)
    prefix = list(accumulate(seq,initial=0))
    separated = touching = overlap = outside = 0
    for q,n in pairs.items():
        a,b,c,d = q
        assert a < c and b < d
        other = flip(q)
        m = prefix[c]-prefix[a]
        assert m == prefix[d]-prefix[b]
        assert (other in pairs) == (m <= x)
        if other in pairs:
            assert pairs[other] == m and flip(other)==q
        if b == c:
            touching += 1
        elif b < c:
            separated += 1
            outside += int(m > x)
        else:
            overlap += 1
    total = sum(comb(len(v),2) for v in starts.values())
    assert total == touching+2*overlap+outside
    assert separated == overlap+outside
    return total,touching,overlap,outside


def parameters(low, high, step):
    if not (0 < low <= high and step>0 and (high-low)%step == 0):
        raise ValueError("positive arithmetic progression required")
    excess = step//gcd(low,step)
    target = excess*low//step + comb(excess,2)
    return (high-low)//step+1-excess, excess, target


def possible(low, high, h, step=1):
    width, _, target = parameters(low,high,step)
    t = min(h,max(0,width//2))
    return t*(width-t) >= target


def witness(low, high, h, step=1):
    """Two adjacent equal sums in a strictly increasing sublist."""
    if not possible(low,high,h,step):
        return None
    width, e, target = parameters(low,high,step)
    k = next(r for r in range(1,min(h,width//2)+1) if r*(width-r)>=target)
    left = [low+step*i for i in range(k+e)]
    q,s = divmod(target,k)
    right = [low+step*(e+q+i+int(i>=k-s)) for i in range(k)]
    return left+right,left,right


def safe(seq, i, h, g, odd_tail=False):
    """odd_tail promises all terms except possibly the first are odd."""
    radius = 2*h+g+int(odd_tail)
    left = max(0,i-radius)
    low = seq[left]
    high = seq[min(len(seq)-1,i+radius)]
    step = 2 if odd_tail and left else 1
    return not possible(low,high,h,step)


def primes(x):
    return [i for i,b in enumerate(sieve(x)) if b]


def examples():
    seq = primes(23)
    pairs,_ = collisions(seq,72)
    return [q for q in sorted(pairs) if q[1]<=q[2] and flip(q) in pairs]


def terms():
    return dict(turn=fmt(TURN).upper(), primes=primes(23), choices=examples())


def audit_isolation(seq, x, odd_tail=False):
    pairs,_ = collisions(seq,x)
    tests = long = 0
    for h in range(1,min(len(seq),5)+1):
        for g in range(4):
            cert = [safe(seq,i,h,g,odd_tail) for i in range(len(seq))]
            failures = len(seq)-sum(cert)
            assert failures*log(1+1/h) <= 2*(2*h+g+int(odd_tail))*log(seq[-1]/seq[0])+1e-10
            for a,b,c,d in pairs:
                if c-b <= g:
                    if b-a<=h:
                        assert not cert[a]
                        tests += 1
                    if d-c<=h:
                        assert not cert[c]
                        tests += 1
                        long += int(b-a > h)
    return tests,long


def fractions(x):
    seq = primes(x)
    g = int(x**(1/3))
    while (g+1)**3<=x:
        g+=1
    while g**3>x:
        g-=1
    h = int(g/log(x))
    rows,_ = profile(x)
    # For each length the valid starts form an initial segment.
    good = []
    for odd_tail in (False,True):
        cert = [safe(seq,i,h,g,odd_tail) for i in range(len(seq))]
        good.append(sum(sum(cert[:n]) for n in rows[:h]))
    return h,g,sum(rows),sum(rows[:h]),*good


def main():
    count = tests = long = checked = 0
    for n in range(1,10):
        for seq in combinations(range(1,11),n):
            count += 1
            t,u = audit_isolation(seq,sum(seq))
            tests += t
            long += u
    for n in range(1,10):
        for rest in combinations(range(3,20,2),n):
            seq = (2,)+rest
            audit_isolation(seq,sum(seq),True)
    assert long
    print("increasing lists, incidences, longer partners",count,tests,long)
    for n in range(1,8):
        for seq in product(range(1,4),repeat=n):
            for x in (sum(seq),sum(seq)//2):
                audit_pairs(seq,x)
                checked += 1
    print("positive list cutoffs",checked)
    # Equal lengths can collide if the list ceases to increase strictly.
    assert safe([3,3],0,1,0) and collisions([3,3],3)[0]
    # Minimum shorter length among all subsets of each small interval.
    trials = 0
    for low,step in product(range(1,19),range(1,6)):
        for span in range(10):
            high = low+span*step
            shortest = span+2
            for size in range(2,span+2):
                for seq in combinations(range(low,high+1,step),size):
                    for a,b,c,d in collisions(seq,sum(seq))[0]:
                        shortest = min(shortest,d-c)
            for h in range(1,span+2):
                trials += 1
                result = witness(low,high,h,step)
                assert (result is not None) == (shortest<=h)
                if result:
                    seq,left,right = result
                    assert low<=seq[0]<seq[-1]<=high
                    assert seq[:len(left)]==left and seq[-len(right):]==right
                    assert all(a<b for a,b in zip(seq,seq[1:]))
                    assert all((a-low)%step==0 for a in seq)
                    assert len(left)-len(right)==step//gcd(low,step)
                    assert len(right)==shortest and sum(left)==sum(right)
    print("interval thresholds",trials)
    samples = examples()
    assert len(samples)==4
    print("turn leaves",leaves(TURN))
    pairs,_ = collisions(primes(1000),1000)
    for q in pairs:
        assert read(q,1)==(flip(q),14)
        assert read(q,2)==(q,28)
    print("SK checks",2*len(pairs))
    for x in [17,40,41,72,100,1000,10000,100000,1000000]:
        seq=primes(x)
        print(x,audit_pairs(seq,x),fractions(x) if x>=1000 else "")
    assert fractions(1000)[1]==10


if __name__=="__main__":
    main()
