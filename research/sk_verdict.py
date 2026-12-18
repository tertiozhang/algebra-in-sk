"""Build and check evidence on either side of a formal polynomial comparison."""
from functools import cache
import argparse
import ast

from clock_bit import abstract
from natural_numbers import I, K, NEXT, app
from number_steps import ZERO
from sk_engine import reduce_both
from sk_matching import (SKIP, compile_pair, encode, equal_monomial, matcher,
                         producer, propose, signed_words, sub)
from strong_divisibility import EQUAL


@cache
def counts(size):
    """Read the multiplicities of u on the two signs and pass them to j."""
    hit = abstract("v",app(equal_monomial(size),"u","v",NEXT,I))
    return abstract("auj",app("j",app("a",hit,SKIP,ZERO),app("a",SKIP,hit,ZERO)))


@cache
def validator(size):
    # Each branch must justify its own claim. Neither an invalid proof nor an
    # invalid refutation implies the claim on the other side.
    accept = abstract("c",app(matcher(size),"a","c","yes","invalid"))
    compare = abstract("ij",app(EQUAL,"i","j","invalid","no"))
    reject = abstract("u",app(counts(size),"a","u",compare))
    return abstract(("yes","no","invalid","a","p"),app("p",accept,reject))


@cache
def certified(size):
    # Close all three result labels to make the whole program a value.
    return abstract(("yes","no","invalid","a"),
                    app(validator(size),"yes","no","invalid","a",
                        (producer(size,witness=True),"a")))


def judge(left,right,budget=2000000):
    size,lhs,rhs = compile_pair(left,right)
    program = app(certified(size),"yes","no","invalid",sub(lhs,rhs))
    result,steps = reduce_both(program,budget)
    assert result in ("yes","no")
    return result=="yes",steps


@cache
def report(size):
    """A closed reader, parameterized by six distinct observation labels."""
    def natural(n):
        return app(n,"tick","zero")
    cell = abstract("it",app("cell",natural("i"),"t"))
    read = abstract("c",app("yes",app("c",cell,"end")))
    degrees = "end"
    for i in reversed(range(size)):
        basis = abstract("q",app("q",*(I if i==j else ZERO for j in range(size))))
        degrees = app("cell",natural(("u",basis)),degrees)
    pair = abstract("ij",app("no",degrees,natural("i"),natural("j")))
    negative = abstract("u",app(counts(size),"a","u",pair))
    return abstract(("yes","no","cell","end","tick","zero","a"),
                    app(producer(size,witness=True),"a",read,negative))


def explain(left,right,budget=2000000):
    def integer(t):
        i = 0
        while t!="zero":
            tag,t = t
            assert tag=="tick"
            i += 1
        return i

    def items(t):
        values = []
        while t!="end":
            (cell,x),t = t
            assert cell=="cell"
            values.append(integer(x))
        return tuple(values)

    size,lhs,rhs = compile_pair(left,right)
    t = app(report(size),"yes","no","cell","end","tick","zero",sub(lhs,rhs))
    result,cost = reduce_both(t,budget)
    if result[0]=="yes":
        return ("yes",items(result[1])),cost
    ((tag,powers),a),b = result
    assert tag=="no"
    return (tag,items(powers),integer(a),integer(b)),cost


LESSONS = {
    "difference": ("Difference of squares","(k+1)*(k-1)","k*k-1","(k + 1)(k − 1) = k² − 1"),
    "square": ("Two ways to pair","(x+y)*(x+y)","x*x+y*y+x*y+x*y","(x + y)² = x² + y² + xy + xy"),
    "prime": ("Prime partners","(k*(k-1)-1)*k+1","(k-1)*(k-1)*(k+1)","(k(k − 1) − 1)k + 1 = (k − 1)²(k + 1)"),
    "missing": ("Find the missing term","(x+y)*(x+y)","x*x+y*y","(x + y)² = x² + y²"),
    "binary": ("Zero and one agree","x*x","x","x² = x"),
}


def web_terms():
    """Export closed programs and literal SK inputs. No verdicts or proof ranks."""
    from analyze import fmt
    from sk_matching import END, PREPEND

    def closed(term):
        s = fmt(term)
        assert set(s)<=set("sk ()")
        return s.upper()

    programs = {}
    cases = {}
    for key,(name,a,b,label) in LESSONS.items():
        size,lhs,rhs = compile_pair(a,b)
        if size not in programs:
            programs[size] = {
                "report":closed(report(size)), "judge":closed(certified(size)),
                "prefix":closed(matcher(size,prefix=True)), "check":closed(matcher(size)),
            }
        signed = signed_words(a)+[(-i,u) for i,u in signed_words(b)]
        cases[key] = {
            "name":name, "label":label, "size":size,
            "input":closed(sub(lhs,rhs)),
            "plus":["".join(u) for i,u in signed if i>0],
            "minus":["".join(u) for i,u in signed if i<0],
            "letters":sorted({x for _,u in signed for x in u}),
        }
    return {"programs":programs,"cases":cases,
            "nil":closed(END),"cons":closed(PREPEND)}


def check_claims():
    from sk_polynomial import symbols
    x = symbols(1)[0][1]

    def verify(a,b,proof):
        size,lhs,rhs = compile_pair(a,b)
        term = app(validator(size),"yes","no","invalid",sub(lhs,rhs),proof)
        return reduce_both(term)[0]

    good = abstract("yn",("y",encode((0,))))
    short = abstract("yn",("y",encode(())))
    blame = abstract("yn",("n",x))
    assert verify("x","x",good)=="yes"
    assert verify("x","x",short)=="invalid"
    assert verify("x","x",blame)=="invalid"
    assert verify("x","1",good)=="invalid"
    assert verify("x","1",blame)=="no"
    assert verify("x*x","1",blame)=="invalid"
    assert verify("x","x+x",blame)=="no"
    for a,b in (("x*x","x"),("x","x+x"),("0","1"),("1","0"),
                ("(x+y)*(x+y)","x*x+y*y"),("S*k","s*K"),("x*y","y*x")):
        print(a,b,explain(a,b),judge(a,b))


def check_examples(full=False):
    from sk_polynomial import cubic_samples
    samples = cubic_samples()
    positive = negative = spent = 0
    names = {expr:{t.id for t in ast.walk(ast.parse(expr,mode="eval"))
                   if isinstance(t,ast.Name)} for expr in samples}
    words = {expr:signed_words(expr) for expr in samples}
    items = list(samples) if full else list(samples)[:52]
    for i,a in enumerate(items):
        for b in items:
            expected = samples[a]==samples[b]
            out,d = judge(a,b)
            msg,e = explain(a,b)
            assert out==expected==(msg[0]=="yes"), (a,b)
            if expected:
                assert msg[1]==propose(a,b)
                positive += 1
            else:
                _,powers,m,n = msg
                alphabet = sorted(names[a]|names[b])
                assert len(powers)==max(1,len(alphabet)) and m!=n
                if not alphabet:
                    assert powers==(0,)
                target = tuple(x for x,c in zip(alphabet,powers) for _ in range(c))
                signed = words[a]+[(-s,u) for s,u in words[b]]
                assert m==signed.count((1,target)) and n==signed.count((-1,target))
                negative += 1
            spent += d+e
        if full and (i+1)%100==0:
            print(i+1,len(items),positive,negative,spent,flush=True)
    print("Proofs, refutations, combined cost of judgment and readback",
          positive,negative,spent)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cubic",action="store_true")
    args = parser.parse_args()
    web_terms()
    check_claims()
    check_examples(args.cubic)
