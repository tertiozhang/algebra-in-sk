"""Read a factorization as a coverage bound and a constructive divisor program."""
from collections import Counter
from functools import lru_cache

from analyze import fmt
from clock_bit import abstract, leaves
from inverse_sigma import BLOCK, geometric
from natural_numbers import B, I, K, NEXT, app, numeral
from number_choice import V6, choose
from partitions import CONS, FOLD, NIL, READ, number, reduce_both
from prime_readings import factors, record
from unit_fractions import divisors

# g d is the old action with every divisor scaled by d.
grow = abstract("av", app(B, ("a",app(B,"p","v")), ("g","v")))
LAYER = abstract("peg", app("e",grow,"g"))
DONE = abstract("ugz", app("z","u",("g",I)))
advance = app("f",app(B,"u",app(BLOCK,"p","e")),app(LAYER,"p","e","g"))
halt = app(DONE,"u","g")
PASS = abstract("pefug", (choose(V6,"p",(NEXT,"u"),I,I,(K,halt)),advance))
base = abstract("d", ("r",("h","d")))
RUN = abstract("crh",app("c",PASS,DONE,"r",base))
LIMIT = abstract("cr",app(RUN,"c","r",I,K))

# A target is a stack of ticks. Underflow skips this divisor and restores the stack.
TICK = abstract("tab", ("a","t"))
pop = abstract("gl",app("l","g",("f","t")))
keep = abstract("l",app(CONS,"d",("f","l")))
TAKE = abstract("dft",app("d",pop,keep,"t"))
emit = app("a",app("w",(K,NIL),app("x",TICK,NIL)))
query = abstract("uwab",(choose(V6,"x","u",I,I,(K,"b")),emit))
PICK = abstract("crx",app(RUN,"c","r",TAKE,query))


def card(n):
    return record(list(factors(n)))


def limit(n, r):
    out, steps = reduce_both(app(LIMIT,card(n),numeral(r),"f","x"))
    return number(out), steps


def pick(n, r, x):
    read = app(FOLD,app(READ,"pair","f","x"),"end")
    out, steps = reduce_both(app(PICK,card(n),numeral(r),numeral(x),read,"outside"))
    if out == "outside":
        return None, steps
    pieces = []
    while out != "end":
        (tag,d), out = out
        assert tag == "pair"
        pieces.append(number(d))
    return tuple(pieces), steps


EXAMPLES = (1, 6, 10, 12, 16, 25, 66, 70)


def coverage(n, r):
    """Return the guaranteed interval end, first blocking prime and program order."""
    u, order = r, [1]*r
    for p,e in factors(n):
        if p > u+1:
            return u, p, order
        u *= geometric(p,e)
        order = [d*p**j for j in range(e,-1,-1) for d in order]
    return u, None, order


