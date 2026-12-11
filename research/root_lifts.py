"""One-digit root lifting and the possible continuations of a polynomial table."""
from itertools import product
from math import comb, factorial, prod

from analyze import fmt
from clock_bit import abstract
from difference_clocks import SUB
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_division import DIV
from number_remainder import REM
from number_steps import ZERO
from partitions import number, reduce_both
from rational_paths import PAIR

# A result receives three actions: all digits, one digit and no digits.
ALL = abstract("ayz","a")
NONE = abstract("ayz","z")
ONE = abstract("tayz",("y","t"))
TAIL = abstract("t",("t",ZERO))
LOOK = abstract("lx",app("x",TAIL,"l",K))
MUL = abstract("pxy",app(REM,app(B,"x","y"),"p"))
SAMPLE = abstract("pmfx",app(REM,app(DIV,("f","x"),"m",K),"p"))
digit = app(MUL,"p",("i","d"),app(SUB,"p","u",ZERO))
CHOOSE = abstract("piud",
    app("d",(K,(ONE,digit)),app("u",(K,NONE),ALL)))
LINE = abstract("piuv",app(CHOOSE,"p","i","u",app(SUB,"p","u","v")))
LIFT = abstract("pmifa",app(LINE,"p","i",app(SAMPLE,"p","m","f","a"),
                           app(SAMPLE,"p","m","f",app(PLUS,"a","m"))))
SQUARE = abstract("x",app(B,"x","x"))
PLUS_ONE = app(B,NEXT,SQUARE)

# Boolean tables: K means digit 1 and K I means digit 0.
XOR = abstract("ab",app("a",app("b",ZERO,K),"b"))
COMPLETE = abstract("abcdefh",app("h","a","b","c","d","e","f",
                  app(XOR,"a",app(XOR,"c","e")),app(XOR,"b",app(XOR,"d","f"))))


def inverse_table(p):
    row = I
    for x in reversed(range(p)):
        row = app(PAIR,numeral(pow(x,-1,p) if x else 0),row)
    return LOOK,row


def scalar(t):
    out,steps = reduce_both(app(t,"f","x"))
    return number(out),steps


def verdict(t,p):
    # 0 = none, 1+t = only digit t, p+1 = all p digits.
    return scalar(app(t,numeral(p+1),NEXT,ZERO))


def weights(p,k):
    """Coefficient of binom(x,j) can vary one digit while v_p(j!) <= k."""
    vals = []
    j,v = 0,0
    while v<=k:
        vals.append(v)
        j += 1
        n = j
        while n%p==0:
            v += 1
            n //= p
    return vals


def differences(row,p):
    coeffs = []
    while row:
        coeffs.append(row[0]%p)
        row=[(b-a)%p for a,b in zip(row,row[1:])]
    return coeffs


