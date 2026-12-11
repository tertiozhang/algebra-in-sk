"""Count factors of two in reciprocal power sums without adding fractions."""
from fractions import Fraction
from itertools import product

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, PLUS, TWO, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from partitions import number, reduce_both

HALF = abstract("x", app(DIV,"x",TWO,K))
REM = abstract("x", app(DIV,"x",TWO,ZERO))
# V is partial at zero. Every call below has a strictly positive argument.
COUNT = abstract("gqr", app("r",(K,ZERO),(NEXT,app("g","g","q"))))
STEP = abstract("gx", app(DIV,"x",TWO,app(COUNT,"g")))
V = STEP,STEP
CENTER = abstract("ahn", app(PLUS,"a",app(B,(P,"n"),"h")))
ROW = abstract("ahne", app(PLUS,(V,"n"),app(B,(REM,"e"),(V,app(CENTER,"a","h","n")))))
# On an odd stride 2h-1, one pass selects and halves just the even entries.
KEEP = abstract("ghnqr", app(NEXT,app("g","g",app(PLUS,"q",app(B,"r","h")),
                                    "h",(HALF,app("r",(K,"n"),(NEXT,"n"))))))
LOOP = abstract("gahn", app((P,"n"),(K,app(DIV,"a",TWO,app(KEEP,"g","h","n"))),(V,"a")))
PEAK = LOOP,LOOP


def build():
    return {key:fmt(t).upper() for key,t in (("v",V),("peak",PEAK),("row",ROW))}


def observe(op,*args):
    out,steps = reduce_both(app(op,*map(numeral,args),"f","x"))
    return number(out),steps


def v(x):
    assert x > 0
    return (x & -x).bit_length()-1


def order(x):
    return v(x.numerator)-v(x.denominator)


def peak(a,h,n):
    while n>1:
        r = a%2
        a,n = a//2+r*h,(n+1-r)//2
        yield a,n


def predict(a,d,n,e):
    assert min(a,d,n,e)>0
    common = min(v(a),v(d))
    a,d = a>>common,d>>common
    if d%2:
        path = [(a,n),*peak(a,(d+1)//2,n)]
        return -e*(common+len(path)-1+v(path[-1][0]))
    return v(n)+(e%2)*v(a+(n-1)*(d//2))-e*common


def audit():
    cases = odd = transforms = 0
    for a,d,n in product(range(1,17),range(1,13),range(1,17)):
        xs = range(a,a+d*n,d)
        for e in range(1,7):
            total = sum(Fraction(1,x**e) for x in xs)
            assert order(total)==predict(a,d,n,e)
            cases += 1
            if a%2 and d%2==0:
                assert order(sum(x**e for x in xs))==order(total)
                odd += 1
        if a%2 and d%2==0:
            for b in (0,1):
                total = sum(Fraction(x**b*(x*x+2),2*x*x+1) for x in xs)
                assert order(total)==predict(a,d,n,2-b)
                transforms += 1
        if v(d)<=v(a):
            levels = [v(x) for x in xs]
            assert levels.count(max(levels))==1
    # Odd output at each odd input alone does not suffice.
    assert order(sum(Fraction(1,x)+2 for x in (1,3)))==4 != predict(1,2,2,1)
    print("reciprocal sums, matching positive powers, rational maps:",cases,odd,transforms)


def audit_sk():
    steps = []
    for a in range(1,17):
        got,cost = observe(V,a)
        assert got==v(a)
        steps.append(cost)
    for a,h,n in product(range(1,6),range(1,4),range(1,9)):
        got,cost = observe(PEAK,a,h,n)
        assert got==max(v(a+j*(2*h-1)) for j in range(n))
        steps.append(cost)
    for a,h,n,e in product((1,3,5),(1,2),range(1,9),range(1,5)):
        got,cost = observe(ROW,a,h,n,e)
        assert got==order(sum(Fraction(1,(a+j*2*h)**e) for j in range(n)))
        steps.append(cost)
    print("two reducers, maximum steps:",len(steps),max(steps))
    print("V, Peak, Row leaves:",*(leaves(t) for t in (V,PEAK,ROW)))


if __name__ == "__main__":
    audit()
    audit_sk()
