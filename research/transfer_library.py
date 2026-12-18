"""Shared product proofs, obstruction sets and testing on larger tree shapes."""
import argparse
from collections import Counter
from functools import cache
from itertools import combinations, product

from clock_bit import leaves
from natural_numbers import app
from prime_transport import (D, ENV, atoms, compose_under, constant, mul,
                             premise, samples, under)
from sk_engine import reduce_both
from sk_evidence import Invalid, all_of, arr, check, identity

# Prefix expressions. I stops, L/R lift into one side, Q branches on the source.
def fork(xs):
    return all(isinstance(x,tuple) for x in xs)


def side(xs,i):
    return tuple(x[i] for x in xs)


def frontier(xs):
    if not fork(xs):
        return {xs}
    return frontier(side(xs,1)) | frontier(side(xs,2))


def possible(xs,ys):
    return frontier(xs) <= frontier(ys)


def accepts(code,x,y):
    """Read against one goal, without choosing new paths or accepting a prefix."""
    it = iter(code)
    def walk(a,b):
        op = next(it,None)
        if op=="I":
            return a==b
        if op in ("L","R"):
            return isinstance(b,tuple) and walk(a,b[1 if op=="L" else 2])
        if op=="Q":
            return isinstance(a,tuple) and walk(a[1],b) and walk(a[2],b)
        return False
    return walk(x,y) and next(it,None) is None


def solve(rows, *, by_leaves=False, prune=True):
    """Exact optimum in the four-constructor grammar on a nonempty batch."""
    @cache
    def best(xs,ys):
        if xs==ys:
            return "I"
        if prune and not possible(xs,ys):
            return None
        choices = []
        if fork(ys):
            for i,op in enumerate("LR",1):
                part = best(xs,side(ys,i))
                if part:
                    choices.append(op+part)
        if fork(xs):
            a,b = (best(side(xs,i),ys) for i in (1,2))
            if a and b:
                choices.append("Q"+a+b)
        return min(choices,key=lambda c:score(c,by_leaves),default=None)
    xs,ys = zip(*rows)
    return best(xs,ys)


def size(c):
    return 6*c.count("I")+36*c.count("L")+34*c.count("R")+31*c.count("Q")


def score(c,by_leaves):
    return (size(c),len(c),c) if by_leaves else (len(c),size(c),c)


@cache
def routes(x,y):
    out = {"I"} if x==y else set()
    if isinstance(y,tuple):
        for i,op in enumerate("LR",1):
            out.update(op+a for a in routes(x,y[i]))
    if isinstance(x,tuple):
        out.update("Q"+a+b for a in routes(x[1],y) for b in routes(x[2],y))
    return frozenset(out)


def replay(code,x,y):
    """Specialize the same erased expression at the requested formula."""
    if not accepts(code,x,y):
        raise Invalid("route does not establish the supplied implication")
    it = iter(code)
    def build(a,b):
        op = next(it)
        if op=="I":
            return constant(identity(D(a)))
        if op=="Q":
            branch = premise(0,(a[1],a[2],D(b)))
            return under(under(branch,build(a[1],b)),build(a[2],b))
        i = 1 if op=="L" else 2
        return compose_under(premise(i,(b[1],b[2])),build(a,b[i]))
    proof = build(x,y)
    formula = arr(*ENV,D(x),D(y))
    for v in sorted(atoms(y)):
        proof = ("generalize",v,proof)
        formula = all_of(v,formula)
    return check(proof,formula)


@cache
def trees(n,alphabet):
    if n==1:
        return alphabet
    return tuple(mul(a,b) for i in range(1,n) for a in trees(i,alphabet)
                 for b in trees(n-i,alphabet))


def word(t):
    return (t,) if isinstance(t,str) else word(t[1])+word(t[2])


def goals(n,letters):
    """Exactly n leaves on the larger side. Normalize names by first occurrence."""
    alphabet = ("fa","fb","fc")[:letters]
    small = sum((trees(i,alphabet) for i in range(1,n+1)),())
    for x in small:
        if tuple(dict.fromkeys(word(x)))!=alphabet[:len(atoms(x))]:
            continue
        for y in small:
            if max(len(word(x)),len(word(y)))!=n or len(atoms(y))!=letters:
                continue
            if tuple(dict.fromkeys(word(x)+word(y)))==alphabet:
                yield x,y

