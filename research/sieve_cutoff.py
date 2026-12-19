"""The location of holes changes which finite extension tests are decidable."""
from math import isqrt

from analyze import fmt, next_sk
from clock_bit import abstract
from interval_carries import prime
from natural_numbers import I, K, S, app
from number_steps import ZERO
from proof_words import CONS
from sk_engine import reduce_both


# Church list of answers to "is this missing residue supplied?"
BOTH = abstract("br", app("b", "r", ZERO))
ALL = abstract("l", app("l", BOTH, K))
BLOCK = abstract("abcdh", app("a", ZERO, app("b", (ALL,app("c","d","h")), ZERO)))
DELTA = app(S,I,I)
PREFIX = [app(K,K,K), I, (I,K), (DELTA,DELTA)]


def stages(n):
    """Stage s is assigned to program e at time t, independently of behavior."""
    banned, probes, rows = [], [], []
    root = 0
    for s in range(n):
        d = (isqrt(8*s+1)-1)//2
        e = s-d*(d+1)//2
        xs = []
        while len(xs)<s+1:
            root += 2
            x = root*root
            if all(x%p != marker for p,marker in banned):
                xs.append(x)
        probes.append(tuple(xs))
        p = max(xs[-1], rows[-1][0] if rows else 0)+1
        while not prime(p):
            p += 1
        banned.append((p,probes[e][0]))
        rows.append((p,e,d-e))
    return probes,rows


def flags(e,t):
    """Normalization by t-1 and t, with a false initial flag at time -1."""
    term = PREFIX[e]
    for j in range(t+1):
        step = next(next_sk(term),None)
        if step is None:
            return j<t,True
        term = step
    return False,False


def supplies(xs,p,holes):
    residues = {x%p for x in xs}
    return [x in residues for x in holes]


def word(bits):
    w = ZERO
    for bit in reversed(bits):
        w = app(CONS,K if bit else ZERO,w)
    return w


def cases():
    probes, rows = stages(19)
    return [dict(p=p,e=e,t=t,before=flags(e,t)[0],now=flags(e,t)[1],
                 fixed=probes[e],moving=list(range(p-e-1,p)))
            for p,e,t in rows if e<4 and t<3]


def terms():
    return dict(rows=cases(),**{name:fmt(t).upper() for name,t in
                (("block",BLOCK),("cons",CONS),("empty",ZERO))})


def verify():
    probes, rows = stages(55)
    assert [p for p,e,t in rows] == sorted(set(p for p,e,t in rows))
    # Every earlier or later probe misses a hole of every other target.
    for p,e,t in rows:
        for i,xs in enumerate(probes):
            assert all(supplies(xs,p,probes[e])) == (i==e)
    samples = cases()
    assert len(samples)==12
    count = 0
    for row in samples:
        p,e,t = row["p"],row["e"],row["t"]
        first = [1,0,2,None][e]
        assert row["before"] == (first is not None and first<t)
        assert row["now"] == (first is not None and first<=t)
        for moving in (False,True):
            holes = row["moving" if moving else "fixed"]
            for xs in probes[:4]+[row["moving"],row["fixed"][:-1],row["moving"][:-1]]:
                inputs = (row["before"],row["now"],not moving)
                term = app(BLOCK,*(K if b else ZERO for b in inputs),
                           *(word(supplies(xs,p,row[k])) for k in ("fixed","moving")))
                answer, _ = reduce_both(app(term,"yes","no"))
                blocked = t==first and set(holes)<={x%p for x in xs}
                assert answer == ("yes" if blocked else "no")
                count += 1
    # Pin the example and the first three event locations.
    assert probes[:2]==[(4,),(16,36)]
    assert [r["p"] for r in samples if r["now"] and not r["before"]]==[37,257,102407]
    print("isolated probes",len(rows)*len(probes),"SK event checks",count)


if __name__ == "__main__":
    verify()
