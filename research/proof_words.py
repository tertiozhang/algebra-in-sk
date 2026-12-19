"""Let the same SK network return a path or a forest of inequality proofs."""
import argparse
from collections import Counter
from functools import reduce
from itertools import combinations, combinations_with_replacement, product

from analyze import fmt
from clock_bit import abstract
from euclid import decode
from natural_numbers import K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import ZERO
from prime_monomials import CELL, TAIL, evaluate, solve
from sk_engine import BudgetExhausted, reduce_both


# A proof is a Church word of rule indices. Read it as a natural number
# by supplying the same action at every index, or as a script by keeping them.
CONS = abstract("rpaz",app("a","r",app("p","a","z")))
CAT = abstract("pqaz",app("p","a",app("q","a","z")))
SIZE = abstract("pf",("p",(K,"f")))
BEST = abstract("pq",choose(V6,(SIZE,"p"),(SIZE,"q"),"q","p","p"))
branch = abstract("npyt",choose(V6,(SIZE,"p"),"n","t","t",("y","p")))
# y consumes a walk, j consumes the complete vector of lower bounds.
DECIDE = abstract("nudgyj",app(branch,"n",("g",app("n",("u",BEST),"d")),
                                 "y",("j",app("n",("u",CAT),(K,ZERO)))))
READ = abstract("p",app("p",abstract("rz",app("cell",app("r","f","x"),"z")),"end"))


def labels(n,rules):
    if type(n) is not int or n<1:
        raise ValueError("positive vertex count required")
    groups = [[] for _ in range(n)]
    for i,(v,parents) in enumerate(rules):
        if any(type(x) is not int or not 0<=x<n for x in (v,*parents)):
            raise ValueError("bad vertex")
        groups[v].append((i,parents))
    return groups


def combine(op,terms):
    return reduce(lambda p,q:app(op,p,q),terms)


def circuit(n,rules):
    """Compile only wiring. Inputs may have cycles, ties and repeated tails."""
    groups = labels(n,rules)
    names = [f"v{i}" for i in range(n)]
    at = [abstract(names,key) for key in names]
    old = [("o",i) for i in at]
    # Only heads can contribute a row. A vertex without rules has no
    # marker in either mode and cannot extend a path or a bound.
    rounds = sum(bool(group) for group in groups)
    seed = [app(CONS,numeral(len(rules)+i),ZERO) if groups[i] else ZERO
            for i in range(n)]
    out = []
    for v,group in enumerate(groups):
        options = []
        for i,parents in group:
            rest = combine("b",[old[j] for j in parents]) if parents else ZERO
            options.append(app(CONS,numeral(i),rest))
        out.append(combine(BEST,options) if options else old[v])
    update = abstract("boi",app("i",*out))
    start = abstract("i",app("i",*seed))
    gather = abstract("o",combine(BEST,old))
    return app(DECIDE,numeral(rounds),update,start,gather),at


def readout(at):
    cycle = abstract("p",("walk",(READ,"p")))
    forest = abstract("o",app("forest",*((READ,("o",i)) for i in at)))
    return cycle,forest


def word(t):
    xs = []
    while t!="end":
        (tag,i),t = t
        assert tag=="cell"
        xs.append(decode(i))
    return tuple(xs)


def run(n,rules,budget=2000000):
    term,at = circuit(n,rules)
    t,steps = reduce_both(app(term,*readout(at)),budget)
    if t[0]=="walk":
        return "walk",word(t[1]),steps
    paths = []
    for _ in at:
        t,p = t
        paths.append(word(p))
    assert t=="forest"
    return "forest",tuple(reversed(paths)),steps


A,B,C,D,E = (0,()),(1,(0,0)),(2,(0,1)),(2,(1,1)),(0,(2,))
EXAMPLES = ((A,B,C),(A,B,C,D),(A,B,C,D,E))


def terms():
    # Close the output constructors too. The browser supplies six free tags.
    programs = []
    for rules in EXAMPLES:
        t,at = circuit(3,rules)
        t = abstract(["walk","forest","cell","end","f","x"],app(t,*readout(at)))
        programs.append(fmt(t).upper())
    return programs


def differences(n,rules):
    labels(n,rules)
    return tuple(tuple(int(i==v)-parents.count(i) for i in range(n))
                 for v,parents in rules)


