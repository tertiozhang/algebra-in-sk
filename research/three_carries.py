"""Three-digit starts from fixed binomial valuations."""
import argparse
from itertools import combinations, combinations_with_replacement

from carry_queries import valuation
from kummer_blocks import STOP, block
from natural_numbers import I, app
from number_choice import V6, choose
from number_steps import ZERO
from sum_probes import read


def answer(p,n,k):
    return sum(n%q+k%q >= q for q in (p,p*p,p**3))


def groups(p):
    d = (p+1)//3
    w = p-2*d-1
    e = d+w if p != 5 else 3
    for j in range(1,p+1):
        if j < d:
            yield (-j-1,d-j)
        elif j == e:
            yield (-1,p-d-1)
        elif d <= j < d+w:
            yield (j,)
        elif j > p-w:
            yield (j-p+w+d-1,)
        else:
            yield (0,)


def design(p):
    if p == 2:
        return (1,2,4)
    if p == 3:
        return (2,7,14,19)
    if p == 4:
        return (2,12,24,35,37,48)
    return tuple(j*p*(p-1)+x for j,xs in enumerate(groups(p),1) for x in xs)


def lift(p,xs,q,counts):
    # At threshold b a digit may gain one. Before t empties, t-1
    # must have sent an entry, possibly at the same threshold.
    def emit(t,limit,left,out):
        if t==p:
            yield out
            return
        used = set()
        for ids in combinations(range(len(left)),counts[t]):
            if ids and left[ids[0]] > limit:
                break
            vals = tuple(left[i] for i in ids)
            if vals in used:
                continue
            used.add(vals)
            rest = tuple(x for i,x in enumerate(left) if i not in ids)
            yield from emit(t+1,max(vals,default=0),rest,out+tuple(t*q+x for x in vals))
    yield from emit(0,q,xs,())


def cover_sets(p):
    counts = [tuple((i>0)+e.count(i) for i in range(p))
              for e in combinations_with_replacement(range(p),2)]
    for low in counts:
        xs = tuple(i for i,c in enumerate(low) for _ in range(c))
        for mid in counts:
            for ys in lift(p,xs,p,mid):
                for high in counts:
                    for ks in lift(p,ys,p*p,high):
                        if ks[0] and len(set(ks))==p+1:
                            yield ks


def static_test(p):
    cols = [bytes(answer(p,n,k) for n in range(p**3)) for k in range(p**3)]
    count = 0
    for ks in cover_sets(p):
        count += 1
        seen = set()
        for row in zip(*(cols[k] for k in ks)):
            if row in seen:
                break
            seen.add(row)
        else:
            raise AssertionError(("smaller design",p,ks))
    return count


def split(p,row):
    it = iter(row)
    return [tuple(next(it) for _ in xs) for xs in groups(p)]


def recover(p,row):
    """Use the paired comparisons and then parse a single exceptional block."""
    assert p >= 5
    parts = split(p,row)
    marked = [x>y for x,y in (part for part in parts if len(part)==2)]
    possible = []
    for b in range(p):
        if marked != [-x <= b < p-y for x,y in (g for g in groups(p) if len(g)==2)]:
            continue
        clean = []
        shifted = set()
        for j,(xs,part) in enumerate(zip(groups(p),parts),1):
            if len(xs)==2:
                clean.append(part[0]-1 if b>=-xs[0] else part[1])
            else:
                if b+xs[0] >= p:
                    shifted.add(j)
                clean.append(part[0]-(j in shifted))
        outside = [j for j,v in enumerate(clean,1) if v!=1]
        if not outside:
            continue
        i,j = outside[0],outside[-1]
        a,c = (p-j,i-1) if clean[i-1]==0 else (p-i,j)
        for m in (c-1,c):
            if 0<=m<p and m+((m+1) in shifted)==c:
                n = (a*p+m)*p+b
                if tuple(answer(p,n,k) for k in design(p)) == row:
                    possible.append(n)
    assert len(possible)==1
    return possible[0]


def check(p):
    ks = design(p)
    assert min(ks)>0 and max(ks)<p**3 and len(set(ks))==p+(p+1)//3+(p==4)
    rows = set()
    for n in range(p**3):
        row = tuple(answer(p,n,k) for k in ks)
        if p in (2,3,5,7,11,13):
            assert row==tuple(valuation(p,n,k) for k in ks)
        if p>=5:
            assert recover(p,row)==n
        rows.add(row)
    assert len(rows)==p**3


def sk_check(p,n):
    ks = design(p)
    probes = [app(block(n,k,p,3),STOP,ZERO) for k in ks]
    row = tuple(read(term)[0] for term in probes)
    assert row == tuple(valuation(p,n,k) for k in ks)
    if p>=5:
        assert recover(p,row)==n
        # Both raw probes remain unevaluated inside the comparison.
        for g,part in zip(groups(p),split(p,probes)):
            if len(g)==2:
                marker = choose(V6,*part,ZERO,ZERO,I)
                assert read(marker)[0] == (-g[0] <= n%p < p-g[1])


def main(full):
    for p in range(2,14 if full else 8):
        check(p)
    cases = [(3,5),(5,23),(7,1),(7,49),(7,123),(7,127),(7,128),(7,300)]
    if full:
        cases = [(p,n) for p in (2,3,5,7) for n in range(p**3)]
    for p,n in cases:
        sk_check(p,n)
    print("SK rows checked",len(cases))
    # In base three compare the pruned generator against all four-subsets.
    full_sets = set(cover_sets(3))
    assert len(full_sets)==525 and (2,7,14,19) in full_sets
    if full:
        cols = [tuple(answer(3,n,k) for n in range(27)) for k in range(27)]
        good = {ks for ks in combinations(range(1,27),4)
                if len(set(zip(*(cols[k] for k in ks))))==27}
        assert len(good)==40 and good<=full_sets
    for p in ([4,5,7] if full else [4]):
        print("Insufficient designs after coverage tests",p,static_test(p))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    main(parser.parse_args().full)
