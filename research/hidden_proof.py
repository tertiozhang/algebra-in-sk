"""Search for a tight recurrence, a proof by slacks and a closed form in SK."""
import argparse
import json
import re
from pathlib import Path
from dataclasses import dataclass
from functools import cache
from itertools import product

from analyze import fmt
from clock_bit import abstract, leaves
from euclid import decode
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_steps import ZERO
from prime_elimination import expand
from prime_monomials import CELL, hidden
from sk_engine import BudgetExhausted, reduce_both
from sk_matching import check_match, extract
from sk_evidence import all_of, apply, arr, check
from proof_builder import close, context, use, var
from strong_divisibility import EQUAL


# Uniform monomial specification. F0 and G agree except at the first index.
# The moving premise and G agree except at two consecutive indices.
@dataclass(frozen=True)
class Family:
    first: int
    goal: int
    left: int
    right: int

    def rows(self,n):
        if n<1 or any(type(x) is not int or x<0 for x in vars(self).values()):
            raise ValueError("positive length and natural exponents required")
        target = (self.goal,)*n
        rows = [(self.first,)+target[1:]]
        rows.extend(target[:i]+(self.left,self.right)+target[i+2:] for i in range(n-1))
        return rows,target


# x,y are adjacent multiplicities, t is the proposed lower bound at x.
# The proof may combine a raw nonnegative margin with the preceding slack.
# The last equation asks for an invariant m*t+c = c*r**i + d*i.
BASE = ("y-b","u*(first*y-goal*y-1)")
STEP = ("y-(a*t+b)","v*(left*x+right*y-goal*x-goal*y-1)+h*(x-t)")
FORM = ("m*(a*t+b)+c+r*d*i","r*(m*t+c)+d*(i+1)")
LAWS = BASE,STEP,FORM
RAW = ("first","goal","left","right")
SLOTS = ("u","b","v","h","a","m","r","c","d")
POSITIVE = set("uvbamr")
FORMAL = set("xyti")

# Scan count candidates from start. try receives the value and a lazy
# continuation containing every remaining choice.
advance = abstract("pi",app("try","i",("p",(NEXT,"i"))))
PICK = abstract(["count","start","try","miss"],
                app("count",advance,(K,"miss"),"start"))


def columns(laws):
    """Separate formal monomials. Coefficients still contain every unknown."""
    for lhs,rhs in laws:
        groups = {}
        for monomial,sign in expand("("+lhs+")-("+rhs+")").items():
            key = tuple(x for x in monomial if x in FORMAL)
            factors = tuple(x for x in monomial if x not in FORMAL)
            groups.setdefault(key,[]).extend([(sign>0,factors)]*abs(sign))
        yield from groups.values()


def coefficient(group,sign):
    terms = []
    for positive,names in group:
        if positive==sign:
            term = names[0] if names else I
            for name in names[1:]:
                term = app(B,term,name)
            terms.append(term)
    if not terms:
        return ZERO
    result = terms[0]
    for term in terms[1:]:
        result = app(PLUS,result,term)
    return result


@cache
def search_term(limit):
    if limit<1:
        raise ValueError("positive bound required")
    tests = {key:[] for key in SLOTS}
    for group in columns(LAWS):
        names = {n for _,factors in group for n in factors}
        last = next(k for k in reversed(SLOTS) if k in names)
        tests[last].append(app(EQUAL,coefficient(group,True),coefficient(group,False)))
    # Delay tests only until the last required hole is filled.
    body = app("found",*SLOTS)
    for key in reversed(SLOTS):
        attempt = body
        for guard in reversed(tests[key]):
            attempt = app(guard,attempt,"miss")
        lo = int(key in POSITIVE)
        body = app(PICK,numeral(limit+1-lo),numeral(lo),
                   abstract([key,"miss"],attempt),"miss")
    return abstract([*RAW,"found","miss"],body)


# A separate checker. Evaluate affine forms on zero and the unit vectors.
# This is exact for identities of degree <= 1 in the *formal* variables.
# It does not read the search compiler's columns, ordering, or slot bounds.
def add(x,*xs):
    for y in xs:
        x = app(PLUS,x,y)
    return x


def mul(x,y):
    return app(B,x,y)


def accept(tests):
    out = K
    for test in reversed(tests):
        out = app(test,out,ZERO)
    return out


def equal(x,y):
    return app(EQUAL,x,y)


def positive(x):
    return app(x,(K,K),ZERO)


