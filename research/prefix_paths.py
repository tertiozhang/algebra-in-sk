"""Allocate executable paths in a binary tree, with optional left-to-right order."""
from itertools import product

from analyze import fmt
from clock_bit import abstract
from divisor_levels import SUB
from natural_numbers import I, K, NEXT, app, numeral
from number_steps import ZERO
from partitions import CONS, NIL, FOLD, READ, number, reduce_both
from rational_paths import PAIR
from triple_products import DOUBLE

# A path runs the two supplied actions, from the root to its destination.
ROOT = abstract("lrx", "x")
LEFT = abstract("plrx", ("l", app("p","l","r","x")))
RIGHT = abstract("plrx", ("r", app("p","l","r","x")))
START = app(CONS, app(PAIR,ZERO,ROOT), NIL)

stop = abstract("bpfy", app("y","p","f"))
desc = abstract("gbpfy", app("g",(NEXT,"b"),(LEFT,"p"),
                           app(CONS,app(PAIR,(NEXT,"b"),(RIGHT,"p")),"f"),"y"))

# A slot stores its depth and its path. Only the treatment of skipped slots differs.
resume = abstract("wv", app("y","w",app("m","a","v")))
skip = app("g","g","m","d","t",resume,"n")
use = app(SUB,"d","b",desc,stop,"b","p","t","y")
inspect = abstract("bp", app(SUB,"b","d",(K,skip),use))
visit = abstract("at", ("a",inspect))
walk = abstract("gmdfyn", app("f",visit,"n"))
TAKE = walk, walk

# Fold the requests into a function of the current forest and two continuations.
done = abstract("fyn", ("y",NIL))
save = abstract("wv", app("g","v",abstract("q",("y",app(CONS,"w","q"))),"n"))
more = abstract("mdgfyn", app(TAKE,"m","d","f",save,"n"))
PACK = abstract("mq", app(FOLD,(more,"m"),done,"q",START))
READER = abstract("hlrxwt", app("h",app("w","l","r","x"),"t"))
KEEP = CONS
DROP = ZERO
EXAMPLES = ((3,1,3),(1,3,3),(2,1,2),(3,1),(3,3,2,1),(1,1,2),(0,),(),(0,1))


def request_list(lengths):
    out = NIL
    for d in reversed(lengths):
        out = app(CONS,numeral(d),out)
    return out


def sk_paths(lengths, ordered, numeric=False):
    if numeric:
        record = app(READER,app(READ,"word","f","x"),NEXT,DOUBLE,I)
    else:
        record = app(READER,"word","L","R","x")
    success = app(FOLD,record,"end")
    out, cost = reduce_both(app(PACK,DROP if ordered else KEEP,request_list(lengths),success,"fail"))
    if out == "fail":
        return None, cost
    paths = []
    while out != "end":
        (tag,route), out = out
        assert tag == "word"
        if numeric:
            paths.append(number(route))
            continue
        backwards = []
        while route != "x":
            move,route = route
            assert move in ("L","R")
            backwards.append(move)
        paths.append("".join(reversed(backwards)))
    return tuple(paths), cost


def allocate(lengths, ordered):
    forest, result = [""], []
    for d in lengths:
        i = next((j for j,p in enumerate(forest) if len(p)<=d), None)
        if i is None:
            return None
        p = forest[i]
        earlier = [] if ordered else forest[:i]
        later = forest[i+1:]
        while len(p)<d:
            later.insert(0,p+"R")
            p += "L"
        forest = earlier+later
        assert all(len(a)>len(b) and a<b for a,b in zip(forest,forest[1:]))
        result.append(p)
    return tuple(result)


def exhaustive(lengths, ordered, assigned=()):
    if not lengths:
        return assigned
    for route in product("LR",repeat=lengths[0]):
        path = "".join(route)
        if ordered and assigned and path<=assigned[-1]:
            continue
        if any(path.startswith(p) or p.startswith(path) for p in assigned):
            continue
        answer = exhaustive(lengths[1:],ordered,assigned+(path,))
        if answer is not None:
            return answer
    return None


def run_actions(path):
    n = 1
    for step in path:
        n = n+1 if step=="L" else 2*n
    return n


def endpoint(cursor,width):
    return ((cursor+width-1)//width+1)*width


def cheapest_obstruction(depth):
    """Dynamic programming on the right endpoint; retain counts of tied minima."""
    size = 2**depth
    # One final state collects all first overflows with Kraft mass at most one.
    fail = size+1
    costs = {0:(0,1,())}
    for cursor in range(size+1):
        if cursor not in costs:
            continue
        total,count,path = costs[cursor]
        for k in range(depth+1):
            width = 2**k
            weight = total+width
            if weight>size:
                continue
            target = min(fail,endpoint(cursor,width))
            best = costs.get(target)
            if best is None or weight<best[0]:
                costs[target] = weight,count,path+(width,)
            elif weight==best[0]:
                costs[target] = weight,count+best[1],best[2]
    return costs.get(fail)


def audit():
    profiles = cases = 0
    for n in range(5):
        for lengths in product(range(4),repeat=n):
            size = 8
            widths = [size>>d for d in lengths]
            cursor = 0
            for w in widths:
                cursor = endpoint(cursor,w)
            for ordered in (False,True):
                packed = allocate(lengths,ordered)
                brute = exhaustive(lengths,ordered)
                assert (packed is not None)==(brute is not None)
                if ordered:
                    assert packed==brute and (packed is not None)==(cursor<=size)
                else:
                    assert (packed is not None)==(sum(widths)<=size)
                if packed is not None:
                    assert tuple(map(len,packed))==lengths
                    assert all(not a.startswith(b) for i,a in enumerate(packed)
                               for j,b in enumerate(packed) if i!=j)
                cases += 1
            profiles += 1
    for depth in range(2,11):
        half = 2**(depth-1)
        assert cheapest_obstruction(depth)==(half+2,1,(1,half,1))
    assert cheapest_obstruction(0) is None and cheapest_obstruction(1) is None
    print("profiles and search comparisons:",profiles,cases)
    print("unique lightest failures checked at depths 2 through 10")

    steps = []
    for lengths in EXAMPLES + tuple(product(range(3),repeat=2)):
        for ordered in (False,True):
            paths,cost = sk_paths(lengths,ordered)
            assert paths==allocate(lengths,ordered)
            steps.append(cost)
            values,cost = sk_paths(lengths,ordered,numeric=True)
            expected = None if paths is None else tuple(run_actions(p) for p in paths)
            assert values==expected
            steps.append(cost)
    print("two-reducer observations and peak steps:",len(steps),max(steps))


def build():
    return dict(pack=fmt(PACK).upper(), reader=fmt(READER).upper(), examples=EXAMPLES)


if __name__ == "__main__":
    audit()