def check(n,rules,kind,proof):
    """Replay by summing exponent rows, without executing the network."""
    rows = differences(n,rules)
    m = len(rules)

    def total(script):
        if any(type(i) is not int or not 0<=i<m for i in script):
            raise ValueError("bad row")
        return tuple(sum(rows[i][j] for i in script) for j in range(n))

    if kind=="walk":
        heads = {v for v,_ in rules}
        if len(proof)!=len(heads)+1 or any(type(i) is not int or not 0<=i<m+n for i in proof):
            raise ValueError("bad walk length or label")
        seen = {}
        for j,i in enumerate(proof):
            v = rules[i][0] if i<m else i-m
            if v not in heads:
                raise ValueError("marker without a rule")
            if j and (proof[j-1]>=m or v not in rules[proof[j-1]][1]):
                raise ValueError("broken walk")
            if v in seen:
                cycle = proof[seen[v]:j]
                if max(total(cycle))>0:
                    raise ValueError("cycle fails to cancel")
                return cycle
            seen[v] = j
        raise ValueError("no repetition")
    if kind!="forest" or len(proof)!=n:
        raise ValueError("need one bound per input")
    w = tuple(map(len,proof))
    for v,script in enumerate(proof):
        if any(c>int(i==v) for i,c in enumerate(total(script))):
            raise ValueError("invalid lower bound")
    if any(sum(a*b for a,b in zip(row,w))<1 for row in rows):
        raise ValueError("unattainable bounds")
    return w


def lookup(items):
    # Each valid Church index selects a suffix and then its head.
    table = ZERO
    for value in reversed(items):
        table = app(CELL,value,table)
    return abstract("r",app("r",TAIL,table,K))


def valid_indices(word,m):
    step = abstract("rt",choose(V6,"r",numeral(m),"t",ZERO,ZERO))
    return app(word,step,K)


def mass(p,weights):
    table = lookup([numeral(x) for x in weights])
    return abstract("f",app(p,abstract("r",app(table,"r","f"))))


def guards(tests):
    out = K
    for test in reversed(tests):
        out = app(test,out,ZERO)
    return out


def validators(n,rules,at):
    """Independent SK consumers for a path and for a vector of words.

    All letters are Church naturals. No parsing of a proof tree is required.
    """
    m = len(rules)
    heads = {v for v,_ in rules}
    rows = differences(n,rules)
    # Read right to left. The suffix reports a vertex, blank or rejected.
    # Only a marker for a head can start the walk at its right end.
    names = [f"state{i}" for i in range(n+2)]
    states = [abstract(names,k) for k in names]
    bad,blank = states[-2:]
    moves = []
    for v,parents in rules:
        args = [states[v] if i in parents else bad for i in range(n)]
        moves.append(abstract("t",app("t",*args,bad,bad)))
    for v in range(n):
        init = states[v] if v in heads else bad
        moves.append(abstract("t",app("t",*([bad]*(n+1)),init)))
    path = abstract("p",guards([
        valid_indices("p",m+n),
        choose(V6,(SIZE,"p"),numeral(len(heads)),ZERO,ZERO,K),
        app("p",lookup(moves),blank,*([K]*n),ZERO,ZERO)]))

    # For each vertex, check the signed coefficient of every input in
    # the sum of its proof rows. Then substitute all lengths in every rule.
    tests = []
    for v,q in enumerate(at):
        p = ("o",q)
        tests.append(valid_indices(p,m))
        for j in range(n):
            pos = mass(p,[max(0,row[j]) for row in rows])
            neg = mass(p,[max(0,-row[j]) for row in rows])
            rhs = (NEXT,neg) if j==v else neg
            tests.append(choose(V6,pos,rhs,K,K,ZERO))
    w = [(SIZE,("o",i)) for i in at]
    for v,parents in rules:
        total = combine(PLUS,[w[j] for j in parents]) if parents else ZERO
        tests.append(choose(V6,total,w[v],K,ZERO,ZERO))
    return path,abstract("o",guards(tests))


def direct(n,rules):
    program,at = circuit(n,rules)
    return reduce_both(app(program,*validators(n,rules,at),"yes","no"),5000000)


def quoted(script):
    word = ZERO
    for r in reversed(script):
        word = app(CONS,numeral(r),word)
    return word


def validate_examples():
    for rules in EXAMPLES:
        answer,cost = direct(3,rules)
        assert answer=="yes"
        print("search and SK check",len(rules),cost)
    _,at = circuit(3,EXAMPLES[1])
    _,forest = validators(3,EXAMPLES[1],at)
    path,_ = validators(3,EXAMPLES[2],at)
    for p in [(4,1,4,7),(4,2,5),(4,2,4,9),(4,2,4,2)]:
        assert reduce_both(app(path,quoted(p),"yes","no"))[0]=="no"
    for last in [(2,0,1,0,0),(3,1,0,0,1,0,2),(3,1,0,0,1,0,4)]:
        words = map(quoted,[(0,),(1,0,0),last])
        fake = abstract("i",app("i",*words))
        assert reduce_both(app(forest,fake,"yes","no"))[0]=="no"