def checker():
    tests = [positive(i) for i in "uvbamr"]
    f = lambda t:add(mul("a",t),"b")
    for y in (ZERO,I):
        tests.append(equal(add(y,mul("u",add(mul("goal",y),I))),
                           add("b",mul("u",mul("first",y)))))
    for x,y,t in [(ZERO,ZERO,ZERO),(I,ZERO,ZERO),(ZERO,I,ZERO),(ZERO,ZERO,I)]:
        cost = add(mul("goal",x),mul("goal",y),I)
        gain = add(mul("left",x),mul("right",y))
        tests.append(equal(add(y,mul("v",cost),mul("h",t)),
                           add(f(t),mul("v",gain),mul("h",x))))
    for t,i in [(ZERO,ZERO),(I,ZERO),(ZERO,I)]:
        tests.append(equal(add(mul("m",f(t)),"c",mul("r",mul("d",i))),
                           add(mul("r",add(mul("m",t),"c")),mul("d",(NEXT,i)))))
    # Also verify the entire attaining path, independently of slack transport.
    tests.append(equal(mul("first","b"),add(mul("goal","b"),I)))
    for t in (ZERO,I):
        tests.append(equal(add(mul("left",t),mul("right",f(t))),
                           add(mul("goal",t),mul("goal",f(t)),I)))
    return abstract([*RAW,*SLOTS],accept(tests))


CHECK = checker()
READ = abstract(SLOTS,app("answer",*(app(x,"f","x") for x in SLOTS)))
GATE = abstract(["check","emit","bad",*SLOTS],
                app("check",*SLOTS,app("emit",*SLOTS),"bad"))
REPORT = abstract(["tag","tick","base",*SLOTS],
                  app("tag",*(app(x,"tick","base") for x in SLOTS)))


def terms():
    return {name:fmt(t).upper() for name,t in
            [("search",search_term(4)),("check",CHECK),("gate",GATE),("report",REPORT)]}


def inputs(family):
    family.rows(1)
    return tuple(numeral(getattr(family,x)) for x in RAW)


def query(family,limit,consumer):
    return app(search_term(limit),*inputs(family),consumer,"miss")


def search(family,limit=4,budget=2000000,*,checked=False):
    reader = READ
    if checked:
        reader = app(GATE,app(CHECK,*inputs(family)),app(REPORT,"answer","f","x"),"invalid")
    result,steps = reduce_both(query(family,limit,reader),budget)
    if result=="invalid":
        raise ValueError("independent SK checker rejected the candidate")
    if result=="miss":
        return None,steps
    values = {}
    for name in reversed(SLOTS):
        result,item = result
        values[name] = decode(item)
    assert result=="answer"
    return {k:values[k] for k in SLOTS},steps


def verify(family,cert):
    args = [numeral(cert[x]) for x in SLOTS]
    out,steps = reduce_both(app(CHECK,*inputs(family),*args,"yes","no"),2000000)
    assert out in ("yes","no")
    return out=="yes",steps


def direct(family,limit):
    # No decoding or external substitution between discovery and checking.
    continuation = abstract(SLOTS,app(CHECK,*inputs(family),*SLOTS,"yes","no"))
    return reduce_both(query(family,limit,continuation),2000000)


# The search result can be consumed directly as a proof transformer.
# z is the previous slack and e is the new premise's surplus over 1.
INIT = abstract(SLOTS,abstract("e",app(CELL,"b",mul("u","e"))))
transport = abstract("tz",app(CELL,add(mul("a","t"),"b"),
                               add(mul("h","z"),mul("v","e"))))
ADVANCE = abstract(SLOTS,abstract("pe",("p",transport)))
TRACE = abstract(SLOTS,abstract("ej",app("j",app(INIT,*SLOTS,"e"),app(ADVANCE,*SLOTS))))
BOUND = abstract(SLOTS,abstract("n",app("n",abstract("t",add(mul("a","t"),"b")),ZERO)))
HEIGHT = abstract(SLOTS,abstract("n",app(BOUND,*SLOTS,"n",numeral(2))))


def checked_call(family,consumer,*args,limit=4,budget=2000000):
    gate = app(GATE,app(CHECK,*inputs(family)),consumer,"invalid")
    return reduce_both(app(query(family,limit,gate),*args),budget)


def trace(family,slacks):
    """A Church fold of the remaining margins in their original order."""
    if not slacks:
        raise ValueError("positive chain length required")
    t = "z"
    for e in slacks[1:]:
        t = app("f",t,numeral(e))
    fold = abstract("zf",t)
    reader = abstract("tz",app("pair",app("t","f","x"),app("z","f","x")))
    out,cost = checked_call(family,TRACE,numeral(slacks[0]),fold,reader)
    (tag,bound),extra = out
    assert tag=="pair"
    return decode(bound),decode(extra),cost


# Independent symbolic replay, without coefficient grouping or basis evaluation.
# Each list of ranks says which remaining negative monomial cancels the next
# positive one. Both discovering this list and checking it use SK programs.
TIGHT = (("first*b","goal*b+1"),
         ("left*t+right*(a*t+b)","goal*t+goal*(a*t+b)+1"))


