"""Odd divisors, consecutive positive sums, and a decoder for a doubled input."""
from collections import defaultdict
from math import isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, PLUS, TWO, app, numeral
from number_choice import V6, choose
from number_division import DIV
from number_steps import P, ZERO
from partitions import CONS, NIL, FOLD, encode, number, reduce_both
from symmetric_card import read


def cmp(x,y,l,e,r):
    return choose(V6,x,y,l,e,r)


PAIR = abstract("abh", app("h","a","b"))
# d = 2u+1, n = d*q. If the centered run would start below 1, reflect.
odd = app(PAIR,app("u",P,"q"),"d")
even = app(PAIR,(NEXT,app("q",P,"u")),app(B,TWO,"q"))
FROM = abstract("dq", (abstract("u",cmp("u","q",odd,even,even)),
                        app(DIV,"d",TWO,K)))
BACK = abstract("al", app(DIV,"l",TWO,abstract("vr",
    app("r",(K,app(PAIR,"l",app(PLUS,"a","v"))),
        app(PAIR,app(PLUS,"l",(P,app(B,TWO,"a"))),"v")))))

# A supplied complete list of odd divisors stays complete under doubling.
AT = abstract("nd",app(FROM,"d",app(DIV,"n","d",K)))
put = abstract("dv", (abstract("l",cmp("l","v","v","l","l")),
                      app(AT,"n","d",(K,I))))
ROOF = abstract("nt",app(FOLD,put,ZERO,"t"))

# Three continuation slots: exact number, least member of a doubling tail, unknown.
EXACT = abstract("wabc", ("a","w"))
TAIL = abstract("wabc", ("b","w"))
UNKNOWN = abstract("abc", "c")
twice = B,TWO
fresh = app("g","g",(twice,"b"),"x","x",EXACT,"t")
repeat = app("g","g",(twice,"b"),"x",(twice,"w"),"h","t")
FOLLOW = abstract("gbzwhxt", cmp("x","z",fresh,repeat,fresh))
again = app("t",app(FOLLOW,"g","b","z","w","h"),UNKNOWN)
WALK = abstract("gbzwht",cmp("z","b",("h","w"),again,again))
START = abstract("zt",app(WALK,WALK,TWO,"z","z",TAIL,"t"))
DECODE = abstract("t",app("t",START,UNKNOWN))

# Only a constant doubling trace needs the second experiment. Restart at n.
advance = app("g","g","m","y","r")
found = (EXACT,app(B,"m",app(DIV,"y",TWO,K)))
consume = abstract("yr",cmp("y",app(B,numeral(3),"z"),found,advance,UNKNOWN))
TRIPLE = abstract("gmzt",app("t",consume,UNKNOWN))
restart = abstract("w",app("x",abstract("mu",app(TRIPLE,TRIPLE,"m","m","y")),UNKNOWN))
SOLVE = abstract("xy",app(DECODE,"x",EXACT,restart,UNKNOWN))


def build():
    terms = dict(run=FROM,at=AT,roof=ROOF,back=BACK,decode=DECODE,solve=SOLVE)
    return {name:fmt(t).upper() for name,t in terms.items()}


def read_pair(op,x,y):
    t = app(op,numeral(x),numeral(y))
    return tuple(number(reduce_both(app(t,h,"f","x"))[0]) for h in (K,(K,I)))


def decode_sk(xs,triples=None):
    t = NIL
    for x in reversed(xs):
        t = app(CONS,numeral(x),t)
    mark = lambda name: abstract("w", (name,app("w","f","x")))
    term = (DECODE,t) if triples is None else app(SOLVE,t,encode(triples))
    out,_ = reduce_both(app(term,mark("exact"),mark("tail"),"unknown"))
    return None if out == "unknown" else (out[0],number(out[1]))


