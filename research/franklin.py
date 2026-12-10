"""Franklin's involution, Euler's recurrence and tests for preserved scores."""
from collections import Counter
from itertools import combinations

from analyze import fmt
from clock_bit import abstract, leaves
from diagonal_hooks import LEN
from natural_numbers import I, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import P, ZERO
from partitions import CONS, NIL, FOLD, convert, encode, number, reduce_both
from strong_divisibility import EQUAL

# Read the last part and the initial run of consecutive descending parts.
END = abstract("gxt",app("t",("g","g"),"x"))
LAST = abstract("l",app("l",(END,END),ZERO))
LOOK = abstract("gxyu",app(EQUAL,"x",(NEXT,"y"),(NEXT,app("g","g","y","u")),I))
RUN = abstract("gxt",app("t",app(LOOK,"g","x"),I))
STAIR = abstract("l",app("l",(RUN,RUN),ZERO))
TOP = abstract("xt",app(PLUS,"x",(LEN,"t")))
RIM = abstract("l",app("l",TOP,ZERO))

# Edit a prefix. The continuation handles the untouched suffix.
KEEP = abstract("gxyu",app(CONS,"x",app("g","g","y","u")))
DROP = abstract("gxt",app("t",app(KEEP,"g","x"),NIL))
INIT = abstract("l",app("l",(DROP,DROP),NIL))
APPEND = abstract("x",app(FOLD,CONS,app(CONS,"x",NIL)))
HEAD = abstract("fgxt",app(CONS,("f","x"),("g","t")))
EDIT = abstract("fgl",app("l",app(HEAD,"f","g"),NIL))
UP = abstract("bl",app("b",(EDIT,NEXT),INIT,"l"))
DOWN = abstract("dl",app("d",(EDIT,P),(APPEND,"d"),"l"))

# Fix the two cases where moving a strip would overlap or repeat a row.
up,down = app(UP,"b","l"),app(DOWN,"d","l")
tie = app(EQUAL,"b","m","l",up)
lower = app(EQUAL,"d","m",app(EQUAL,"b",(NEXT,"d"),"l",down),down)
DECIDE = abstract("lbdm",choose(V6,"b","d",up,tie,lower))
PAIR = abstract("l",app(DECIDE,"l",(LAST,"l"),(STAIR,"l"),(LEN,"l")))


def move(p):
    if not p:
        return ()
    b = p[-1]
    d = next((i for i in range(1,len(p)) if p[i-1]-p[i] > 1),len(p))
    if d == len(p) and b in (d,d+1):
        return p
    if b <= d:
        return tuple(x+1 for x in p[:b])+p[b:-1]
    return tuple(x-1 for x in p[:d])+p[d:]+(d,)


def rim(p):
    return p[0]+len(p)-1 if p else 0


def strict(n,top=None):
    if not n:
        yield ()
        return
    for x in range(min(n,top if top is not None else n),0,-1):
        for t in strict(n-x,x-1):
            yield (x,)+t


def offsets(k):
    return k*(3*k-1)//2,k*(3*k+1)//2


def pentagonal(limit):
    # Ordinary partitions, repetitions allowed.
    p = [1]
    for n in range(1,limit+1):
        v = 0
        k = 1
        while offsets(k)[0] <= n:
            v += (-1)**(k+1)*sum(p[n-j] for j in offsets(k) if j <= n)
            k += 1
        p.append(v)
    return p


