"""Integral composition laws, closed SK products and four-square descent."""
from itertools import combinations, product
from math import factorial, isqrt, prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import app
from partitions import number, reduce_both
from quadratic_actions import ADD, point
from signed_quadratics import NEG, Z_MUL


def constraints(d):
    """Sign equations on the translation table of an elementary abelian group."""
    assert d>0 and d & (d-1)==0

    def bit(i,j):
        return 1 << (i*d+j)

    for i in range(d):
        yield bit(0,i),0
        yield bit(i,0),0
    for i in range(1,d):
        for k in range(d):
            yield bit(i,k)^bit(i,i^k),1
    for i,j in combinations(range(1,d),2):
        for k in range(d):
            yield bit(j,k)^bit(i,j^k)^bit(i,k)^bit(j,i^k),1


def solve(d):
    """Return rank, all sign choices, or an explicit inconsistent subset."""
    rows = {}
    for index,(mask,b) in enumerate(constraints(d)):
        why = 1 << index
        while mask:
            pivot = mask.bit_length()-1
            if pivot not in rows:
                rows[pivot] = mask,b,why
                break
            m,c,w = rows[pivot]
            mask,b,why = mask^m,b^c,why^w
        else:
            if b:
                return len(rows),[],tuple(i for i in range(index+1) if why>>i&1)

    answers = [0]
    for i in range(d*d):
        if i in rows:
            mask,b,_ = rows[i]
            answers = [v | ((b ^ ((v&mask).bit_count()%2)) << i) for v in answers]
        else:
            answers += [v | (1 << i) for v in answers]
    return len(rows),answers,()


def sign(v,d,i,j):
    return 1-2*((v>>(i*d+j))&1)


def check_law(d,v):
    # Compare polynomial coefficients directly, independently of elimination.
    coeff = {}
    for i,j,k in product(range(d),repeat=3):
        l = i^j^k
        key = (min(i,k),max(i,k),min(j,l),max(j,l))
        coeff[key] = coeff.get(key,0)+sign(v,d,i,j)*sign(v,d,k,l)
    assert {key:c for key,c in coeff.items() if c}=={
        (i,i,j,j):1 for i in range(d) for j in range(d)}


def associative(d,v):
    return all(sign(v,d,i,j)*sign(v,d,i^j,k)==sign(v,d,j,k)*sign(v,d,i,j^k)
               for i,j,k in product(range(d),repeat=3))


def unrestricted_count(d,unital):
    # Choose e=F(e0,e0), then the two signed permutations with first column e.
    choices = 2**(d-1)*factorial(d-1)
    return unital*2*d*choices**2


def tiny_count(d):
    # Cross-check normalization in dimensions 1 and 2 only. Degree at most
    # two in each variable makes the grid {0,1,2} an exact polynomial test.
    columns = [tuple(s*int(i==j) for i in range(d)) for j in range(d) for s in (1,-1)]
    points = list(product(range(3),repeat=d))

    def ok(table,x,y):
        z = tuple(sum(x[i]*y[j]*table[d*i+j][k] for i,j in product(range(d),repeat=2))
                  for k in range(d))
        return norm(z)==norm(x)*norm(y)

    return sum(all(ok(t,x,y) for x,y in product(points,repeat=2))
               for t in product(columns,repeat=d*d))


def search():
    for d in (1,2,4,8):
        rank,answers,bad = solve(d)
        assert not bad
        assert len(answers)=={1:1,2:1,4:2,8:16}[d]
        assert all(associative(d,v)==(d<8) for v in answers)
        for v in answers:
            check_law(d,v)
        automorphisms = prod(d-2**i for i in range(d.bit_length()-1))
        supports = factorial(d-1)//automorphisms
        total = unrestricted_count(d,supports*len(answers))
        assert total=={1:2,2:16,4:36864,8:3196260974592000}[d]
        if d<=2:
            assert tiny_count(d)==total
        print(d,"unrestricted labeled laws",total)
        print(d,"rank",rank,"signs",len(answers),"supports",supports,
              "tables",supports*len(answers),"associative",sum(associative(d,v) for v in answers))
    _,answers,bad = solve(16)
    assert not answers and bad
    rows = list(constraints(16))
    lhs = rhs = 0
    for i in bad:
        lhs ^= rows[i][0]
        rhs ^= rows[i][1]
    assert (lhs,rhs)==(0,1)
    print("16 contradiction:",len(bad),bad)
    assert len(bad)==9
    # A symmetric certificate. Each participating sign occurs twice.
    check = 0
    for i,j in product((1,2,3),(4,8,12)):
        k = (2 if i==1 else 1) ^ (8 if j==4 else 4)
        for a,b in ((j,k),(i,j^k),(i,k),(j,i^k)):
            check ^= 1 << (16*a+b)
    assert check==0


def norm(x):
    return sum(a*a for a in x)


def times(x,y,v):
    d = len(x)
    return tuple(sum(x[i]*y[i^k]*sign(v,d,i,i^k) for i in range(d)) for k in range(d))


def bar(x):
    return (x[0],)+tuple(-u for u in x[1:])


LAWS = sorted(solve(4)[1],key=lambda v:-sign(v,4,1,2))
POS,NEGATIVE = LAWS


QUAD = abstract("abcdh",app("h","a","b","c","d"))
PICKS = tuple(abstract("abcd",x) for x in "abcd")


def dot_term():
    ae,bf,cg,dh = (app(Z_MUL,x,y) for x,y in zip("abcd","efgh"))
    total = app(ADD,app(ADD,ae,bf),app(ADD,cg,dh))
    return abstract("pq",("p",abstract("abcd",("q",abstract("efgh",total)))))


