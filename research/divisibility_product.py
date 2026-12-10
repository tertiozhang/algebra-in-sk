"""Multiplication from unlabeled divisibility intervals and optimal prime-power probes."""
from functools import lru_cache
from itertools import permutations, product
from math import gcd

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import I, K, app
from partitions import reduce_both
from permutation_roots import labels

YES, NO = K, (K, I)
CASES = (4, 6, 8, 12, 16, 24, 30, 36, 144, 900)


def interval(n):
    points = [a for a in range(1,n+1) if n % a == 0]
    return {b: frozenset(a for a in points if b % a == 0) for b in points}


def axes(down):
    """Only the relation is available here. An axis point has exactly one atom below."""
    atoms = [p for p in down if len(down[p]) == 2]
    chains = [[] for _ in atoms]
    for x, lower in down.items():
        hits = [i for i,p in enumerate(atoms) if p in lower]
        if len(hits) == 1:
            chains[hits[0]].append(x)
    return [sorted(c, key=lambda v: len(down[v])) for c in chains]


def split(offset, k):
    """Binary search the clipped x exponent, then ask at most one question about y."""
    def search(lo,hi):
        if lo == hi:
            return True if lo == k else ("y",offset+k-lo-1,True,False)
        i = (lo+hi+1)//2
        return ("x",offset+i-1,search(i,hi),search(lo,i-1))
    return search(0,k)


def query(tree, selectors):
    if isinstance(tree,bool):
        return YES if tree else NO
    side, i, yes, no = tree
    return app(side, selectors[i], query(yes,selectors), query(no,selectors))


def compile_order(down):
    chains = axes(down)
    slots = [q for chain in chains for q in chain]
    names = labels(len(slots))
    selectors = [abstract(names,v) for v in names]
    cards = {x: abstract("h", app("h", *(YES if q in lower else NO for q in slots)))
             for x,lower in down.items()}
    trees, tests = [], []
    for chain in chains:
        start = len(trees)
        trees.extend(split(start,j) for j in range(1,len(chain)+1))
        tests.append(trees[-1])
    all_yes = YES
    for tree in reversed(tests):
        all_yes = app(query(tree,selectors), all_yes, NO)
    check = abstract("xy", all_yes)
    multiply = abstract("xyh", app("h", *(query(t,selectors) for t in trees)))
    return slots, cards, selectors, check, multiply, tests


def observe(t):
    out, _ = reduce_both(app(t,"yes","no"))
    assert out in ("yes","no")
    return out == "yes"


def bits(t, selectors):
    return tuple(observe((t,s)) for s in selectors)


def trace(trees, a, b):
    path = []
    for t in trees:
        while not isinstance(t,bool):
            side, i, yes, no = t
            bit = (a if side == "x" else b)[i]
            path.append((side,i,bit))
            t = yes if bit else no
        if not t:
            return False, path
    return True, path


def mixed(down):
    """Find the clipped x by balanced divisibility questions. Then ask y at most once."""
    chains = axes(down)
    slots = [d for d in down if len(down[d]) > 1]
    names = tuple(chr(0x400+i) for i in range(len(slots)))
    picks = [abstract(names,v) for v in names]
    cards = {x: abstract("h", app("h", *(YES if q in lower else NO for q in slots)))
             for x,lower in down.items()}
    def profile(x):
        return tuple(sum(p in down[x] for p in chain) for chain in chains)
    look = {profile(x):x for x in down}

    @lru_cache(None)
    def visit(pool,budget):
        if len(pool) == 1:
            need = tuple(len(c)-a for c,a in zip(chains,profile(pool[0])))
            return ("y",slots.index(look[need]),True,False) if any(need) else True
        if len(pool) > 2**budget:
            return None
        choices = []
        for i,q in enumerate(slots):
            yes = tuple(x for x in pool if q in down[x])
            no = tuple(x for x in pool if q not in down[x])
            if max(len(yes),len(no)) <= 2**(budget-1) and yes and no:
                choices.append((abs(len(yes)-len(no)),i,yes,no))
        for _,i,yes,no in sorted(choices):
            left = visit(yes,budget-1)
            if left is not None:
                right = visit(no,budget-1)
                if right is not None:
                    return "x",i,left,right
        return None

    for depth in range((len(down)-1).bit_length(),1+sum(len(c).bit_length() for c in chains)):
        tree = visit(tuple(down),depth)
        if tree is not None:
            return slots, cards, abstract("xy",query(tree,picks)), [tree]
    raise AssertionError("Independent axis searches give a feasible bound")


def minimax(n, probes):
    """Independent finite oracle. Split the remaining input pairs by a nonconstant bit."""
    pairs = list(product(interval(n),repeat=2))
    good = sum(1 << i for i,(x,y) in enumerate(pairs) if x*y % n == 0)
    questions = [sum(1 << i for i,pair in enumerate(pairs) if pair[s] % d == 0)
                 for s in (0,1) for d in probes]

    @lru_cache(None)
    def cost(mask):
        if (mask & good) in (0,mask):
            return 0
        splits = {mask & q for q in questions} - {0,mask}
        return 1+min(max(cost(part),cost(mask ^ part)) for part in splits)
    return cost((1 << len(pairs))-1)


