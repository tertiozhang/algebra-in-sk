"""Compile the first 2n-2 entries of an EGZ problem into a unary SK program."""
from itertools import combinations_with_replacement, product
from math import isqrt, prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, PLUS, app, numeral
from number_division import DIV
from number_steps import ZERO
from partitions import CONS, NIL, convert
from rational_paths import PAIR

# Each stage accepts a continuation, a value and a list builder for its positions.
TAIL = abstract("t", ("t",ZERO))
TAKE = abstract("cuqwz", app("z",app(PLUS,"c","q"),app(B,"u","w")))
FIXED = abstract("cuzxw", app("z","c","u"))
PICK = abstract("tzwqr", app("r",TAIL,"t",K,"q","w","z"))
GATE = abstract("ptzxw", app(DIV,"x","p",app(PICK,"t","z","w")))
OUT = abstract("aw", app(CONS,"a",("w",NIL)))


def prime(n,items):
    """Each item is (mean, tuple of original positions), with equal block sizes."""
    row = sorted(items,key=lambda z:z[0]%n)
    for i in range(n-1):
        if row[i][0]%n==row[i+n-1][0]%n:
            group = row[i:i+n]
            return (sum(x for x,_ in group)//n, sum((w for _,w in group),()))
    table = {0:(0,())}
    for i in range(n-1):
        following = {}
        for x,w in (row[i],row[i+n-1]):
            for a,u in table.values():
                following.setdefault((a+x)%n,(a+x,u+w))
        assert len(following)>=min(n,len(table)+1)
        table = following
    # Store one answer for each residue of the unseen input.
    return [((table[-r%n][0]+r)//n,table[-r%n][1]) for r in range(n)]


def run(plan,x,w):
    for stage in plan:
        if isinstance(stage,tuple):
            x,w = stage
        else:
            q,r = divmod(x,len(stage))
            c,u = stage[r]
            x,w = q+c,u+w
    return x,w


def factors(n):
    assert n>=1
    while n>1:
        p = next((d for d in range(2,isqrt(n)+1) if n%d==0),n)
        yield p
        n //= p


def plan_for(n,items,order):
    assert len(items)==2*n-2
    if n==1:
        return []
    p = order[0]
    if p==n:
        return [prime(p,items)]
    # Save 2m-2 disjoint p-blocks, leaving exactly the prefix of the live block.
    m = n//p
    blocks = []
    for _ in range(2*m-2):
        stage = prime(p,items[:2*p-2])
        block = run([stage],*items[2*p-2])
        used = set(block[1])
        items = [item for item in items if item[1][0] not in used]
        blocks.append(block)
    return [prime(p,items)] + plan_for(m,blocks,order[1:])


def compile_prefix(n,prefix,descending=True):
    order = sorted(factors(n),reverse=descending)
    return plan_for(n,[(x,(i,)) for i,x in enumerate(prefix,1)],order)


def builder(w):
    t = I
    for i in reversed(w):
        t = app(B,(CONS,numeral(i)),t)
    return t


def layer(stage):
    if isinstance(stage,tuple):
        c,u = stage
        return app(FIXED,numeral(c),builder(u))
    t = I
    for c,u in reversed(stage):
        t = app(PAIR,app(TAKE,numeral(c),builder(u)),t)
    return app(GATE,numeral(len(stage)),t)


def program(plan):
    if not plan:
        return I
    term = layer(plan[-1])
    for stage in reversed(plan[:-1]):
        term = app(B,layer(stage),term)
    return term


def observe(term,x,i):
    return convert(app(term,OUT,numeral(x),builder((i,))))


def check(n,prefix,plan,x):
    a,w = run(plan,x,(2*n-1,))
    xs = (*prefix,x)
    assert len(w)==len(set(w))==n and all(1<=i<2*n for i in w)
    assert sum(xs[i-1] for i in w)==a*n
    return (a,*w)


def address(plan,path):
    """Invert the live quotient updates, keeping just the input residue."""
    y = 0
    for table,r in reversed(list(zip(plan,path,strict=True))):
        y = len(table)*(y-table[r][0])+r
    return y%prod(map(len,plan))


def slots(plan):
    return sum(len(u) for stage in plan for _,u in
               ([stage] if isinstance(stage,tuple) else stage))


def audit():
    count = live = queries = 0
    for n in range(1,7):
        for prefix in combinations_with_replacement(range(n),2*n-2):
            plan = compile_prefix(n,prefix)
            count += 1
            answers = [check(n,prefix,plan,x) for x in range(n)]
            queries += n
            if any(isinstance(s,tuple) for s in plan):
                assert len(set(answers))==1 and 2*n-1 not in answers[0][1:]
                continue
            live += 1
            assert len({frozenset(a[1:]) for a in answers})==n
            assert all(2*n-1 in a[1:] for a in answers)
            paths = product(*(range(len(s)) for s in plan))
            for path in paths:
                x = address(plan,path)
                for stage,r in zip(plan,path):
                    assert x%len(stage)==r
                    x = x//len(stage)+stage[r][0]
    print("sorted prefixes, live plans, queries:",count,live,queries)
    # A nonzero difference need not generate all residues modulo four.
    assert {sum(w)%4 for w in product((0,2),repeat=3)}=={0,2}
    for n in range(2,101):
        prefix = (0,)*(n-1)+(1,)*(n-1)
        fast,slow = (compile_prefix(n,prefix,b) for b in (True,False))
        for plan in (fast,slow):
            size = 1
            cost = 0
            for s in plan:
                assert isinstance(s,list)
                cost += size*len(s)*(len(s)-1)
                size *= len(s)
            assert size==n and slots(plan)==cost
            for x in range(n):
                check(n,prefix,plan,x)
        assert slots(fast)<=slots(slow)
        if n & (n-1)==0:
            assert slots(fast)==2*n-2
    print("two orders on 99 tight families, all residues")


EXAMPLES = (
    (3,(0,1,2,3),True),
    (4,(0,0,0,1,1,1),True),
    (4,(0,0,0,2,2,2),True),
    (6,(0,)*5+(1,)*5,True),
    (6,(0,)*5+(1,)*5,False),
    (8,(0,)*7+(1,)*7,True),
)


def build():
    examples = []
    for n,prefix,desc in EXAMPLES:
        plan = compile_prefix(n,prefix,desc)
        stages = [dict(fixed=isinstance(s,tuple),rows=[s] if isinstance(s,tuple) else s)
                  for s in plan]
        examples.append(dict(n=n,prefix=prefix,stages=stages,slots=slots(plan),
                             term=fmt(program(plan)).upper()))
    return dict(out=fmt(OUT).upper(),examples=examples)


def audit_sk():
    steps = []
    for n,prefix,desc in (*EXAMPLES,(1,(),True),(2,(1,2),True),(3,(1,4,7,1),True),
                          (5,(9,6,2,8,5,1,3,4),True),(6,(1,0,4,2,3,5,7,9,2,7),True)):
        plan = compile_prefix(n,prefix,desc)
        term = program(plan)
        for x in range(2*n):
            got,cost = observe(term,x,2*n-1)
            assert got==check(n,prefix,plan,x)
            steps.append(cost)
    print("two SK reducers, max steps:",len(steps),max(steps))
    print("displayed programs, SK leaves:",[leaves(program(compile_prefix(*e))) for e in EXAMPLES])


if __name__=="__main__":
    audit()
    audit_sk()