DOT = dot_term()


def turn(v,k):
    # Column k of the bilinear form, indexed by the left coordinate.
    args = []
    for i in range(4):
        j = i^k
        y = "abcd"[j]
        args.append(y if sign(v,4,i,j)==1 else (NEG,y))
    return abstract("q",("q",abstract("abcd",app(QUAD,*args))))


ASSEMBLE = abstract("mabcdpq",app(QUAD,*(app("m","p",(k,"q")) for k in "abcd")))
SWAP = abstract("mpq",app("m","q","p"))
MUL = app(ASSEMBLE,DOT,*(turn(POS,k) for k in range(4)))
REV = SWAP,MUL
READ = abstract("hfxab",app("h",app("a","f","x"),app("b","f","x")))


def encode(x,offset=0):
    return app(QUAD,*(point(max(a,0)+offset,max(-a,0)+offset) for a in x))


def decode(t):
    out = []
    peak = 0
    for pick in PICKS:
        ((tag,a),b),cost = reduce_both(app(t,pick,app(READ,"out","f","x")))
        assert tag=="out"
        out.append(number(a)-number(b))
        peak = max(peak,cost)
    return tuple(out),peak


def build():
    return {k:fmt(t).upper() for k,t in
            dict(quad=QUAD,mul=MUL,swap=SWAP,read=READ,**{
                "p"+str(i):pick for i,pick in enumerate(PICKS)}).items()}


def seed(p):
    # Intersect the squares with -1 minus the squares in linear work.
    half = range(p//2+1)
    squares = {b*b%p:b for b in half}
    for a in half:
        b = squares.get((-1-a*a)%p)
        if b is not None:
            return (a,b,1,0)
    raise AssertionError("expected an odd prime")


def centered(a,m):
    # Break ties toward the sign of a. This makes reduction an odd function.
    r = abs(a)%m
    if 2*r>m:
        r -= m
    return r if a>=0 else -r


def descend(p,v=POS):
    if p==2:
        return (1,1,0,0),[]
    x = seed(p)
    assert norm(x)%p==0
    m = norm(x)//p
    assert 0<m<p
    steps = []
    while m>1:
        r = tuple(centered(a,m) for a in x)
        k,t = divmod(norm(r),m)
        assert t==0 and 0<k<m
        z = times(x,bar(r),v)
        assert all(t%m==0 for t in z)
        y = tuple(t//m for t in z)
        assert norm(y)==k*p
        steps.append((m,x,r,z,k,y))
        m,x = k,y
    return x,steps


def factors(n):
    d = 2
    while d*d<=n:
        while n%d==0:
            yield d
            n //= d
        d += 1
    if n>1:
        yield n


def represent(n,v=POS):
    if n<0:
        raise ValueError("natural numbers only")
    if n==0:
        return (0,0,0,0)
    x = (1,0,0,0)
    for p in factors(n):
        x = times(x,descend(p,v)[0],v)
    return x


def reflect(x):
    return x[:3]+(-x[3],)


def shape(x):
    return tuple(sorted(map(abs,x)))


def first_split():
    # Multiplying by any unit vector only permutes signs and positions.
    # Reversal preserves coordinate parities. Search the remaining norm buckets.
    from itertools import combinations_with_replacement
    shapes = {}
    for z in combinations_with_replacement(range(4),4):
        shapes.setdefault((norm(z),sum(a%2 for a in z)),set()).add(z)
    ceiling = min(n for (n,h),bucket in shapes.items() if len(bucket)>1)
    assert ceiling==9
    short = [x for x in product(range(2),repeat=4) if norm(x)==3]
    return next((x,y) for x,y in combinations(short,2)
                if shape(times(x,y,POS))!=shape(times(y,x,POS)))


def audit():
    search()
    assert all(sign(POS,4,i,j)==sign(NEGATIVE,4,j,i)
               for i,j in product(range(4),repeat=2))
    a,b = first_split()
    print("First change of shape:",a,b,times(a,b,POS),times(b,a,POS))
    assert (norm(a),norm(b))==(3,3)
    for n in range(10001):
        x,y = (represent(n,v) for v in LAWS)
        assert norm(x)==n and reflect(x)==y
    print("Both laws: 0 through 10000")
    for p in (7,79,439):
        print(p,descend(p))


def audit_sk(large=False):
    peak = count = 0
    def check(x,y,offset=0):
        nonlocal count,peak
        for op,v in zip((MUL,REV),LAWS):
            out,cost = decode(app(op,encode(x,offset),encode(y)))
            assert out==times(x,y,v) and norm(out)==norm(x)*norm(y)
            peak = max(peak,cost)
            count += 1

    basis = [tuple(int(i==j) for j in range(4)) for i in range(4)]
    for x,y in product(basis,repeat=2):
        check(x,y)
    check(*first_split())
    check(*first_split(),offset=1)
    check((1,-2,3,4),(5,6,-7,8))
    check((1,1,1,0),(0,2,1,1))
    check((1,2,0,0),(2,0,3,0))
    check((0,0,0,0),(1,1,1,1))
    primes = (7,23,31,79)
    if large:
        primes += (439,)
    for p in primes:
        for m,x,r,z,k,y in descend(p)[1]:
            check(x,bar(r))
    print("SK products, peak per coordinate:",count,peak)
    print("Leaves:",[leaves(t) for t in (QUAD,DOT,MUL,REV)])


if __name__ == "__main__":
    import sys
    sys.setrecursionlimit(6000)
    audit()
    audit_sk(large="--large" in sys.argv)
