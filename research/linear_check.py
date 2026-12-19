"""Search for integer multipliers and check a linear induction step in SK."""
import argparse
from fractions import Fraction
from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, K, PLUS, NEXT, app, numeral
from number_choice import V6, choose
from number_division import DIV
from number_steps import ZERO
from prime_clocks import call
from proof_words import CONS
from sk_engine import reduce_both
from euclid import decode
from sum_probes import read


PAIR = abstract("uvh",app("h","u","v"))
EQ = abstract("abyz",choose(V6,"a","b","z","y","z"))
test = abstract("cr",("c",abstract("uv",app(EQ,("w","u"),("w","v"),"r",ZERO))))
CHECK = abstract("lw",app("l",test,K))
QUO = abstract("nd",app(DIV,"n","d",K))
divides = abstract("ndyz",app(DIV,"n","d",abstract("qr",app("r",(K,"z"),"y"))))
gate = abstract("n",app(divides,"n",numeral(7),
                        app(divides,"n",numeral(12),"n",("g","n")),("g","n")))
advance = abstract("gj",(gate,app(PLUS,"j",numeral(30))))
SEARCH = abstract("h",app("h",advance,(K,ZERO),ZERO))
PACK = abstract("nh",app("h","n","n",app(QUO,"n",numeral(12)),
                          app(QUO,"n",numeral(7)),app(QUO,"n",numeral(30))))

# Coordinates p,t,v,w,z,X,Y,B,D. Each row dotted with them is nonnegative.
ROWS = ((-1,1,1,-1,1,0,0,0,0),
        (0,-1,0,0,0,1,2,0,0),
        (0,0,-12,0,0,0,0,2,5),
        (0,0,0,7,0,-1,7,0,0),
        (0,0,0,0,-30,0,0,3,10))
GOAL=(-420,0,0,0,0,360,1260,112,315)


# Scott cases: K for empty, otherwise retain the previous stack and its
# successor length. Stepping back from the empty stack leaves it empty.
BACK = abstract("p",app("p",K,K))
VALUE = abstract("p",app("p",ZERO,ZERO))
BUILD = abstract("pac",app("c","p",(NEXT,(VALUE,"p"))))
DIFF = abstract("nm",(VALUE,app("m",BACK,app("n",BUILD,K))))


def nat(n):
    """Use short closed syntax for large Church numerals."""
    if type(n) is not int or n<0:
        raise ValueError("natural number required")
    if n<16:
        return numeral(n)
    twice = app(B,numeral(2),nat(n//2))
    return (NEXT,twice) if n%2 else twice


def form(row):
    """Nonnegative part of an affine form. The final entry is a constant."""
    names = ['v'+str(i) for i in range(len(row)-1)]
    out = nat(max(0,row[-1]))
    for a,t in zip(row,names):
        if a>0:
            part = t if a==1 else app(B,t,nat(a))
            out = part if out==ZERO else app(PLUS,out,part)
    return abstract(names,out)


def columns(rows,goal):
    if not rows or not goal or any(len(row)!=len(goal) for row in rows):
        raise ValueError("rectangular system required")
    if any(type(x) is not int for row in (*rows,goal) for x in row):
        raise ValueError("clear denominators first")
    out = ZERO
    for xs,t in reversed(list(zip(zip(*rows),goal))):
        line = xs+(-t,)
        out = app(CONS,app(PAIR,form(line),form([-a for a in line])),out)
    return out


def weights(xs):
    return abstract("h",app("h",*map(nat,xs)))


def verify(rows,goal,xs):
    if len(xs)!=len(rows):
        raise ValueError("one weight per row")
    return call(app(CHECK,columns(rows,goal),weights(xs)),1,0)[0]


def bounds():
    # Fixed sign pattern of ROWS. The target coefficients are not inputs.
    cols = list(zip(*ROWS))
    def value(i,sign=1):
        return ("w",form(tuple(sign*a for a in cols[i])+(0,)))
    result = app("c",app(DIFF,value(5),value(5,-1)),app(DIFF,value(0,-1),value(7)),
                 value(6),app(DIFF,value(0,-1),value(8)))
    hidden = columns([r[1:5] for r in ROWS],(0,)*4)
    return abstract("wce",app(value(0,-1),(K,app(CHECK,hidden,"w",result,"e")),"e"))


SOLVE = abstract("h",(bounds(),(PACK,(SEARCH,"h"))))
VIEW = abstract("tfzabcd",app("t",*[app(x,"f","z") for x in "abcd"]))
TYPO = GOAL[:-1]+(105,)
REVERSED = ROWS[:3]+(tuple(-a for a in ROWS[3]),)+ROWS[4:]


def run(h):
    term = app(SOLVE,nat(h),app(VIEW,"tag","f","x"),"skip")
    out,cost = reduce_both(term,5000000)
    if out=="skip":
        return None,cost
    ((((tag,a),b),c),d) = out
    assert tag=="tag"
    return [decode(x) for x in (a,b,c,d)],cost


def terms():
    return {k:fmt(t).upper() for k,t in (
        ("solve",SOLVE),("view",VIEW),("check",CHECK),("pack",PACK),
        ("correct",columns(ROWS,GOAL)),("typo",columns(ROWS,TYPO)),
        ("reverse",columns(REVERSED,GOAL)))}


def main(full):
    for n in range(10):
        for m in range(10):
            assert call(DIFF,n,m)[0]==max(n-m,0)
    good = (420,420,35,60,14)
    assert verify(ROWS,GOAL,good)==1
    assert verify(ROWS,TYPO,good)==verify(REVERSED,GOAL,good)==0
    assert verify(ROWS,GOAL,(0,)*5)==0
    assert run(13)[0] is None
    result,cost = run(14)
    assert result==[360,308,1260,105]
    a,b,c,d = result
    assert (Fraction(a,b),5*Fraction(c,d))==(Fraction(90,77),60)
    print("SK outputs, contractions",result,cost)
    print("coefficients",Fraction(a,b),5*Fraction(c,d))
    if full:
        assert call(SEARCH,14)[0]==420
        verdict,steps = read(app(CHECK,columns(ROWS,GOAL),
                                 (PACK,(SEARCH,nat(14))),nat(1),ZERO))
        assert verdict==1
        print("direct check with search",verdict,steps)
        for i in range(len(ROWS)):
            for delta in (-1,1):
                bad = list(good)
                bad[i] += delta
                assert not verify(ROWS,GOAL,bad)
        for j in range(len(GOAL)):
            for delta in (-1,1):
                bad = list(GOAL)
                bad[j] += delta
                assert not verify(ROWS,bad,good)
        for i in range(len(ROWS)):
            for j in range(len(GOAL)):
                bad = list(map(list,ROWS))
                bad[i][j] += 1
                assert not verify(bad,GOAL,good)
        print("rejected 10 weight, 18 goal and 45 premise mutations")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    main(parser.parse_args().full)
