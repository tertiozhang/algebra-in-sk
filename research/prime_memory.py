"""One parity problem as prime multiplication and as digit-by-digit input."""
from itertools import combinations, product
from math import prod

from clock_bit import abstract, leaves
from natural_numbers import I, K, app
from observable_states import selector
from prime_branches import BEST, FLIP, RIGHT, first_difference
from sk_engine import reduce_both

ODD = BEST[1:]
NAMES = tuple("abcde")
SLOTS = tuple(f"q{p}" for p in BEST) + ("more",)
STATES = tuple(product((False,True), repeat=len(BEST)))


def pack(flags):
    return abstract("f", app("f", *(RIGHT if bit else K for bit in flags)))


def multiply(p, flip=FLIP):
    if p not in BEST:
        return I
    row = list(NAMES)
    j = BEST.index(p)
    row[j] = RIGHT if j==0 else (flip, row[j])
    update = abstract(NAMES, app("f", *row))
    return abstract("tf", ("t",update))


def reading():
    choices = selector(6,5)
    for j in reversed(range(5)):
        choices = app(NAMES[j], selector(6,j), choices)
    return abstract("t", ("t",abstract(NAMES,choices)))


READ = reading()
ACTIONS = {p:multiply(p) for p in (*BEST,5)}


def consume(word, initial=STATES[0], *, actions=ACTIONS):
    # No intermediate decoding or substitution of precomputed states.
    t = pack(initial)
    for p in word:
        t = (actions.get(p,I), t)
    return t


def flags(k, odd=ODD):
    if k<1:
        raise ValueError("positive inputs only")
    return (k%2==0, *(bool(valuation(k,p)%2) for p in odd))


def valuation(k,p):
    if k<1 or p<2:
        raise ValueError('use k>0 and p>=2')
    n = 0
    while k%p==0:
        k //= p
        n += 1
    return n


def build():
    from analyze import fmt
    return dict(probes=BEST, inputs=sorted(ACTIONS),
                start=fmt(pack(STATES[0])).upper(), read=fmt(READ).upper(),
                actions={str(p):fmt(t).upper() for p,t in ACTIONS.items()})


def audit_sk():
    costs = []
    for state in STATES:
        n = prod(p for p,b in zip(BEST,state) if b)
        for p, op in ACTIONS.items():
            expected = flags(n*p)
            normal, cost = reduce_both(app(op,pack(state),"tag"))
            assert normal == app("tag",*(RIGHT if b else K for b in expected))
            costs.append(cost)
        value, count = reduce_both(app(READ,pack(state),*SLOTS))
        assert value == SLOTS[next((i for i,b in enumerate(state) if not b),5)]
    pairs = 0
    for a,b in combinations(STATES,2):
        # If they differ only at 2, extend the state already containing 2.
        if b[0] and not a[0]:
            a,b = b,a
        tail = tuple(p for p,bit in zip(BEST,a) if not bit)
        result = [reduce_both(app(READ,consume(tail,s),*SLOTS))[0] for s in (a,b)]
        assert result[0] == "more" and result[1] != "more"
        pairs += 1
    assert len(costs)==192 and pairs==496
    print("prime actions and reader", [leaves(t) for t in ACTIONS.values()],leaves(READ))
    print(len(costs),"moves",min(costs),max(costs),"contractions",pairs,"separations")
    for word in [BEST, BEST[::-1], BEST+(2,), BEST+(3,), BEST+(5,127), (3,3,2,7)]:
        out, steps = reduce_both(app(READ,consume(word),*SLOTS))
        assert out == first_difference(prod(word))[0]
        print(word,out,steps)

def column(b,p,L):
    """Power removed from b**L, remaining factor, first p-power covering that factor."""
    removed = p**(valuation(b,p)*L)
    width = b**L // removed
    mod = 1
    while mod < width:
        mod *= p
    return removed,width,mod


def digit_state(a,b,L,odd=ODD):
    """Signature of a positive prefix with at most L digits still to come."""
    state = [a%2]
    for p in odd:
        _,w,m = column(b,p,L)
        r = (-a*w)%m
        extra = valuation(a*w+r,p)%2 if r<w else 0
        state.append((a%m,extra))
    return tuple(state)


