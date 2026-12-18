"""The same closed SK operators realize the optimal finite state counts."""
from itertools import product

from alternating_zeros import ADVANCE, EMPTY, LEFT, PAIR, RETURN, RIGHT, SOME, V, WRITE
from clock_bit import abstract, leaves
from eraser_space import example, pack, scores, spectrum
from missing_step import action, points
from natural_numbers import K, app
from number_steps import ZERO
from partitions import reduce_both


SWAP = abstract("p", app(PAIR, ("p", ZERO), ("p", K)))
MIRROR = V, ADVANCE
BOTH = abstract("x", app(PAIR, (SOME, "x"), (SOME, "x")))


def nf(t):
    return reduce_both(t, 100_000)[0]


def symbolic():
    payload = app(PAIR,"h","x")
    after = app(PAIR,"h",("h","x"))
    tests = [
        ((SWAP,(WRITE,(SWAP,"p"))),(MIRROR,"p")),
        ((SWAP,(MIRROR,(SWAP,"p"))),(WRITE,"p")),
        ((SWAP,(SWAP,(SWAP,"p"))),(SWAP,"p")),
        ((SWAP,EMPTY), EMPTY),
        ((SWAP,(LEFT,"p")), (RIGHT,"p")),
        ((SWAP,(RIGHT,"p")), (LEFT,"p")),
        ((SWAP,(BOTH,"p")), (BOTH,"p")),
        ((WRITE,(WRITE,"p")), EMPTY),
        ((MIRROR,(MIRROR,"p")), EMPTY),
        ((WRITE,(BOTH,payload)), (RIGHT,after)),
        ((MIRROR,(BOTH,payload)), (LEFT,after)),
        ((WRITE,(LEFT,payload)), (RIGHT,after)),
        ((MIRROR,(RIGHT,payload)), (LEFT,after)),
        ((WRITE,(RIGHT,payload)), EMPTY),
        ((MIRROR,(LEFT,payload)), EMPTY),
        ((RETURN,(RIGHT,payload)), (LEFT,payload)),
    ]
    for t, target in tests:
        assert nf(t)==nf(target)
    # The mirror need only square to the identity on the carrier.
    assert nf((SWAP,(SWAP,"p"))) != "p"
    print("Open checks:",len(tests), "sizes:",*(leaves(f) for f in (WRITE,RETURN,MIRROR,SWAP)))

def replay(g, reflected, h=None):
    if h is None:
        h = pack(g) if reflected else g
    table = action(h)
    entries = [app(PAIR,table,c) for c in points(len(h))]
    image = set(h)
    # An unpaired point occupies both fields. No extra tag or mirror.
    old = [(BOTH if reflected and i not in image else LEFT,t) for i,t in enumerate(entries)]
    copies = {i:(RIGHT,entries[i]) for i in image}
    all_states = old+list(copies.values())+[EMPTY]
    v = MIRROR if reflected else RETURN
    expected = len(h)-len(g)+len(image)
    if reflected:
        assert expected >= scores(g)[1][1]
    assert len(all_states) == len(g)+expected+1
    normal = {nf(s):i for i,s in enumerate(all_states)}
    assert len(normal) == len(all_states)
    steps = 0
    total = 0

    def check(src,dst):
        nonlocal total,steps
        out,cost = reduce_both(src,100_000)
        assert normal[out] == normal[nf(dst)]
        steps = max(steps,cost)
        total += 1

    for i,s in enumerate(old):
        check((WRITE,s),copies[h[i]])
        check((v,s),old[h[i]] if reflected and i not in image else EMPTY)
        if reflected:
            check((SWAP,s),copies.get(i,s))
        if i < len(g):
            check((v,(WRITE,s)),old[g[i]])
    for i,s in copies.items():
        check((WRITE,s),EMPTY)
        check((v,s),old[h[i]] if reflected else old[i])
        if reflected:
            check((SWAP,s),old[i])
    for op in (WRITE,v):
        check((op,EMPTY),EMPTY)
    return total,steps


def audit():
    symbolic()
    examples = set()
    for n in range(1,4):
        examples.update(product(range(n),repeat=n))
    for n in range(4,9):
        for r in range(1,n+1):
            for d in spectrum(n,r):
                examples.add(example(n,r,d))
    checks = [replay(g,b) for g in sorted(examples) for b in (False,True)]
    print("Representations, reductions, peak contractions:",
          len(checks),sum(n for n,_ in checks),max(s for _,s in checks))


if __name__ == "__main__":
    audit()
