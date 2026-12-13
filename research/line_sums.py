"""Point counts from line sums. Search mixed measurements and compile the inverse."""
from collections import Counter
from itertools import combinations, product
from math import gcd

from clock_bit import abstract
from cyclic_plane import closed, display, search
from natural_numbers import B, K, PLUS, app, numeral
from number_division import DIV
from number_remainder import REM
from number_steps import P
from partitions import number, reduce_both


def lines(q):
    v = q*q+q+1
    marks = min(display(v,d) for d in search(q)[0])
    return [tuple(x for x in range(v) if (x+i)%v in marks) for i in range(v)]


FANO = lines(2)
NAMES = "abcdefg"
SLOTS = [abstract(NAMES, i) for i in NAMES]

def survey(xs, rows=FANO):
    return tuple(sum(xs[i] for i in r) for r in rows)


def residues(xs,m):
    return tuple(x%m for x in xs)


def rank(rows,p):
    # Reduce incidence rows over the prime field.
    base = {}
    for row in rows:
        a = [int(i in row) for i in range(len(rows))]
        for j in range(len(a)):
            if not a[j]:
                continue
            if j not in base:
                inv = pow(a[j],-1,p)
                base[j] = [x*inv%p for x in a]
                break
            a = [(x-a[j]*y)%p for x,y in zip(a,base[j])]
    return len(base)


def det(mat):
    if not mat:
        return 1
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in mat[1:]])
               for i,x in enumerate(mat[0]) if x)


def minor(points, kept):
    return abs(det([[int(x in FANO[i]) for x in range(7) if x not in points]
                    for i in kept]))


def peel(points, kept):
    """Each unknown is a signed linear form in the seven observed values."""
    unit = [tuple(int(i==j) for j in range(7)) for i in range(7)]
    forms = dict(zip(points,unit))
    while len(forms) < 7:
        for i,j in enumerate(kept,len(points)):
            missing = set(FANO[j])-forms.keys()
            if len(missing) == 1:
                x, = missing
                forms[x] = tuple(unit[i][h]-sum(forms[y][h] for y in FANO[j] if y!=x)
                                 for h in range(7))
                break
        else:
            return None
    return [forms[x] for x in range(7)]


def designs(points):
    """Generate the three families of unimodular four-line choices for a triangle."""
    if tuple(sorted(points)) in FANO:
        return
    sides = [next(j for j,row in enumerate(FANO) if set(pair)<=set(row))
             for pair in combinations(points,2)]
    tips = [next(iter(set(FANO[j])-set(points))) for j in sides]
    hub, = set(range(7))-set(points)-set(tips)
    spokes = [next(j for j,row in enumerate(FANO) if {hub,t}<=set(row)) for t in tips]
    cap = FANO.index(tuple(sorted(tips)))
    pairs = list(zip(sides,spokes))
    for i in range(3):
        j,h = (i+1)%3,(i+2)%3
        for a,b in product(pairs[j],pairs[h]):
            yield (pairs[i][0],a,b,pairs[i][1])
        for l in (j,h):
            for a in pairs[l]:
                yield (*pairs[i],a,cap)
        yield (sides[j],sides[h],spokes[i],cap)


def audit_designs():
    # Independent audit including every seven-reading subset of the 14 available.
    count = 0
    for n in range(8):
        hist = Counter()
        for ps in combinations(range(7),n):
            predicted = set()
            if n == 3:
                candidates = list(designs(ps))
                predicted = {tuple(sorted(c)) for c in candidates}
                assert len(predicted) == len(candidates) == (0 if ps in FANO else 27)
            for kept in combinations(range(7),7-n):
                d = minor(ps,kept)
                hist[d] += 1
                count += 1
                if n == 3:
                    assert (kept in predicted) == (d==1) == (peel(ps,kept) is not None)
        print(n, dict(sorted(hist.items())))
        if n<3:
            assert all(d%2==0 for d in hist)
        if n==3:
            assert hist == {0:273, 1:756, 2:168, 3:28}
    assert count == 3432


