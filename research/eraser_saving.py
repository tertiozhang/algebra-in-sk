"""Leaving X at the half step saves at most floor((n-11)/6) places, sharply."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb

from eraser_slots import replay
from eraser_space import check, cores, pack, partial, reflect, scores, then


def witnesses(saving, padding=0):
    """h0 never leaves X. h1 uses just one additional middle point."""
    assert saving >= 1 and padding >= 0
    a = saving+1
    m = 2*a+1
    c = tuple(range(2,2+m))
    left = tuple(x+m for x in c)
    right = tuple(x+m for x in left)
    g = (0,1)+(1,)*m+(0,)*m+c+(0,)*padding
    h0 = (1,0)+(0,)*m+c+left+(1,)*padding
    h1 = ((0,1)+(1,)*a+c[:a]+(1,)+(0,)*m+
          c[a:-1]+right[:a]+(len(g),)+(0,)*padding+(c[-1],))
    return g,h0,h1


def branch_count(n):
    """Star with m children, one of which has an extra child."""
    m = n-2
    assert m >= 1
    return (1+sum(comb(m,k)*(k+1)**(m-k) for k in range(m+1))
            +sum(comb(m-1,k-1)*(m-k)*(k+1)**(m-k-1) for k in range(1,m)))


def build():
    """Full closed terms and labels for the four interactive examples."""
    from alternating_zeros import EMPTY, LEFT, PAIR, RIGHT, WRITE
    from analyze import fmt
    from eraser_slots import BOTH, MIRROR, SWAP
    from missing_step import action, points

    def sk(t):
        return fmt(t).upper()

    g,h0,h1 = witnesses(1)
    names = ["A","B"]+[prefix+str(i) for prefix in "CLD" for i in range(1,6)]
    rows = [
        ((1,0), (3,2,0,1), ["A","B","X","Y"]),
        ((1,0,3,2), (2,3,1,0), ["A","B","C","D"]),
        (g,h0,names), (g,h1,names+["X"]),
    ]
    terms = dict(pair=PAIR, left=LEFT, right=RIGHT, both=BOTH, swap=SWAP,
                 write=WRITE, mirror=MIRROR, empty=EMPTY)
    examples = []
    for target,h,labels in rows:
        assert then(h,h)[:len(target)] == target
        assert len(h)==len(labels)
        examples.append(dict(labels=labels, target=target, half=sk(action(h)),
                             points=list(map(sk,points(len(h))))))
    return dict(terms={k:sk(v) for k,v in terms.items()},examples=examples)


def accounting():
    for n in range(3,11):
        g = (0,0,1)+(0,)*(n-3)
        assert branch_count(n) == sum(1 for _ in partial(g))
        assert len(list(cores(g)))==3
    print("Partial assignments, 13 and 15:",branch_count(13),branch_count(15))


def bounds(g):
    """Check the inequalities for every image choice, independent of winners."""
    r = len(set(g))
    loss = r-len(set(then(g,g)))
    for k,q,w,_ in cores(g):
        domain = set(w).intersection(g)
        targets = {w[x] for x in domain}
        c = r-len(domain)
        d = r-len(targets)
        assert c <= k and loss <= 2*d-c and q-r == d+k
        if k == 0:
            assert d <= loss and len(g) >= r+2*d
        if loss == 2*d:
            assert not k
    (k0,q0),(k1,q1) = scores(g)
    if k0 == 0:
        assert q0-q1 <= max(0,(len(g)-11)//6)
        assert q0-q1 <= max(0,(loss+1)//2-2)
        if q0 > q1:
            assert k1 and q0-r <= r-2


def audit():
    accounting()
    for n in range(1,6):
        for g in product(range(n),repeat=n):
            bounds(g)
    for s in range(1,101):
        for p in range(6):
            g,h0,h1 = witnesses(s,p)
            assert len(g) == 6*s+11+p and len(h0)==len(g) and len(h1)==len(g)+1
            assert check(g,*reflect(g,h0)) == 4*s+8
            assert check(g,*reflect(g,h1)) == 3*s+8
            if s<=2 and p in (0,5):
                bounds(g)
                assert scores(g) == ((0,4*s+8),(1,3*s+8))
                assert len(pack(g,True)) == len(g)
    print("Witnesses:",600)
    g,h0,h1 = witnesses(1)
    print("First strict saving:",g,scores(g),"core choices",sum(1 for _ in cores(g)))
    for h in (h0,h1):
        print("Half step, closed SK checks, max steps:",h,replay(g,True,h))


def bags(n, choices, floor=()):
    if n==0:
        yield ()
    for i in range(1,n+1):
        for b in choices(i):
            if (i,b)>=floor:
                for rest in bags(n-i,choices,(i,b)):
                    yield ((i,b),)+rest

@cache
def trees(n):
    return tuple(bags(n-1,trees))

def words(n):
    if n==0: yield ()
    for i in range(1,n+1):
        for t in trees(i):
            for r in words(n-i):
                yield ((i,t),)+r

@cache
def comp(n):
    return tuple(w for w in words(n) if all(w<=w[i:]+w[:i] for i in range(1,len(w))))

def maps(n):
    """Unlabeled endomaps. Use multisets of cycles of rooted trees."""
    for bundle in bags(n,comp):
        f=[]
        def node(t,y):
            pos=len(f)
            f.append(y)
            for _,c in t:
                node(c,pos)
            return pos
        for _,w in bundle:
            cyc=[node(t,None) for _,t in w]
            for x,y in zip(cyc,cyc[1:]+cyc[:1]):
                f[x]=y
        yield tuple(f)

def shapes(limit):
    for n in range(1,limit+1):
        histogram = Counter()
        for g in maps(n):
            first,second = scores(g)
            histogram[first[1]-second[1]] += 1
        print(n, histogram, flush=True)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shapes", type=int, help="optional scan through this many points up to relabeling")
    limit = parser.parse_args().shapes
    audit()
    if limit:
        shapes(limit)