# Two-bit prefix literals. A packed Q costs one extra bit to open a slot for
# 111 + a three-bit dictionary index. Each task can opt out with a one-bit tag.
OPS = dict(I="00",L="01",R="10",Q="11")
WIDTH = 3
LIMIT = 2**WIDTH


def literal(code):
    return "".join(OPS[i] for i in code)


def packed(library):
    """Find the shortest packed message over all valid routes."""
    @cache
    def best(x,y):
        if not atoms(x)<=atoms(y):
            return None
        if x==y:
            return "I","00"
        options = []
        if isinstance(y,tuple):
            for i,op in enumerate("LR",1):
                child = best(x,y[i])
                if child:
                    options.append((op+child[0],OPS[op]+child[1]))
        if isinstance(x,tuple):
            a,b = best(x[1],y), best(x[2],y)
            options.append(("Q"+a[0]+b[0],"110"+a[1]+b[1]))
        for i,code in enumerate(library):
            if accepts(code,x,y):
                options.append((code,"111"+format(i,"03b")))
        return min(options,key=lambda t:(len(t[1]),size(t[0]),t[0]))
    return best


def fixed(c,library):
    """Optimal segmentation of an already chosen route."""
    pos = 0
    def part():
        nonlocal pos
        start = pos
        op = c[pos]
        pos += 1
        bits = "110" if op=="Q" else OPS[op]
        for _ in range(2 if op=="Q" else int(op!="I")):
            bits += part()
        key = c[start:pos]
        if len(bits)>6 and key in library:
            return "111"+format(library.index(key),"03b")
        return bits
    return c,part()


def message(raw,option):
    c,s = option
    if len(s)<2*len(raw):
        return c,"1"+s
    return raw,"0"+literal(raw)


def read(bits,library=None):
    """Decode a whole stream of self-delimiting routes."""
    used = 0
    def take(n):
        nonlocal used
        used += n
        if used>len(bits):
            raise ValueError("truncated route")
        return int(bits[used-n:used],2)
    def parse(shared):
        op = "ILRQ"[take(2)]
        if op=="Q" and shared and take(1):
            return library[take(WIDTH)]
        return op+"".join(parse(shared) for _ in range({"I":0,"L":1,"R":1,"Q":2}[op]))
    if library is None:
        library = tuple(parse(False) for _ in range(LIMIT))
    out = []
    while used<len(bits):
        out.append(parse(bool(take(1))))
    return library,out


def header(library):
    return "".join(map(literal,library))


def train(rows,raw):
    """Greedily add the route giving the largest net reduction on training only."""
    pool = set().union(*(routes(*row) for row in rows))
    library = ()
    for _ in range(LIMIT):
        def cost(c):
            best = packed(library+(c,))
            value = sum(min(2*len(old),len(best(*row)[1]))
                        for row,old in zip(rows,raw))
            best.cache_clear()
            return value+2*len(c),len(c),c
        item = min(pool,key=cost)
        library += (item,)
        pool.remove(item)
    return library

def schema(c):
    """Recover the most general product implication from the route alone."""
    it = iter(c)
    def scan(path):
        op = next(it)
        if op=="I":
            return [path]
        if op=="Q":
            return scan(path)+scan(path)
        return scan(path+op)
    paths = scan("")
    def target(prefix):
        if any(len(p)>len(prefix) and p.startswith(prefix) for p in paths):
            return mul(target(prefix+"L"),target(prefix+"R"))
        return "f"+prefix.lower()
    y = target("")
    it = iter(c)
    def source(t):
        op = next(it)
        if op=="I":
            return t
        if op=="Q":
            return mul(source(t),source(t))
        return source(t[1 if op=="L" else 2])
    return source(y),y


def obstruction(n):
    """n individually true rows. Every proper part has a route, all n do not."""
    from prime_transport import join
    return [("fa",join(["fb" if j==i else "fa" for j in range(n)]))
            for i in range(n)]


def terms():
    from analyze import fmt
    return {c:fmt(replay(c,*schema(c))).upper()
            for c in ("LI","RLI","RRI","LQII","QLIRLI")}


