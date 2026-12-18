"""Check a cancellation certificate as data, using a closed SK program."""
import ast
from functools import cache

from clock_bit import abstract, leaves
from natural_numbers import K, I, NEXT, app, numeral
from number_steps import ZERO
from sk_engine import reduce_both
from sk_polynomial import compile_pair, equal_monomial, sub

# Scott lists for the remaining monomials. A selector cannot consume an empty list.
FALSE = ZERO
NIL = K
CONS = abstract("utnc",app("c","u","t"))
SKIP = (K,I)
POP = abstract("tj",app("t",FALSE,"j"))
# Given a deletion program q, remove one position further down. The continuation
# receives the removed item and a list with exactly that occurrence missing.
NEXT_POP = abstract("qtj",app("t",FALSE,
    abstract("uh",app("q","h",
        abstract("vr",app("j","v",app(CONS,"u","r")))))))
FAIL = (K,(K,FALSE))
DONE = abstract("pn",app("p",app("n",K,FAIL),FAIL))
# Church list of positions, independent of the number of variables.
END = abstract("az","z")
PREPEND = abstract("htaz",app("a","h",app("t","a","z")))


@cache
def matcher(size, *, prefix=False):
    same = equal_monomial(size)
    keep_going = abstract("vw",app(same,"u","v",app("r","t","w"),FALSE))
    take = abstract("ut",app("i",NEXT_POP,POP,"n",keep_going))
    step = abstract("irpn",app("p",FALSE,take))
    done = (K,(K,K)) if prefix else DONE
    return abstract("ac",app("c",step,done,
                               app("a",CONS,SKIP,NIL),app("a",SKIP,CONS,NIL)))


@cache
def automatic(size):
    """Consume one equal negative per positive. The search is itself a pure SK term."""
    same = equal_monomial(size)
    restore = abstract("w",("j",app(CONS,"v","w")))
    advance = app("g","g","u","t",restore)
    looking = abstract("vt",app(same,"u","v",("j","t"),advance))
    loop = abstract("gunj",app("n",FALSE,looking))
    remove = abstract("urn",app(loop,loop,"u","n","r"))
    finished = abstract("n",app("n",K,FAIL))
    return abstract("a",app("a",remove,SKIP,finished,app("a",SKIP,CONS,NIL)))


@cache
def producer(size, *, witness=False):
    """Return a list of Church ranks, or optionally an unmatched monomial."""
    same = equal_monomial(size)
    just = abstract("cyn",("y","c"))
    restore = abstract("dw",app("j","d",app(CONS,"v","w")))
    advance = app("g","g","u","t",(NEXT,"i"),restore)
    looking = abstract("vt",app(same,"u","v",app("j","i","t"),advance))
    # A failed search leaves an unmatched positive u. On normal exhaustion
    # of positives, a nonempty negative list supplies the opposite witness.
    missing = abstract("yn",("n","u")) if witness else FALSE
    excess = abstract("utyn",("n","u")) if witness else FAIL
    loop = abstract("gunij",app("n",missing,looking))
    save = abstract("c",("h",app(PREPEND,"d","c")))
    accept = abstract("dw",app("r","w",save))
    step = abstract("urnh",app(loop,loop,"u","n",ZERO,accept))
    finished = abstract("nh",app("n",("h",END),excess))
    return abstract("a",app("a",step,SKIP,finished,app("a",SKIP,CONS,NIL),just))


@cache
def replay(size):
    return abstract("a",app(producer(size),"a",(matcher(size),"a"),FALSE))


def extract(left,right,budget=2000000):
    """Read a produced certificate through free constructor labels."""
    size,lhs,rhs = compile_pair(left,right)
    cell = abstract("it",app("cell",app("i","tick","zero"),"t"))
    read = abstract("c",app("c",cell,"end"))
    term = app(producer(size),sub(lhs,rhs),read,"absent")
    out,steps = reduce_both(term,budget)
    if out=="absent":
        return None,steps
    ranks = []
    while out!="end":
        (tag,x),out = out
        assert tag=="cell"
        i = 0
        while x!="zero":
            tag,x = x
            assert tag=="tick"
            i += 1
        ranks.append(i)
    return tuple(ranks),steps


def decide(left,right,budget=2000000,*,with_proof=False):
    size,lhs,rhs = compile_pair(left,right)
    run = replay if with_proof else automatic
    term = app(run(size),sub(lhs,rhs),"yes","no")
    result,steps = reduce_both(term,budget)
    assert result in ("yes","no")
    return result=="yes",steps


def encode(ranks):
    term = END
    for i in reversed(ranks):
        if type(i) is not int or i<0:
            raise ValueError("expected nonnegative integer ranks")
        term = app(PREPEND,numeral(i),term)
    return term


def check_match(left,right,ranks,budget=1000000):
    size,lhs,rhs = compile_pair(left,right)
    term = app(matcher(size),sub(lhs,rhs),encode(ranks),"yes","no")
    result,steps = reduce_both(term,budget)
    assert result in ("yes","no")
    return result=="yes",steps


