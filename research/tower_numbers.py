"""Two successor systems with identical zero and predecessor, different arithmetic."""
from itertools import product

from clock_bit import abstract, leaves
from natural_numbers import I, K, S, app
from partitions import reduce_both

Z = I
P = abstract("n",("n",I))
C = abstract("xf",("f","x"))
TEST = abstract("ntf",app("n",(K,I),(K,"f"),"t"))
# Recursion is explicit self-application. No host decoding in a fold.
GO = abstract("rnfa",app(TEST,"n","a",("f",app("r","r",(P,"n"),"f","a"))))
FOLD = GO,GO
ADD = abstract("nm",app(FOLD,"n",C,"m"))
DOUBLE = abstract("n",app(ADD,"n","n"))


def iterate(op,n,t=Z):
    for _ in range(n):
        t = op,t
    return t


def tower(n):
    return iterate(K,n)


def branch(name, children, r=0):
    """Ask one input for a finite case, or finish with an unbounded tail."""
    args = [iterate(K,len(children)-1-i,t) for i,t in enumerate(children)]
    return iterate(K,r,app(name,*args))


def grid(table):
    """Any nonempty rectangular finite sample, with a total extension."""
    return abstract("xy",branch("x",[branch("y",list(map(tower,row))) for row in table]))


def translate(prefix, r):
    """Synthesize prescribed initial values followed by r, r+1, ..."""
    if r < 0 or any(v < r for v in prefix):
        raise ValueError("each early value must reach the fixed outer depth")
    return abstract("x",branch("x",[tower(v-r) for v in prefix],r))


def nf(t):
    return reduce_both(t,250000)[0]


def audit():
    assert nf((P,Z))==Z
    for op in (K,C):
        assert nf((P,(op,"x")))=="x"
    assert nf(app(TEST,Z,"t","f"))=="t"
    assert nf(app(TEST,(C,"x"),"t","f"))=="f"
    print("Sizes for zero, predecessor, successors, test, fold, addition:",
          *(leaves(t) for t in (Z,P,K,C,TEST,FOLD,ADD)))
    count = 0
    for k in range(5):
        for r in range(4):
            for offsets in product(range(3),repeat=k):
                vals = tuple(x+r for x in offsets)
                f = translate(vals,r)
                for n in range(k+6):
                    expected = vals[n] if n<k else n-k+r
                    assert nf((f,tower(n)))==tower(expected)
                    count += 1
                for extra in (0,1,3):
                    raw = iterate(K,k+extra,"tail")
                    assert nf((f,raw)) == iterate(K,r+extra,"tail")
    print("Prefix checks:",count,"programs:",4*sum(3**k for k in range(5)))
    for n in range(13):
        t = iterate(C,n)
        assert nf(app(FOLD,t,"f","a"))==iterate("f",n,"a")
        assert nf(app(FOLD,t,K,I))==tower(n)
        assert nf((DOUBLE,t))==nf(iterate(C,2*n))
        for m in range(13):
            assert nf(app(ADD,t,iterate(C,m)))==nf(iterate(C,n+m))
    example = app(ADD,iterate(C,3),iterate(C,4))
    out,steps = reduce_both(example,10000)
    assert out == nf(iterate(C,7))
    print("3+4 contractions:",steps)
    for size in (1,2,4,8,16):
        add = grid([[x+y for y in range(size)] for x in range(size)])
        for x,y in product(range(size+3),repeat=2):
            expected = x-size if x>=size else y-size if y>=size else x+y
            assert nf(app(add,tower(x),tower(y)))==tower(expected)
        assert nf(app(add,iterate(K,size,"x"),"y"))=="x"
        print("Sample side, leaves, first missed sum:",size,leaves(add),size,"+ 0 returns 0")
    # Any two different towers can nevertheless be separated individually.
    for n in range(16):
        for m in range(n+1,17):
            cases = ["yes"]*m+["no"]
            f = abstract("x",branch("x",cases))
            assert nf((f,tower(n)))=="yes"
            assert nf((f,tower(m)))=="no"


if __name__ == "__main__":
    audit()
