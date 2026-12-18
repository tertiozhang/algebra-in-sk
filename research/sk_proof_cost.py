"""Length and checking cost of different proofs of the same polynomial equation."""
import argparse
from itertools import product
from math import factorial

from clock_bit import leaves
from natural_numbers import K, S, app, numeral
from sk_matching import (END, NEXT_POP, POP, PREPEND, compile_pair, encode,
                         matcher, propose, signed_words, sub)
from sk_engine import reduce_both

SHORT_ZERO = S,K


def head_replay(t,expected):
    """Contract by the original one-step rules up to a free head. Keep arguments."""
    from analyze import next_sk

    def spine(term):
        args = []
        while isinstance(term,tuple):
            term,z = term
            args.append(z)
        return term,*reversed(args)

    for _ in range(expected):
        assert spine(t)[0] in (S,K)
        t = next(next_sk(t))
    head,*args = spine(t)
    assert head not in (S,K)
    return head,*args


def local_costs():
    """Open reductions for the constants. Every symbol other than s,k is free."""
    from natural_numbers import NEXT
    from sk_matching import FALSE, CONS

    assert leaves(PREPEND)==20 and leaves(END)==4 and leaves(NEXT)==5
    assert head_replay(app(numeral(0),"f","z"),3)==("z",)
    assert head_replay(app(SHORT_ZERO,"f","z"),2)==("z",)
    assert head_replay(app(numeral(1),"f","z"),2)==("f","z")
    assert head_replay(app(NEXT,"m","f","z"),5)==("f",app("m","f","z"))
    assert head_replay(app(PREPEND,"i","t","f","z"),18)==(
        "f",app(K,"i","f"),app("t","f","z"))

    for size in range(1,7):
        head,step,_,_,_ = head_replay(app(matcher(size),"a","c"),11)
        assert head=="c"
        head,_,take = head_replay(app(step,"i","r","p","n"),15)
        assert head=="p"
        head,f,b,n,_ = head_replay(app(take,"u","t"),39)
        assert (head,f,b,n)==("i",app(K,NEXT_POP,"i"),app(K,POP,"i"),"n")

    fail = app(K,FALSE,"l")
    assert head_replay(app(POP,"l","j"),3)==("l",fail,"j")
    tag,other,h = head_replay(app(NEXT_POP,"q","l","j"),12)
    assert (tag,other)==("l",fail)
    tag,tail,g = head_replay(app(h,"u","t"),17)
    assert (tag,tail)==("q","t")
    tag,hit,rest = head_replay(app(g,"v","w"),24)
    assert (tag,hit)==("j","v")
    cell = ("b",app(K,"u","b"),app(K,K,"u","w","b"))
    assert head_replay(app(rest,"a","b"),24)==cell
    assert head_replay(app(CONS,"u","w","a","b"),20)==cell
    assert head_replay(cell[1],1)==("u",)
    assert head_replay(cell[2],2)==("w",)


def signature(ranks):
    return sum(ranks),sum(x>0 for x in ranks)


def cost_delta(size,inv,nonzero,short):
    return (85+size)*inv-(5 if short else 6)*nonzero


def length(n,inv,nonzero,short):
    return 4+(22 if short else 24)*n+5*inv-(4 if short else 6)*nonzero


def program(a,b):
    size,lhs,rhs = compile_pair(a,b)
    return size, (matcher(size),sub(lhs,rhs))


def proof(ranks,short):
    if not short:
        return encode(ranks)
    term = END
    for i in reversed(ranks):
        term = app(PREPEND,numeral(i) if i else SHORT_ZERO,term)
    return term


def measure(t,ranks,short):
    certificate = proof(ranks,short)
    out,steps = reduce_both(app(t,certificate,"yes","no"))
    assert out=="yes"
    return leaves(certificate), steps