def feasible(n, probes, budget, boundary_only=False):
    """Check every adaptive tree, merging identical sets of possible input pairs."""
    pairs = [(x,y) for x,y in product(interval(n),repeat=2) if not boundary_only or x*y == n]
    good = sum(1 << i for i,(x,y) in enumerate(pairs) if x*y % n == 0)
    edge = sum(1 << i for i,(x,y) in enumerate(pairs) if x*y == n)
    questions = [sum(1 << i for i,pair in enumerate(pairs) if pair[s] % d == 0)
                 for s in (0,1) for d in probes]

    @lru_cache(None)
    def can(pool,h):
        size = (pool & edge).bit_count()
        if boundary_only:
            if size <= 1:
                return True
        elif (pool & good) in (0,pool):
            return True
        if h == 0 or size > 2**(h if boundary_only else h-1):
            return False
        parts = {pool & q for q in questions} - {0,pool}
        for part in sorted(parts, key=lambda m: abs(2*(m & edge).bit_count()-size)):
            if can(part,h-1) and can(pool^part,h-1):
                return True
        return False

    return can((1 << len(pairs))-1,budget)


def depth(t):
    return 0 if isinstance(t,bool) else 1+max(depth(t[2]),depth(t[3]))


def build():
    def example(n):
        down = interval(n)
        slots, cards, selectors, check, multiply, tests = compile_order(down)
        wide, full, combined, trees = mixed(down)
        def code(t):
            return fmt(t).upper()
        def pack(ds,rows,test,plans):
            return dict(slots=ds, cards={str(x):code(v) for x,v in rows.items()},
                        test=code(test), trees=plans)
        return dict(axis=pack(slots,cards,check,tests), mixed=pack(wide,full,combined,trees),
                    picks=list(map(code,selectors)), mul=code(multiply),
                    separate=sum(len(c).bit_length()+1 for c in axes(down)),
                    by_axis=1+sum(len(c).bit_length() for c in axes(down)),
                    joint=depth(trees[0]),
                    lower=(2*len(down)-2).bit_length())
    return {str(n):example(n) for n in CASES}


def audit():
    count = triples = 0
    for n in (1,)+CASES:
        down = interval(n)
        ds, cards, picks, test, mul, trees = compile_order(down)
        wide, full, joint, plan = mixed(down)
        separate = sum(len(c).bit_length()+1 for c in axes(down))
        both = depth(plan[0])
        assert sum(depth(t) for t in trees) == separate
        if both:
            assert not feasible(n,wide,both-1)
        if n <= 144:
            assert minimax(n,ds) == separate and minimax(n,wide) == both
        worst = [0,0]
        for x,y in product(down,repeat=2):
            z = gcd(n,x*y)
            actual = app(mul,cards[x],cards[y])
            assert bits(actual,picks) == tuple(q in down[z] for q in ds)
            for i,(slots,rows,op,steps) in enumerate(((ds,cards,test,trees),(wide,full,joint,plan))):
                a,b = (tuple(q in down[v] for q in slots) for v in (x,y))
                result,path = trace(steps,a,b)
                assert observe(app(op,rows[x],rows[y])) == result == (z == n)
                worst[i] = max(worst[i],len(path))
            count += 1
        assert worst == [separate,both]
        if n in (6,12):
            for x,y,z in product(down,repeat=3):
                a,b,c = cards[x],cards[y],cards[z]
                expected = tuple(x*y*z % q == 0 for q in ds)
                assert bits(app(mul,app(mul,a,b),c),picks) == expected
                assert bits(app(mul,a,app(mul,b,c)),picks) == expected
                triples += 1
        print(n,len(down),worst,"SK leaves",leaves(test),leaves(joint),leaves(mul))
    assert feasible(900,list(interval(900))[1:],5,boundary_only=True)
    print(count,"SK products and both decisions,",triples,"triples, 900 boundary depth 5")

    # Vary the names and order of the six elements. Nothing uses their spelling.
    d = interval(12)
    for perm in permutations("abcdef"):
        rename = dict(zip(d,perm))
        rel = {rename[x]:frozenset(rename[y] for y in d[x]) for x in reversed(d)}
        assert {tuple(c) for c in axes(rel)} == {(rename[2],rename[4]),(rename[3],)}
    for perm in ("qwerty","forest"):
        rename = dict(zip(d,perm))
        rel = {rename[x]:frozenset(rename[y] for y in d[x]) for x in sorted(d,key=rename.get)}
        ds,cards,picks,_,mul,_ = compile_order(rel)
        for x,y in product(d,repeat=2):
            assert bits(app(mul,cards[rename[x]],cards[rename[y]]),picks) == tuple(
                q in rel[rename[gcd(12,x*y)]] for q in ds)
    print("720 relabelings of the axes, 72 products on renamed orders")


if __name__ == "__main__":
    audit()
