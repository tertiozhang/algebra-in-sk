"""Exactly which computable hints make K towers decodable?"""
from math import gcd

from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, PLUS, TWO, app
from number_steps import ZERO
from partitions import reduce_both
from rational_paths import PAIR
from tower_numbers import iterate, tower
from visible_patches import VISIBLE


# After b updates the fields are W_b v = K^b v and a selector F_b.
SEED = app(PAIR,I,abstract("it",("t","i")))
EXTEND = abstract("awf",app(PAIR,app(B,K,"w"),
    abstract("it",app("f",("a","i"),("t",(K,("w","i")))))))
STEP = abstract("av",("v",(EXTEND,"a")))
SELECT = abstract("azbt",app("b",(STEP,"a"),SEED,abstract("wf",app("f","z","t"))))
READ = app(SELECT,NEXT,ZERO)
# For a tag u = phi(n+1), n+1 <= 2 u^2.
BOUND = abstract("u",app(B,TWO,app(B,"u","u")))
RESTORE = abstract("p",app(READ,(BOUND,("p",ZERO)),("p",K)))
SUM = abstract("pq",app(PLUS,(RESTORE,"p"),(RESTORE,"q")))


# A Church count is stored in the fixed syntax N^n ZERO, even at one.
def value(n):
    return iterate(NEXT,n,ZERO)


# Traverse i=1,...,m. Each coprime i wraps the rest in N once.
TAKE = abstract("mgi",app(app(VISIBLE,"m","i"),NEXT,I,("g",(NEXT,"i"))))
PHI = abstract("m",app("m",(TAKE,"m"),(K,ZERO),I))
ENCODE = abstract("n",app(PAIR,app("n",K,I),(PHI,(NEXT,"n"))))
ADD = app(B,(B,ENCODE),SUM)


def phi(k):
    return sum(gcd(x,k)==1 for x in range(1,k+1))


def encoded(n):
    return app(PAIR,tower(n),value(phi(n+1)))


def check(t,n):
    out,steps = reduce_both(app(t,"tick","end"),2_000_000)
    for _ in range(n):
        assert isinstance(out,tuple) and out[0]=="tick"
        out = out[1]
    assert out == "end"
    return steps

def build():
    from analyze import fmt

    terms = dict(select=SELECT, read=READ, bound=BOUND, restore=RESTORE, phi=PHI,
                 pair=PAIR, encode=ENCODE, add=ADD)
    return {name:fmt(t).upper() for name,t in terms.items()}


def audit():
    from inverse_totients import inverse
    from minimal_option import head

    probes = 0
    for b in range(33):
        t = app(SELECT,"tick","end",value(b),"input")
        label,args = head(t,5000)
        assert label=="input" and len(args)==b+1
        for n in range(b+1):
            assert reduce_both(app(READ,value(b),tower(n)))[0]==value(n)
            out = reduce_both(app(SELECT,"tick","end",value(b),tower(n)))[0]
            assert out == iterate("tick",n,"end")
            probes += 1
        # At the first invalid input all b+1 arguments disappear.
        assert reduce_both(app(READ,value(b),tower(b+1)))[0]==I
    print("Valid pairs, exact head widths and first overshoots:",probes,33,33)
    for u in range(1,13):
        possible = inverse(u)
        assert possible == [m for m in range(1,2*u*u+1) if phi(m)==u]
        if len(possible)>1:
            b = max(possible)-1
            for m in possible:
                assert reduce_both(app(READ,value(b),tower(m-1)))[0]==value(m-1)
    print("Heights sharing hint four:",[m-1 for m in inverse(4)])
    for n in range(32):
        assert reduce_both((RESTORE,encoded(n)))[0] == value(n)
        assert reduce_both((ENCODE,value(n)))[0] == reduce_both(encoded(n))[0]
    cases = [(n,m) for n in range(7) for m in range(7)]+[(7,11),(11,7)]
    for n,m in cases:
        out,steps = reduce_both(app(ADD,encoded(n),encoded(m)),2_000_000)
        assert out == reduce_both(encoded(n+m))[0]
        if (n,m)==(7,11):
            print("7+11, raw reading and full re-encoding steps:",
                  check(app(SUM,encoded(n),encoded(m)),18),steps)
    print("Full sums:",len(cases))
    print("SK leaves (select, restore, encode, add):",
          *(leaves(t) for t in (SELECT,RESTORE,ENCODE,ADD)))


if __name__ == "__main__":
    audit()
