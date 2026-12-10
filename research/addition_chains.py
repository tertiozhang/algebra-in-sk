"""What does an extra register buy when building a numeral by composition?"""
from collections import Counter, deque
from itertools import combinations_with_replacement, product
from math import gcd

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, app
from partitions import number, reduce_both

LIMIT = 395
EXAMPLES = (4,6,8,15,31,89,128,255,395)


def registers(limit, both=False):
    """Breadth first modulo slot exchange. Keep concrete names for witnesses."""
    best = {1:()}
    queue = deque([((1,1),())])
    seen = {(1,1)}
    reads = [(0,1)] if both else [(0,1),(0,0),(1,1)]
    while len(best) < limit:
        values,word = queue.popleft()
        for i,j in reads:
            z = values[i]+values[j]
            if z > limit or z in values:
                continue
            for d in range(2):
                after = list(values)
                after[d] = z
                key = tuple(sorted(after))
                if key in seen:
                    continue
                seen.add(key)
                code = word+((d,i,j),)
                best.setdefault(z,code)
                queue.append((after,code))
    return best


def euclid(n):
    """Minimize quotient sum over unordered coprime final pairs."""
    def cost(a,b):
        total = 0
        while b:
            q,r = divmod(a,b)
            total += q
            a,b = b,r
        return total
    return min((cost(n-b,b),n-b,b) for b in range(1,n//2+1) if gcd(n,b)==1)


def chains(n,steps):
    """Enumerate increasing value lists. The next value must reach n by doubling."""
    def extend(s,r):
        if not r:
            if s[-1] == n:
                yield s
            return
        lo = max(s[-1]+1,((n-1) >> (r-1))+1)
        if lo > 2*s[-1]:
            return
        if r == 1:
            if n >= lo and any(n-x in s for x in s):
                yield s+(n,)
            return
        choices = set()
        for i in reversed(range(len(s))):
            if 2*s[i] < lo:
                break
            for j in reversed(range(i+1)):
                z = s[i]+s[j]
                if z < lo:
                    break
                if z < n:
                    choices.add(z)
        for z in sorted(choices,reverse=True):
            yield from extend(s+(z,),r-1)
    yield from extend((1,),steps)


def graphs(chain):
    choices = [[(x,y) for x,y in combinations_with_replacement(chain[:i],2)
                if x+y == z] for i,z in enumerate(chain) if i]
    for operands in product(*choices):
        yield dict(zip(chain[1:],operands))


def needed(graph,done):
    return {u for v,pair in graph.items() if v not in done for u in pair if u in done}


def cuts(graph,depth):
    """All order ideals after exactly depth additions, merging equal completed sets."""
    level = {frozenset([1])}
    for _ in range(depth):
        level = {done | {z} for done in level for z,(x,y) in graph.items()
                 if z not in done and x in done and y in done}
    return [tuple(sorted(needed(graph,done))) for done in level]


def schedule(graph,slots):
    state = [1]*slots
    done = {1}
    word = []
    for z,(x,y) in sorted(graph.items()):
        i,j = state.index(x),state.index(y)
        done.add(z)
        live = needed(graph,done)
        d = next(k for k,v in enumerate(state) if v not in live or state.count(v)>1)
        state[d] = z
        word.append((d,i,j))
    return tuple(word)


def trace(word,slots):
    v = [1]*slots
    for d,i,j in word:
        v[d] = v[i]+v[j]
        yield tuple(v)


def instruction(slots,op):
    names = "abc"[:slots]
    d,i,j = op
    args = list(names)
    args[d] = app(B,names[i],names[j])
    return abstract("g"+names,app("g",*args))


def finish(slots,d):
    names = "abc"[:slots]
    return abstract(names,names[d])


def execute(word,slots):
    t = finish(slots,word[-1][0])
    for op in reversed(word):
        t = instruction(slots,op),t
    result,steps = reduce_both(app(t,*(["f"]*slots),"x"))
    return number(result),steps


def plans():
    both = registers(LIMIT,True)
    two = registers(LIMIT)
    graph = next(graphs(next(chains(LIMIT,11))))
    return {n:[both[n],two[n],schedule(graph,3) if n == LIMIT else two[n]]
            for n in EXAMPLES}


def dual_lengths(limit):
    """Independent backward calculation of output coefficients on two slots."""
    answer = {}
    layer = {(1,0)}
    depth = 0
    while len(answer) < limit:
        after = set()
        for x,y in layer:
            answer.setdefault(x+y,depth)
            for u,v in ((x,y),(y,x)):
                # Weight u is on the overwritten slot, v is on the retained one.
                for pair in ((2*u,v),(u,v+u),(0,v+2*u)):
                    if sum(pair) <= limit:
                        after.add(tuple(sorted(pair)))
        layer = after
        depth += 1
    return answer


def key(slots,op):
    return str(slots)+"".join("ABC"[j] for j in op)


def build():
    examples = {}
    terms = {}
    for n,words in plans().items():
        examples[n] = []
        for k,w in zip((2,2,3),words):
            codes = []
            for op in w:
                codes.append(key(k,op))
                terms[codes[-1]] = instruction(k,op)
            last = key(k,[w[-1][0]])
            terms[last] = finish(k,w[-1][0])
            examples[n].append(codes+[last])
    return dict(examples=examples,terms={name:fmt(t).upper() for name,t in terms.items()})


def audit():
    both = registers(LIMIT,True)
    two = registers(LIMIT)
    dual = dual_lengths(LIMIT)
    assert {n:len(w) for n,w in two.items()} == dual
    for n in range(2,LIMIT+1):
        assert len(both[n]) == euclid(n)[0]
        for w in (two[n],both[n]):
            assert list(trace(w,2))[-1][w[-1][0]] == n
        # The upper bound comes from a two-slot program, or an 11-step witness.
        target = len(two[n]) if n < LIMIT else 11
        for steps in range((n-1).bit_length(),target):
            assert next(chains(n,steps),None) is None, (n,steps)
    assert min(n for n in both if len(two[n]) < len(both[n])) == 4
    assert (len(both[LIMIT]),len(two[LIMIT])) == (13,12)
    shortest = list(chains(LIMIT,11))
    dags = [g for s in shortest for g in graphs(s)]
    assert len(shortest) == len(dags) == 20
    live = Counter(row for g in dags for row in cuts(g,4))
    assert live == {(1,8,16):8,(1,4,16):4,(1,3,12):4,(2,3,12):4}
    for g in dags:
        word = schedule(g,3)
        assert list(trace(word,3))[-1][word[-1][0]] == LIMIT
    print("Lengths through",LIMIT,"checked. Live values after four additions:",live)
    for n,words in plans().items():
        for k,w in zip((2,2,3),words):
            assert execute(w,k)[0] == n
        print(n,"additions",list(map(len,words)))


if __name__ == "__main__":
    audit()
