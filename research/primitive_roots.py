"""Synthesize a multiplier of maximum order from two shorter cycles."""
from itertools import product
from math import gcd, lcm, prod

from analyze import fmt
from carmichael import prime
from clock_bit import abstract
from factorial_marks import vector
from natural_numbers import B, I, K, app, numeral
from number_steps import T, ZERO
from partitions import FOLD, number, reduce_both
from prime_readings import factors
from rational_paths import PAIR
from strong_divisibility import EQUAL
from zeckendorf import encode

# A profile contains each prime of the common period at least once in the orders.
FACTOR = abstract("qijr", app("i",(K,app(EQUAL,"i","j",app(B,"q","r"),"r")),"r"))
WEIGHT = app(FOLD,I,I)
MERGE = abstract("dab",app(B,"a",app((WEIGHT,"d"),"b")))
BACK = abstract("uhge", (app("e","g","u"),"h"))
MISS = abstract("fex",app(("f","e"),ZERO,"x"))
CHECK = abstract("ufgnl",app((app(BACK,"u","f","g"),"n"),
                            app(FOLD,(MISS,app(BACK,"u","f","g")),K,"l"),ZERO))
EXAMPLES = ((7,2,6),(13,5,3),(31,6,15),(31,6,9),(31,6,7),(13,3,9))


def orbit_order(p,a):
    x = a%p
    length = 1
    while x!=1:
        x = x*a%p
        length += 1
        if length>=p:
            raise ValueError("expected a unit modulo a prime")
    return length


def profile(m,n):
    left,right = dict(factors(m)),dict(factors(n))
    return [(q,left.get(q,0),right.get(q,0)) for q in sorted(left.keys()|right.keys())]


def multiplier(rows):
    return prod(q for q,i,j in rows if i==j and i)


def safe(rows,k):
    return all((i!=j or k%q==0) and (i>=j or k%q!=0) for q,i,j in rows)


def marks(rows):
    return vector([app(FACTOR,numeral(q),numeral(i),numeral(j)) for q,i,j in rows])


def fork(items):
    if len(items)==1:
        return items[0]
    mid = len(items)//2
    return app(PAIR,fork(items[:mid]),fork(items[mid:]))


class Carrier:
    """A residue is an SK selector. A table supplies the leaves it can read."""
    def __init__(self,p):
        assert prime(p)
        self.p = p
        depth = (p-2).bit_length()
        self.width = 1<<depth
        self.points = [abstract("t",app("t",*(ZERO if i>>j&1 else K
                       for j in reversed(range(depth))))) for i in range(p-1)]
        self.one = self.points[0]
        self.home = self.table([K]+[ZERO]*(p-2))
        self.read = self.table([numeral(i) for i in range(1,p)])

    def table(self,items):
        assert len(items)==self.p-1
        return fork(items+[items[0]]*(self.width-len(items)))

    def action(self,a):
        assert 0<a<self.p
        return T,self.table([self.points[a*x%self.p-1] for x in range(1,self.p)])

    def residue(self,g,e):
        return count((app(numeral(e),g,self.one),self.read))

    def certified(self,g,n):
        probes = encode([n//q for q,_ in factors(n)])
        return count(app(CHECK,self.one,self.home,g,numeral(n),probes,I,ZERO))


def count(t):
    out,steps = reduce_both(app(t,"f","x"))
    return number(out),steps


def build():
    primes = sorted({p for p,_,_ in EXAMPLES})
    points = {str(p):[fmt(t).upper() for t in Carrier(p).points] for p in primes}
    return dict(points=points,terms={k:fmt(t).upper() for k,t in
                dict(factor=FACTOR,weight=WEIGHT,merge=MERGE,check=CHECK,
                     pair=PAIR,flip=T).items()},examples=EXAMPLES)


def audit_orders():
    """Enumerate actual elements using additive coordinates in cyclic groups."""
    profiles = choices = 0
    for size in range(1,49):
        order = [size//gcd(t,size) for t in range(size)]
        by_order = {m:[u for u in range(size) if order[u]==m] for m in set(order)}
        for m,n in product(by_order,repeat=2):
            if lcm(m,n)!=size:
                continue
            rows = profile(m,n)
            valid = []
            for k in range(1,size+1):
                works = all(order[(a+k*b)%size]==size
                            for a in by_order[m] for b in by_order[n])
                assert safe(rows,k)==works
                if works:
                    valid.append(k)
                choices += 1
            assert valid[0]==multiplier(rows)
            profiles += 1
    print("order profiles, universally classified exponents:",profiles,choices)


def audit_three():
    patterns = 0
    for size in (4,6,8,9,12,15):
        order = [size//gcd(t,size) for t in range(size)]
        for weights in product(range(3),repeat=3):
            observed = {}
            for xs in product(range(size),repeat=3):
                ms = tuple(order[x] for x in xs)
                if lcm(*ms)==size:
                    result = order[sum(w*x for w,x in zip(weights,xs))%size]
                    observed[ms] = observed.get(ms,True) and result==size
            for ms,want in observed.items():
                enough = True
                for q,t in factors(size):
                    count = sum(m%q**t==0 and w%q!=0 for m,w in zip(ms,weights))
                    enough &= bool(count%2) if q==2 else count==1
                assert enough==want
                patterns += 1
    print("three-action universal classifications:",patterns)


def audit_sk():
    costs = []
    for p,a,b in (*EXAMPLES,(2,1,1)):
        carrier = Carrier(p)
        m,n = orbit_order(p,a),orbit_order(p,b)
        rows = profile(m,n)
        k = multiplier(rows)
        d = marks(rows)
        value,cost = count((WEIGHT,d))
        assert value==k
        costs.append(cost)
        left,right = carrier.action(a),carrier.action(b)
        merged = app(MERGE,d,left,right)
        for action,h in ((left,a),(right,b),(app(B,left,right),a*b%p),
                         (app(B,left,app(numeral(2),right)),a*b*b%p),
                         (merged,a*pow(b,k,p)%p)):
            ord_h = orbit_order(p,h)
            if action==merged:
                assert ord_h==lcm(m,n)
            for target in sorted({p-1,lcm(m,n)}):
                passed,cost = carrier.certified(action,target)
                assert passed==int(ord_h==target)
                costs.append(cost)
            for e in sorted({0,1,p-1,*[(p-1)//q for q,_ in factors(p-1)]}):
                out,cost = carrier.residue(action,e)
                assert out==pow(h,e,p)
                costs.append(cost)
    print("two SK reducers, max steps:",len(costs),max(costs))


if __name__=="__main__":
    audit_orders()
    audit_three()
    audit_sk()
