"""Cover sparse Goldbach patterns with a single step and check isolation."""
import argparse
from itertools import combinations
from math import isqrt

from goldbach_words import FIRST, prime, word
from natural_numbers import app, numeral
from sum_probes import read


def requests(b,m):
    slots = range(m)
    return {tuple(p if i in subset else 0 for i in slots)
            for p in range(3,b+1,2) if prime(p)
            for size in range(3) for subset in combinations(slots,size)}


def classify(n,b,sk=False):
    # Zero means empty. Multiple hits are different from every requested symbol.
    assert n%2==0 and n>2*b>=6 and n-b>isqrt(n)
    hits = []
    if sk:
        trial = word([r for r in range(3,isqrt(n)+1,2) if prime(r)])
    for p in range(3,b+1,2):
        if not prime(p):
            continue
        if sk:
            probe = app(FIRST,numeral(b),trial,word([p]),numeral(n-b))
            out,_ = read(probe)
            assert out in (0,p)
            hit = out==p
        else:
            hit = prime(n-p)
        if hit:
            hits.append(p)
    return (hits[0] if len(hits)==1 else -1) if hits else 0


def optimize(b,m,limit):
    """All answers minimizing the largest target, or {} within this limit."""
    if b<3 or m<2:
        raise ValueError("bound at least 3 and length at least 2")
    want = sorted(requests(b,m))
    lo = 2*b+2
    # A set bit j denotes that lo+2j has exactly the requested label.
    rows = {}
    for j,n in enumerate(range(lo,limit+1,2)):
        label = classify(n,b)
        rows[label] = rows.get(label,0) | (1<<j)
    winners = {}
    for d in range(2,(limit-lo)//(m-1)+1,2):
        # Each requested word needs a different start.
        if lo+2*(len(want)-1)+(m-1)*d>limit:
            break
        starts = {}
        for pattern in want:
            mask = rows.get(pattern[0],0)
            for i,label in enumerate(pattern[1:],1):
                mask &= rows.get(label,0)>>(i*d//2)
                if not mask:
                    break
            if not mask:
                break
            j = (mask & -mask).bit_length()-1
            starts[pattern] = lo+2*j
        else:
            end = max(starts.values())+(m-1)*d
            if end<limit:
                winners.clear()
                limit = end
            if end==limit:
                winners[d] = starts
    return winners


def direct(b,m,limit):
    # No step pruning, no masks, no sharing between positions in a word.
    lo = 2*b+2
    want = requests(b,m)
    values = {n:classify(n,b) for n in range(lo,limit+1,2)}
    for d in range(2,(limit-lo)//(m-1)+1,2):
        starts = {}
        for a in range(lo,limit-(m-1)*d+1,2):
            pattern = tuple(values[a+i*d] for i in range(m))
            if pattern in want:
                starts.setdefault(pattern,a)
        if starts.keys()==want:
            yield d,starts

def thin(xs,horizon):
    """Accept in increasing order unless a pair would make a short ratio."""
    chosen = []
    for z in sorted(set(xs)):
        if all(a*(z-x)!=b*(y-x)
               for x,y in combinations(chosen,2)
               for b in range(2,2*horizon+1) for a in range(1,b)):
            chosen.append(z)
    return chosen


def collision(xs,horizon,b):
    # For every multiplier, try every ordered window based at the left endpoint.
    for h in range(1,horizon+1):
        protected = {h*x for x in xs}
        for x,y in combinations(xs,2):
            for j in range(-horizon,horizon+1):
                for e in range(-b,b+1):
                    if e==0 and j in (0,h):
                        continue
                    if h*x+j*(y-x)+e in protected:
                        return h,x,y,j,e
    return None


def audit(full):
    assert collision([0,6,12],3,5) is not None
    xs = thin(range(0,1500,6),3)
    assert len(xs)>=5 and collision(xs,3,5) is None
    assert not optimize(5,4,334) and not dict(direct(5,4,334))
    winners = optimize(5,4,500)
    assert winners==dict(direct(5,4,336)) and set(winners)=={14}
    starts = winners[14]
    assert len(starts)==21 and starts[0,0,5,5]==294
    assert starts[3,0,0,3]==40 and starts[5,0,0,5]==136
    targets = range(12,337,2) if full else (12,16,40,54,68,82)
    for n in targets:
        assert classify(n,5,True)==classify(n,5)
    if full:
        for b in (3,5,7):
            for m in (2,3,4):
                for cap in (60,142,335,450):
                    all_steps = dict(direct(b,m,cap))
                    best = min((max(s.values())+(m-1)*d for d,s in all_steps.items()),
                               default=None)
                    assert optimize(b,m,cap)=={d:s for d,s in all_steps.items()
                                               if max(s.values())+(m-1)*d==best}
        for w,a in sorted(starts.items()):
            print("".join(map(str,w)),a)
    print("21 patterns, common step 14, minimum endpoint 336, SK targets",len(targets))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    audit(parser.parse_args().full)
