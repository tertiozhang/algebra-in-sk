"""Compare both reading orders for a fixed sieve and compile the quotients to SK."""
from math import gcd, prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import K, app
from number_steps import ZERO
from prime_links import check, selector, tree
from proof_words import CONS
from sk_engine import reduce_both


def period(odds,h):
    """Expected counts for a nonempty set of even offsets and distinct odd primes."""
    m = prod(odds)
    good = [r for r in range(m) if all(gcd(r+t,m)==1 for t in h)]
    if not good:
        return 1,1,0
    rotations = []
    for p in odds:
        forbidden = {t%p for t in h}
        rotations.append({frozenset((x+j)%p for x in forbidden) for j in range(p)})
    power = 2
    d = 1
    while any(frozenset(power*t%p for t in h) not in orbit
              for p,orbit in zip(odds,rotations)):
        d += 1
        power = power*2%m
    return m+len(good),m*d+2,d


def minimize(rows,final):
    """Refine by the empty continuation, then both possible first digits."""
    cls = list(map(int,final))
    while True:
        labels = {}
        new = []
        for i,(a,b) in enumerate(rows):
            key = cls[i],cls[a],cls[b]
            new.append(labels.setdefault(key,len(labels)))
        if new==cls:
            break
        cls = new
    ids = [cls.index(i) for i in range(len(labels))]
    return [(cls[rows[i][0]],cls[rows[i][1]]) for i in ids],[final[i] for i in ids]


def machine(odds,h,low):
    modulus = 2*prod(odds)
    good = [all((i+t)%2 and all((i+t)%p for p in odds) for t in h)
            for i in range(modulus)]
    rows = [((2*i)%modulus,(2*i+1)%modulus) for i in range(modulus)]
    if not low:
        return minimize(rows,good)
    # Reverse the original automaton by taking preimages of final states.
    masks = [tuple(good)]
    ids = {masks[0]:0}
    back = []
    for mask in masks:
        row = []
        for bit in range(2):
            prev = tuple(mask[r[bit]] for r in rows)
            if prev not in ids:
                ids[prev] = len(masks)
                masks.append(prev)
            row.append(ids[prev])
        back.append(tuple(row))
    return minimize(back,[mask[0] for mask in masks])


def compile_sk(rows,final):
    width = max(1,(len(rows)-1).bit_length())
    states = [selector(i,width) for i in range(len(rows))]
    padding = 2**width-len(rows)
    branches = [tree([states[r[bit]] for r in rows]+[states[0]]*padding)
                for bit in (0,1)]
    step = abstract("dru",("r",("u",app("d",*branches))))
    done = abstract("u",("u",tree([K if a else ZERO for a in final+[False]*padding])))
    run = abstract("w",app("w",step,done,states[0]))
    return run,step,done,states


def word(n,low):
    assert n>=0
    bits = bin(n)[2:]
    out = ZERO
    for b in bits if low else reversed(bits):
        out = app(CONS,K if b=="0" else ZERO,out)
    return out


CASES = [(0,),(0,2)]+[(0,2,t) for t in range(4,14,2)]


def terms():
    cases = []
    for h in CASES:
        orders = []
        for low in (False,True):
            rows,final = machine((7,),h,low)
            run = compile_sk(rows,final)[0]
            orders.append(dict(rows=rows,final=final,op=fmt(run).upper()))
        cases.append(dict(offsets=h,orders=orders,phases=period((7,),h)[2]))
    return dict(cases=cases,cons=fmt(CONS).upper(),zero=fmt(ZERO).upper())


def validate(h,low):
    rows,final = machine((7,),h,low)
    run,step,done,states = compile_sk(rows,final)
    for i,state in enumerate(states):
        assert reduce_both((done,state),20000)[0]==(K if final[i] else ZERO)
        for bit,digit in enumerate((K,ZERO)):
            result,_ = reduce_both(app(step,digit,"r",state),20000)
            assert result==("r",states[rows[i][bit]])
    for n in (*range(64),2**40-1,2**40+1):
        want = all(gcd(n+t,14)==1 for t in h)
        assert check((run,word(n,low)))[0]==want
    return len(rows)


def pump(p,i,j):
    """Insert p(p-1) copies of a nonempty block of an odd prime's binary word."""
    w = bin(p)[2:]
    return int(w[:i]+w[i:j]*(1+p*(p-1))+w[j:],2)


def main():
    for h in CASES:
        counts = tuple(validate(h,low) for low in (False,True))
        assert counts==period((7,),h)[:2]
        print(h,counts)
    assert [h[-1] for h in CASES[2:] if period((7,),h)[1]==9]==[6,10]
    for odds in ((3,5,7),(3,5),(5,7),(11,)):
        for h in CASES+[(0,2,4,6,8,10,12)]:
            counts = tuple(len(machine(odds,h,low)[0]) for low in (False,True))
            assert counts==period(odds,h)[:2]
            if odds==(3,5,7):
                print(odds,h,counts)
    # All nonempty forbidden sets modulo 7, including the empty language.
    for mask in range(1,128):
        h = tuple(2*i for i in range(7) if mask>>i&1)
        counts = tuple(len(machine((7,),h,low)[0]) for low in (False,True))
        assert counts==period((7,),h)[:2]
    for p in (3,5,7,11,13,17,19,23,29,31,37):
        for j in range(1,p.bit_length()+1):
            for i in range(j):
                big = pump(p,i,j)
                assert big>p and big%p==0


if __name__=="__main__":
    main()
