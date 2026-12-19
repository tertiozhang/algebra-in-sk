"""Least prime counts for strict averages, including cyclic dependencies."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from fractions import Fraction
from math import factorial, gcd, lcm

from analyze import fmt
from clock_bit import abstract
from euclid import decode
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_division import DIV
from number_steps import ZERO
from proof_words import combine
from sk_engine import BudgetExhausted, reduce_both


# Each input is a selector. Index 0 denotes a fixed zero outside the system.
# All k positions matter, including repetitions and zeros.
AND = abstract("xy",app("x","y",ZERO))
OR = abstract("xy",app("x",K,"y"))
MAX = abstract("xy",choose(V6,"x","y","y","x","x"))
STRICT = abstract("qt",(NEXT,app(DIV,"t","q",K)))
TRAP = abstract("np",app("n",app("p",AND,OR,I),(K,K)))
RAISE = abstract("qp",app("p",PLUS,MAX,(STRICT,"q")))
LIMIT = abstract("qn",app("n",abstract("w",(NEXT,app(B,"q","w"))),ZERO))

# One tuple per head. Each of its entries lists the k removed factors.
RESET = (((0,3),),((1,3),),((2,3),))
TIE = RESET[:2]+(((2,2),),)
SHORT = (((0,0),),)+RESET[1:]
CLOSED = (((0,3),(2,3)),)+RESET[1:]
EXAMPLES = (SHORT,RESET,TIE,CLOSED)


def validate(k,rows):
    n = len(rows)
    if type(k) is not int or k<1 or not n:
        raise ValueError("need positive arity and vertex count")
    for group in rows:
        for r in group:
            if len(r)!=k or any(type(j) is not int or not 0<=j<=n for j in r):
                raise ValueError("bad dependency list")


@lru_cache(maxsize=8192)
def ports(n):
    keys = [f"v{i}" for i in range(n)]
    return tuple(abstract(keys,k) for k in keys)


def network(k,rows):
    validate(k,rows)
    values = [ZERO]+[("o",i) for i in ports(len(rows))]
    vector = []
    for group in rows:
        choices = [("h",combine("a",[values[j] for j in r])) for r in group]
        vector.append(combine("b",choices) if choices else ZERO)
    return abstract("abhoi",app("i",*vector))


def pack(values):
    return abstract("i",app("i",*(numeral(v) for v in values)))


def read(state,n,bits,budget):
    names = [f"v{i}" for i in range(n)]
    args = ("yes","no") if bits else ("f","x")
    consumer = abstract(names,app("vector",*(app(v,*args) for v in names)))
    result,cost = reduce_both((state,consumer),budget)
    seen = []
    for _ in names:
        result,value = result
        if bits:
            assert value in args
            seen.append(int(value=="yes"))
        else:
            seen.append(decode(value))
    assert result=="vector"
    return tuple(reversed(seen)),cost


def limit(k,n):
    return sum(k**i for i in range(n))


def run(k,rows,budget=2000000):
    n = len(rows)
    net = network(k,rows)
    mask,steps = read(app(TRAP,numeral(n),net),n,True,budget)
    if any(mask):
        return mask,[],steps
    tick = app(RAISE,numeral(k),net)
    history = [(0,)*n]
    while True:
        # Re-encode only at the boundary between synchronous rounds.
        nxt,cost = read((tick,pack(history[-1])),n,False,budget)
        steps += cost
        if nxt==history[-1]:
            return mask,history,steps
        assert all(a<=b<=limit(k,n) for a,b in zip(history[-1],nxt))
        history.append(nxt)


def upper(k,n):
    t,cost = reduce_both(app(LIMIT,numeral(k),numeral(n),"f","x"))
    return decode(t),cost


def terms():
    pack3 = abstract("abci",app("i","a","b","c"))
    consume = abstract("abc",app("r",*(app(i,"f","x") for i in "abc")))
    read3 = abstract("vfxr",("v",consume))
    return dict(pack3=fmt(pack3).upper(),read3=fmt(read3).upper(),
                nets=[fmt(network(2,r)).upper() for r in EXAMPLES],
                trap=fmt(TRAP).upper(),raiseAll=fmt(RAISE).upper(),limit=fmt(LIMIT).upper())

def eliminate(rows):
    # Remove heads one at a time. The production SK pass is synchronous.
    pending = set(range(1,len(rows)+1))
    order = []
    while pending:
        first = next((v for v in sorted(pending)
                      if all(any(j not in pending for j in r) for r in rows[v-1])),None)
        if first is None:
            break
        pending.remove(first)
        order.append(first)
    return pending,order


def sharp(k,rows,order):
    # In removal order, each earlier head must allow a reset to the last.
    # At the last head, any positive number of penultimate slots works.
    last = order[-1]
    for j,v in enumerate(order):
        prev = order[j-1] if j else 0
        if v==last:
            if not any(prev in r and set(r)<={prev,last} for r in rows[v-1]):
                return False
        elif not any(r.count(prev)==1 and r.count(last)==k-1 for r in rows[v-1]):
            return False
    return True


def feasible(k,rows,w):
    vals = (0,*w)
    return all(k*vals[i]>sum(vals[j] for j in r)
               for i,group in enumerate(rows,1) for r in group)


def audit_result(k,rows,mask,history):
    n = len(rows)
    pending,order = eliminate(rows)
    assert pending=={i for i,x in enumerate(mask,1) if x}
    if pending:
        assert not history
        assert all(any(set(r)<=pending for r in rows[i-1]) for i in pending)
        return "trap"
    ceiling = [0]*n
    for v in order:
        ceiling[v-1] = limit(k,n)-limit(k,n-1-order.index(v))
    assert feasible(k,rows,ceiling)
    assert history[0]==(0,)*n
    for w,nxt in zip(history,history[1:]+history[-1:]):
        vals = (0,*w)
        assert nxt==tuple(max((1+sum(vals[j] for j in r)//k for r in group),default=0)
                          for group in rows)
    w = history[-1]
    assert feasible(k,rows,w) and all(a<=b for a,b in zip(w,ceiling))
    assert (max(w)==limit(k,n))==sharp(k,rows,order)
    if max(w)==limit(k,n):
        assert tuple(ceiling)==w
        return "sharp"
    return "below"


def box(k,n,choices):
    """Tabulate each inequality independently on all vectors in the proved box."""
    side = limit(k,n)+1
    vals = [(0,*w) for w in product(range(side),repeat=n)]
    bits = list(range(len(vals)))

    def mask(indices):
        return sum(1<<j for j in indices)

    ok = {(i,r):mask(j for j in bits if k*vals[j][i]>sum(vals[j][x] for x in r))
          for i in range(1,n+1) for r in choices}
    coords = [[mask(j for j in bits if vals[j][i]==v) for v in range(side)]
              for i in range(1,n+1)]

    def minimum(rows):
        possible = (1<<len(vals))-1
        for i,group in enumerate(rows,1):
            for r in group:
                possible &= ok[i,r]
        if not possible:
            return None
        w = tuple(next(j for j,b in enumerate(col) if b&possible) for col in coords)
        assert feasible(k,rows,w)
        return w

    return minimum


def columns(k,n,i,r):
    return tuple(k*int(i==j)-r.count(j) for j in range(1,n+1))


def plan(k,rows,w):
    """Select one tight row per head. Prefer the unchanged right side 1.

    Code zero means a free vertex. Codes 1..m are ordinary rows and
    m+1..2m use the row gcd. The final code means no individual row works.
    """
    n = len(rows)
    m = sum(map(len,rows))
    x = [ZERO]+list(map(numeral,w))
    prefix = 0
    selected = []
    for i,group in enumerate(rows,1):
        tests = []
        lhs = app(B,numeral(k),x[i])
        for j,r in enumerate(group,1):
            g = gcd(*columns(k,n,i,r))
            assert g>0  # zero rows would already be trapped
            cost = app(PLUS,numeral(g),combine(PLUS,[x[a] for a in r]))
            tests.append((prefix+j+(m if g>1 else 0),cost))
        t = numeral(2*m+1) if group else ZERO
        for j,cost in sorted(tests,reverse=True):
            # A feasible integral w guarantees lhs >= cost.
            t = choose(V6,lhs,cost,"impossible",numeral(j),t)
        prefix += len(group)
        selected.append(t)
    return read(abstract("i",app("i",*selected)),n,False,2000000)[0]


def check_plan(k,rows,w):
    actual = plan(k,rows,w)
    m = sum(map(len,rows))
    prefix = 0
    for i,group in enumerate(rows,1):
        allowed = []
        for j,r in enumerate(group,1):
            row = columns(k,len(w),i,r)
            d = sum(a*b for a,b in zip(row,w))
            if d==gcd(*row):
                allowed.append(prefix+j+(m if d>1 else 0))
        prefix += len(group)
        assert actual[i-1]==min(allowed,default=2*m+1 if group else 0)
    if 2*m+1 in actual:
        return "combine"
    return "individual" if max(actual)>m else "plain"


def mixed_example():
    # Search for mixtures yielding a single variable before rounding.
    rows = (((0,2),),((0,3),),((1,2),))
    matrix = [columns(2,3,i,r) for i,(r,) in enumerate(rows,1)]
    x = run(2,rows)[1][-1]
    assert x==(2,2,3) and check_plan(2,rows,x)=="combine"
    for j in (0,1):
        rhs = [int(i==j) for i in range(3)]
        # Exact elimination on the transposed matrix, using the same system
        # with each possible target vector. No bound on the denominator.
        a = [[Fraction(x) for x in col]+[Fraction(b)] for col,b in zip(zip(*matrix),rhs)]
        for i in range(3):
            row = a[i]
            assert row[i]
            a[i] = [v/row[i] for v in row]
            for h in range(3):
                if h!=i:
                    a[h] = [v-a[h][i]*u for v,u in zip(a[h],a[i])]
        weights = [row[-1] for row in a]
        den = lcm(*(v.denominator for v in weights))
        copies = [int(v*den) for v in weights]
        assert min(copies)>=0
        assert [sum(c*v for c,v in zip(copies,col)) for col in zip(*matrix)]==[den*b for b in rhs]
        # ceil(total/den) = 1 + floor((total-1)/den) for total > 0.
        assert sum(copies)>0
        result,_ = reduce_both(app(STRICT,numeral(den),numeral(sum(copies)-1),"f","x"))
        assert decode(result)==x[j]
        print("combined cut",j,copies,den,decode(result))
    assert 2*x[2]>x[0]+x[1] and 2*(x[2]-1)<=x[0]+x[1]


def grid(k,n,all_subsets=False):
    choices = list(combinations_with_replacement(range(n+1),k))
    oracle = box(k,n,choices)
    groups = [(r,) for r in choices]
    if all_subsets:
        groups = [tuple(r for r,b in zip(choices,bits) if b)
                  for bits in product(range(2),repeat=len(choices))]
    counts,plans = Counter(),Counter()
    for rows in product(groups,repeat=n):
        mask,history,_ = run(k,rows)
        kind = audit_result(k,rows,mask,history)
        assert oracle(rows)==(history[-1] if history else None)
        counts[kind] += 1
        if history:
            result = check_plan(k,rows,history[-1])
            plans[result] += 1
            assert kind!="sharp" or result!="combine"
    if not all_subsets:
        assert counts["sharp"]==factorial(n)*k
    print(k,n,"subsets" if all_subsets else "one per head",dict(counts),dict(plans),flush=True)


def audit(full):
    mixed_example()
    for rows in EXAMPLES:
        mask,h,cost = run(2,rows)
        print(audit_result(2,rows,mask,h),mask,h[-1:] or "-",cost,plan(2,rows,h[-1]) if h else "-")
    for k in range(1,5):
        for n in range(1,5):
            assert upper(k,n)[0]==limit(k,n)
    assert run(2,TIE)[1]==run(2,RESET)[1]
    assert run(2,((),((0,0),(1,2))))[1][-1]==(0,1)
    assert run(2,(((1,1),),(),((0,1),)))[0]==(1,0,0)
    try:
        run(2,RESET,1)
    except BudgetExhausted:
        pass
    else:
        raise AssertionError("timeout is unknown")
    grid(1,3)
    grid(2,2)
    if full:
        grid(2,2,True)
        grid(2,3)
        grid(3,3)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    audit(parser.parse_args().full)
