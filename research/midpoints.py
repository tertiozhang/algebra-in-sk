"""Two ways to generate operations on points, with no chosen origin."""
from fractions import Fraction
from itertools import product
from math import gcd

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, K, PLUS, TWO, app, numeral
from number_divisibility import TEST
from number_division import DIV
from one_law import M
from partitions import number, reduce_both
from permutation_roots import observe, router


# ITER takes the operation as an argument and uses j=(n-1)/2.
ITER = abstract("jmxy", app("j", app("m","x","y"), "x"))


def split3(n):
    # Distribute the internal nodes among three children as evenly as possible.
    q, r = divmod((n-3)//2, 3)
    return [2*(q+(i < r))+1 for i in range(3)]


def from_heap(n, start=0):
    assert n > 0 and n % 2
    if n == 1:
        return "xy"[start % 2]
    children = []
    for size in split3(n):
        children.append(from_heap(size, start))
        start += size
    return app("m", *children)


def from_half(n):
    assert n > 0 and n % 2
    size = 1 << (n-1).bit_length()
    r = size-n
    row = list("x"*r + "y"*(n-r) + "z"*r)
    if n == 1:
        return "x"
    while len(row) > 1:
        row = [app("h",a,b) if a != b else a for a,b in zip(row[::2],row[1::2])]
    return row[0]


def reflection(n, a):
    return tuple((a-i) % n for i in range(n))


def point(n, a):
    return router(reflection(n, a))


def read(t, n):
    p = observe(t, n)
    assert p == reflection(n, p[0])
    return p[0]


# Signed rationals (a-b)/d with d positive. Inputs need not be reduced.
TRIPLE = abstract("abdh", app("h","a","b","d"))
READER = abstract("hfxabd", app("h",*(app(i,"f","x") for i in "abd")))


def rational_op(mean):
    def cross(a, b):
        return app(PLUS, app(B,a,"g"), app(B,b,"d"))
    pos, neg = ("c","e") if mean else ("e","c")
    den = app(B,"d","g")
    result = app(TRIPLE, cross("a",pos), cross("b",neg), app(B,TWO,den) if mean else den)
    return abstract("pq", ("p", abstract("abd", ("q", abstract("ceg",result)))))


REF = rational_op(False)
AVG = rational_op(True)
HALF = abstract("uvt", app(AVG,("u","t"),("v","t")))


def rat(a,b,d):
    assert a >= 0 and b >= 0 and d > 0
    return app(TRIPLE, numeral(a), numeral(b), numeral(d))


def unpack(t):
    (((tag,a),b),d), _ = reduce_both((t,app(READER,"out","f","x")))
    assert tag == "out"
    return tuple(map(number,(a,b,d)))


def value(t):
    a,b,d = unpack(t)
    return Fraction(a-b,d)


def terms(n):
    return abstract("mxy", from_heap(n)), abstract("hxyz", from_half(n))


def build():
    def code(t):
        return fmt(t).upper()
    def clock(n):
        row = dict(points=[code(point(n,a)) for a in range(n)])
        if n % 2:
            p, q = terms(n)
            row.update(mid=code(p), recover=code(q))
        return row
    return dict(clocks={str(n): clock(n) for n in range(3,8)},
                ref=code(REF), avg=code(HALF), reader=code(READER),
                zero=code(rat(0,0,1)), one=code(rat(1,0,1)), repeat=code(ITER))


def shape(t):
    """Return weights, number of nodes and depth. Keep weights exact."""
    if isinstance(t, str):
        return tuple(Fraction(int(t == v)) for v in "xyz"), 0, 0
    if t[0][0] == "h":
        parts = (t[0][1], t[1])
        weights = (Fraction(1,2), Fraction(1,2))
    else:
        assert t[0][0][0] == "m"
        parts = (t[0][0][1], t[0][1], t[1])
        weights = (1,-1,1)
    data = [shape(u) for u in parts]
    coeff = tuple(sum(w * a[i] for w,(a,_,_) in zip(weights,data)) for i in range(3))
    return coeff, 1+sum(s for _,s,_ in data), 1+max(h for _,_,h in data)


# Arithmetic means on the rational line. Church application d n denotes n^d.
DEPTH = abstract("nmd", app(TEST, ("d","n"), "m"))
CAN = abstract("nm", app(TEST, (app(DIV,"m",TWO,K),"n"), "m"))


def check_arity():
    # Remove the available factors independently of the SK power test.
    cases = [(2,3), (2,4), (2,8), (3,2), (6,2), (6,3), (3,6), (4,3)]
    for n,m in cases:
        left = m
        depth = 0
        while gcd(n,left) > 1:
            left //= gcd(n,left)
            depth += 1
        args = numeral(n), numeral(m)
        possible = reduce_both(app(CAN,*args,"yes","no"))[0]
        assert possible == ("yes" if left == 1 else "no")
        for d in range(4):
            got = reduce_both(app(DEPTH,*args,numeral(d),"yes","no"))[0]
            assert got == ("yes" if left == 1 and depth <= d else "no")
    print("8 mean translations and 32 depth tests, SK leaves:", leaves(CAN), leaves(DEPTH))


def check_shapes():
    for n in range(3, 202, 2):
        a, size, height = shape(from_heap(n))
        assert a == ((n+1)//2, -(n-1)//2, 0) and size == (n-1)//2
        assert 3**(height-1) < n <= 3**height
        b, _, depth = shape(from_half(n))
        N = 2**depth
        assert N//2 < n <= N
        assert tuple(v*N for v in b) == (N-n, 2*n-N, N-n)
    # Independent search by reachable coefficients. Merge equivalent
    # formulas before combining three children, never enumerate source trees.
    levels = [{0,1}]
    for j in range(1, 10):
        hits = {a-b+c for p in range(j) for q in range(j-p)
                for a in levels[p] for b in levels[q] for c in levels[j-1-p-q]}
        assert hits == set(range(-j,j+2))
        levels.append(hits)
    for n in range(3,20,2):
        assert next(i for i,s in enumerate(levels)
                    if any((2*k-1)%n == 0 for k in s)) == (n-1)//2
    print("100 odd exponents, exact weights and depths, all coefficients through 9 nodes")


def check_clocks():
    total = halves = back = 0
    for n in range(3,8):
        points = [point(n,i) for i in range(n)]
        if n%2:
            mid, recover = terms(n)
            h = mid, M
        doubles = [[read(app(M,t,x,t), n) for t in points] for x in points]
        for a,b in product(range(n), repeat=2):
            roots = [i for i,v in enumerate(doubles[a]) if v == b]
            assert roots == [t for t in range(n) if (2*t-a-b)%n == 0]
            total += 1
            if n%2:
                x,y = points[a],points[b]
                assert [read(app(h,x,y),n)] == roots
                assert [read(app(ITER,numeral(n//2),M,x,y),n)] == roots
                halves += 1
        if n%2:
            # Direct nested reductions for selected inputs. All triples are
            # separately covered by the exact coefficient check.
            for a,b,c in ((0,1,0),(1,0,2),(n-1,1,1)):
                assert read(app(recover,h,points[a],points[b],points[c]),n) == (a-b+c)%n
                back += 1
    print(total, "clock pairs,", halves, "midpoints by two SK routes,", back, "nested reverse tests")


def staged(t, h, n):
    # Close each subtree on the same fixed-arity observation
    # interface and re-encode its reflection. This is a host evaluation policy.
    if isinstance(t,str):
        return point(n, int(t == "y"))
    assert t[0][0] == "h"
    v = read(app(h,staged(t[0][1],h,n),staged(t[1],h,n)),n)
    return point(n,v)


def check_joint():
    # The same formulas must work on the three clocks simultaneously.
    mid, recover = terms(105)
    for n in (3,5,7):
        x,y = point(n,0),point(n,1)
        assert read(app(mid,M,x,y),n) == (n+1)//2
        assert read(app(ITER,numeral(52),M,x,y),n) == (n+1)//2
        h = terms(n)[0], M
        assert read(staged(from_half(105),h,n),n) == n-1
        if n < 7:
            assert read(app(recover,h,x,y,x),n) == n-1
    print("Common exponent 105, three forward and staged reverse examples")


def check_fractions():
    zero = rat(0,0,1)
    u, v = (REF,zero), (REF,rat(1,0,1))
    mid, recover = terms(5)
    assert value(app(mid,M,u,v,zero)) == -2
    assert value(app(recover,HALF,u,v,u,zero)) == Fraction(1,4)
    assert value(app(HALF,u,v,zero)) == Fraction(1,2)
    assert value(app(M,u,v,u,zero)) == -1
    p = app(HALF,u,v)
    assert value(app(M,p,u,p,zero)) == 1
    count = 0
    for a,b in product([(0,0,1),(1,0,1),(2,2,3),(3,1,2),(0,1,2),(1,0,3)], repeat=2):
        x,y = rat(*a),rat(*b)
        l,r = Fraction(a[0]-a[1],a[2]),Fraction(b[0]-b[1],b[2])
        f,g = (REF,x),(REF,y)
        for arg in (zero,rat(1,0,2)):
            assert value(app(HALF,f,g,arg)) == (l+r)/2 - value(arg)
            count += 1
        assert value(app(M,g,f,g,zero)) == 2*r-l
    # A larger unreduced nested example. Re-encode its midpoint at 0
    # after observing it, then check the defining equation at a second input.
    f,g = (REF,rat(1,0,2)),(REF,rat(1,0,3))
    j = value(app(HALF,f,g,zero))
    assert j == Fraction(5,12)
    w = REF,rat(j.numerator,0,j.denominator)
    assert value(app(M,w,f,w,rat(1,0,2))) == Fraction(-1,6)
    print(count,"rational midpoint observations, 36 reflections and a staged midpoint equation")


if __name__ == "__main__":
    print("SK leaves for ITER, REF, HALF:", *(leaves(t) for t in (ITER,REF,HALF)))
    check_arity()
    check_shapes()
    check_clocks()
    check_joint()
    check_fractions()
