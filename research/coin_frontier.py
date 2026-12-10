"""A finite set of incomparable pairs answers two minimum-length problems."""
from collections import deque
from itertools import combinations
from math import gcd

from analyze import fmt
from clock_bit import abstract, leaves
from consecutive_runs import PAIR
from factorial_marks import SOME, NONE, observe, vector
from natural_numbers import I, K, PLUS, app, numeral
from number_choice import V6, choose
from number_division import DIV
from partitions import FOLD

# A certificate (x,y) means that x has a representation of deficit y.
# Compare only candidates whose sum with the queried deficit is a multiple of b.
minimum = choose(V6,"u","v","u","u","v")
BEST = abstract("ut", app("t",abstract("v",(SOME,minimum)),(SOME,"u")))
test = abstract("qr",app("r",(K,"t"),app(BEST,"q","t")))
eligible = app(DIV,app(PLUS,"n","y"),"b",test)
USE = abstract("bnxyt",choose(V6,"x","n",eligible,eligible,"t"))
direction = abstract("xy",app("h",app(USE,"b","n","x","y","t"),
                                   app(USE,"b","n","y","x","t")))
STEP = abstract("hbnpt",("p",direction))
ASK = abstract("hbnt",app(FOLD,app(STEP,"h","b","n"),NONE,"t"))


def mirror(coins):
    b = max(coins)
    return tuple(sorted({b} | {b-a for a in coins if a < b}))


def frontier(coins):
    """Breadth first by number of pieces. A strict dominator is always earlier."""
    b = max(coins)
    rows = [[] for _ in range(b)]
    pending = deque([(0,0)])
    while pending:
        x,y = pending.popleft()
        row = rows[x%b]
        if any(u <= x and v <= y for u,v in row):
            continue
        row.append((x,y))
        for a in coins:
            if a < b:
                pending.append((x+a,y+b-a))
    return [sorted(row) for row in rows]


def certified(coins,rows):
    """Verify a proposed table by local conditions, without replaying the search."""
    b = max(coins)
    if len(rows) != b or (0,0) not in rows[0]:
        return False
    pairs = {p for row in rows for p in row}
    for r,row in enumerate(rows):
        if any(x >= u or y <= v for (x,y),(u,v) in zip(row,row[1:])):
            return False
        for x,y in row:
            if min(x,y) < 0 or x%b != r or (x+y)%b != 0:
                return False
            if (x or y) and not any((x-a,y-b+a) in pairs for a in coins):
                return False
            for a in coins:
                if not any(u <= x+a and v <= y+b-a for u,v in rows[(x+a)%b]):
                    return False
    return True


def encode(pairs):
    return vector([app(PAIR,numeral(x),numeral(y)) for x,y in pairs])


def ask(b,n,pairs,flip=False):
    h = (K,I) if flip else K
    return observe(app(ASK,h,numeral(b),numeral(n),encode(pairs)))[0]


def build():
    return {k:fmt(t).upper() for k,t in dict(ask=ASK,pair=PAIR).items()}


def cost(rows,n):
    b = len(rows)
    return min(((n+y)//b for x,y in rows[n%b] if x <= n), default=None)


def holes(rows):
    """All (total, deficit) that pass both unbounded tests yet fail jointly."""
    b = len(rows)
    for row in rows:
        for (x,y),(u,_) in zip(row,row[1:]):
            for n in range(x,u,b):
                for d in range(row[-1][1],y,b):
                    yield n,d


def limits(rows):
    b = len(rows)
    last_jump = max(x for row in rows for x,_ in row)-b
    last_hole = max(((u+y)//b-2 for row in rows
                     for (_,y),(u,_) in zip(row,row[1:])),default=-1)
    return max(-1,last_jump), last_hole


def direct(coins,limit):
    values = [0]
    for n in range(1,limit+1):
        values.append(min((values[n-a]+1 for a in coins
                           if a <= n and values[n-a] is not None),default=None))
    return values


def audit_tables():
    cases = cells = 0
    for b in range(2,11):
        for k in range(2,b+1):
            peak = 0
            for small in combinations(range(1,b),k-1):
                coins = small+(b,)
                rows = frontier(coins)
                assert certified(coins,rows)
                dual = frontier(mirror(coins))
                assert {(x,y) for row in rows for x,y in row} == {
                    (y,x) for row in dual for x,y in row}
                for r,row in enumerate(rows):
                    assert bool(row) == (r%gcd(*coins) == 0)
                    assert all(x < u and y > v for (x,y),(u,v) in zip(row,row[1:]))
                    for x,y in row:
                        assert x%b == r and (x+y)%b == 0 and x+y <= b*(b-k+1)
                        peak = max(peak,x)
                limit = 2*b*b
                dp,other = direct(coins,limit),direct(mirror(coins),limit)
                assert [cost(rows,n) for n in range(limit+1)] == dp
                bad = {(n,b*h-n) for h in range(2*b+1) for n in range(b*h+1)
                       if dp[n] is not None and dp[n] > h and other[b*h-n] is not None}
                assert set(holes(rows)) == bad
                jumps = [n for n in range(limit-b+1) if dp[n+b] is not None
                         and (dp[n] is None or dp[n+b] != dp[n]+1)]
                assert limits(rows) == (max(jumps,default=-1),
                                         max(((x+y)//b for x,y in bad),default=-1))
                cases += 1
                cells += len(rows)
            assert peak == (b-1)*(b-k+1)
    print(cases,"denomination sets,",cells,"residue rows, all sharp bounds attained")


def audit_sk():
    coins = (3,8,10)
    rows = frontier(coins)
    assert rows[2] == [(12,28),(22,18),(32,8)]
    for replacement in ([(12,28),(32,8)], [(12,8)]):
        broken = rows.copy()
        broken[2] = replacement
        assert not certified(coins,broken)
    assert limits(rows) == (25,4) and len(list(holes(rows))) == 10
    cases = 0
    for coins in [(1,4,5),(4,7),(4,6),(4,7,9),(3,8,10)]:
        b = max(coins)
        pairs = sum(frontier(coins),[])
        for flip,system in enumerate((coins,mirror(coins))):
            dp = direct(system,36)
            for n in (0,1,2,3,6,7,8,12,15,17,18,19,22,25,28,32,35,36):
                assert ask(b,n,pairs,flip) == dp[n]
                cases += 1
    print(cases,"two-reducer SK observations,",leaves(ASK),"leaves in Ask")


if __name__ == "__main__":
    audit_tables()
    audit_sk()
