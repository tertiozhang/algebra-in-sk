"""Find offsets where translations of primality implement every truth table."""
import argparse
from itertools import combinations, product

from analyze import fmt
from clock_bit import abstract
from goldbach_words import GATE, prime
from natural_numbers import K, NEXT, PLUS, app, numeral
from number_steps import P, ZERO
from sk_engine import BudgetExhausted, reduce_both


# For n >= 2 perform n-2 trials starting at 2. A divisor discards the tail.
TRIAL = abstract("ngd",app(GATE,"n",ZERO,"d",("g",(NEXT,"d"))))
PRIME = abstract("n",app(P,(P,"n"),(TRIAL,"n"),(K,K),numeral(2)))
ROW = abstract("nx",(PRIME,app(PLUS,"n","x")))
pos = app(PLUS,app("a",numeral(12),ZERO),app("b",numeral(4),ZERO))
LOGIC = abstract("nab",app(ROW,"n",pos))


def truth(t,budget=3000000):
    answer,steps = reduce_both(app(t,"yes","no"),budget)
    assert answer in ("yes","no")
    return answer=="yes",steps


def examples(xs,limit):
    rows = {}
    for n in range(3,limit-xs[-1]+1,2):
        pattern = tuple(prime(n+x) for x in xs)
        rows.setdefault(pattern,n)
    return rows


def layouts(m,limit):
    """Shatter m even offsets containing 0 with odd starts >=3, sum <= limit."""
    if m<2:
        raise ValueError("need at least two positions")
    # Bits index eligible starts, not the numeral encoding in the SK program.
    masks = {x:sum(1<<i for i,n in enumerate(range(3,limit-x+1,2)) if prime(n+x))
             for x in range(0,limit-1,2)}

    def split(groups,x,needed):
        out = []
        for group in groups:
            yes = group & masks[x]
            no = group ^ yes
            if min(yes.bit_count(),no.bit_count())<needed:
                return None
            out.extend((no,yes))
        return out

    def fill(prefix,last,groups):
        remaining = m-len(prefix)-1
        if not remaining:
            yield (*prefix,last)
            return
        for x in range(prefix[-1]+2,last-2*(remaining-1),2):
            parts = split(groups,x,1<<(remaining-1))
            if parts:
                yield from fill((*prefix,x),last,parts)

    for last in range(2*(m-1),limit-2*(1<<m),2):
        size = (limit-last-1)//2
        first = split([(1<<size)-1],0,1<<(m-1))
        if not first:
            break  # Larger last offsets only remove starts.
        groups = split(first,last,1<<(m-2))
        if groups:
            yield from fill((0,),last,groups)


def optimum(m):
    # Called only for the four finite demonstrations below.
    lo,hi = 0,8
    while next(layouts(m,2*hi+1),None) is None:
        lo,hi = hi,2*hi
    while hi-lo>1:
        mid = (lo+hi)//2
        if next(layouts(m,2*mid+1),None):
            hi = mid
        else:
            lo = mid
    return 2*hi+1,sorted(layouts(m,2*hi+1))


def terms():
    limit,(xs,) = optimum(4)
    rows = examples(xs,limit)
    return dict(logic=fmt(LOGIC).upper(),offsets=list(xs),
                starts=[rows[w] for w in product((False,True),repeat=4)])

def exhaustive(m,limit):
    # Independent scan of every increasing tuple with room for all starts.
    # Sieve the odd integers once. Reject a tuple on its first missing word.
    odd = [True]*((limit-1)//2)
    for d in range(3,limit+1,2):
        for n in range(d*d,limit+1,2*d):
            odd[(n-3)//2] = False
    seq = sum(int(v)<<i for i,v in enumerate(odd))
    for xs in combinations(range(1,len(odd)-(1<<m)+1),m-1):
        cols = [seq]+[seq>>x for x in xs]
        full = (1<<(len(odd)-xs[-1]))-1
        one = full
        for col in cols:
            one &= col
        if not one:
            continue
        for word in product((0,1),repeat=m):
            common = full
            for col,w in zip(cols,word):
                common &= col if w else ~col
            if not common:
                break
        else:
            yield (0,*(2*x for x in xs))


def audit(full):
    expected = [(25,[(0,4),(0,10)]),(37,[(0,8,10)]),
                (107,[(0,4,12,16)]),(241,[(0,8,12,24,32)])]
    for m,(limit,choices) in enumerate(expected,2):
        assert optimum(m)==(limit,choices)
        assert not list(layouts(m,limit-2))
        if full or m<=3:
            assert list(exhaustive(m,limit))==choices
            assert not list(exhaustive(m,limit-2))
        for xs in choices:
            rows = examples(xs,limit)
            assert len(rows)==1<<m
            if full:
                for pattern,n in rows.items():
                    f = (ROW,numeral(n))
                    assert tuple(truth((f,numeral(x)))[0] for x in xs)==pattern
        print(m,limit,choices)
    assert truth((PRIME,numeral(2)))[0]
    try:
        truth((PRIME,numeral(7)),1)
    except BudgetExhausted:
        pass
    else:
        raise AssertionError("budget exhaustion must stay unknown")
    data = terms()
    assert data["offsets"]==[0,4,12,16]
    for pattern,n in zip(product((False,True),repeat=4),data["starts"],strict=True):
        if full or n in (21,49):
            gate = (LOGIC,numeral(n))
            assert tuple(truth(app(gate,a,b))[0]
                         for a,b in product((ZERO,K),repeat=2))==pattern
    # Composition without reading the intermediate truth values.
    xor = (LOGIC,numeral(49))
    both = (LOGIC,numeral(21))
    for a,b in product((ZERO,K),repeat=2):
        assert truth(app(xor,app(both,a,b),a))[0]==(a==K and b==ZERO)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    audit(parser.parse_args().full)
