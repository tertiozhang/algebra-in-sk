"""Count ordered sums with prescribed gcds by local factors and two moments."""
import argparse
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import comb, gcd, lcm

from analyze import fmt
from clock_bit import abstract
from forward_steps import AT, PAD, UNIT, ZEROS, ZIP
from natural_numbers import app, numeral
from partitions import FOLD, encode, number
from prime_readings import factors
from sk_engine import reduce_both
from sk_matching import decide


# Exactly one choice from a list of allowed summands, acting on a count stream.
SHIFT_ADD = abstract("rxt", app(ZIP, ZIP, app("x",PAD,"r"), "t"))
PICK = abstract("ar", app(FOLD,(SHIFT_ADD,"r"),(ZEROS,ZEROS),"a"))
EXAMPLES = ((3,2,1), (3,2,2,1), (3,1,1,1),
            (2,2,2,2,2), (2,1,1,1,1), (2,2,2,2,1,1), (1,1,1,1,1,1))


def choices(n,d):
    return [x for x in range(1,n) if gcd(x,n)==d]


def terms():
    def sk(t):
        return fmt(t).upper()
    return dict(pick=sk(PICK),unit=sk(UNIT),at=sk(AT),examples=EXAMPLES,
                lists={str(d):sk(encode(choices(6,d))) for d in (1,2,3)})


def stream(n,ds):
    t = UNIT
    for d in ds:
        t = app(PICK,encode(choices(n,d)),t)
    return t


def read(row,total,budget=500000):
    out,steps = reduce_both(app(AT,numeral(total),row,"f","x"),budget)
    return number(out),steps