def odd_divisors(n):
    ds = set()
    for i in range(1,isqrt(n)+1):
        if n%i == 0:
            ds.update(d for d in (i,n//i) if d%2)
    return sorted(ds)


def stretch(d,q):
    return (abs(d-2*q)+1)//2, min(d,2*q)


def trace(n,ds):
    xs = []
    threshold = 2
    while True:
        height = max(min(d,threshold*(n//d)) for d in ds)
        xs.append(height)
        if height < threshold:
            return tuple(xs)
        threshold *= 2


def answer(n):
    m = n
    while m%2 == 0:
        m //= 2
    first = m * (1 << (m.bit_length()-1))
    return ("exact",n) if n < first else ("tail",first)


def tripling_trace(n,m):
    """Measured at 3n, 9n, ... only when the doubling trace is constant."""
    z = m
    ys = []
    while True:
        n *= 3
        height = max(stretch(d,n//d)[1] for d in odd_divisors(n))
        ys.append(height)
        if height < 3*z:
            return tuple(ys)
        assert height == 3*z
        z = height


def audit_integers(limit):
    # Independent oracle: add each interval directly, including singletons.
    spans = defaultdict(set)
    for a in range(1,limit+1):
        x,total = a,0
        while total+x <= limit:
            total += x
            spans[total].add((a,x-a+1))
            x += 1
    classes = defaultdict(list)
    restarts = 0
    for n in range(1,limit+1):
        ds = odd_divisors(n)
        assert len(ds) == len(spans[n])
        assert {stretch(d,n//d) for d in ds} == spans[n]
        xs = trace(n,ds)
        classes[xs].append(n)
        assert all(x <= y for x,y in zip(xs,xs[1:]))
        assert xs[-1] == ds[-1] and len(xs) == ds[-1].bit_length()
        for j,z in enumerate(xs):
            if n << j <= limit:
                assert z == max(l for _,l in spans[n << j])
        pos = xs.index(xs[-1])
        assert ("exact" if pos else "tail", xs[-1] << (len(xs)-1-pos)) == answer(n)
        if not pos:
            restarts += 1
            ys = tripling_trace(n,xs[0])
            assert xs[0]*ys[-1] == 2*n
            for j,y in enumerate(ys,1):
                total = n * 3**j
                if total <= limit:
                    assert y == max(l for _,l in spans[total])
    for xs,group in classes.items():
        kind,x = answer(group[0])
        expected = [x]
        if kind == "tail":
            while expected[-1]*2 <= limit:
                expected.append(expected[-1]*2)
        assert group == expected
    print(limit,"totals,",sum(map(len,spans.values())),"intervals,",len(classes),"traces,",restarts,"restarts")


def audit_sk():
    cases = list(range(1,22)) + [25,30,36,45]
    runs = prefixes = roofs = 0
    assert decode_sk([]) is None and decode_sk([],[]) is None
    for n in cases:
        ds = odd_divisors(n)
        for d in ds:
            q = n//d
            a,l = stretch(d,q)
            assert read_pair(AT,n,d) == read_pair(FROM,d,q) == (a,l)
            assert read_pair(BACK,a,l) == (d,q)
            runs += 1
        xs = trace(n,ds)
        for j in range(1,len(xs)):
            assert decode_sk(xs[:j]) is None
            prefixes += 1
        assert decode_sk(xs) == decode_sk(xs+(xs[-1],)) == answer(n)
        if n <= 15 or n in (20,25,30):
            assert read(app(ROOF,numeral(n),encode(ds))) == xs[0]
            roofs += 1
    print(runs,"SK round trips,",roofs,"maxima,",prefixes,"proper nonempty prefixes,",
          len(cases),"complete traces with and without an extra reading")
    for n in cases + [24,32,40,48,64,80,120]:
        xs = trace(n,odd_divisors(n))
        ys = tripling_trace(n,xs[0]) if xs[0] == xs[-1] else ()
        assert decode_sk(xs,ys) == ("exact",n)
        if ys:
            assert decode_sk(xs,ys[:-1]) is None
    print("SK leaves (from, at, back, roof, decode, solve):",
          *(leaves(t) for t in (FROM,AT,BACK,ROOF,DECODE,SOLVE)))


if __name__ == "__main__":
    audit_integers(4096)
    audit_sk()