def signed_words(side):
    """Independent host proposal. Preserve the exact left-to-right distribution."""
    def visit(node):
        if isinstance(node,ast.Name):
            return [(1,(node.id,))]
        if isinstance(node,ast.Constant) and type(node.value) is int and node.value in (0,1):
            return [(1,())] if node.value else []
        if isinstance(node,ast.BinOp):
            a,b = visit(node.left),visit(node.right)
            if isinstance(node.op,ast.Add):
                return a+b
            if isinstance(node.op,ast.Sub):
                return a+[(-i,u) for i,u in b]
            if isinstance(node.op,ast.Mult):
                return [(i*j,tuple(sorted(u+v))) for i,u in a for j,v in b]
        raise ValueError("unsupported expression")
    return visit(ast.parse(side,mode="eval").body)


def propose(left,right):
    """First equal entry still in the negative list, indexed from zero."""
    words = signed_words(left)+[(-i,u) for i,u in signed_words(right)]
    negatives = [u for i,u in words if i<0]
    ranks = []
    for i,u in words:
        if i>0:
            if u not in negatives:
                return None
            j = negatives.index(u)
            ranks.append(j)
            negatives.pop(j)
    return None if negatives else tuple(ranks)


def ranking_examples():
    from itertools import permutations, product
    from sk_engine import BudgetExhausted

    # Enumerate all legal rank lists even where there are several correct proofs.
    for n in range(5):
        for letters in product("xy",repeat=n):
            lhs = "+".join(letters) or "0"
            for rhs_letters in sorted(set(permutations(letters))):
                rhs = "+".join(rhs_letters) or "0"
                first = None
                for ranks in product(*[range(j) for j in range(n,0,-1)]):
                    pool = list(rhs_letters)
                    result = tuple(pool.pop(i) for i in ranks)==letters
                    assert check_match(lhs,rhs,ranks)[0]==result
                    if result and first is None:
                        first = ranks
                assert first is not None and first==propose(lhs,rhs)==extract(lhs,rhs)[0]
    for a,b,r in [("x","x",()),("0","0",(0,)),("0","x",()),
                  ("x","0",(0,)),("x","y",(0,)),("x","x",(1,)),
                  ("x+x","x+y",(0,0)),("x+y","x+y",(0,1))]:
        assert not check_match(a,b,r)[0]
    for r in ((-1,), (1.0,), (True,)):
        try:
            encode(r)
        except ValueError:
            continue
        raise AssertionError("invalid ranks")
    for f in (extract,decide,lambda a,b,budget:check_match(a,b,(0,),budget)):
        try:
            f("x","x",budget=1)
        except BudgetExhausted:
            continue
        raise AssertionError("missing unknown")


def demonstrations():
    from prime_rigidity import IDENTITIES
    from prime_elimination import discover,formula,show
    raw,_,target,compact = discover()
    examples = {"lesson":("(k+1)*(k-1)","k*k-1"),**IDENTITIES,
                "raw":formula(raw,"1"),"compact":formula(compact,show(target))}
    print("names, matcher, automatic, producer, composed")
    for size in range(1,7):
        print(size,*(leaves(f(size)) for f in (matcher,automatic,producer,replay)))
    print("name, pairs, inversions, proof size, check, decide, extract, replay")
    for name,(a,b) in examples.items():
        r = propose(a,b)
        observed,e = extract(a,b)
        assert r==observed and r is not None
        ok,c = check_match(a,b,r)
        direct,d = decide(a,b)
        combined,h = decide(a,b,with_proof=True)
        assert ok and direct and combined
        assert not check_match(a,b,r[:-1])[0]
        assert not check_match(a,b,r+(0,))[0]
        assert not check_match(a,b,(len(r),)+r[1:])[0]
        wrong = b+"+1"
        assert not check_match(a,wrong,r)[0]
        assert extract(a,wrong)[0] is None
        assert not decide(a,wrong)[0]
        assert not decide(a,wrong,with_proof=True)[0]
        print(name,len(r),sum(r),leaves(encode(r)),c,d,e,h,flush=True)


def compare(full=False):
    from sk_polynomial import cubic_samples, check_identity
    samples = cubic_samples()
    # Keep a small and deliberately mixed sample in the regular test suite.
    items = list(samples) if full else list(samples)[:52]
    stats = {key:[0]*8 for key in (False,True)}
    for i,a in enumerate(items):
        for b in items:
            truth = samples[a]==samples[b]
            baseline,old = check_identity(a,b)
            direct,d = decide(a,b)
            with_proof,h = decide(a,b,with_proof=True)
            r,e = extract(a,b)
            assert truth==baseline==direct==with_proof==(r is not None), (a,b)
            assert r==propose(a,b)
            ok,c = check_match(a,b,r if r is not None else ())
            assert ok==truth
            for j,x in enumerate((1,old,d,h,e,c,d<old,h<old)):
                stats[truth][j]+=x
        if full and (i+1)%100==0:
            print(i+1,len(items),stats,flush=True)
    print("valid, count, baseline, auto, composed, readback, supplied, auto wins, composed wins")
    for truth in (False,True):
        print(truth,*stats[truth])


if __name__=="__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cubic",action="store_true")
    options = parser.parse_args()
    ranking_examples()
    demonstrations()
    compare(options.cubic)
