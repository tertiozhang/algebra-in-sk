"""Lucas or geometric? A positive second-order recurrence as a triangle."""
from fractions import Fraction
from itertools import product
from math import gcd, prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from partitions import number, reduce_both
from strong_divisibility import EQUAL, STEP, row

# Three continuations receive the Lucas, geometric or rejected branch.
aligned = app(EQUAL,"d",app(B,"a","c"))
third = app(PLUS,app(B,"a","d"),app(B,"b","c"))
geometric = app(EQUAL,app(B,"d","d"),app(B,"c",third))
CLASS = abstract("abcdlrz",app(aligned,"l",app(geometric,"r","z")))

# U(0)=0, U(1)=1. The rectangle (m,n) is column m in row m+n.
U = abstract("abn",app("n",app(STEP,"a","b"),K,ZERO,I))
left = app("g","g","a","b",(P,"m"),"n")
up = app("g","g","a","b","m",(P,"n"))
weighted = app(PLUS,app(B,app(U,"a","b",(NEXT,"n")),left),
               app(B,app(B,"b",app(U,"a","b",(P,"m"))),up))
LOOP = abstract("gabmn",app("m",(K,app("n",(K,weighted),I)),I))
LUCAS = LOOP,LOOP
POWER = abstract("rmn",app(B,"m","n",(B,"r"),I))
TRIANGLE = abstract("abcdmn",app(CLASS,"a","b","c","d",
                    app(LUCAS,"a","b","m","n"),
                    app(POWER,app(DIV,"d","c",K),"m","n")))


def kind(params):
    a,b,c,d = params
    if d == a*c:
        return "lucas"
    if d*d == c*(a*d+b*c):
        return "power"
    return "reject"


def cell(params,m,n):
    t = app(TRIANGLE,*map(numeral,params),numeral(m),numeral(n),"outside","f","x")
    out,cost = reduce_both(t)
    return (None if out == (("outside","f"),"x") else number(out)),cost


def factorials(params,limit):
    f = [1]
    for x in row(params,limit)[1:limit+1]:
        f.append(x*f[-1])
    return f


def quotient(f,m,n):
    return Fraction(f[m+n],f[m]*f[n])


def outside(params,limit):
    """Return a first index and the part of its term prime to b(d-ac)."""
    a,b,c,d = params
    s = b*abs(d-a*c)
    assert s
    for j,x in enumerate(row(params,limit)[1:limit+1],1):
        while (g := gcd(s,x)) > 1:
            x //= g
        if x > 1:
            return j,x
    return None


def delayed(j):
    """A scaled recurrence whose first bad cell is (j,j)."""
    from math import isqrt
    p = 2**(2*j)+1
    while any(p % d == 0 for d in range(2,isqrt(p)+1)):
        p += 2
    def y(i):
        return (p+1)*2**(i-1) - (-1)**(i+j)*2**(j-1)
    r = prod(y(i) for i in range(1,j))
    return (r,2*r*r,y(1),r*y(2)),p


def check_delays():
    for j in range(1,11):
        params,p = delayed(j)
        f = factorials(params,2*j)
        assert kind(params) == "reject"
        for s in range(2*j+1):
            for i in range(s+1):
                den = quotient(f,i,s-i).denominator
                if s == 2*j and i == j:
                    assert den % p == 0
                else:
                    assert den == 1
    print("Prescribed first nonintegral rows 2,4,...,20")


def audit_integers():
    counts = dict(lucas=0,power=0,reject=0)
    first = {}
    for params in product(range(1,11),repeat=4):
        a,b,c,d = params
        counts[kind(params)] += 1
        f = factorials(params,32)
        u = row(params,32)
        g = gcd(a*a,b)
        t, q = (a*a+2*b)//g, (b//g)**2
        assert gcd(t,q) == 1
        z = [u[2*i+2]//g**i for i in range(16)]
        assert all(z[i]*g**i == u[2*i+2] for i in range(16))
        h = z[0]*z[2]-z[1]**2
        assert h*g*g == -b*a*a*(c*(a*d+b*c)-d*d)
        for i in range(14):
            assert z[i+2] == t*z[i+1]-q*z[i]
            assert z[i+1] > 2*z[i]
            assert z[i]*z[i+2]-z[i+1]**2 == h*q**i
        if kind(params) == "reject":
            witness = outside(params,16)
            assert witness is not None
            j,v = witness
            assert all(gcd(v,u[i]) == 1 for i in range(1,2*j+1) if i != j)
            assert quotient(f,j,j).denominator % v == 0
            bad = next(i for i in range(1,j+1) if quotient(f,i,i).denominator > 1)
            first.setdefault(bad,params)
        else:
            assert all(f[s] % (f[i]*f[s-i]) == 0 for s in range(33) for i in range(s+1))
            assert all(u[j] % u[i] == 0 for i in range(1,33) for j in range(i,33,i))
    assert first[6] == (1,6,1,6)
    print("Parameter box:",counts,"latest first central gap:",max(first),first[max(first)])


# Values after the parameters give the last displayed row. Rejected families
# are shown with the host's exact fractions, never as certified triangles.
EXAMPLES = (((1,1,1,1),5),((2,2,1,2),4),((1,2,1,2),5),
            ((1,1,1,2),4),((1,6,1,6),12))


def build():
    return dict(terms={k:fmt(t).upper() for k,t in dict(test=CLASS,cell=TRIANGLE).items()},
                examples=EXAMPLES)


def audit_sk():
    assert [leaves(t) for t in (U,CLASS,LUCAS,POWER,TRIANGLE)] == [121,306,1418,35,2018]
    for params in product(range(1,5),repeat=4):
        t = app(CLASS,*map(numeral,params),"lucas","power","reject")
        assert reduce_both(t)[0] == kind(params)
    count = peak = 0
    for params,limit in EXAMPLES:
        if kind(params) == "reject":
            t = app(TRIANGLE,*map(numeral,params),"m","n","outside")
            assert reduce_both(t)[0] == "outside"
            continue
        f = factorials(params,limit)
        for s in range(limit+1):
            for m in range(s+1):
                v,cost = cell(params,m,s-m)
                assert v == quotient(f,m,s-m)
                peak = max(peak,cost)
                count += 1
    # The parameter b disappears from the choice of branch when d=ac.
    t = app(CLASS,numeral(2),"b",I,numeral(2),"lucas","power","reject")
    assert reduce_both(t)[0] == "lucas"
    print("256 SK classifications, 3 open tests, cells and peak steps:",count,peak)


if __name__ == "__main__":
    audit_integers()
    check_delays()
    audit_sk()
