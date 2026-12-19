"""Reversal and nonzero residues for products of two central binomial coefficients."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, isqrt

from analyze import fmt
from clock_bit import abstract, app, leaves
from natural_numbers import B, I, K, numeral
from number_remainder import REM
from sk_engine import reduce_both


def central(n):
    return comb(2*n,n)


def direct(r, n, p):
    return central(2*r*n)*central(n) % p


def table(r, p):
    """Live edges, weighted to include the final carry immediately."""
    c = [central(i)%p for i in range(p//2+1)]
    edges = {}
    for j in range(r):
        for d in range(p//2+1):
            i,b = divmod(2*r*d+j,p)
            if b<=p//2:
                w = c[d]*c[b]*c[i]*pow(c[j],-1,p)%p
                edges[j,d] = i,w
    return edges


def value(edges, p, word):
    j,v = 0,1
    for d in word:
        if (j,d) not in edges:
            return 0
        j,w = edges[j,d]
        v = v*w%p
    return v


# Bind the same digit as both the source of a row and a selector for a column.
TAGS = tuple(abstract("abc",t) for t in "abc")
ROLL = abstract("dfe",app(B,("d","e"),("f","d")))
END = K,I


def pack(row, tag):
    u = abstract("gvt",app("v",*map(numeral,row)))
    return abstract("f",app("f",u,tag))


@lru_cache(None)
def parts(p):
    if p not in (11,13):
        raise ValueError(p)
    edges = table(3,p)
    codes, digits = [],[]
    for d in range(p):
        targets = {edges[j,d][0] for j in range(3) if (j,d) in edges}
        assert len(targets)<=1
        row = [edges.get((j,d),(0,0))[1] for j in range(3)]
        term = pack(row,TAGS[next(iter(targets),0)])
        if term not in digits:
            digits.append(term)
        codes.append(digits.index(term))
    finish = abstract("z",app(REM,("z",digits[0]),numeral(p)))
    return codes,digits,finish


def terms():
    def write(t):
        return fmt(t).upper()
    out = dict(roll=write(ROLL),end=write(END))
    for p in (11,13):
        codes,digits,finish = parts(p)
        out[p] = dict(codes=codes,digits=list(map(write,digits)),finish=write(finish))
    return out


def read(p, word):
    codes,digits,finish = parts(p)
    t = END
    for d in reversed(word):
        t = app(ROLL,digits[codes[d]],t)
    got,cost = reduce_both(app(finish,t,"f","x"),100000)
    result = 0
    while got!="x":
        assert isinstance(got,tuple) and got[0]=="f"
        got = got[1]
        result += 1
    return result,cost


def reachable(edges, p):
    """Residues of finite words. A zero between words returns to the start."""
    live = {1}
    for w in sorted({v for _,v in edges.values()}):
        for v in list(live):
            while v*w%p not in live:
                v = v*w%p
                live.add(v)
        if len(live)==p-1:
            break
    return live


def distribution(edges, p, h):
    state = Counter({(0,1):1})
    for _ in range(h):
        new = Counter()
        for (j,v),count in state.items():
            for d in range(p//2+1):
                if (j,d) in edges:
                    i,w = edges[j,d]
                    new[i,v*w%p] += count
        state = new
    result = Counter()
    for (_,v),count in state.items():
        result[v] += count
    return result


def small_certificate(r, p, edges):
    # Independent Lucas evaluation of whole words without the carry table.
    def lucas(n):
        z = 1
        for k in (n,2*r*n):
            while k:
                k,t = divmod(k,p)
                z = z*central(t)%p
        return z

    weights = set()
    for j in range(r):
        a = -(-j*p//(2*r))
        base = lucas(a)
        assert base!=0
        for d in range(p):
            w = lucas(a+d*p)*pow(base,-1,p)%p
            assert w==edges.get((j,d),(0,0))[1]
            if w:
                weights.add(w)
    cover = {1}
    for length in range(1,6):
        cover = {x*w%p for x in cover for w in weights}
        if len(cover)==p-1:
            return length
    raise AssertionError((r,p))


def check_ratios(r, p, edges):
    # Check the adjacent-carry identity and the allowable slots of the proof.
    h = p//2
    m = 2*r
    seen = set()
    def ratio(t):
        return (2*t-1)*pow(t,-1,p)%p
    for j in range(1,r):
        for d in range(h+1):
            if (j,d) in edges and (j-1,d) in edges:
                i,w = edges[j,d]
                k,v = edges[j-1,d]
                if i==k:
                    t = m*d+j-p*i
                    assert 1<=t<=h
                    assert w*ratio(j)%p==v*ratio(t)%p
                    seen.add(t)
    missing = set(range(1,h+1))-seen
    if p%m==1:
        gaps = {r,r+1}
    elif p%m==m-1:
        gaps = {m-1,0}
    else:
        gaps = set()
    assert missing=={t for t in range(1,h+1) if t%m in gaps}


def check_family(limit):
    small = total = reversible = 0
    widths = {}
    for p in range(7,limit):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        for r in range(2,(p+1)//4+1):
            edges = table(r,p)
            assert len(reachable(edges,p))==p-1
            check_ratios(r,p,edges)
            if p<53:
                widths[p] = max(widths.get(p,0),small_certificate(r,p,edges))
            # Each carry and each edge occurs in a word of length at most two.
            entry = [0]+[-(-i*p//(2*r)) for i in range(1,r)]
            for i,d in enumerate(entry):
                assert edges[0,d][0]==i and edges[i,0]==(0,1)
            if p==4*r-1:
                reversible += 1
                assert all(value(edges,p,(a,b))==value(edges,p,(b,a))
                           for a,b in product(range(p//2+1),repeat=2))
            else:
                a = entry[1]
                assert value(edges,p,(a,1))!=value(edges,p,(1,a))
            total += 1
            small += p<53
    print("pairs, small certificates, reversible",total,small,reversible)
    print("maximum factors per small prime",widths)


def main():
    check_family(128)
    for p in (11,13):
        edges = table(3,p)
        print("codes",p,parts(p)[0],"leaves",list(map(leaves,parts(p)[1])))
        calls = cost = 0
        for length in range(4):
            freq = Counter()
            for word in product(range(p),repeat=length):
                n = sum(d*p**i for i,d in enumerate(word))
                ans = value(edges,p,word)
                if length<=2:
                    assert ans==direct(3,n,p)
                if length<=2 or ans:
                    got,used = read(p,word)
                    assert got==ans
                    cost = max(cost,used)
                    calls += 1
                if p==11:
                    assert ans==value(edges,p,word[::-1])
                if ans:
                    freq[ans] += 1
            assert freq==distribution(edges,p,length)
        print("SK calls, max steps",calls,cost)
        for h in (3,6,12,24):
            dist = distribution(edges,p,h)
            assert sum(dist.values())==(3 if p==11 else 4)**h
            print("length, min, max",h,min(dist[i] for i in range(1,p)),max(dist.values()))


if __name__=="__main__":
    main()