def render(law,family,cert):
    values = {**vars(family),**cert}

    def literal(match):
        name = match.group()
        if name in FORMAL:
            return name
        n = values[name]
        return "("+"+".join(["1"]*n)+")" if n else "0"

    return tuple(re.sub("[a-z]+",literal,side) for side in law)


def cancellations(family,cert):
    result = []
    for law in LAWS+TIGHT:
        left,right = render(law,family,cert)
        proof,_ = extract(left,right)
        assert proof is not None and check_match(left,right,proof)[0]
        result.append(proof)
    return result


# A positive integer index is represented by its induction eliminator.
# Tags denote abstract predicates. The checker only knows their logical types.
def succ(i):
    return ("*","next",i)


def fact(tag,i):
    return ("D",("*",tag,i))


def induction(tag):
    pred = lambda i:fact(tag,i)
    return pred("one"),all_of("j",arr(pred("j"),pred(succ("j"))))


TAGS = ("least","attained","formula")
INDEX = all_of("P",arr(("P","one"),all_of("j",arr(("P","j"),("P",succ("j")))),("P","n")))
GOALS = tuple(fact(tag,"n") for tag in TAGS)
JOIN = arr(*GOALS,"Z")
ASSUMPTIONS = tuple(f for tag in TAGS for f in induction(tag))
CLAIM = all_of("n",all_of("Z",arr(INDEX,*ASSUMPTIONS,JOIN,"Z")))


@cache
def induction_proof():
    # Instantiate the index at each predicate. Select premises by exact type,
    # allowing only application and specialization. No arithmetic axioms here.
    args = [var(str(i),t) for i,t in enumerate((INDEX,*ASSUMPTIONS,JOIN))]
    known = {context(x)[1]:x for x in args}
    for tag in TAGS:
        term = use(args[0],("i",fact(tag,"i")))
        while context(term)[1][0]=="->":
            term = apply(term,known[context(term)[1][1]])
        known[context(term)[1]] = term
    body = apply(args[-1],*(known[t] for t in GOALS))
    proof = close(args,body)
    return ("generalize","n",("generalize","Z",proof))


PROGRAMS = {"weight":BOUND,"height":HEIGHT,"slack_fold":TRACE}


def slot_numeral(key,value):
    # Reproduce the search spelling, not just the numeric value. A range
    # starting at zero constructs one as Next Zero rather than I.
    if key in POSITIVE:
        return numeral(value)
    term = ZERO
    for _ in range(value):
        term = NEXT,term
    return term


def bundle(family,limit=4):
    cert,steps = search(family,limit,checked=True)
    if not cert:
        return None
    programs = {}
    for name,t in PROGRAMS.items():
        # Ask the SK solver for a closed program, without passing the
        # externally decoded coefficients back into the computation.
        term,_ = checked_call(family,t,limit=limit)
        programs[name] = fmt(term).upper()
    return dict(inputs=vars(family),limit=limit,certificate=cert,programs=programs,
                cancellation_ranks=cancellations(family,cert),
                induction=fmt(check(induction_proof(),CLAIM)).upper(),
                checked_steps=steps)


def replay(data):
    family = Family(**data["inputs"])
    cert = data["certificate"]
    if set(cert)!=set(SLOTS) or any(type(x) is not int or x<0 for x in cert.values()):
        return False
    if not verify(family,cert)[0]:
        return False
    args = [slot_numeral(k,cert[k]) for k in SLOTS]
    programs = {name:fmt(reduce_both(app(t,*args))[0]).upper()
                for name,t in PROGRAMS.items()}
    if programs!=data["programs"]:
        return False
    ranks = data["cancellation_ranks"]
    if len(ranks)!=len(LAWS+TIGHT):
        return False
    for law,proof in zip(LAWS+TIGHT,ranks):
        if not check_match(*render(law,family,cert),proof)[0]:
            return False
    return data["induction"]==fmt(check(induction_proof(),CLAIM)).upper()


ORIGINAL = Family(3,2,0,3)
ARCHIVE = Path(__file__).with_suffix(".json")


def closed_formula(cert):
    # Presentation only. Keep the unsimplified invariant in the certificate.
    m,r,c,d = (cert[k] for k in "mrcd")
    if not c:
        return "n" if d==m else f"{d}*n/{m}"
    expr = ("" if c==1 else f"{c}*")+f"{r}^n"
    if d:
        expr += f"+{d}*n"
    expr += f"-{c}"
    return expr if m==1 else f"({expr})/{m}"