def weighted(n,rules,v,weights):
    """Interpret each label as an increment. Only called on the forest side."""
    assert len(weights)==len(rules)
    term,at = circuit(n,rules)
    consume = abstract("o",app(mass(("o",at[v]),weights),"f","x"))
    result,_ = reduce_both(app(term,(K,"invalid"),consume),2000000)
    assert result!="invalid"
    return decode(result)


def control(n,rules):
    """Independent bounded brute force on multiplicities, only for tiny inputs."""
    # At most two parents per rule, so the largest finite bound is <= 2**n-1.
    assert all(len(parents)<=2 for _,parents in rules)
    ok = [w for w in product(range(2**n),repeat=n)
          if all(w[v]>sum(w[j] for j in parents) for v,parents in rules)]
    if not ok:
        return None
    ans = tuple(map(min,zip(*ok)))
    assert ans in ok
    return ans


def compare(n,rules,lp=False):
    kind,p,_ = run(n,rules)
    result = check(n,rules,kind,p)
    w = control(n,rules)
    assert (kind=="walk")==(w is None)
    goal = (2,)*n
    rows = tuple(tuple(2+i for i in diff) for diff in differences(n,rules))
    if w is not None:
        assert result==w
        xs = tuple(2**i for i in w)
        target = evaluate(goal,xs)
        assert all(evaluate(row,xs)%(2*target)==0 for row in rows)
    if lp and rows:
        assert (solve(rows,goal).pointwise==1)==(w is None)
    return kind


def grid(n,limit):
    options = [(v,p) for v in range(n) for k in range(3)
               for p in combinations_with_replacement(range(n),k)]
    counts = Counter()
    for k in range(limit+1):
        for rules in combinations(options,k):
            counts[compare(n,rules)] += 1
            assert direct(n,rules)[0]=="yes"
    return dict(counts)


def audit(full=False):
    validate_examples()
    expected = ((1,3,5),(1,3,7),(4,2))
    for rules,want in zip(EXAMPLES,expected):
        kind,p,cost = run(3,rules)
        assert check(3,rules,kind,p)==want
        assert compare(3,rules,True)==kind
        print(kind,p,want,cost)
    assert weighted(3,EXAMPLES[1],2,(1,1,1,1))==7
    assert weighted(3,EXAMPLES[1],2,(1,2,5,0))==8
    for i,value in enumerate((4,2,0,1)):
        assert weighted(3,EXAMPLES[1],2,tuple(int(i==j) for j in range(4)))==value
    # Pruning to distinct heads resolves the former three-round timeout.
    sparse = ((0,()),(0,(0,0)),(0,(0,1)))
    assert run(3,sparse)==("walk",(1,3),10676)
    # Three equal branches, a vertex without any incoming requirement,
    # a tie and a change of input order are legal beyond the small grid.
    for rules,w in [(((2,(0,0,0)),A),(1,0,4)),(((2,(1,1)),),(0,0,1)),
                    ((C,A,B,C),(1,3,5))]:
        kind,p,_ = run(3,rules)
        assert kind=="forest" and check(3,rules,kind,p)==w
        assert direct(3,rules)[0]=="yes"
    for n in range(1,6):
        rules = [(0,())]+[(i,(i-1,i-1)) for i in range(1,n)]
        kind,p,_ = run(n,rules)
        assert check(n,rules,kind,p)==tuple(2**i-1 for i in range(1,n+1))
    for kind,p in [("walk",(4,1,4,7)),("forest",((0,),(1,0,0),(2,0,1,0,0))),
                   ("forest",((0,),(1,0,0),(3,1,0,0,1,0,2)))]:
        try:
            check(3,EXAMPLES[2 if kind=="walk" else 1],kind,p)
        except ValueError:
            continue
        raise AssertionError("accepted bad evidence")
    try:
        run(3,EXAMPLES[0],1)
    except BudgetExhausted:
        pass
    else:
        raise AssertionError("exhaustion must not return a verdict")
    two = grid(2,3)
    assert two=={"forest":26,"walk":273}
    print("two inputs",two)
    if full:
        three = grid(3,3)
        assert three=={"forest":593,"walk":3933}
        print("three inputs",three)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    audit(parser.parse_args().full)