def audit():
    expected = {(0,0):1}
    for k in range(1,10):
        for i,n in enumerate(offsets(k)):
            if n <= 50:
                expected[n,3*k-2+i] = (-1)**k
    fixed = {}
    balance = Counter()
    count = 0
    for n in range(51):
        for p in strict(n):
            q = move(p)
            assert sum(q) == n and all(x > 0 for x in q)
            assert all(x>y for x,y in zip(q,q[1:]))
            assert move(q) == p and rim(q) == rim(p)
            sign = (-1)**len(p)
            balance[n,rim(p)] += sign
            if q == p:
                assert (n,rim(p)) not in fixed
                fixed[n,rim(p)] = sign
            else:
                assert abs(len(p)-len(q)) == 1
            count += 1
    assert fixed == expected == {k:v for k,v in balance.items() if v}
    print("Areas 0..50, strict diagrams, fixed:",count,len(fixed))
    counts = [1]+[0]*400
    for part in range(1,len(counts)):
        for n in range(part,len(counts)):
            counts[n] += counts[n-part]
    assert pentagonal(400) == counts
    print("Ordinary partitions through 400:",counts[10],counts[100],counts[400])


def tests(m):
    # The smaller part count is obtained by removing the last row.
    assert m >= 7
    yield from ((x,1) for x in range(2,m))
    yield from (tuple(range(k,0,-1)) for k in range(3,m))
    yield from ((x,x-1,2) for x in range(4,m))
    yield (6,5,4,3)


def equation(p):
    def score(rows):
        return Counter([("A",rows[0]),("B",len(rows))]+[("f",x) for x in rows[1:]])
    v = score(p)
    v.subtract(score(move(p)))
    return {k:x for k,x in v.items() if x}


def independent(rows):
    """Incremental elimination over Q. All pivots for these rows are units."""
    pivots = {}
    for p in rows:
        v = equation(p)
        while v:
            c = min(v)
            factor = v[c]
            if c not in pivots:
                assert abs(factor) == 1
                pivots[c] = {j:x*factor for j,x in v.items()}
                break
            for j,x in pivots[c].items():
                v[j] = v.get(j,0)-factor*x
                if not v[j]:
                    del v[j]
    return len(pivots)


def check_scores():
    def blind(p):
        return sum(x>=3 for x in p[1:])
    for m in (*range(7,14),100):
        probes = list(tests(m))
        assert all(blind(p) == blind(move(p)) for p in probes[:-1])
        assert blind(probes[-1]) != blind(move(probes[-1]))
        assert len(probes) == independent(probes) == 3*m-8
        if m <= 13:
            # Keep each nontrivial pair just once, oriented toward fewer rows.
            full = [p for k in range(2,m) for p in combinations(range(m,0,-1),k)
                    if p[0]<m and len(move(p))<k]
            assert set(probes) <= set(full)
            assert independent(probes+full) == len(probes)
            print("Bound, all pairs, spanning tests:",m,len(full),len(probes))
        else:
            print("Bound and independent tests:",m,len(probes))


def build():
    terms = dict(last=LAST,stair=STAIR,rim=RIM,pair=PAIR)
    return dict(terms={k:fmt(t).upper() for k,t in terms.items()},
                examples=[(5,3,2),(6,5,4,3),(5,4,3),(6,5,4),(7,6,3,2),(4,2,1),(3,)])


def audit_sk():
    assert [leaves(t) for t in (LAST,STAIR,UP,DOWN,RIM,PAIR)] == [67,359,262,323,182,2209]
    samples = {p for n in range(13) for p in strict(n)}
    samples.update(tests(7))
    samples.update(build()["examples"])
    samples |= {move(p) for p in samples}
    peak = 0
    for p in sorted(samples):
        t = encode(p)
        q,c = convert((PAIR,t))
        back,d = convert((PAIR,(PAIR,t)))
        assert q == move(p) and back == p
        peak = max(peak,c,d)
        for op,v in ((LAST,p[-1] if p else 0),(RIM,rim(p)),
                     (STAIR,sum(x+i == p[0] for i,x in enumerate(p)))):
            out,e = reduce_both(app(op,t,"f","x"))
            assert number(out) == v
            peak = max(peak,e)
    print("SK diagrams, direct double applications and peak:",len(samples),peak)


if __name__ == "__main__":
    audit()
    check_scores()
    audit_sk()
