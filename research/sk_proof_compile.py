"""Compile rank lists into closed SK programs. Check compressed proofs unchanged."""
import argparse
from dataclasses import dataclass
from functools import cache
from itertools import product

from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, S, app
from sk_engine import reduce_both
from sk_matching import END, encode, propose, signed_words
from sk_proof_cost import SHORT_ZERO, frontier, program


@dataclass(frozen=True)
class Plan:
    term: object
    size: int
    work: int


def best(plans):
    """All nondominated scores, one representative per score, shortest first."""
    by_size = {}
    for plan in plans:
        if plan.size not in by_size or plan.work<by_size[plan.size].work:
            by_size[plan.size] = plan
    out = []
    for size in sorted(by_size):
        if not out or by_size[size].work<out[-1].work:
            out.append(by_size[size])
    return tuple(out)


def numeric(n,t):
    expected = "zero"
    for _ in range(n):
        expected = ("tick",expected)
    out,cost = reduce_both(app(t,"tick","zero"))
    assert out==expected
    return Plan(t,leaves(t),cost)


@cache
def numerals(n):
    """A finite dictionary. Power arguments use already retained spellings."""
    if n==0:
        return (numeric(0,SHORT_ZERO),)
    if n==1:
        return (numeric(1,I),)
    trials = [(NEXT,x.term) for x in numerals(n-1)]
    for i in range(2,n):
        if n%i==0:
            for x,y in product(numerals(i),numerals(n//i)):
                trials.append(app(B,x.term,y.term))
        j = 2
        while i**j<n:
            j += 1
        if i**j==n:
            for x,y in product(numerals(i),numerals(j)):
                trials.append((y.term,x.term))
    return best(numeric(n,t) for t in trials)


def one(x):
    return Plan(app(S,I,(K,x.term)),x.size+5,x.work+4)


def join(u,v):
    return Plan(app(S,app(S,(K,B),u.term),v.term),
                u.size+v.size+7,u.work+v.work+7)


def repeat(n,m,u):
    return Plan(app(S,(K,m.term),u.term),m.size+u.size+2,
                m.work+n*u.work+2)


def compile_list(ranks):
    """Pareto dynamic programming on contiguous subwords of this one proof."""
    @cache
    def segment(word):
        if not word:
            return (Plan(END,4,3),)
        if len(word)==1:
            return tuple(one(x) for x in numerals(word[0]))
        trials = []
        for k in range(1,len(word)):
            block = word[:k]
            for u,v in product(segment(block),segment(word[k:])):
                trials.append(join(u,v))
            n,r = divmod(len(word),k)
            if not r and block*n==word:
                for m,u in product(numerals(n),segment(block)):
                    trials.append(repeat(n,m,u))
        return best(trials)
    return segment(tuple(ranks))


READ = abstract("it",app("cell",app("i","tick","zero"),"t"))


def read(term,ranks):
    out,steps = reduce_both(app(term,READ,"end"))
    for rank in ranks:
        (tag,u),out = out
        assert tag=="cell"
        for _ in range(rank):
            tag,u = u
            assert tag=="tick"
        assert u=="zero"
    assert out=="end"
    # The compiled observer delays the free tick under one K for each use.
    return steps-7*len(ranks)-sum(ranks)


def audit_ranks(t,ranks):
    raw = encode(ranks)
    old = read(raw,ranks)
    assert old==19*len(ranks)+3+sum(5*i-3 if i else 3 for i in ranks)
    ok,base = reduce_both(app(t,raw,"yes","no"))
    assert ok=="yes"
    results = []
    for plan in compile_list(ranks):
        assert leaves(plan.term)==plan.size
        assert read(plan.term,ranks)==plan.work
        answer,steps = reduce_both(app(t,plan.term,"yes","no"))
        assert answer=="yes" and steps==base-old+plan.work
        results.append((plan.size,steps))
    return (leaves(raw),base),results


def audit():
    from prime_elimination import discover,formula,show
    from prime_rigidity import IDENTITIES
    raw,_,target,compact = discover()
    samples = {**IDENTITIES,"raw":formula(raw,"1"),"compact":formula(compact,show(target))}
    for name,(a,b) in samples.items():
        _,t = program(a,b)
        print(name,*audit_ranks(t,propose(a,b)),flush=True)
    for n in (0,1,2,4,8,16,32,64):
        side = "+".join(["x"]*n) or "0"
        _,t = program(side,side)
        print(n,*audit_ranks(t,(0,)*n),flush=True)


def all_proofs(a,b,*,replay_all=False):
    from sk_proof_cost import all_ranks
    words = signed_words(a)+[(-i,u) for i,u in signed_words(b)]
    pos = tuple(u for i,u in words if i>0)
    neg = tuple(u for i,u in words if i<0)
    size,t = program(a,b)
    greedy,_ = frontier(pos,neg)
    old,usual = audit_ranks(t,greedy)
    from sk_proof_cost import signature
    offset = old[1]-19*len(pos)-3-sum(5*i-3 if i else 3 for i in greedy)
    offset -= (80+size)*signature(greedy)[0]
    count = tried = 0
    by_size = {}
    for r in all_ranks(pos,neg):
        count += 1
        for plan in compile_list(r):
            tried += 1
            steps = offset+(80+size)*sum(r)+plan.work
            if replay_all:
                assert read(plan.term,r)==plan.work
                assert reduce_both(app(t,plan.term,"yes","no"))==("yes",steps)
            if plan.size not in by_size or steps<by_size[plan.size][0]:
                by_size[plan.size] = steps,r,plan
    out = []
    for length in sorted(by_size):
        steps,r,plan = by_size[length]
        if not out or out[-1][1]>steps:
            assert read(plan.term,r)==plan.work and leaves(plan.term)==length
            assert reduce_both(app(t,plan.term,"yes","no"))==("yes",steps)
            out.append((length,steps,r))
    print("proofs",count,"trials",tried,"frontier",len(out),
          "greedy shortest",usual[0],"best size",out[0],"best time",out[-1],flush=True)
    return out


def full_audit(full=False):
    examples = all_proofs("x+x+y+x","x+y+x+x",replay_all=True)
    assert examples[0]==(42,2238,(2,0,0,0))
    assert examples[-1]==(50,2151,(0,1,0,0))
    if full:
        from prime_elimination import discover,formula,show
        raw,_,target,compact = discover()
        for args in ((raw,"1"),(compact,show(target))):
            all_proofs(*formula(*args),replay_all=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all-proofs",action="store_true")
    args = parser.parse_args()
    audit()
    full_audit(args.all_proofs)