def exercise():
    a,b = "fa","fb"
    rows = [(a,a),(mul(a,a),a)]
    assert solve(rows) is None
    for n in range(2,13):
        rows = obstruction(n)
        assert solve(rows) is None and solve(rows,prune=False) is None
        for i in range(n):
            sub = rows[:i]+rows[i+1:]
            c = solve(sub)
            assert not accepts(c,*rows[i])
            assert len({replay(c,*r) for r in sub})==1
    for code in ["","II","L","Z","QI"]:
        try:
            replay(code,a,a)
        except Invalid:
            pass
        else:
            raise AssertionError("malformed route accepted")
    # Compare against literal full route sets, including false individual goals.
    pool = trees(1,(a,b))+trees(2,(a,b))
    batch = list(product(pool,repeat=2))
    cases = 0
    for k in (1,2,3):
        for rows in combinations(batch,k):
            common = frozenset.intersection(*(routes(*r) for r in rows))
            assert possible(*zip(*rows))==bool(common)
            assert solve(rows)==min(common,key=lambda c:score(c,False),default=None)
            assert solve(rows,by_leaves=True)==min(
                common,key=lambda c:score(c,True),default=None)
            cases += 1
    print("Frontier and full intersections",cases)


def training():
    return [r for n in range(1,4) for l in (1,2,3) for r in goals(n,l)]


LIBRARY = ('QRILI','QIQII','QQIII','QLIRLI','QLRIRI','QRILLI','QRRILI','QLIRQII')


def audit(label,rows,library,*,exhaust=False):
    from sk_evidence import infer
    choose = packed(library)
    plain,keep,adapt = [],[],[]
    for row in rows:
        c = solve([row])
        plain.append(c)
        keep.append(message(c,fixed(c,library)))
        new = message(c,choose(*row))
        adapt.append(new)
        assert len(new[1])<=len(keep[-1][1])
        if exhaust:
            assert c==min(routes(*row),key=lambda s:score(s,False))
            assert len(new[1])==min(len(message(c,fixed(s,library))[1])
                                     for s in routes(*row))
    choose.cache_clear()
    bits = [sum(2*len(c) for c in plain)]
    lines = [plain]
    for packets in keep,adapt:
        packed_bits = header(library)+"".join(s for _,s in packets)
        decoded,codes = read(packed_bits)
        assert decoded==library and codes==[c for c,_ in packets]
        lines.append(codes)
        bits.append(len(packed_bits))
    assert lines[0]==lines[1]
    costs = [[0,0],[0,0]]
    longer = changed = 0
    for i,(row,old,new) in enumerate(zip(rows,plain,lines[-1])):
        changed += new!=old
        longer += len(new)>len(old)
        for cost,code in zip(costs,(old,new)):
            term = replay(code,*row)
            assert size(code)==leaves(term)
            cost[0] += size(code)
            cost[1] += reduce_both(app(term,"q","l","r","d"))[1]
        if i%128==127:
            infer.cache_clear()
    print(label,len(rows),"bits",*bits,"changed/longer",changed,longer,
          "leaves/steps",*costs,flush=True)
    return bits


def main(full):
    exercise()
    rows = training()
    if full:
        assert train(rows,[solve([r]) for r in rows])==LIBRARY
    print("Library",LIBRARY,"bits",len(header(LIBRARY)))
    for c in LIBRARY:
        assert accepts(c,*schema(c))
        replay(c,*schema(c))
    assert audit("train",rows,LIBRARY,exhaust=True)==[3962,3808,3692]
    try:
        read(header(LIBRARY)+"1111")
    except ValueError:
        pass
    else:
        raise AssertionError("truncated reference")
    # Test the formal proof of a*a -> a*(a*(a*b)) for both decisions.
    a,b = "fa","fb"
    row = mul(a,a),mul(a,mul(a,mul(a,b)))
    direct = solve([row])
    plan = packed(LIBRARY)(*row)
    assert direct=="LQII" and plan==("QLIRLI","111011")
    for c in direct,plan[0]:
        assert replay(c,*row)==replay(c,*schema(c))
    totals = []
    for l in (1,2,3):
        rows = list(goals(4,l))
        totals.append(audit("four-"+str(l),rows if full else rows[:20],LIBRARY))
    if full:
        assert totals==[[660,745,707],[79774,77220,74046],[352348,344652,341162]]
    previous = [r for _,(a,b) in samples() for r in ((a,b),(b,a))]
    assert audit("partners",previous,LIBRARY)==[1990,2054,2036]
    print("Compatible partner pairs",sum(solve(pair) is not None
                                         for pair in combinations(previous,2)))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    main(parser.parse_args().full)
