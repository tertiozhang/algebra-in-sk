"""Integer grids from squared distances. Replay Gaussian quotients in pure SK."""
from itertools import product
from math import gcd, isqrt

from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import abstract
from consecutive_runs import PAIR
from natural_numbers import B, PLUS, app, numeral
from transfer.terms import step


def plus(z, w):
    return z[0]+w[0], z[1]+w[1]


def minus(z, w):
    return z[0]-w[0], z[1]-w[1]


def bar(z):
    return z[0], -z[1]


def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def norm(z):
    return z[0]**2 + z[1]**2


def quotients(u, v):
    qs = []
    while v != (0, 0):
        x, y = mul(u, bar(v))
        n = norm(v)
        q = tuple((2*t+n)//(2*n) for t in (x,y))
        u, v = v, minus(u, mul(q, v))
        assert 2*norm(v) <= n
        qs.append(q)
    return qs


def replay(qs):
    u, v = (1, 0), (0, 0)
    for q in reversed(qs):
        u, v = plus(mul(q, u), v), u
    return u, v


def roots(g):
    # One representative under quarter turns. Distinguish conjugates.
    for x in range(1, isqrt(g)+1):
        y = isqrt(g-x*x)
        if x*x+y*y == g:
            yield x, y


def primitive(squares):
    a, b, c = squares
    if min(squares) < 1:
        raise ValueError("Positive squared distances required")
    g = gcd(a,b,c)
    a, b, c = a//g, b//g, c//g
    dot2 = a+b-c
    gap = 4*a*b - dot2**2
    if gap <= 0:
        raise ValueError("Not a strict triangle")
    cross2 = isqrt(gap)
    if cross2**2 != gap:
        return None
    assert dot2%2 == cross2%2 == 0
    z = (dot2//2, cross2//2)
    qs = quotients((a,0), z)
    u, v = replay(qs)
    assert norm(u) == a and norm(v) == b and mul(bar(u),v) == z
    assert norm(minus(u,v)) == c
    return g, qs, (u,v)

# Nonnegative counters on 1, i, -1, -i. Opposite entries cancel on observation.
QUAD = abstract("abcdh", app("h", *"abcd"))
TURN = abstract("uh", ("u", abstract("abcd", app("h", *"dabc"))))
CONJ = abstract("uh", ("u", abstract("abcd", app("h", *"adcb"))))
NAMES = "abcd"
SLOTS = [abstract(NAMES, x) for x in NAMES]


def combine(terms):
    return abstract("uvh", ("u", abstract("abcd", ("v", abstract("pqrx", app("h", *terms))))))


ADD = combine([app(PLUS, a, b) for a, b in zip("abcd", "pqrx")])


def coeff(k):
    terms = [app(B, a, "pqrx"[(k-i)%4]) for i,a in enumerate(NAMES)]
    v = terms[-1]
    for t in reversed(terms[:-1]):
        v = app(PLUS, t, v)
    return v


MUL = combine([coeff(k) for k in range(4)])


def encode(z):
    a,b = z
    return app(QUAD, *(numeral(max(0,x)) for x in (a,b,-a,-b)))


SEED = app(PAIR, encode((1,0)), encode((0,0)))
PREPEND = abstract("qth", ("t", abstract("uv", app("h", app(ADD, app(MUL, "q", "u"), "v"), "u"))))
PLACE = abstract("wth", ("t", abstract("uv", app("h", app(MUL, "w", "u"), app(MUL, "w", "v")))))
SQ = abstract("u", app(MUL, (CONJ, "u"), "u"))
GRAM = abstract("th", ("t", abstract("uv", app("h", (SQ,"u"), (SQ,"v"),
                (SQ, app(ADD, "u", (TURN, (TURN, "v")))), app(MUL, (CONJ,"u"), "v")))))
FIRST = abstract("uv","u")
SECOND = abstract("uv","v")


def frame(qs):
    t = SEED
    for q in reversed(qs):
        t = app(PREPEND, encode(q), t)
    return t


def read(t, budget=500000):
    # A fresh inert f fixes one output stroke. No rewrite can erase it.
    u = app(t,"f","x")
    v = upper(u)
    count = 0
    for i in range(budget+1):
        while isinstance(u,tuple) and u[0]=="f":
            assert isinstance(v,tuple) and v[0]=="f"
            count += 1
            u,v = u[1],v[1]
        if u == "x":
            assert v == "x"
            return count,i
        if i == budget:
            break
        u,v = next(next_sk(u),None),step(v)
        assert u is not None and v is not None
    raise RuntimeError("Unknown: grid reduction budget exceeded")

# Each row is a primitive squared shape and the scaling factors shown in the atlas.
EXAMPLES = (
    ((25,841,900), (1,3,5)),
    ((9,16,25), (1,3,5,9,25,65)),
    ((1,1,2), (1,2,3,5,9,25,65)),
    ((25,25,36), (1,3,5)),
    ((169,196,225), (1,)),
    ((1,1,1), (1,)),
)


def build():
    def closed(t):
        s = fmt(t).upper()
        assert set(s) <= set("SK ()")
        return s

    terms = dict(quad=QUAD, pair=PAIR, seed=SEED, prepend=PREPEND, place=PLACE,
                 gram=GRAM, first=FIRST, second=SECOND)
    rows = []
    for shape, scales in EXAMPLES:
        base = primitive(shape)
        assert base is None or base[0] == 1
        rows.append(dict(squares=shape, qs=None if base is None else base[1], scales=scales))
    return dict(terms={k:closed(t) for k,t in terms.items()}, rows=rows,
                slots=[closed(t) for t in SLOTS])


def measurements(u, v):
    return (norm(u), norm(v), norm(minus(u,v))), mul(bar(u),v)


def placements(squares):
    p = primitive(squares)
    if p is None:
        return
    g, _, (u,v) = p
    for w in roots(g):
        for _ in range(4):
            yield mul(u,w), mul(v,w)
            w = (-w[1],w[0])


def audit_lattice(limit=40):
    # Independent enumeration includes every labelled pair of positive orientation.
    s = isqrt(limit)
    vectors = [z for z in product(range(-s,s+1),repeat=2) if 0 < norm(z) <= limit]
    actual = {}
    for u,v in product(vectors,repeat=2):
        t, (_,h) = measurements(u,v)
        if h > 0 and t[2] <= limit:
            actual.setdefault(t,set()).add((u,v))
    strict = rational = misses = 0
    for a,b,c in product(range(1,limit+1),repeat=3):
        gap = 4*a*b-(a+b-c)**2
        if gap <= 0:
            continue
        strict += 1
        t = (a,b,c)
        found = list(placements(t))
        assert len(found) == len(set(found)) and set(found) == actual.get(t,set())
        if isqrt(gap)**2 == gap:
            rational += 1
            misses += not found
    print("limit, strict, rational, obstructed, realized shapes, oriented pairs",
          limit, strict, rational, misses, len(actual), sum(map(len,actual.values())))


def audit_sides():
    count = rational = 0
    oblique = []
    multiplicities = {}
    for n in range(3,301):
        for a in range(1,n//3+1):
            for b in range(max(a,n//2+1-a), (n-a)//2+1):
                c = n-a-b
                count += 1
                rad = n*(n-2*a)*(n-2*b)*(n-2*c)
                r = isqrt(rad)
                t = a*a,b*b,c*c
                p = primitive(t)
                assert (p is not None) == (r*r == rad)
                if p is None:
                    continue
                rational += 1
                assert r%4 == 0 and n%2 == 0
                g, _, (u,v) = p
                assert g == gcd(a,b,c)**2
                copies = len(set(placements(t)))//4
                assert copies%2 == 1
                multiplicities[copies] = multiplicities.get(copies,0)+1
                assert measurements(mul((isqrt(g),0),u),mul((isqrt(g),0),v)) == (
                    t, ((a*a+b*b-c*c)//2,r//2))
                if all((r//2)%k for k in (a,b,c)):
                    oblique.append((n,(a,b,c),r//4))
    print("through perimeter 300, rational areas, no horizontal edge",count,rational,len(oblique))
    print("placements per integer-sided shape", multiplicities)
    assert multiplicities == {1:499, 3:32, 5:1}
    print("first oblique",oblique[0])
    assert oblique[0] == (64,(5,29,30),72)


def distance_table(points):
    return tuple(tuple(norm(minus(p,q)) for q in points) for p in points)


def normalized_grid(table):
    """Host construction for a finite planar set, with 0,1,2 noncollinear.

    Input is a squared distance matrix of distinct points. Return the scale
    and one oriented normalized grid or None for irrational first area.
    """
    g = gcd(*(x for row in table for x in row))
    t = [[v//g for v in row] for row in table]
    a,b,c = t[0][1],t[0][2],t[1][2]
    r = 4*a*b-(a+b-c)**2
    if r <= 0:
        raise ValueError("Use a noncollinear initial triangle")
    h = isqrt(r)
    if h*h != r:
        return None
    assert h%2 == 0
    h //= 2

    def dot(i,j):
        x = t[0][i]+t[0][j]-t[i][j]
        assert x%2 == 0
        return x//2

    column = []
    d = (0,0)
    for j in range(len(t)):
        x = dot(1,j)
        y, rem = divmod(a*dot(2,j)-dot(1,2)*x, h)
        assert rem == 0
        z = x,y
        column.append(z)
        # Fold Gaussian gcd by the same nearest-quotient divisions.
        for q in quotients(d,z):
            d,z = z,minus(d,mul(q,z))
        assert z == (0,0)
    assert norm(d) == a
    points = []
    for z in column:
        x,y = mul(z,bar(d))
        assert x%a == y%a == 0
        points.append((x//a,y//a))
    assert distance_table(points) == tuple(map(tuple,t))
    return g,points


def audit_four():
    disk = [z for z in product(range(-3,4),repeat=2) if 0 < norm(z) <= 9]
    actual = {}
    for u,v,w in product(disk,repeat=3):
        if mul(bar(u),v)[1] <= 0 or w in (u,v):
            continue
        shape = ((0,0),u,v,w)
        actual.setdefault(distance_table(shape),set()).add(shape)
    for table,embeddings in actual.items():
        g,basis = normalized_grid(table)
        predicted = set()
        for w in roots(g):
            for _ in range(4):
                predicted.add(tuple(mul(w,z) for z in basis))
                w = -w[1],w[0]
        assert predicted == embeddings
        scaled = tuple(tuple(3*x for x in row) for row in table)
        assert normalized_grid(scaled) == (3*g,basis)
        assert not list(roots(3*g))
        for row in table:
            assert all(not list(roots(3*x)) for x in row if x)
    print("four-point distance tables, oriented embeddings",len(actual),sum(map(len,actual.values())))


def audit_sk():
    steps = []

    def counters(t):
        out = []
        for s in SLOTS:
            v,cost = read((t,s))
            out.append(v)
            steps.append(cost)
        return out

    def unpack(xs):
        a,b,c,d = xs
        return a-c, b-d

    tested = 0
    for shape, scales in EXAMPLES:
        p = primitive(shape)
        if p is None:
            continue
        _,qs,(u,v) = p
        for scale in scales:
            for w in roots(scale):
                t = app(PLACE, encode(w), frame(qs))
                cols = [counters((t,selector)) for selector in (FIRST,SECOND)]
                assert list(map(unpack,cols)) == [mul(w,u),mul(w,v)]
                # Re-encode all eight counters verbatim, with no cancellation.
                data = app(PAIR, *(app(QUAD,*map(numeral,xs)) for xs in cols))
                values = [unpack(counters(app(GRAM,data,slot))) for slot in SLOTS]
                assert values[:3] == [(scale*x,0) for x in shape]
                assert values[3] == mul((scale,0),mul(bar(u),v))
                tested += 1
    print("placements, dual counter readings, peak steps",tested,len(steps),max(steps))


if __name__ == "__main__":
    audit_lattice()
    audit_sides()
    audit_four()
    audit_sk()
    build()