@cache
def divisors(q):
    """Pairs (d, mu(q/d)) with nonzero weight."""
    rows = [(q,1)]
    for p,_ in factors(q):
        rows += [(d//p,-sign) for d,sign in rows]
    return tuple(rows)


@cache
def layers(q):
    """Signed uniform measures grouped by the order of their sum subgroup."""
    weights = {1:1}
    for x in q:
        nxt = Counter()
        for d,sign in divisors(x):
            for m,w in weights.items():
                h = gcd(m,d)
                nxt[m*(d//h)] += w*sign*h
        weights = {m:w for m,w in nxt.items() if w}
    return tuple(weights.items())


@cache
def dedekind(a,b):
    """Ordinary sawtooth sum via reciprocity, gcd(a,b)=1."""
    a %= b
    total,sign = Fraction(),1
    while a:
        total += sign*Fraction(a*a+b*b+1-3*a*b,12*a*b)
        a,b,sign = b%a,a,-sign
    assert b==1
    return total


@cache
def diagonal(q):
    # Uniform average of (2x-1)^2 for reduced fractions with denominator q.
    return sum(Fraction(s*(d-1)*(d-2),3*d) for d,s in divisors(q))/sum(
        d*s for d,s in divisors(q))


@cache
def kernel(a,b,m):
    ha,hb = gcd(a,m),gcd(b,m)
    g = gcd(a//ha,b//hb)
    if g<=2:
        return Fraction()
    u = (m//ha)*pow(m//hb,-1,g)%g
    return dedekind(u,g)


@cache
def cross(a,b,m):
    return sum(s*t*kernel(x,y,m) for x,s in divisors(a) for y,t in divisors(b))


def moments(q):
    """Return M and H = sum (2*sum(x_i/q_i)-k)^2 over integral sums."""
    if not q or any(type(x) is not int or x<=1 for x in q):
        raise ValueError("exact reduced denominators must exceed one")
    q = tuple(sorted(q))
    count = sum(w for _,w in layers(q))
    if not count:
        return 0,0
    h = count*sum(map(diagonal,q))
    for i,j in combinations(range(len(q)),2):
        rest = q[:i]+q[i+1:j]+q[j+1:]
        h -= 8*sum(w*cross(q[i],q[j],m) for m,w in layers(rest))
    assert h>=0 and h.denominator==1
    return count,int(h)


def profile(q):
    """Histogram at sums 1,...,k-1, for k from 2 through 5."""
    k = len(q)
    if k not in (2,3,4,5):
        raise ValueError("two moments only suffice here through five terms")
    m,h = moments(q)
    if k==2:
        assert h==0
        return (m,)
    if k==3:
        assert h==m and m%2==0
        return m//2,m//2
    if k==4:
        assert h%8==0
        return h//8,m-h//4,h//8
    a,r = divmod(h-m,16)
    assert r==0 and m%2==0
    return a,m//2-a,m//2-a,a


def splits(n,ds):
    ds = tuple(ds)
    if type(n) is not int or n<2 or any(type(d) is not int or d<=0 or d>=n or n%d for d in ds):
        raise ValueError("positive proper divisors of the sum required")
    return profile(tuple(n//d for d in ds))[0]


def direct(q):
    """Independent convolution counting all choices of reduced fractions."""
    n = lcm(*q)
    totals = Counter({0:1})
    for d in q:
        new = Counter()
        for a in range(1,d):
            if gcd(a,d)==1:
                for t,c in totals.items():
                    new[t+a*(n//d)] += c
        totals = new
    return tuple(totals[n*i] for i in range(1,len(q)))

def collision(k):
    """Two nonempty examples with equal M,H for each k >= 6."""
    if k<6:
        raise ValueError("need at least six positions")
    r = k-6
    b = 1
    while b<r+2:
        b *= 3
    return 6*b,(2,2,2,2,1,1)+(6,)*r,(1,)*6+(6,)*r


def existence_collision(k):
    """The same summaries can also hide whether a representation exists."""
    if k<6:
        raise ValueError("need at least six positions")
    r = k-6
    b = 1 << r.bit_length()
    twos = b-1-r
    extra = (30,)*(r-twos)+(60,)*twos
    return 30*b,(1,1,1,5,15,15)+extra,(1,1,3,5,5,15)+extra


def gap(k,b):
    """[w^(b-1)] ((w+w^2)/(1-w^3))^(k-6) / (1-w)^2."""
    r = k-6
    if not r:
        return b
    return sum(comb(r,j)*comb(r+t-1,t)*(b-r-j-3*t)
               for j in range(r+1) for t in range((b-1-r-j)//3+1))


def measured(hist):
    k = len(hist)+1
    return sum(hist),sum(c*(2*i-k)**2 for i,c in enumerate(hist,1))


def check_family(last):
    for k in range(6,last+1):
        n,ds,es = collision(k)
        a,c = (tuple(n//d for d in row) for row in (ds,es))
        left,right = direct(a),direct(c)
        assert moments(a)==measured(left)==moments(c)==measured(right)
        assert right[0]>left[0]>0
        assert right[0]-left[0]==gap(k,n//6)
    print("Nonempty collisions and predicted gaps verified for k = 6 through",last)


def check_existence(last):
    for k in range(6,last+1):
        n,ds,es = existence_collision(k)
        assert len(ds)==len(es)==k and sum(ds)==n+8 and sum(es)==n
        assert all(0<d<n and n%d==0 for d in ds+es)
        a,c = (tuple(n//d for d in row) for row in (ds,es))
        assert moments(a)==moments(c)
        if k<=13:
            left,right = direct(a),direct(c)
            assert measured(left)==measured(right)==moments(a)
            assert (left[0],right[0])==(0,1)
        if k==6:
            assert left==(0,18,36,18,0) and right==(1,14,42,14,1)
            for row,answer in ((ds,0),(es,1)):
                value,steps = read(stream(n,row),n)
                assert value==answer
                print("SK n=30",row,value,steps)
    print("Existence collisions through",last,"with direct checks through",min(last,13))


def check_lemmas(left,right):
    """Re-encode observed rows, dropping their common initial power of w."""
    def polynomial(hist):
        return "+".join("*".join(["w"]*j) if j else "1"
                        for j,c in enumerate(hist) for _ in range(c)) or "0"

    lhs = polynomial(right)
    rhs = polynomial(left)+"+(1-w)*(1-w)*(1-w)*(1-w)"
    # For every center x and spacing y, the five shifted weights cancel.
    outer = "(x-y-y)*(x-y-y)+(x+y+y)*(x+y+y)+(1+1+1)*(1+1)*x*x"
    inner = "(1+1)*(1+1)*((x-y)*(x-y)+(x+y)*(x+y))"
    for a,b in ((lhs,rhs),(outer,inner)):
        ok,steps = decide(a,b,with_proof=True)
        assert ok
        assert not decide(a+"+1",b,with_proof=True)[0]
        print("SK proof produced and replayed",steps)


def check_sk():
    six = []
    peak = checks = 0
    for ds in EXAMPLES:
        row = stream(6,ds)
        hist = []
        for j in range(1,len(ds)):
            value,steps = read(row,6*j)
            peak = max(peak,steps)
            checks += 1
            hist.append(value)
        q = tuple(6//d for d in ds)
        assert tuple(hist)==direct(q)
        assert moments(q)==measured(hist)
        if len(ds)==6:
            six.append(hist)
        print("SK n=6",ds,hist,measured(hist))
    check_lemmas(*six)
    print(checks,"observations, peak",peak)
    n,a,c = collision(7)
    for ds in (a,c):
        expected = direct(tuple(n//d for d in ds))[0]
        for order in (ds,ds[::-1]):
            value,steps = read(stream(n,order),n,800000)
            assert value==expected
            print("SK n=18",order,value,steps)


def check_profiles(bound):
    count = 0
    for n in range(2,bound+1):
        denoms = [d for d in range(2,n+1) if n%d==0]
        for k in range(2,7):
            for q in combinations_with_replacement(denoms,k):
                if lcm(*q)!=n:
                    continue  # changing the common scale repeats the same case
                hist = direct(q)
                assert hist==hist[::-1] and measured(hist)==moments(q),q
                if k<=5:
                    assert profile(q)==hist,q
                    assert splits(n,(n//d for d in q))==hist[0]
                count += 1
    print(count,"profiles with lcm <=",bound)
    # With a prime target every positive composition works.
    for k in range(2,6):
        assert splits(1000003,(1,)*k)==comb(1000002,k-1)
    for n,ds in [(6,(1,)*6),(6,(1,6)),(6,(4,1)),(6,(0,1))]:
        try:
            splits(n,ds)
        except ValueError:
            continue
        raise AssertionError((n,ds))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="widen the direct convolution checks")
    args = parser.parse_args()
    check_sk()
    check_family(30 if args.full else 13)
    check_existence(30 if args.full else 13)
    check_profiles(36 if args.full else 18)
