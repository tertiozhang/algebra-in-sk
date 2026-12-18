"""Synthesize a single rank list for several polynomial equalities at once."""
import argparse
from collections import defaultdict, deque
from itertools import product
from math import factorial, prod

from clock_bit import abstract
from natural_numbers import K, app
from number_steps import ZERO
from sk_engine import reduce_both
from sk_proof_cost import program, proof
from sk_proof_rotation import expression, rotate_program

BOTH = abstract("uvc",app("u","c",("v","c"),ZERO))


def probes(k):
    if k<1:
        raise ValueError("choose a positive exponent")
    n = 2**k
    words = ["".join("y" if i>>j&1 else "x" for i in range(n)) for j in range(k)]
    words.append(words[0].translate(str.maketrans("xy","yx")))
    assert all(w.count("y")==n//2 for w in words)
    return tuple((w+"x","x"+w) for w in words)


def solve(rows):
    """Find one common matching and count all, without knowing the permutation."""
    if not rows or len({len(side) for row in rows for side in row})!=1:
        raise ValueError("supply a nonempty rectangular array")
    pos,neg = zip(*rows)
    origins = defaultdict(deque)
    for i,column in enumerate(zip(*neg)):
        origins[column].append(i)
    count = prod(factorial(len(group)) for group in origins.values())
    # Fenwick tree of positions not yet removed. Initially every slot is live.
    n = len(neg[0])
    tree = [i&-i for i in range(n+1)]
    ranks = []
    for column in zip(*pos):
        if not origins[column]:
            return 0,None
        position = origins[column].popleft()
        j,rank = position,0
        while j:
            rank += tree[j]
            j -= j&-j
        ranks.append(rank)
        j = position+1
        while j<=n:
            tree[j] -= 1
            j += j&-j
    return count,tuple(ranks)


def fuse(rows):
    """Encode each column as a squarefree monomial, preserving all positions."""
    def monomial(column):
        if not set(column)<={"x","y"}:
            raise ValueError("two letters required")
        return "*".join(f"a{i}" for i,c in enumerate(column) if c=="y") or "1"

    if not rows or len({len(side) for row in rows for side in row})!=1 or not rows[0][0]:
        raise ValueError("nonempty rectangular array required")
    return tuple(expression([monomial(c) for c in zip(*side)]) for side in zip(*rows))


def joint_search(rows,*,budget=40000000):
    from sk_matching import extract,decide
    args = fuse(rows)
    # Neither computation receives the host solution or a proposed ordering.
    ranks,read_cost = extract(*args,budget)
    ok,cost = decide(*args,budget,with_proof=True)
    assert ok==(ranks is not None)
    assert ranks==solve(rows)[1]
    return ranks,read_cost,cost


def together(checkers,certificate,budget=12000000):
    """The full closed conjunction accepts a single proof argument."""
    checks = (K,K)
    for t in reversed(checkers):
        checks = app(BOTH,t,checks)
    out,cost = reduce_both(app(checks,certificate,"yes","no"),budget)
    assert out in ("yes","no")
    return out=="yes",cost


def execute(k):
    rows = probes(k)
    n = 2**k
    count,ranks = solve(rows)
    assert count==1 and ranks==(1,)*n+(0,)
    assert solve(rows[:-1])[0]==2
    checkers = [program(expression(a),expression(b))[1] for a,b in rows]
    answer,read_cost,checked = joint_search(rows)
    assert answer==ranks
    print(n+1,"slots, fused readback",read_cost,"fused search + check",checked,flush=True)
    shared = rotate_program(k)
    passed,work = together(checkers,shared.term)
    assert passed
    print(n+1,"slots",len(rows),"tests",shared.size,"leaves",work,"joint steps",flush=True)
    if k<=6:
        other = proof((0,)+(1,)*(n-1)+(0,),True)
        assert together(checkers[:-1],other)[0]
        assert not together(checkers,other)[0]
        assert together(checkers,proof(ranks,True))[0]


def brute(rows):
    n = len(rows[0][0])
    answers = []
    for r in product(*(range(j) for j in range(n,0,-1))):
        pool = list(range(n))
        order = [pool.pop(i) for i in r]
        if all(a=="".join(b[i] for i in order) for a,b in rows):
            answers.append(r)
    return len(answers),answers[0] if answers else None


def audit():
    from itertools import permutations
    # Non-rotation targets and incompatible rows.
    words = ["".join(w) for w in product("xy",repeat=3)]
    equations = list(product(words,repeat=2))
    for rows in product(equations,repeat=2):
        expected = brute(rows)
        assert solve(rows)==expected
        assert joint_search(rows)[0]==expected[1]
    for order in permutations(range(5)):
        rows = tuple(("".join(b[i] for i in order),b) for a,b in probes(2))
        expected = brute(rows)
        assert expected[0]==1 and expected==solve(rows)
        assert joint_search(rows)[0]==expected[1]
    for r in product("xy",repeat=4):
        rows = (("xy",r[0]+r[1]),("xy",r[2]+r[3]))
        assert joint_search(rows)[0]==brute(rows)[1]
    # All individual equations hold. Two different permutations are needed.
    clash = (("xy","xy"),("xy","yx"))
    assert joint_search(clash)[0] is None
    for k in range(1,7):
        execute(k)
    for k in range(7,13):
        assert solve(probes(k))==(1,(1,)*(2**k)+(0,))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__,
        epilog="Large powers automatically use the Python reducers unless an engine is forced.")
    parser.add_argument("--power",type=int,choices=range(1,11))
    option = parser.parse_args()
    if option.power:
        import os
        import subprocess
        import sys
        # Avoid a known native workspace limit on these optional large terms.
        # Respect an explicit choice of engine and leave imports unaffected.
        if option.power>=8 and os.environ.get("SK_ENGINE","auto")=="auto":
            print("Large replay: using SK_ENGINE=python",flush=True)
            subprocess.run([sys.executable,"-B",__file__,"--power",str(option.power)],
                           env=dict(os.environ,SK_ENGINE="python"),check=True)
        else:
            execute(option.power)
    else:
        audit()
