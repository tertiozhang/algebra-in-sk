"""Open prime windows, verified with a finite-state SK comparison."""
from math import isqrt

from clock_bit import abstract
from natural_numbers import I, K, S, app
from number_steps import ZERO
from prime_cover import isprime, small_primes
from proof_words import CONS
from sk_engine import reduce_both


def move(d,a,b):
    return min(7,max(-8,2*d+8*a-7*b))


def selector(n,width):
    # Apply a branching tree to the successive choices in n, high bit first.
    out = I
    for j in reversed(range(width)):
        out = app(S,out,(K,ZERO if n>>j&1 else K))
    return out


def tree(leaves):
    if len(leaves)==1:
        return leaves[0]
    m = len(leaves)//2
    return app(S,app(S,I,(K,tree(leaves[:m]))),(K,tree(leaves[m:])))


STATES = [selector(i,4) for i in range(16)]
DIGITS = [selector(i,2) for i in range(4)]
TABLE = tree([tree([STATES[move(d,a,b)+8] for d in range(-8,8)])
              for a in range(2) for b in range(2)])
STEP = abstract("dru",("r",("u",("d",TABLE))))
FINISH = abstract("u",("u",tree([ZERO]*9+[K]*7)))
LINK = abstract("w",app("w",STEP,FINISH,STATES[8]))


def word(p,q,pad=0):
    assert p>=0 and q>=0 and pad>=0
    out = ZERO
    for i in range(max(p.bit_length(),q.bit_length())+pad):
        j = 2*((p>>i)&1)+((q>>i)&1)
        out = app(CONS,DIGITS[j],out)
    return out


def check(t):
    result,cost = reduce_both(app(t,"yes","no"),2000000)
    assert result in ("yes","no")
    return result=="yes",cost


ITEM = abstract("wxf",app("f","w","x"))
VISIT = abstract("cr",("c",abstract("wx",app(LINK,"w","r","x"))))
FIND = abstract("lz",app("l",VISIT,"z"))


def find(pairs):
    # Fold from the most recent pair back to the oldest.
    xs = ZERO
    for j,(p,q) in enumerate(pairs):
        xs = app(CONS,app(ITEM,word(p,q),"at"+str(j)),xs)
    mark,steps = reduce_both(app(FIND,xs,"clear"),2000000)
    assert mark=="clear" or mark.startswith("at")
    return (-1 if mark=="clear" else int(mark[2:])),steps


LIMIT = 2**35
RANK = 16


def chain():
    primes = small_primes(isqrt(LIMIT*2))
    ws = [p for p in primes if p<=2048]
    split = len(ws)
    while ws[-RANK]<=LIMIT:
        q = (8*ws[-RANK]-1)//7
        batch = []
        while len(batch)<RANK:
            assert q>ws[-1]
            if isprime(q,primes):
                batch.append(q)
            q -= 1
        ws.extend(reversed(batch))
    return ws,split


def thresholds(ws,split):
    results = []
    for k in range(1,RANK+1):
        pairs = list(zip(ws[:split-k],ws[k:split]))
        j,cost = find(pairs)
        assert j>=0
        results.append((ws[j+k],cost))
    return results


def terms():
    from analyze import fmt
    ps = small_primes(2048)
    rows = []
    for k,(q,_) in enumerate(thresholds(ps,len(ps)),1):
        j = ps.index(q)
        rows.append(ps[j-k:j+2])
    return dict(rows=rows,link=fmt(LINK).upper(),digits=[fmt(t).upper() for t in DIGITS],
                cons=fmt(CONS).upper(),empty=fmt(ZERO).upper())


def finite_table():
    # Every state and input, before reading any particular sequence.
    for i,state in enumerate(STATES):
        assert reduce_both((FINISH,state),20000)[0]==(K if i>8 else ZERO)
        for j,digit in enumerate(DIGITS):
            expected = move(i-8,j//2,j%2)+8
            # A free continuation sees the exact next state, for any suffix.
            out,_ = reduce_both(app(STEP,digit,"r",state),20000)
            assert out==("r",STATES[expected])
    for p,q in [(0,0),(7,8),(8,9),(31,37),(113,131),(127,137),(7*2**33,8*2**33)]:
        assert check((LINK,word(p,q,3)))[0]==(8*p>7*q)
    assert find([(1,2),(2,3),(7,8),(37,41)])[0]==2
    assert find([])[0]==-1


def main():
    finite_table()
    ws,split = chain()
    assert ws[:split]==[p for p in range(2,2049)
                        if all(p%d for d in range(2,isqrt(p)+1))]
    assert all(p<q for p,q in zip(ws,ws[1:]))
    assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in ws[split:])
    assert ws[-RANK]>LIMIT and 2**32>64*35*RANK
    proof = thresholds(ws,split)
    for k,(q,cost) in enumerate(proof,1):
        # Independent counts in the complete prefix, with both ends open.
        def count(y):
            return sum(7*y<8*p and p<y for p in ws[:split])
        assert count(q)==k-1
        assert all(count(y)>=k for y in ws[:split] if y>q)
        print(k,q,cost)
    assert [q for q,_ in proof]==[37,131,137,229,233,337,367,379,
                                 563,599,601,607,757,811,853,881]
    steps = 0
    # The strongest requirement suffices for the whole sparse tail.
    tail = list(zip(ws[split-RANK:-RANK],ws[split:]))
    assert len(tail)==len(ws)-split
    for start in range(0,len(tail),64):
        block = tail[start:start+64]
        j,cost = find(block)
        assert j==-1 and all(7*q<8*p for p,q in block)
        steps += cost
    print("prefix and tail",split,len(tail),"SK steps",sum(t for _,t in proof),steps)


if __name__=="__main__":
    main()
