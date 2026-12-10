"""A subtraction-free power lift on (x+y, xy, (x-y)^2)."""
from itertools import product
from math import comb

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, PLUS, TWO, app, numeral
from number_steps import ZERO, P
from partitions import number, reduce_both

CARD = abstract("updh", app("h","u","p","d"))
FOUR = abstract("abceh", app("h","a","b","c","e"))
START = abstract("u", app(FOUR,TWO,ZERO,"u",I))
# State at n: the power sum, H_(n-1), the next power sum and H_n.
row = abstract("abce", app(FOUR,"c","e",
    app(PLUS,app(B,"p","a"),app(B,"d","e")),
    app(PLUS,"c",app(B,"p","b"))))
STEP = abstract("pdt", ("t",row))
RUN = abstract("nupd", app("n",app(STEP,"p","d"),(START,"u")))
readout = abstract("abce", app(CARD,"a",("n","p"),app(B,"d",app(B,"b","b"))))
RAISE = abstract("nt", ("t",abstract("upd", (app(RUN,"n","u","p","d"),readout))))
FIRST = abstract("upd","u")
SECOND = abstract("upd","p")
THIRD = abstract("upd","d")
# One optional cancellation before constructing the card from sum and product.
GAP = abstract("up", app(app(B,numeral(4),"p"),P,app(B,"u","u")))
PREPARE = abstract("up", app(CARD,"u","p",app(GAP,"u","p")))


def coords(x,y):
    return x+y, x*y, (x-y)**2


def card(x,y):
    return app(CARD,*map(numeral,coords(x,y)))


def read(t):
    out, _ = reduce_both(app(t,"f","x"))
    return number(out)


def unpack(t):
    return tuple(read((t,h)) for h in (FIRST,SECOND,THIRD))


def build():
    terms = dict(card=CARD,run=RUN,step=STEP,raiseTo=RAISE,gap=GAP,prepare=PREPARE,
                 first=FIRST,second=SECOND,third=THIRD)
    return {name:fmt(t).upper() for name,t in terms.items()}


def top_possible(n, c, target):
    """Exact positive span in the basis u^(n%2) d^(n//2-j) p^j."""
    generators = set()
    for k in range(n//2+1):
        for j in range(n//2-k+1):
            # (d + c p)^k p^j (d + 4p)^i after stripping u^(n%2).
            i = n//2-k-j
            v = [0]*len(target)
            for a, b in product(range(k+1), range(i+1)):
                v[j+a+b] += comb(k,a)*c**a*comb(i,b)*4**b
            generators.add(tuple(v))

    def reachable(rest):
        if not any(rest):
            return True
        for v in generators:
            if all(a >= b for a,b in zip(rest,v)):
                if reachable(tuple(a-b for a,b in zip(rest,v))):
                    return True
        return False

    return reachable(target)


def audit():
    targets = ((1,2), (1,1), (1,4,2))
    choices = {0,1,2}
    for n, target in enumerate(targets, 2):
        choices = {c for c in choices if top_possible(n,c,target)}
        assert choices == set(range(5-n))
        print("Through degree", n, "surviving coefficients:", sorted(choices))

    for x,y in product(range(13), repeat=2):
        u,p,d = coords(x,y)
        a,b,c,e = 2,0,u,1
        for n in range(25):
            assert (a,p**n,d*b*b) == coords(x**n,y**n)
            assert e == sum(x**i*y**(n-i) for i in range(n+1))
            a,b,c,e = c,e,p*a+d*e,c+p*b

    checks = 0
    for x,y,last in ((0,0,4),(0,1,4),(0,2,4),(1,1,5),(1,2,5),
                     (2,2,4),(1,3,3),(2,3,3)):
        u,p,d = coords(x,y)
        saved = card(x,y)
        assert unpack(app(PREPARE,numeral(u),numeral(p))) == (u,p,d)
        for n in range(last+1):
            assert unpack(app(RAISE,numeral(n),saved)) == coords(x**n,y**n)
            checks += 1
    assert read((app(RAISE,numeral(3),card(5,7)),FIRST)) == 468
    for x,y in ((0,1),(1,2),(2,2)):
        square = (RAISE,TWO)
        assert unpack(app(B,square,square,card(x,y))) == coords(x**4,y**4)
    print("Two reducers:", checks, "power cards, 8 preparations, 3 compositions, one sum")
    print("SK leaves (step, run, raise, prepare):", *(leaves(t) for t in (STEP,RUN,RAISE,PREPARE)))


if __name__ == "__main__":
    audit()
