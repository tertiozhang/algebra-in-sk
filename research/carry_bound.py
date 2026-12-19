"""Extract a collision from any undersized three-digit carry experiment."""
import argparse
from collections import Counter

from carry_queries import valuation
from kummer_blocks import STOP, block
from natural_numbers import app
from number_steps import ZERO
from sum_probes import read
from three_carries import answer, design


def optimum(p):
    assert p >= 2
    return (4*p+1)//3+(p==4)


def witness(p,ks):
    """Return a reason and two distinct starts. No search over pairs of starts."""
    assert p>=6 and len(ks)<optimum(p) and all(0<k<p**3 for k in ks)
    digits = [(k//(p*p),k//p%p,k%p) for k in ks]
    low = Counter(k%p for k in ks)
    middle = {u for t,u,l in digits}
    for j in range(1,p):
        if not low[j]:
            return "low",p-j-1,p-j
        if j not in middle:
            return "middle",(p-j-1)*p,(p-j)*p

    # Each row contains every top threshold throughout the low digit sweep.
    # A moving threshold contributes one unit at each of its two positions.
    for m in range(p):
        bins = [[] for _ in range(p+1)]
        for t,u,l in digits:
            start = t+(m+u>=p)
            end = t+(m+u+(l!=0)>=p)
            unique = l!=0 and low[l]==1
            if start!=end:
                bins[start].append(("exit",0))
                bins[end].append(("entry",0))
            elif unique:
                bins[start].append(("single",p-l))
            else:
                bins[start].extend([("fixed",0)]*2)
        for t in range(1,p):
            if len(bins[t])>=2:
                continue
            label,b = bins[t][0] if bins[t] else ("absent",0)
            a = p-t
            if label=="single":
                return "exchange",(a*p+m)*p+b-1,((a-1)*p+m)*p+b
            y = (a*p+m)*p+(p-1 if label=="exit" else 0)
            return "top",y-p*p,y
        if m and not low[0] and all(0<t+(m+u>=p)<p for t,u,l in digits):
            return "wrap",m*p-1,(p-1)*p*p+m*p
    raise AssertionError("prefix obstruction did not fire")


def confirm(p,ks):
    reason,x,y = witness(p,ks)
    assert 0<=x<p**3 and 0<=y<p**3 and x!=y
    assert all(answer(p,x,k)==answer(p,y,k) for k in ks)
    return reason


# Attempt to save one question at p=3d+2 by dropping the unshifted slot.
def near(p):
    assert p>=8 and p%3==2
    d = (p-2)//3
    w = d+1
    e = d+w
    for j in range(1,p+1):
        if j<d: xs=(-j-1,d-j)
        elif j==e: xs=(-1,p-d-1)
        elif j<e: xs=(j,)
        else: xs=(j-e+d-1,)
        for x in xs:
            yield j*p*(p-1)+x


def replay(p,ks):
    reason,x,y = witness(p,ks)
    for k in ks:
        v = valuation(p,x,k)
        assert v==valuation(p,y,k)
        for n in (x,y):
            assert read(app(block(n,k,p,3),STOP,ZERO))[0]==v
    return reason


def main(full):
    counts = Counter()
    for p in range(6,42 if full else 14):
        ks = design(p)
        assert len(ks)==optimum(p)
        for i in range(len(ks)):
            counts[confirm(p,ks[:i]+ks[i+1:])] += 1
        if p%3==2:
            attempt = tuple(near(p))
            assert len(attempt)==optimum(p)-1
            assert confirm(p,attempt)=="wrap"
            counts["wrap"] += 1
        if full:
            # Vary the alignment of the low and upper digits while preserving
            # their separate frequency counts. Repetitions are harmless here.
            for i in range(len(ks)):
                shorter = ks[:i]+ks[i+1:]
                for shift in range(1,len(shorter)):
                    moved = tuple(k-k%p+shorter[j-shift]%p for j,k in enumerate(shorter))
                    if 0 not in moved:
                        counts[confirm(p,moved)] += 1
    assert set(counts)=={"low","middle","top","exchange","wrap"}
    print("Witnesses checked",sum(counts.values()),counts)
    ks = tuple(near(11))
    assert witness(11,ks)==("wrap",21,1232)
    rows = {tuple(answer(11,n,k) for k in ks) for n in range(11**3)}
    assert len(rows)==1322
    assert replay(11,ks)=="wrap"
    tests = design(7)
    assert {replay(7,tests[:i]+tests[i+1:]) for i in range(len(tests))}==set(counts)-{"wrap"}
    print("Independent binomial and SK replays passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    main(parser.parse_args().full)