def full_suffix(bit,p,b,L,z):
    """Parity at p after exactly L digits encoding z, including leading zeros."""
    removed,w,m = column(b,p,L)
    if z%removed:
        return valuation(z,p)%2
    a,extra = bit
    r = (a*w+z//removed)%m
    v = valuation(r,p)%2 if r else extra
    return (L*valuation(b,p)+v)%2


def advance(state,b,L,digit,odd=ODD):
    """Use only the signature and remaining length. The prefix is unavailable."""
    assert 0<=digit<b and L>0
    nxt = [(state[0]*b+digit)%2]
    for p,bit in zip(odd,state[1:]):
        removed,w,m = column(b,p,L-1)
        a = (bit[0]*b+digit)%m
        r = (-a*w)%m
        extra = 0
        if r<w:
            z = digit*b**(L-1)+r*removed
            extra = (full_suffix(bit,p,b,L,z)-(L-1)*valuation(b,p))%2
        nxt.append((a,extra))
    return tuple(nxt)


def read(state,b,L,odd=ODD):
    # Append L zero digits virtually and subtract their known valuations.
    return state[0]==0 and all(
        (full_suffix(bit,p,b,L,0)-L*valuation(b,p))%2
        for p,bit in zip(odd,state[1:]))


def quotas(b,L,odd=ODD):
    """Distinct prefixes 1,...,product(quotas)-1 need different states."""
    out = {}
    for p in odd:
        C = 2*prod(q*q for q in odd if q!=p)
        w = column(b,p,L)[1]
        M = 1
        while M*p*p*C<=w:
            M *= p
        out[p] = M
    return out


def separate(a,c,b,L,odd=ODD):
    """Find a common suffix of length L making exactly one prefix accept."""
    D = quotas(b,L,odd)
    assert 0<a<c<prod(D.values())
    p = next(q for q in odd if (c-a)%D[q])
    d = valuation(c-a,p)+L*valuation(b,p)
    high = a if d%2==0 else c
    # At p the high prefix has valuation d+1. The other has d.
    rows = [(p**(d+1)-high*b**L,p**(d+2)), (-a*b**L,2)]
    rows.extend((q-a*b**L,q*q) for q in odd if q!=p)
    z,mod = 0,1
    for residue,m in rows:
        z += ((residue-z)*pow(mod,-1,m)%m)*mod
        mod *= m
    assert 0<=z<mod<=b**L
    return z


def digit_audit(b, digits, odd=ODD):
    """Use signature transitions on every positive canonical word up to a width."""
    count = hits = 0

    def check(a,L,s):
        nonlocal count,hits
        label = read(s,b,L,odd)
        assert label == all(flags(a,odd))
        count += 1
        hits += label
        if L:
            for digit in range(b):
                check(a*b+digit,L-1,advance(s,b,L,digit,odd))

    for a in range(1,b):
        check(a,digits-1,digit_state(a,b,digits-1,odd))
    assert count == b**digits-1
    print("replay",b,digits,count,hits,flush=True)
    return hits


def audit_digits():
    for odd in [(3,7),ODD]:
        for b in sorted({2,3,7,10,21,prod(odd)}):
            for L in (0,1,2,4):
                for a in (*range(1,18),2*prod(odd),2*prod(odd)*3):
                    state = digit_state(a,b,L,odd)
                    assert read(state,b,L,odd) == all(flags(a,odd))
                    if L:
                        for digit in set((0,1,2%b,b//2,b-1)):
                            assert advance(state,b,L,digit,odd) == digit_state(
                                a*b+digit,b,L-1,odd)
            L = 1
            while prod(quotas(b,L,odd).values())<32:
                L += 1
            D = prod(quotas(b,L,odd).values())
            prefixes = sorted(set([1,2,D-1,*[1+i*(D-1)//24 for i in range(24)]]))
            for a,c in combinations(prefixes,2):
                z = separate(a,c,b,L,odd)
                sa,sc = (digit_state(t,b,L,odd) for t in (a,c))
                assert sa!=sc
                assert all(flags(a*b**L+z,odd))
                assert not all(flags(c*b**L+z,odd))
            print(odd,b,L,D,"checked",len(prefixes),"prefixes")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exhaustive",action="store_true")
    if parser.parse_args().exhaustive:
        for b,length,hits in [(2,22,2),(10,7,4)]:
            assert digit_audit(b,length) == hits
    else:
        audit_sk()
        audit_digits()
        digit_audit(10,4,(3,7))
        digit_audit(2,12,(3,7))