def extension(p,k,row):
    """Return integer falling-factorial coefficients realizing the readings."""
    vals = weights(p,k)
    assert len(row)==len(vals)
    return [(d*pow(factorial(j)//p**v,-1,p)%p)*p**(k-v)
            for j,(d,v) in enumerate(zip(differences(row,p),vals))]


def evaluate(coeffs,x):
    value = 0
    for j in reversed(range(len(coeffs))):
        value = coeffs[j]+(x-j)*value
    return value


def local(p,m,a,f):
    assert f(a)%m==0
    u,v = (f(x)//m%p for x in (a,a+m))
    slope=(v-u)%p
    if slope:
        return [(-u*pow(slope,-1,p))%p]
    return list(range(p)) if u==0 else []


def build():
    terms = dict(line=LINE,lift=LIFT,complete=COMPLETE,square=SQUARE,
                 plusOne=PLUS_ONE,look=LOOK,pair=PAIR)
    return dict(terms={name:fmt(t).upper() for name,t in terms.items()},
                readers=[fmt(abstract('abcdefgh',x)).upper() for x in 'abcdefgh'])


def audit_local():
    checks = 0
    for coeffs in product(range(-2,3),repeat=4):
        def f(x):
            return sum(c*x**j for j,c in enumerate(coeffs))
        for p in (2,3,5):
            for m in (p,p*p,p**3):
                for a in range(m):
                    if f(a)%m:
                        continue
                    expected=[t for t in range(p) if f(a+t*m)%(p*m)==0]
                    assert local(p,m,a,f)==expected
                    checks += 1
    print("small polynomial root nodes:",checks)


def audit_extensions():
    rows_seen = 0
    for p,k in ((2,1),(2,2),(2,3),(2,4),(3,1)):
        size = len(weights(p,k))
        for row in product(range(p),repeat=size):
            coeffs = extension(p,k,row)
            delta = differences(row,p)
            modulus = p**k
            for x in range(modulus*p):
                value = evaluate(coeffs,x)%(modulus*p)
                assert value==modulus*(sum(c*comb(x,j) for j,c in
                                            enumerate(delta) if j<=x)%p)
                if x<size:
                    assert value==row[x]*modulus
                if (p,k)==(2,3):
                    completed=(*row,row[0]^row[2]^row[4],row[1]^row[3]^row[5])
                    assert value==8*completed[x%8]
            rows_seen += 1
    # Independently form all possible digits in the falling-factorial basis.
    words=set()
    for bits in product(range(2),repeat=6):
        coeffs=[b*2**(3-v) for b,v in zip(bits,weights(2,3))]
        words.add(tuple(sum(c*prod(x-i for i in range(j))
                            for j,c in enumerate(coeffs))//8%2 for x in range(8)))
    assert len(words)==64
    for word in product(range(2),repeat=8):
        even=word[0]^word[2]^word[4]^word[6]
        odd=word[1]^word[3]^word[5]^word[7]
        assert (word in words)==(even==odd==0)
    # For the old table x²−1, only the four odd residues can remain roots.
    # A monic quadratic representative differs from x²−1 by degree at most one.
    masks_by_degree = [set() for _ in range(6)]
    for row in product(range(2), repeat=6):
        coeffs = extension(2, 3, row)
        survivors = tuple(a for a in (1, 3, 5, 7)
                          if (a*a - 1 + evaluate(coeffs, a)) % 16 == 0)
        for degree, masks in enumerate(masks_by_degree):
            if not any(coeffs[degree+1:]):
                masks.add(survivors)
    assert [len(masks) for masks in masks_by_degree[1:]] == [2, 4, 4, 8, 8]
    print("interpolated prefixes:",rows_seen,"; all 256 eight-position masks classified")
    print("x²−1 survival masks, monic quadratic / degree ≤2 / ≤3 / ≤4:", 2, 4, 4, 8)


def audit_sk():
    costs=[]
    for p in (2,3,5,7):
        inv = inverse_table(p)
        for u,v in product(range(p),repeat=2):
            digits = [t for t in range(p) if (u+(v-u)*t)%p==0]
            want = p+1 if len(digits)==p else digits[0]+1 if digits else 0
            got,steps = verdict(app(LINE,numeral(p),inv,numeral(u),numeral(v)),p)
            assert got==want
            costs.append(steps)
    for p,m,a,f,op in ((2,2,0,lambda x:x*x,SQUARE),(2,4,2,lambda x:x*x,SQUARE),
                        (2,4,0,lambda x:x*x,SQUARE),(2,2,1,lambda x:x*x+1,PLUS_ONE),
                        (5,5,2,lambda x:x*x+1,PLUS_ONE),(5,5,3,lambda x:x*x+1,PLUS_ONE)):
        digits = local(p,m,a,f)
        want = p+1 if len(digits)==p else digits[0]+1 if digits else 0
        got,steps = verdict(app(LIFT,numeral(p),numeral(m),inverse_table(p),op,numeral(a)),p)
        assert got==want
        costs.append(steps)
    names = "abcdefgh"
    selectors=[abstract(names,n) for n in names]
    for row in product(range(2),repeat=6):
        term = app(COMPLETE,*(K if v else ZERO for v in row))
        coeffs=extension(2,3,row)
        for i,select in enumerate(selectors):
            got,steps=scalar(app(term,select,I,ZERO))
            assert got==evaluate(coeffs,i)//8%2
            costs.append(steps)
    print("two reducers, max steps:",len(costs),max(costs))


if __name__=="__main__":
    audit_local()
    audit_extensions()
    audit_sk()
