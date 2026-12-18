"""Symbolic checks for the classification of polynomial partners of primes."""
from clock_bit import leaves
from natural_numbers import app
from prime_euclid import closed, diff
from prime_proof import D, mul, must_reject
from proof_builder import close, quantify, use, var
from sk_engine import reduce_both
from sk_evidence import all_of, apply, arr, check
from sk_polynomial import check_identity


# In text expressions dx, dl and dv denote Euler derivatives z*D/n.
F = "(x+1)"
M = "(l*x+1)"
A = f"(l*(l-1)-v*{F})"
B = f"(dv*{F}+v*dx-(l+l-1)*dl)"
C = "(v*(dx-x)-l-dl)"
T = f"((dl*x+l*dx)*l*{F}-{M}*(dl*{F}+l*dx)-{M}*l)"
G = "((l-1)*((v+v)*dl-l*dv-(l+1)*v)-v*(1-v))"
EXCEPTION = "(1+c*v*(v-1))"

IDENTITIES = {
    "log": (f"{T}-(dx-x)*{A}", f"{F}*{C}"),
    "divides": (G, f"v*({C}-{B})-(v+dv)*{A}"),
    "boundary": (f"{EXCEPTION}*{EXCEPTION}-v",
                 "(v-1)*(c*c*v*v*(v-1)+(c+c)*v-1)"),
    "half": ("v*v*(v-1)+(1+1+1+1)*(v-1)",
             "(v-1)*(v*v+1+1+1+1)"),
    "shared": ("(l*(l-1)-1)*l+1", "(l-1)*(l-1)*(l+1)"),
    "square": ("(1+1+1+1)*x*(x+1)+1", "(x+x+1)*(x+x+1)"),
}


def algebra():
    for name,(lhs,rhs) in IDENTITIES.items():
        ok,steps = check_identity(lhs,rhs)
        assert ok, name
        wrong,negative = check_identity(lhs, f"({rhs})+1")
        assert not wrong, name
        print(name,steps,negative)


# D(u) is "u=0" here. Domain assumptions are deliberately visible.
UP = all_of("i",all_of("j",arr(D("j"),D(mul("i","j")))))
CANCEL = all_of("z",arr(D(mul("f","z")),D("z")))
PARAMS = "fabctuvw"
PREMISES = (UP, closed(D), CANCEL, D("a"), D("b"), D("t"),
            arr(D(diff("t",mul("u","a"))), D(mul("f","c"))))
GOAL = D(diff(mul("v", diff("c","b")),mul("w","a")))


def claim(premises=PREMISES, target=GOAL):
    body = arr(*premises,target)
    for p in reversed(PARAMS):
        body = all_of(p,body)
    return body


def elimination():
    up, sub, cancel, a, b, t, rewrite = args = tuple(
        var(name,ty) for name,ty in zip("psxabtr", PREMISES))
    ua = apply(use(up,"u","a"),a)
    fc = apply(rewrite, apply(use(sub,"t",mul("u","a")),t,ua))
    c = apply(use(cancel,"c"),fc)
    left = apply(use(up,"v",diff("c","b")),apply(use(sub,"c","b"),c,b))
    right = apply(use(up,"w","a"),a)
    proof = close(args,apply(use(sub,mul("v",diff("c","b")),mul("w","a")),
                             left,right))
    for p in reversed(PARAMS):
        proof = ("generalize",p,proof)
    return proof


def audit_proof():
    proof = elimination()
    term = check(proof,claim())
    for i in range(len(PREMISES)):
        must_reject(proof,claim(PREMISES[:i]+PREMISES[i+1:]))
    must_reject(proof,claim(target=D("a")))
    answer, cost = reduce_both(app(term,"up","sub","cancel","a","b","t","rewrite"))
    c = ("cancel",("rewrite",app("sub","t",("up","a"))))
    assert answer == app("sub",("up",app("sub",c,"b")),("up","a"))
    print("Typed elimination",leaves(term),"leaves,",cost,"open contractions")


def classify(p, y, delta=1):
    """Check membership of a numerical pair in the three persistent forms."""
    def power2(a):
        return a>0 and a&(a-1)==0

    if y==p*p-1 and power2(p-delta):
        return "square"
    if delta==1:
        for s in (1,-1):
            k,r = divmod(y+(s==-1),p)
            if not r and k>=2 and power2(k+s) and p==k*(k-s)-1:
                return f"quadratic {s:+d}"
    return "outside"


def audit_rows():
    from collections import Counter
    from prime_census import GROUPS, NEW, compare
    from prime_reverse import names

    rows = compare(GROUPS | NEW)[0]
    classes = Counter(classify(p,y) for p,y in rows)
    outside = [(p,y) for p,y in rows if classify(p,y)=="outside"]
    assert len(rows)==22 and len(outside)==5
    assert outside == [(2,8),(5,80),(11,242),(4409,551124),(116189,149999999)]
    assert classes["quadratic -1"]==classes["quadratic +1"]==6
    print(classes, "outside",outside)
    for delta in (-1,1):
        for p in range(2,201):
            y=p*p-1
            assert (classify(p,y,delta)=="square") == (
                names(p)|names(p+delta)==names(y)|names(y+1))
    assert [y for p,y in rows if p==5 and classify(p,y)!="outside"]==[9,15,24]
    assert [y for p,y in rows if p==11]==[32,242]
    assert max(Counter(p for p,y in rows if p>5 and classify(p,y)!="outside").values())==1
    assert check_identity("a*(a+1)-1-1","(a-1)*(a+1+1)")[0]
    for k in range(2,151):
        for s in (-1,1):
            p=k*(k-s)-1
            if p<2:
                continue
            y=k*p-(s==-1)
            assert (classify(p,y)!="outside") == (
                names(p)|names(p+1)==names(y)|names(y+1))


if __name__ == "__main__":
    algebra()
    audit_proof()
    audit_rows()