def report(family,limit):
    data = bundle(family,limit)
    if data is None:
        print("No certificate in this grammar at bound",limit)
        return
    assert replay(data)
    cert = data["certificate"]
    print("raw exponents",data["inputs"],"bound",limit)
    print("checked SK search",data["checked_steps"],"contractions")
    print("W(0) = 0, W(i+1) =",cert["a"],"* W(i) +",cert["b"])
    print("W(n) =",closed_formula(cert))
    print("minimum largest input = 2^("+closed_formula(cert)+")")
    print("slack weights",tuple(cert[k] for k in "uvh"))
    print("SK cancellation ranks",data["cancellation_ranks"])


def control(family,limit):
    """Slow independent check of this grammar, varying every slot.

    The two sides of each identity are affine in their formal inputs. These
    coefficient tests come directly from the three displayed identities.
    """
    g = family.goal
    for u,b,v,h,a,m,r,c,d in product(*(range(int(k in POSITIVE),limit+1) for k in SLOTS)):
        if (u*(family.first-g)==1 and b==u and v*(family.right-g)==1
                and h==v*(g-family.left) and a==h and b==v and m*a==r*m
                and m*b+c==r*c+d and r*d==d):
            yield dict(zip(SLOTS,(u,b,v,h,a,m,r,c,d)))


def audit(full):
    for n in range(1,10):
        assert ORIGINAL.rows(n)==hidden(n)
    saved = json.loads(ARCHIVE.read_text())
    assert saved==json.loads(json.dumps(bundle(ORIGINAL))) and replay(saved)
    cert = saved["certificate"]
    assert search(ORIGINAL)==(cert,6413)
    assert direct(ORIGINAL,4)==("yes",15842)
    assert saved["checked_steps"]==17113
    for name in SLOTS:
        changed = {**cert,name:cert[name]+1}
        assert not verify(ORIGINAL,changed)[0]
    # A matching script and the structural term are also part of the evidence.
    for i in range(len(saved["cancellation_ranks"])):
        broken = json.loads(json.dumps(saved))
        broken["cancellation_ranks"][i].pop()
        assert not replay(broken)
    assert not replay({**saved,"induction":"K"})
    assert not replay({**saved,"programs":{**saved["programs"],"height":"K"}})
    for name,code in saved["programs"].items():
        print("emitted",name,code.count("S")+code.count("K"),"leaves")
    proof = check(induction_proof(),CLAIM)
    args = ("baseL","stepL","baseA","stepA","baseF","stepF")
    expected = app("join",*(app("n",*args[i:i+2]) for i in range(0,6,2)))
    assert reduce_both(app(proof,"n",*args,"join"))[0]==expected
    try:
        search(ORIGINAL,budget=1)
    except BudgetExhausted:
        pass
    else:
        raise AssertionError("an exhausted budget is unknown")
    for n in range(1,4):
        out,steps = checked_call(ORIGINAL,HEIGHT,numeral(n),"f","x")
        assert decode(out)==2**(2**n-1)
        print("height from raw inputs",n,decode(out),steps)
    for slacks in [(0,),(0,0,0),(1,2,0),(0,0,0,0,0)]:
        b,z,cost = trace(ORIGINAL,slacks)
        w = 0
        for e in slacks:
            w = 2*w+1+e
        assert b==2**len(slacks)-1 and b+z==w
        print("slacks",slacks,b,z,cost)
    # A genuine bound miss followed by success. A different row may have
    # no solution of the requested form even at a higher bound.
    large = Family(6,5,0,6)
    assert search(large,4)[0] is None and search(large,5)[0]["r"]==5
    assert search(Family(3,2,0,4),4)[0] is None
    for f in [ORIGINAL,Family(3,2,1,3),Family(4,3,0,4)]:
        found = bundle(f)
        assert replay(found)
        print("control",f,closed_formula(found["certificate"]))
    if full:
        answers = list(control(ORIGINAL,4))
        assert answers[0]==cert
        print("all valid raw certificates in 512000 choices",len(answers))
        count = hits = 0
        for raw in product(range(4),repeat=4):
            f = Family(*raw)
            candidate,_ = search(f,2,checked=True)
            assert candidate==next(control(f,2),None)
            count += 1
            if candidate:
                hits += 1
                assert replay(bundle(f,2))
        print("family comparisons at bound two",count,hits)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--family",type=int,nargs=4,metavar=("FIRST","GOAL","LEFT","RIGHT"))
    parser.add_argument("--limit",type=int,default=4)
    parser.add_argument("--json",action="store_true")
    args = parser.parse_args()
    family = Family(*args.family) if args.family else ORIGINAL
    if args.json:
        print(json.dumps(bundle(family,args.limit),indent=2))
    else:
        report(family,args.limit)
        if args.full or (not args.family and args.limit==4):
            audit(args.full)