def run(n,mixed=False):
    pieces = ("x*y","(y*x)*1","(1*x)*y","x*(y*1)","(x*y)+0") if mixed else ("x",)
    a = "+".join(pieces[i%len(pieces)] for i in range(n))
    b = "+".join(pieces[-1-i%len(pieces)] for i in range(n))
    size,t = program(a,b)
    greedy = propose(a,b)
    assert greedy==(0,)*n
    base = measure(t,greedy,False)[1]
    minima = [[10**9,None,0],[10**9,None,0]]
    count = 0
    for r in product(*(range(j) for j in range(n,0,-1))):
        inv,nz = signature(r)
        for short in (False,True):
            l,c = measure(t,r,short)
            assert l==length(n,inv,nz,short)
            assert c==base-short*n+cost_delta(size,inv,nz,short), (r,short,c,base)
            if l<minima[short][0]:
                minima[short] = [l,r,1]
            elif l==minima[short][0]:
                minima[short][2]+=1
        count += 1
        if count%200000==0:
            print(count,n,mixed,flush=True)
    assert count==factorial(n)
    assert minima[0][1:]==[(1,)*(n-1)+(0,),1]
    assert minima[1][1:]==[greedy,1]
    print(n,"mixed" if mixed else "plain",count,"permutations",
          "baseline",base,"shortest",minima,flush=True)


def frontier(pos,neg):
    """Return the fastest proof and positions allowing a one-leaf saving."""
    pool = list(neg)
    ranks,flips = [],[]
    for i,u in enumerate(pos):
        if pool[:2]==[u,u]:
            flips.append(i)
        j = pool.index(u)
        ranks.append(j)
        pool.pop(j)
    if pool:
        raise ValueError("unbalanced lists")
    return tuple(ranks),tuple(flips)


def all_ranks(pos,neg):
    if not pos:
        assert not neg
        yield ()
    else:
        for i,u in enumerate(neg):
            if u==pos[0]:
                for tail in all_ranks(pos[1:],neg[:i]+neg[i+1:]):
                    yield (i,)+tail


def compare_frontier(a,b):
    words = signed_words(a)+[(-i,u) for i,u in signed_words(b)]
    pos = tuple(u for i,u in words if i>0)
    neg = tuple(u for i,u in words if i<0)
    first,flips = frontier(pos,neg)
    n = len(first)
    size,t = program(a,b)
    data = [{},{}]
    offset = measure(t,first,False)[1]-cost_delta(size,*signature(first),False)
    for r in all_ranks(pos,neg):
        inv,nz = signature(r)
        for short in (False,True):
            point = measure(t,r,short)
            expected = (length(n,inv,nz,short),
                        offset-short*n+cost_delta(size,inv,nz,short))
            assert point==expected,(a,b,r,point,expected)
            data[short][r] = point
    for short,results in enumerate(data):
        # Compute the full nondominated set, keeping ties.
        efficient = set()
        minimum = float("inf")
        for point,r in sorted((v,k) for k,v in results.items()):
            if point[1]<minimum:
                minimum = point[1]
                efficient.add(point)
        found = {r for r,v in results.items() if v in efficient}
        predicted = set()
        choices = () if short else flips
        for bits in product((0,1),repeat=len(choices)):
            candidate = list(first)
            for i,bit in zip(choices,bits):
                candidate[i] = bit
            predicted.add(tuple(candidate))
        assert found==predicted,(a,b,found,predicted)
    return len(data[0]),len(flips),data[0][first],data[1][first]


def applications():
    from prime_elimination import discover,formula,show
    from prime_rigidity import IDENTITIES
    raw,_,target,compact = discover()
    samples = {**IDENTITIES,"raw":formula(raw,"1"),"compact":formula(compact,show(target))}
    for name,(a,b) in samples.items():
        print(name,*compare_frontier(a,b),flush=True)


def words_audit(n):
    from itertools import permutations
    # Distinct syntax for the same monomial, including factors and empty pieces.
    def expression(word,offset):
        formats = ("{}","(1*{})","({}*1)","(0+{})","(({}+0)*1)")
        return "+".join(formats[(i+offset)%5].format(v) for i,v in enumerate(word))

    walked = cases = proofs = 0
    for minus in product("xyz",repeat=n):
        b = expression(minus,1)
        for plus in sorted(set(permutations(minus))):
            cases += 1
            proofs += compare_frontier(expression(plus,0),b)[0]
        walked += 1
        if walked%100==0:
            print(walked,cases,proofs,flush=True)
    assert proofs==factorial(n)*3**n
    print(n,"slots,",cases,"identities,",proofs,"rank lists, each encoded twice")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--copies",type=int,default=5)
    parser.add_argument("--mixed",action="store_true")
    parser.add_argument("--words",type=int,choices=range(1,7))
    args = parser.parse_args()
    if not 1<=args.copies<=10:
        parser.error("choose 1 to 10 copies")
    local_costs()
    if args.words:
        words_audit(args.words)
    else:
        run(args.copies,args.mixed)
        if args.copies==5 and not args.mixed:
            words_audit(3)
            applications()
