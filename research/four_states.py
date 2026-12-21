"""Edit a finite parity row and two flags, without a partition oracle."""
from itertools import product
from analyze import fmt
from clock_bit import abstract
from divisor_chains import HEAD, TAIL, XOR
from divisor_lamps import NOT, ZERO, encode, observe
from natural_numbers import K, app, numeral
from number_choice import V6, choose
from partitions import CONS, NIL

# Scott lists, in ascending order of degree. Zip to the first list's length.
PAD = CONS, ZERO
step = abstract("bt",app(CONS,app(XOR,"b",(HEAD,"y")),
                         app("g","g","t",(TAIL,"y"))))
ZIP_STEP = abstract("gxy",app("x",step,NIL))
ZIP = ZIP_STEP, ZIP_STEP
MUL = abstract("wx",app(ZIP,app("w",PAD,"x"),"x"))

# The first w zeros guard the recursive reference to the quotient.
step = abstract("bt",app(CONS,(HEAD,"y"),app("g","g","t",(TAIL,"y"))))
TAKE_STEP = abstract("gxy",app("x",step,NIL))
TAKE = TAKE_STEP, TAKE_STEP
rec = app("g","g","w","x")
DIV_STEP = abstract("gwx",app(ZIP,"x",app("w",PAD,rec)))
DIV = abstract("wx",app(TAKE,app("w",TAIL,"x"),app(DIV_STEP,DIV_STEP,"w","x")))

# u and v are respectively the high bits of the two counts modulo four.
STATE = abstract("uvxf",app("f","u","v","x"))
x1 = HEAD,(TAIL,"x")
x2 = HEAD,(TAIL,(TAIL,"x"))
inc1 = app(XOR,"u",x1)
inc2 = app(XOR,"v",app(XOR,"u",x2))
change = choose(V6,"d",numeral(2),app(STATE,inc1,"v"),
                app(STATE,"u",inc2),app(STATE,"u","v"))
push = abstract("uvx",(change,app(MUL,"d","x")))
INSERT = abstract("dz",("z",push))


def flip(d):
    assert d in (1,2)
    u,v = ((NOT,"u"),"v") if d==1 else ("u",(NOT,"v"))
    step = app("u" if d==1 else "v",DIV,MUL,numeral(2*d),"x")
    return abstract("z",("z",abstract("uvx",app(STATE,u,v,step))))


A,B = flip(1),flip(2)
VIEW = abstract("uvx",app(CONS,"u",app(CONS,"v","x")))


def build():
    terms = dict(state=STATE,view=VIEW,a=A,b=B,insert=INSERT)
    return {name:fmt(t).upper() for name,t in terms.items()}


def row(shape):
    bits = 1
    for d in shape:
        bits ^= bits<<d
    return tuple(int(b) for b in bin(bits)[2:][::-1])


def record(shape):
    return (shape.count(1)//2%2,shape.count(2)//2%2)+row(shape)


def initial(shape):
    u,v,*bits = record(shape)
    return app(STATE,K if u else ZERO,K if v else ZERO,encode(bits))


def replay(shape,word):
    t = initial(shape)
    ref = list(shape)
    for op in word:
        if op>0:
            t = app(INSERT,numeral(op),t)
            ref.append(op)
        else:
            d = -op
            t = (A if d==1 else B),t
            if ref.count(d)%4<2:
                ref.extend((d,d))
            else:
                ref.remove(d)
                ref.remove(d)
    got,steps = observe((t,VIEW))
    assert got==record(ref),(shape,word,got,record(ref))
    return steps


def shapes(n,lo=1):
    if not n:
        yield ()
    for i in range(lo,n+1):
        for rest in shapes(n-i,i):
            yield (i,)+rest


def check():
    same = [(4,4),(2,2,4),(1,1,2,4),(1,1,2,2,2)]
    assert len({row(s) for s in same})==1
    assert len({record(s)[:2] for s in same})==4
    assert len({len(observe(((B,(A,initial(s))),VIEW))[0])-2 for s in same})==4
    assert record((4,4))==record((2,2,2,2))
    ops = (-1,-2,1,2,3)
    costs = [replay(s,(op,)) for n in range(9) for s in shapes(n)
             for op in (*ops,4,7)]
    print("single",len(costs),max(costs))
    nested = [replay((),word) for n in (2,3) for word in product(ops,repeat=n)]
    for s in same+[(2,2,2,2)]:
        nested.extend(replay(s,word) for word in
                      [(-1,-2),(-2,-1),(-1,-1),(-2,-2),(-1,2,-2),(1,2),(2,1)])
    print("nested",len(nested),max(nested))


if __name__=="__main__":
    check()