def audit_counts():
    for p,a in [(2,1),(3,1),(2,2),(5,1),(7,1),(2,3),(3,2),(11,1),(13,1),(2,4)]:
        q = p**a
        rows = lines(q)
        v = len(rows)
        t = rank(rows,p)
        assert t == 1+(p*(p+1)//2)**a
        for xs in [tuple((i*i+7*i+5)%17 for i in range(v)),tuple(range(v))]:
            assert survey(survey(xs,rows),rows) == tuple(sum(xs)+q*x for x in xs)
        print("order",q,"rank",t,"missing",v-t)
    for m in range(2,7):
        fibers = Counter(residues(survey(xs),m) for xs in product(range(m),repeat=7))
        size = gcd(m,2)**3*gcd(m,3)
        assert set(fibers.values()) == {size} and len(fibers)*size == m**7
        print("mod",m,len(fibers),"reports with",size,"preimages each")


POINTS = (0,1,2)
KEPT = next(designs(POINTS))
FORMS = peel(POINTS,KEPT)


VEC = abstract(NAMES+"h", app("h", *NAMES))
TRI = abstract("abc", app(PLUS,"a",app(PLUS,"b","c")))


def convert(entries):
    return abstract("uh", ("u", abstract(NAMES, app("h", *entries))))


def combine(xs):
    assert 1 <= len(xs) <= 3
    if len(xs) == 1:
        return xs[0]
    return app(PLUS if len(xs)==2 else TRI,*xs)


TOTALS = [combine([NAMES[j] for j in row]) for row in FANO]
SWEEP = convert(TOTALS)
SUM = abstract("u", ("u", abstract(NAMES,app(TRI,app(TRI,*"abc"),app(TRI,*"def"),"g"))))
TOTAL = abstract("u", app(DIV,(SUM,"u"),numeral(3),K))
HALVE = abstract("ab",app(DIV,app("b",P,"a"),numeral(2),K))
REMOVE = abstract("t",convert([app(HALVE,i,"t") for i in NAMES]))
EXACT = abstract("z",app(REMOVE,(TOTAL,"z"),(SWEEP,"z")))

MIX = convert([NAMES[j] for j in POINTS]+[TOTALS[j] for j in KEPT])
MOD = abstract("m", convert([app(REM, x, "m") for x in NAMES]))
DIFF = abstract("mxy", app(PLUS,"x",app(B,(P,"m"),"y")))


def compile_form(coeffs):
    assert set(coeffs) <= {-1,0,1}
    pos = combine([x for x,c in zip(NAMES,coeffs) if c==1])
    neg = [x for x,c in zip(NAMES,coeffs) if c==-1]
    return app(DIFF,"m",pos,combine(neg)) if neg else pos


LIFT = abstract("m",convert([compile_form(c) for c in FORMS]))
RESTORE = abstract("mu",app(MOD,"m",app(LIFT,"m","u")))


def vec(xs):
    return app(VEC,*map(numeral,xs))


def read(t):
    steps = []
    values = []
    for s in SLOTS:
        val,count = reduce_both(app(t,s,"f","x"))
        values.append(number(val))
        steps.append(count)
    return tuple(values),max(steps)


def build():
    terms = dict(vec=VEC,sweep=SWEEP,exact=EXACT,mix=MIX,mod=MOD,restore=RESTORE)
    return dict(lines=FANO, points=POINTS, kept=KEPT, slots=list(map(closed,SLOTS)),
                terms={k:closed(t) for k,t in terms.items()})


def check_sk():
    checks = peak = 0
    def verify(t,xs):
        nonlocal checks, peak
        result,cost = read(t)
        assert result == xs, (result,xs)
        checks += len(xs)
        peak = max(peak,cost)
    for xs in [(0,)*7,(1,0,0,0,0,0,0),(0,0,1,1,1,0,0),(2,1,0,2,1,2,1),(5,)*7]:
        raw = SWEEP,vec(xs)
        sums = survey(xs)
        verify(raw,sums)
        verify((SWEEP,raw),tuple(sum(xs)+2*x for x in xs))
        verify((EXACT,raw),xs)
    for m in range(2,7):
        patterns = [(1,0,0,0,0,0,0),(0,0,1,1,1,0,0),(m-1,)*7,
                    residues((2,1,0,2,1,2,1),m),residues((5,4,5,3,1,2,4),m)]
        for xs in patterns:
            sums = residues(survey(xs),m)
            mixed = tuple(xs[i] for i in POINTS)+tuple(sums[j] for j in KEPT)
            n, x = numeral(m),vec(xs)
            verify(app(MOD,n,(SWEEP,x)),sums)
            report = app(MOD,n,(MIX,x))
            verify(report,mixed)
            verify(app(RESTORE,n,report),xs)
    print(checks,"SK coordinates, peak per observation",peak)


if __name__ == "__main__":
    audit_designs()
    audit_counts()
    check_sk()
