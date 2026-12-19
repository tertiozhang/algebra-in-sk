"""Adaptive carry questions, with complete small decision trees executed in SK."""
import argparse
from functools import lru_cache

from analyze import fmt
from carry_queries import valuation
from clock_bit import abstract
from kummer_blocks import DIGIT, STOP
from natural_numbers import K, app, numeral
from number_steps import ZERO
from sum_probes import read
from three_carries import answer


TURN = abstract("gxyzw",app("g","y","z","w","x"))
FIRST = abstract("xyzw","x")
NODE = abstract("qtuvwf",app("q","f",TURN,FIRST,"t","u","v","w","f"))
QUERY = abstract("tulf",app("f","t","u","l"))
high = app(DIGIT,"p","a","t",STOP)
ORACLE = abstract("pambtul",app(DIGIT,"p","b","l",app(DIGIT,"p","m","u",high),ZERO))


def digits(p,n):
    return n//(p*p),n//p%p,n%p


def compile_tree(p,tree):
    if isinstance(tree,int):
        return K,numeral(max(0,tree))  # -1 is unreachable
    k,children = tree
    query = app(QUERY,*map(numeral,digits(p,k)))
    return app(NODE,query,*(compile_tree(p,c) for c in children))


def execute(p,term,n):
    oracle = app(ORACLE,*map(numeral,(p,*digits(p,n))))
    return read((term,oracle))


def masks(p):
    result = []
    for k in range(1,p**3):
        cells = [0]*4
        for n in range(p**3):
            cells[answer(p,n,k)] |= 1<<n
        result.append(tuple(cells))
    return result


def plan(p,depth):
    """Exact bounded search. -1 is an empty branch. None means impossible."""
    tests = masks(p)

    @lru_cache(None)
    def solve(pool,left):
        if pool.bit_count()<=1:
            return pool.bit_length()-1
        if pool.bit_count()>4**left:
            return None
        options = {}
        for k,test in enumerate(tests,1):
            parts = tuple(pool & cell for cell in test)
            largest = max(part.bit_count() for part in parts)
            if largest>4**(left-1) or pool in parts:
                continue
            # The feasibility test does not depend on the order of answers.
            partition = tuple(sorted(part for part in parts if part))
            options.setdefault(partition,(largest,k,parts))
        for _,k,parts in sorted(options.values()):
            if all(solve(part,left-1) is not None
                   for part in sorted(parts,key=int.bit_count,reverse=True)):
                return k,tuple(solve(part,left-1) for part in parts)
        return None

    result = solve((1<<(p**3))-1,depth)
    solve.cache_clear()
    return result


def trace(p,tree,n):
    path = []
    while not isinstance(tree,int):
        k,children = tree
        r = valuation(p,n,k)
        path.append((k,r))
        tree = children[r]
    assert tree==n
    return path


def terms():
    result = {name:fmt(t).upper() for name,t in
              (("turn",TURN),("first",FIRST),("query",QUERY),("node",NODE),("oracle",ORACLE))}
    result["trees"] = {str(p):plan(p,d) for p,d in [(2,2),(3,3),(5,5)]}
    return result


def bits(n):
    return (n-1).bit_length()


def adaptive(p,n):
    """Top digit first, then compare the two remaining digits together."""
    low,high = 0,p
    path = []
    while high-low>1:
        mid = (low+high)//2
        k = (p-mid)*p*p
        r = answer(p,n,k)
        path.append((k,r))
        if r:
            low = mid
        else:
            high = mid
    a = low
    m0,m1,b0,b1 = 0,p,0,p
    while m1-m0+b1-b0>2:
        size = m1-m0+b1-b0-1
        h = (m0+m1+1)//2
        x = (b0+b1+1)//2
        k = (p-a-1)*p*p+(p-h)*p+p-x
        assert 0<k<p**3
        r = answer(p,n,k)
        path.append((k,r))
        carry = r%2
        if carry:
            b0 = x
        else:
            b1 = x
        if r>=2:
            m0 = max(m0,h-carry)
        else:
            m1 = min(m1,h-carry)
        assert m0<m1 and b0<b1 and m1-m0+b1-b0-1<=(size+1)//2
    assert (a*p+m0)*p+b0==n
    return path


def main(full):
    for p,d in [(2,2),(3,3),(5,5)]+([(7,6)] if full else []):
        assert plan(p,d-1) is None
        tree = plan(p,d)
        assert tree is not None
        paths = [trace(p,tree,n) for n in range(p**3)]
        assert max(map(len,paths))==d
        term = compile_tree(p,tree)
        starts = range(p**3) if full else [0,1,p**3//2,p**3-1]
        for n in starts:
            assert execute(p,term,n)[0]==n
        print("Optimum",p,d,"first length",tree[0],"SK rows",len(starts))
    for p in range(2,24 if full else 10):
        depth = max(len(adaptive(p,n)) for n in range(p**3))
        assert depth==bits(p)+bits(2*p-1)
    print("Top-first bounds verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    main(parser.parse_args().full)