def copies(n):
    prefix, need = 1, 1
    for p,e in factors(n):
        need = max(need, (p-2)//prefix+1)
        prefix *= geometric(p,e)
    return need


def greedy(order, x):
    pieces = []
    for d in order:
        if d <= x:
            pieces.append(d)
            x -= d
    assert x == 0
    return tuple(pieces)


def independent(ds, r):
    # Bit i records reachability of i. Each shift uses a coin exactly once.
    bits = 1
    for d in ds:
        for _ in range(r):
            bits |= bits << d
    return (bits ^ (bits+1)).bit_length()-2


def beyond(n, r, u):
    """Factor out the complete prefix. The suffix uses each scale at most u times."""
    prefix = 1
    for p,e in factors(n):
        if p > u+1:
            break
        prefix *= p**e
    q = n//prefix
    scales = list(reversed([1]+divisors(q)))
    capacity = [0]
    for d in reversed(scales):
        capacity.append(capacity[-1]+d*u)

    @lru_cache(None)
    def solve(i, x):
        if x == 0:
            return ()
        if x < 0 or x > capacity[len(scales)-i]:
            return None
        d = scales[i]
        room = capacity[len(scales)-i-1]
        lo = max(0,(x-room+d-1)//d)
        for c in range(min(u,x//d),lo-1,-1):
            rest = solve(i+1,x-c*d)
            if rest is not None:
                return ((d,c),)+rest if c else rest
        return None
    return lambda x: solve(0,x)


def check_all():
    checked = 0
    for n in range(1,101):
        for r in (1,2):
            u, _, order = coverage(n,r)
            solve = beyond(n,r,u)
            sums = {0}
            for d in range(1,n+1):
                if n%d == 0:
                    for _ in range(r):
                        sums |= {s+d for s in sums}
            for x in range(r*sum(d for d in range(1,n+1) if n%d == 0)+2):
                result = solve(x)
                assert (result is not None) == (x in sums)
                if result is not None:
                    pieces = [d*y for d,c in result for y in greedy(order,c)]
                    assert sum(pieces) == x
                    assert all(n%d == 0 and k <= r for d,k in Counter(pieces).items())
                checked += 1
    print("All-target comparisons:", checked)
    solve = beyond(70,1,3)
    assert solve(4) is None and solve(5) == ((5,1),)
    assert solve(18) == ((7,1),(5,2),(1,1))
    assert sorted(d*y for d,c in solve(18) for y in pick(70,1,c)[0]) == [1,7,10]


def build():
    ops = dict(limit=LIMIT,pick=PICK)
    return dict(terms={k:fmt(v).upper() for k,v in ops.items()},
                examples={n:dict(card=fmt(card(n)).upper(), factors=list(factors(n)))
                          for n in EXAMPLES})


def open_prefix():
    # The last operator can be any continuation, even one without a normal form.
    rest = app(B,app("h",numeral(5),I),"hole")
    return abstract("h",app(B,app("h",numeral(2),I),rest))


def audit_prefix():
    c = open_prefix()
    bound, steps = reduce_both(app(LIMIT,c,I,"f","x"))
    assert number(bound) == 3
    read = app(FOLD,app(READ,"pair","f","x"),"end")
    result, cost = reduce_both(app(PICK,c,I,numeral(3),read,"outside"))
    assert result == (("pair",("f",("f","x"))),(("pair",("f","x")),"end"))
    print("Open tail erased, steps for limit and witness:", steps, cost)


def audit():
    audit_prefix()
    check_all()
    first = {}
    collision = None
    for n in range(1,2049):
        ds = [d for d in range(1,n+1) if n%d == 0]
        for r in (1,2,3,5):
            u, stop, order = coverage(n,r)
            assert independent(ds,r) == u == sum(order)
            assert (stop is None) == (u >= n) == (copies(n) <= r)
            tail_sum = 0
            for d in reversed(order):
                assert d <= tail_sum+1
                tail_sum += d
            if r == 1:
                key = len(ds),sum(ds)
                prev, ok = first.setdefault(key,(n,stop is None))
                if ok != (stop is None) and collision is None:
                    collision = prev,n,key
        if n <= 150:
            k = copies(n)
            assert independent(ds,k) == k*sum(ds)
            if k > 1:
                assert independent(ds,k-1) < n
    assert collision == (66,70,(8,144))
    assert [coverage(742,r)[0] for r in (1,2,3)] == [3,48,3888]
    print("8192 independent interval checks, first matched count and sum:", collision)
    total = peak = 0
    for n in EXAMPLES:
        for r in (1,2):
            u, _, order = coverage(n,r)
            assert limit(n,r)[0] == u
            targets = set(range(u+1)) if n <= 12 else {0,1,4,5,n,u//2,u-1,u}
            for x in sorted(targets | {u+1,u+2}):
                result,steps = pick(n,r,x)
                if x <= u:
                    assert result == greedy(order,x) and sum(result) == x
                    assert all(n%d == 0 and count <= r for d,count in Counter(result).items())
                else:
                    assert result is None
                peak = max(peak,steps)
                total += 1
    assert pick(12,1,4)[0] == (3,1)
    assert pick(70,1,5)[0] is None and 70%5 == 0
    print("SK limits, requests, peak steps, leaves (Limit, Pick):",
          len(EXAMPLES)*2,total,peak,leaves(LIMIT),leaves(PICK))


if __name__ == "__main__":
    audit()
