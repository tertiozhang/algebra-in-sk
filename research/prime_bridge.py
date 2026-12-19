"""Two polynomial premises and one conclusion, at every input and every prime."""
import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, lcm

from analyze import fmt
from clock_bit import abstract, leaves
from counting_cells import compile_cells, differences
from euclid import decode
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_steps import ZERO
from prime_euclid import closed, diff
from prime_iterator import E, Q, finite
from prime_proof import D, mul
from prime_witness import MINUS, READ, WORD
from proof_builder import close, use, var
from sk_engine import BudgetExhausted, reduce_both
from sk_evidence import all_of, apply, arr, check
from sk_matching import decide
from prime_polynomials import (ONE, T, bezout, common, integral, plus, poly,
                               quotient, scale, times, value)
from prime_readings import factors


def power(f,k):
    assert k>=0
    out = ONE
    for _ in range(k):
        out = times(out,f)
    return out


def subtract(f,g):
    return plus(f,scale(g,-1))


@dataclass(frozen=True)
class Result:
    # Success gives the least positive exponent. Failure gives (input, divisor).
    exponent: int | None
    witness: tuple | None
    stripped: int
    constant: int
    probes: int


def missing(u,g):
    """A divisor >1 of u(n), coprime to g(n). Any of its prime divisors works."""
    _,_,c = bezout(u,g)
    a = next(i for i in range(1,len(u)+1) if value(u,i))
    b = value(u,a)
    for i in range(1,len(u)+1):
        n = a+3*abs(b)*c*i
        d = abs(value(u,n)//b)
        if d>1:
            assert value(u,n)%d==0 and gcd(d,value(g,n))==1
            return n,d
    raise AssertionError("too many equal values of a nonconstant polynomial")


def split(f,h):
    if not f or not h:
        raise ValueError("use nonzero premises, repeating one for a single premise")
    j = common(f,h)
    a,b = quotient(f,j),quotient(h,j)
    u,v,c = bezout(a,b)
    return j,a,b,u,scale(v,-1),c


def strip(j,g):
    """Minimum r with j | g**r, or a nonconstant obstruction."""
    r = 0
    while j!=ONE:
        k = common(j,g)
        if k==ONE:
            break
        j = quotient(j,k)
        r += 1
    return r,j


def order(z,p,cap):
    i = 0
    while i<cap and z%p==0:
        z //= p
        i += 1
    return i


def solve(f,h,g):
    f,h,g = map(integral,(f,h,g))
    j,a,b,_,_,c = split(f,h)
    if not g:
        return Result(1,None,0,c,0)
    r,left = strip(j,g)
    if left!=ONE:
        return Result(None,missing(left,g),r,c,0)
    q = quotient(power(g,r),j)
    extra = probes = 0
    for p,e in factors(c):
        # Refine only if both premises still vanish and the current power
        # is not already sufficient on this entire residue class.
        stack = [(0,1,0)]
        while stack:
            base,step,k = stack.pop()
            level = k+1
            for digit in range(p):
                n = base+step*digit
                probes += 1
                d = min(order(value(a,n),p,level),order(value(b,n),p,level))
                if d==0:
                    continue
                z = order(value(g,n),p,level)
                if not z:
                    return Result(None,(n,p),r,c,probes)
                v = order(value(q,n),p,level)
                extra = max(extra,(d-v+z-1)//z)
                if d==level<e and v+extra*z<e:
                    stack.append((n,step*p,level))
    return Result(max(1,r+extra),None,r,c,probes)


def interpolate(residues,mod,length):
    """Lift a periodic table modulo p**e via its forward differences."""
    table = list(residues)
    out,basis = (),ONE
    for k in range(length):
        out = plus(out,scale(basis,table[0]))
        table = [(v-u)%mod for u,v in zip(table,table[1:]+table[:1])]
        if not any(table):
            return out
        basis = scale(times(basis,(-k,1)),Fraction(1,k+1))
    raise AssertionError("periodic differences should vanish")


def integer_valued(f):
    return all(value(f,i).denominator==1 for i in range(len(f)))


def certificate(f,h,g,m):
    """Materialize two integer-valued polynomial multipliers for a small instance."""
    if m<1:
        raise ValueError("positive exponent required")
    f,h,g = map(integral,(f,h,g))
    j,a,b,u,v,c = split(f,h)
    target = quotient(power(g,m),j)
    r,s = (),()
    for p,e in factors(c):
        modulus = p**e
        # Solve each scalar combination, preferring the lower valuation.
        us,vs = [],[]
        for n in range(modulus):
            x,y,z = value(a,n),value(b,n),value(target,n)
            i,k = order(x,p,e),order(y,p,e)
            d = p**min(i,k)
            if z%d:
                raise ValueError("exponent fails at residue "+str(n))
            t = 0
            if d<modulus:
                w = x if i<=k else y
                t = (z//d)*pow(w//d,-1,modulus//d)%(modulus//d)
            us.append(t if i<=k else 0)
            vs.append(t if i>k else 0)
        weight = (c//modulus)*pow(c//modulus,-1,modulus)
        r = plus(r,scale(interpolate(us,modulus,e*modulus),weight))
        s = plus(s,scale(interpolate(vs,modulus,e*modulus),weight))
    rest = subtract(target,plus(times(r,a),times(s,b)))
    w = scale(rest,Fraction(1,c))
    left,right = plus(r,times(u,w)),plus(s,times(v,w))
    assert integer_valued(left) and integer_valued(right)
    assert plus(times(f,left),times(h,right))==power(g,m)
    return left,right


def combine():
    """D(a),D(b) imply D(ar-bs) given two lifts and closure under subtraction."""
    x,y = mul("a","r"),mul("b","s")
    env = arr(D("a"),D(x)),arr(D("b"),D(y)),closed(D),D("a"),D("b")
    l,r,sub,u,v = args = tuple(var(k,t) for k,t in zip("lrhuv",env))
    proof = close(args,apply(use(sub,x,y),apply(l,u),apply(r,v)))
    claim = arr(*env,D(diff(x,y)))
    for k in "abrs":
        proof = ("generalize",k,proof)
        claim = all_of(k,claim)
    return check(proof,claim)


COMBINE = combine()
# A signed number is a word in two actions. Negative copies swap them.
SCALE = abstract("ijwfgz",app("i",app("w","f","g"),
                             app("j",app("w","g","f"),"z")))


def evaluator(f):
    """Church natural -> Church natural, by adding successive differences."""
    names = ["cell"+str(i) for i in range(len(f))]
    args = [app(PLUS,a,b) for a,b in zip(names,names[1:])]+names[-1:]
    run,read = compile_cells(f,names,args)
    return abstract("n",app(run,"n",read[0]))


def expansion(f):
    if not integer_valued(f):
        raise ValueError("the coefficient is not integer-valued")
    return differences([int(value(f,i)) for i in range(max(1,len(f)))])


def lift(f):
    vs = expansion(f)
    positive,negative = (evaluator(tuple(max(0,sign*v) for v in vs)) for sign in (1,-1))
    return abstract("n",app(SCALE,(positive,"n"),(negative,"n")))


# Build a chain of positive marks. Each negative mark drops one link.
CONS = abstract("tzf",("f","t"))
DROP = abstract("t",app("t",K,I))
LOOP = abstract("gu",app("u",ZERO,app(B,NEXT,("g","g"))))
CANCEL = abstract("w",app(LOOP,LOOP,app("w",I,DROP,app("w",CONS,I,K))))


POSITIVE = abstract("w",app("w",NEXT,I,ZERO))


def program(f,h,g,m,reader=None):
    """Inputs n,F(n)/p,H(n)/p are naturals. Require p prime and G(n)>=2."""
    f,h,g = map(integral,(f,h,g))
    left,right = certificate(f,h,g,m)
    if reader is None:
        reader = POSITIVE if min(expansion(left)+expansion(right))>=0 else CANCEL
    u,v = lift(left),lift(scale(right,-1))
    if not g or min(g)<0:
        raise ValueError("this execution needs nonnegative target coefficients")
    target = evaluator(differences([value(g,i) for i in range(len(g))]))
    word = app(COMBINE,(u,"n"),(v,"n"),MINUS,(WORD,"a"),(WORD,"b"))
    result = app(E,(Q,(target,"n")),finite(m),(reader,word))
    return abstract("nab",result)


PAIR = (0,1,1,1),(0,3,1,1),T
CUBE = (0,0,2),(0,0,2),(0,1,1)


def execute(t,n,a,b,budget=500000):
    out,steps = reduce_both(app(t,*map(numeral,(n,a,b)),"f","x"),budget)
    return decode(out),steps


def terms():
    return {key:fmt(program(*fs,m)).upper()
            for key,fs,m in (("pair",PAIR,1),("cube",CUBE,3))}


def dense(f,h,g):
    """Control without strip, valuation scores or pruning. Try each power."""
    j,a,b,_,_,c = split(f,h)
    bound = max(1,len(j)-1+max((e for _,e in factors(c)),default=0))
    for m in range(1,bound+1):
        try:
            target = quotient(power(g,m),j)
        except ValueError:
            continue
        if all(value(target,n)%gcd(c,value(a,n),value(b,n))==0 for n in range(c)):
            return m
    return None


def grid(full):
    pool = [a for cs in product(range(-1,2),repeat=3) if (a:=poly(cs)) and a[-1]>0]
    if not full:
        pool = pool[::4]
    pool += [scale(a,2) for a in pool]+[(3,),(4,),(6,),(1,3,3)]
    total = successes = proofs = 0
    for f,h in combinations_with_replacement(pool,2):
        for g in pool+[()]:
            total += 1
            ans = solve(f,h,g)
            assert ans.exponent==dense(f,h,g),(f,h,g,ans)
            if ans.witness:
                n,d = ans.witness
                assert n>=0 and d>1 and not value(f,n)%d and not value(h,n)%d
                assert gcd(value(g,n),d)==1
            else:
                successes += 1
                if ans.constant<=6:
                    certificate(f,h,g,ans.exponent)
                    proofs += 1
    print("grid, successes, identities:",total,successes,proofs)


def expression(f):
    """Literal Horner form for small integer polynomials in the SK checker."""
    result = "0"
    for c in reversed(integral(f)):
        if result!="0":
            result = "("+result+")*x"
        if c:
            result += ("+" if c>0 else "-")+"("+"+".join(["1"]*abs(c))+")"
    return "("+result+")"


def replay_identity(f,h,g,m,u,v):
    """Clear denominators only. SK expands both products and checks equality."""
    den = lcm(*(c.denominator for c in u+v))
    left = expression(scale(u,den))+"*"+expression(f)+"+"+expression(scale(v,den))+"*"+expression(h)
    right = expression((den,))+"*"+"*".join([expression(g)]*m)
    return decide(left,right,with_proof=True)


def check_examples():
    print("Combine leaves:",leaves(COMBINE))
    # Equality over the rationals alone is unsound. (2x)/2=x, but 2 divides
    # 2x and need not divide x. Check that the two gates disagree here.
    half = (Fraction(1,2),)
    bad = (0,2),(0,2),T
    assert replay_identity(*bad,1,half,())[0] and not integer_valued(half)
    assert solve(*bad).witness==(1,2)
    for fs,m,cases in [
            (PAIR,1,[(2,2),(3,3),(4,2),(5,5),(6,3),(7,7)]),
            (CUBE,3,[(1,2),(2,2),(3,2),(3,3),(4,2),(5,5)])]:
        assert solve(*fs).exponent==m
        u,v = certificate(*fs,m)
        ok,steps = replay_identity(*fs,m,u,v)
        wrong,cost = replay_identity(*fs,m,plus(u,ONE),v)
        assert ok and not wrong
        print("identity and rejected edit:",steps,cost)
        term = program(*fs,m)
        print("m, leaves:",m,leaves(term))
        for n,p in cases:
            a,b,z = [value(f,n) for f in fs]
            assert a%p==b%p==0
            result,steps = execute(term,n,a//p,b//p)
            assert result*p==z
            print(n,p,result,steps)
    try:
        execute(term,2,4,4,budget=1)
    except BudgetExhausted:
        pass
    else:
        raise AssertionError("one step cannot suffice")
    try:
        certificate(*CUBE,2)
    except ValueError:
        pass
    else:
        raise AssertionError("the square fails at input 2")


def check_sharp():
    for p,d,a in [(2,3,12),(3,2,1),(3,2,5),(5,1,3)]:
        j,g = power(T,d),ONE
        for k in range(p):
            g = times(g,(k,1))
        f,h = times(j,(p,1)),scale(j,p**a)
        ans = solve(f,h,g)
        n = p if a==1 else p**a-p
        assert value(g,n)**(d+a-1)%gcd(value(f,n),value(h,n))
        assert ans.exponent==d+a and ans.probes==p*a
        print("sharp",p,d,a,ans)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    full = parser.parse_args().full
    check_examples()
    check_sharp()
    grid(full)
    if full:
        for fs,m,reader,n,p in [(PAIR,1,READ,4,2),(CUBE,3,CANCEL,3,2),
                                (CUBE,3,None,6,2),(CUBE,3,None,7,7)]:
            a,b,z = [value(f,n) for f in fs]
            result,steps = execute(program(*fs,m,reader),n,a//p,b//p,budget=3000000)
            assert result*p==z and steps>500000
            print("extended",n,p,result,steps)
