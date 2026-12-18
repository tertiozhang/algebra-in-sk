"""Given the support of p(p+1), enumerate ALL matching neighbors, with no cap on n."""
from math import gcd, isqrt, lcm, prod

from clock_bit import abstract
from natural_numbers import K, app, numeral
from prime_branches import RIGHT
from prime_flip_cost import LINEAR
from prime_readings import factors
from sk_engine import reduce_both
from prime_questions import seed, smooth, prime


def power(d, root, k, mod):
    """Power in the quadratic ring, retaining exact small values and large residues."""
    def keep(x):
        return x if x < 2*mod else mod + x % mod
    x, y = 1, 0
    a, b = root
    while k:
        if k & 1:
            x, y = keep(x*a + 4*d*y*b), keep(x*b + y*a)
        k //= 2
        if k:
            a, b = keep(a*a + 4*d*b*b), keep(2*a*b)
    return x, y


def entry(d, root, p):
    if d*root[1] % p == 0:
        return 1
    assert p != 2
    sign = 1 if pow(d, (p-1)//2, p) == 1 else -1
    r = (p-sign)//2
    for q, e in factors(r):
        for _ in range(e):
            if power(d, root, r//q, p)[1] % p:
                break
            r //= q
    assert power(d, root, r, p)[1] % p == 0
    return r


def target(d, support, root):
    """Every requested prime must have appeared. A higher index adds a new prime."""
    k = lcm(*(entry(d, root, p) for p in support))
    radical = prod(support)
    mod = radical**6
    while True:
        _, y = power(d, root, k, mod)
        if y < mod:
            if not smooth(y, support):
                return None
            x = isqrt(1+4*d*y*y)
            assert x*x == 1+4*d*y*y and d*y % radical == 0
            return (x-1)//2, d, k
        if mod // gcd(mod, y) % radical == 0:
            return None
        mod *= mod


def exact(support):
    """Primes are distinct, sorted and include 2."""
    support = tuple(support)
    if tuple(sorted(set(support))) != support or not all(map(prime,support)):
        raise ValueError("use distinct increasing primes")
    if 2 not in support:
        return []
    out = []
    for mask in range(1, 1 << len(support)):
        d = prod(p for i,p in enumerate(support) if mask >> i & 1)
        root = seed(d, support)
        if root:
            row = target(d, support, root)
            if row:
                out.append(row)
    return sorted(out)


# Separate the search from the audit of saved positive results.
OBSERVED = {
    3: (2,3,8), 5: (5,9,15,24,80), 11: (11,32,242),
    17: (17,288), 29: (29,144), 41: (41,287), 89: (89,800),
    257: (257,66048), 929: (929,28799), 4289: (4289,278784),
    4409: (4409,551124), 16001: (16001,2032127),
    65537: (65537,4295098368), 116189: (116189,149999999),
    260609: (260609,133171199),
}
WATCH = (2,3,5,7,17,257,65537)


def scan(lo, hi):
    count = 0
    for p in range(max(3, lo|1), hi+1, 2):
        if prime(p):
            support = tuple(q for q,_ in factors(p+1)) + (p,)
            rows = exact(support)
            assert any(n==p for n,d,k in rows)
            count += 1
            if p <= 10**6:
                assert tuple(n for n,d,k in rows) == OBSERVED.get(p,(p,))
            if len(rows)>1:
                print(p, support, rows, flush=True)
    print("odd primes in interval:",lo,hi,count,flush=True)

def record(n):
    e = dict(factors(n))
    e.update(factors(n+1))  # neighboring arguments have disjoint supports
    return e


def compare(classes):
    forced = {}
    failures = []
    pairs = []
    for p,group in classes.items():
        assert p in group and prime(p)
        reports = {n:record(n) for n in group}
        assert all(r.keys()==reports[p].keys() for r in reports.values())
        for x in group:
            for y in group:
                if not prime(x) or prime(y):
                    continue
                pairs.append((x,y))
                diff = {q for q in reports[x] if (reports[x][q]-reports[y][q])%2}
                if len(diff)==1:
                    forced.setdefault(next(iter(diff)),(x,y))
                if diff.isdisjoint(WATCH):
                    failures.append((x,y))
    return pairs,forced,failures


def examples(max_k):
    """Generate two algebraic families. Do not assume primality."""
    for k in range(1,max_k+1):
        for s in (1,-1):
            t = 2**k+s
            if t<3:
                continue
            p = t*(t+s)-1
            n = p*t - (s==1)
            assert p*(p+1)*(t*t-1) == n*(n+1)
            assert record(n).keys()==record(p).keys()
            if prime(p):
                yield p,n


# On two exponent iterators this selects left iff their parities agree.
AGREE = abstract("ab", app("a", LINEAR, app("b", LINEAR, K)))


def sk_member(actual, candidates):
    """Input bucket lookup by exact support is external. OR of seven-test matches."""
    accept = RIGHT
    for reference in candidates:
        branch = K
        for p in reversed(WATCH):
            branch = app(AGREE,numeral(actual.get(p,0)),numeral(reference.get(p,0)),
                         branch, RIGHT)
        accept = app(branch,K,accept)
    return reduce_both(app(accept,"yes","no"))


def replay(classes):
    tested = steps = 0
    for group in classes.values():
        targets = [record(n) for n in group if prime(n)]
        for n in group:
            result,cost = sk_member(record(n),targets)
            assert result == ("yes" if prime(n) else "no")
            steps += cost
            tested += 1
    print(tested,"SK decisions on mixed classes",steps,"contractions")


def prefix_profile(classes):
    """Record changes in the unique least list, for these complete classes."""
    changes = []
    previous = None
    for bound in [2,*sorted(classes)]:
        need = set()
        for group in classes.values():
            for n in group:
                if n>bound or not prime(n):
                    continue
                left = record(n)
                for m in group:
                    if m<=bound and prime(m):
                        continue
                    right = record(m)
                    need.add(frozenset(q for q in left if (left[q]-right[q])%2))
        forced = tuple(sorted(next(iter(a)) for a in need if len(a)==1))
        assert all(not a.isdisjoint(forced) for a in need)
        if previous!=forced:
            changes.append((bound,forced))
            previous = forced
    return changes


def specialize(classes):
    """Once a whole support class is known, synthesize just its necessary tests."""
    from collections import Counter
    from prime_questions import compile_tree, queries
    from clock_bit import leaves

    depths = Counter()
    steps = size = 0
    for group in classes.values():
        support = tuple(sorted(record(group[0])))
        data = [(n,prod(q for q,e in record(n).items() if e%2)) for n in group]
        fixed,depth,tree = queries(support,data,True)
        assert len(fixed)==depth and set(fixed)<=set(WATCH)
        depths[depth] += 1
        # On these classes the optimal tree uses the same columns as its
        # first optimal fixed set. This need not hold on arbitrary inputs.
        program = compile_tree(fixed,[True,False],tree)
        size += leaves(program)
        for n in group:
            e = record(n)
            args = [app(numeral(e[q]),LINEAR,RIGHT) for q in fixed]
            out,cost = reduce_both(app(program,*args,"yes","no"))
            assert out==("yes" if prime(n) else "no")
            steps += cost
    print("specialized",dict(depths),size,"reader leaves",steps,"contractions")
    return depths


def finite(bound):
    from collections import defaultdict
    from prime_crosscheck import sieve
    primes = set(sieve(bound))
    buckets = defaultdict(list)
    for p in sorted(primes):
        e = record(p)
        buckets[tuple(sorted(e))].append({q:e[q] for q in WATCH if q in e})
    accepted = steps = nonempty = 0
    for n in range(1,bound+1):
        e = record(n)
        candidates = buckets.get(tuple(sorted(e)),())
        answer,cost = sk_member(e,candidates)
        assert (answer=="yes") == (n in primes)
        accepted += answer=="yes"
        nonempty += bool(candidates)
        steps += cost
    print(bound,accepted,steps,nonempty)
    if bound==10**6:
        assert (accepted,steps,nonempty)==(78498,19047050,78513)


def audit():
    from prime_crosscheck import partners
    from prime_questions import PRIMES, classify, neighbors, rank
    from prime_decode import unit
    groups = classify(neighbors(PRIMES[:11]))
    for s,v in groups.items():
        assert [(n,d) for n,d,k in exact(s)] == v
    for d in range(2,100):
        if isqrt(d)**2==d:
            continue
        root = unit(4*d)
        for p in PRIMES:
            if 2*d*root[1]%p:
                assert entry(d,root,p)==rank(root[0],p)
    for p,expected in OBSERVED.items():
        s = tuple(sorted(record(p)))
        assert tuple(n for n,d,k in exact(s))==expected
        assert tuple(sorted(partners(s)))==expected
    pairs,forced,failures = compare(OBSERVED)
    assert len(pairs)==20 and len({p for p,n in pairs})==16
    assert len({n for p,n in pairs})==19
    assert sorted(forced)==list(WATCH) and not failures
    examples_seen = set(examples(10))
    assert {(p,n) for p,n in examples_seen if p<=10**6} <= set(pairs)
    assert (1051649,1025*1051649-1) in examples_seen
    out_of_sample = {1051649:(1051649,1077940224)}
    assert tuple(n for n,d,k in exact(tuple(sorted(record(1051649))))) == out_of_sample[1051649]
    assert not compare(out_of_sample)[2]
    changes = prefix_profile({**OBSERVED,**out_of_sample})
    assert [b for b,qs in changes] == [2,3,5,17,257,16001,65537]
    assert changes[-1][1] == WATCH
    print("prefix changes",changes)
    replay(out_of_sample)
    assert specialize(out_of_sample)=={1:1}
    replay(OBSERVED)
    assert specialize(OBSERVED)=={1:14,3:1}
    finite(128)
    assert sk_member(record(1),[])[0]=="no"
    for a in range(8):
        for b in range(8):
            out = reduce_both(app(AGREE,numeral(a),numeral(b),"yes","no"))[0]
            assert out == ("yes" if (a-b)%2==0 else "no")
    print("prime and composite pairs",len(pairs),"mandatory",forced)
    print("parametric examples",sorted(examples_seen))
    scan(1,2000)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--through", type=int)
    mode.add_argument("--finite", type=int,help="direct SK comparison through this integer")
    parser.add_argument("--from-prime", type=int, default=3)
    args = parser.parse_args()
    if args.finite is not None:
        finite(args.finite)
    elif args.through is None:
        audit()
    else:
        scan(args.from_prime,args.through)
