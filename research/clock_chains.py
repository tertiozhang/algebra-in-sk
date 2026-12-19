"""When an entire chain of unit deletions fits a clock but no proper block does."""
import argparse
from itertools import permutations

from analyze import fmt
from clock_bit import abstract
from natural_numbers import app, numeral
from number_steps import P
from prime_clocks import RATE, call

DROP = abstract("me",app(RATE,(P,"m"),"m","e"))
EXAMPLES = [(7,2),(7,4),(8,5),(11,8)]


def possible(p,b):
    return p%b != 0 and (p,b) not in ((5,2),(7,3))


def schedule(p,b):
    """Original positions, in deletion order. Start from the clock of phase 1."""
    assert 2<=b<=p-3 and possible(p,b)
    keep = [n for n in range(1,p+1) if (b*n+1)%p<b]
    if p<2*b:
        holes = [n for n in range(1,p+1) if n not in keep]
        steps = [(x-holes[i-1])%p for i,x in enumerate(holes)]
        longest = max(steps)
        i = max(range(len(holes)),key=lambda j:
                (steps[j]==longest,steps[(j+1)%len(holes)]==longest))
        return holes[i:]+holes[:i]

    gaps = [[n%p+1 for n in range(x,y-1)]
            for x,y in zip(keep,keep[1:]+[p+keep[0]])]
    if p==2*b+1:
        i = (next(j for j,g in enumerate(gaps) if len(g)==2)-2)%b
    else:
        i = next(j for j,g in enumerate(gaps) if len(g)<len(gaps[j-1]))
    return [x for g in gaps[i:]+gaps[:i] for x in g]


def phases(p,order):
    live = list(range(1,p+1))
    for x in order:
        yield live.index(x)
        live.remove(x)


def segments(p,es):
    for i in range(len(es)-1):
        m = p-i
        ys = list(range(m+1))
        for j in range(i,len(es)):
            k = p-j-1
            ys = [(k*y+es[j])//(k+1) for y in ys]
            if j>i:
                errors = [m*y-k*n for n,y in enumerate(ys)]
                yield i,j+1,ys,range(max(errors),min(errors)+m)


def chain(p,es,n):
    t = numeral(n)
    for i,e in enumerate(es):
        t = app(DROP,numeral(p-i),numeral(e),t)
    return t


def terms():
    cases = []
    for p,b in EXAMPLES:
        order = schedule(p,b)
        cases.append(dict(p=p,b=b,order=order,es=list(phases(p,order))))
    return dict(drop=fmt(DROP).upper(),cases=cases)


def check(p,b):
    order = schedule(p,b)
    es = list(phases(p,order))
    count = 0
    for i,j,ys,hs in segments(p,es):
        whole = i==0 and j==p-b
        assert bool(hs)==whole and (not whole or 1 in hs),(p,b,i,j,hs)
        count += 1
    assert count==(p-b)*(p-b-1)//2
    return count


def exhaustive(limit):
    """Independent test by enumerating survivor sets and reranking after deletions."""
    words = {(m,k):{tuple(n for n in range(1,m+1) if (k*n+h)%m<k)
                     for h in range(m)}
             for m in range(2,limit+1) for k in range(1,m)}
    def valid(p,order):
        rows = [tuple(range(1,p+1))]
        for x in order:
            end = tuple(v for v in rows[-1] if v!=x)
            for start in rows[:-1]:
                if len(start)==p and len(end)==p-len(order):
                    continue
                word = tuple(start.index(v)+1 for v in end)
                if word in words[len(start),len(end)]:
                    return False
            rows.append(end)
        return True

    total = wins = 0
    for p in range(5,limit+1):
        for b in range(2,p-2):
            found = False
            for keep in words[p,b]:
                for order in permutations(n for n in range(1,p+1) if n not in keep):
                    total += 1
                    if valid(p,order):
                        wins += 1
                        found = True
            assert found==possible(p,b),(p,b)
            if found:
                assert valid(p,schedule(p,b))
    return total,wins


def replay(p,b):
    es = list(phases(p,schedule(p,b)))
    samples = 0
    for i,j,ys,hs in segments(p,es):
        for n,y in enumerate(ys):
            actual,cost = call(chain(p-i,es[i:j],n))
            assert actual==y,(p,b,i,j,n)
            samples += 1
            if hs:
                direct,steps = call(RATE,b,p,1,n)
                assert direct==actual
                if n==p:
                    print((p,b),"endpoint chain / single",cost,steps)
    return samples


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    full = parser.parse_args().full
    print("all schedules with clock output / successes",exhaustive(9 if full else 8))
    counts = [check(p,b) for p in range(5,56 if full else 25)
              for b in range(2,p-2) if possible(p,b)]
    print("constructions / segments",len(counts),sum(counts))
    print("SK samples",sum(replay(p,b) for p,b in (EXAMPLES if full else EXAMPLES[:1])))
