"""Consecutive pair clues. Host implication solver and a closed SK search."""
from collections import defaultdict
from itertools import combinations, product
from math import gcd, lcm, prod

from analyze import fmt
from clock_bit import abstract, app, leaves
from factorial_zeros import factors
from lamp_matching import YES, NO
from sk_engine import reduce_both


def alternatives(clues):
    """(i,j,shared) tests gcd(x+i,x+j)>1. Forbid residues before branching."""
    banned = defaultdict(set)
    rows = []
    for i, j, shared in clues:
        if not 0 <= i < j:
            raise ValueError("Expected increasing offsets")
        row = [(p, -i % p) for p, _ in factors(j-i)]
        if shared:
            rows.append(row)
        else:
            for p, r in row:
                banned[p].add(r)
    if any(len(rs) == p for p, rs in banned.items()):
        return [()], banned
    return [tuple((p,r) for p,r in row if r not in banned[p]) for row in rows], banned


def combine(choices):
    x, step = 0, 1
    for p, r in choices.items():
        x += step*((r-x)*pow(step, -1, p) % p)
        step *= p
    return x or step


def thin(clues):
    """Keep a rational row basis of the positive tests. Keep every negative."""
    kept, basis = [], {}
    for i,j,bit in clues:
        if not bit:
            kept.append((i,j,bit))
            continue
        coeff = {():1}
        for p,_ in factors(j-i):
            r = -i % p
            coeff = {**{a+(p,):v for a,v in coeff.items()},
                     **{a:-r*v for a,v in coeff.items() if r}}
        while coeff:
            pivot = max(coeff)
            if pivot not in basis:
                kept.append((i,j,bit))
                basis[pivot] = coeff
                break
            other = basis[pivot]
            v, w = coeff[pivot], other[pivot]
            diff = {a:w*coeff.get(a,0)-v*other.get(a,0) for a in coeff.keys() | other.keys()}
            scale = gcd(*diff.values())
            coeff = {a:b//scale for a,b in diff.items() if b}
    return kept


def two(rows):
    """Boolean variable per row. Literal 2*i+t selects option t."""
    if not all(1 <= len(row) <= 2 for row in rows):
        raise ValueError("Need one or two options per row")
    opts = [row[t % len(row)] for row in rows for t in range(2)]
    graph = [[] for _ in opts]
    back = [[] for _ in opts]
    for a, (p,r) in enumerate(opts):
        for b, (q,s) in enumerate(opts):
            if p == q and r != s:
                graph[a].append(b ^ 1)
                back[b ^ 1].append(a)
    seen, order = set(), []
    for root in range(len(opts)):
        stack = [root]
        while stack:
            v = stack.pop()
            if v < 0:
                order.append(~v)
            elif v not in seen:
                seen.add(v)
                stack.append(~v)
                stack.extend(graph[v])
    comp = {}
    for k, root in enumerate(reversed(order)):
        stack = [root]
        while stack:
            v = stack.pop()
            if v not in comp:
                comp[v] = k
                stack.extend(back[v])
    if any(comp[v] == comp[v^1] for v in comp):
        return None
    return dict(opts[v] for v in comp if comp[v] > comp[v^1])


def solve(clues):
    rows, banned = alternatives(clues)
    def visit(rs):
        if not all(rs):
            return None
        long = [row for row in rs if len(row) > 2]
        if not long:
            return two(rs)
        for p, r in min(long, key=len):
            rest = [tuple(t for t in row if t[0] != p)
                    for row in rs if (p,r) not in row]
            result = visit(rest)
            if result is not None:
                return {**result, p:r}
        return None
    solution = visit(rows)
    if solution is None:
        return None
    for p, bad in banned.items():
        if p not in solution:
            solution[p] = next(r for r in range(p) if r not in bad)
    return combine(solution)


def encode(formula):
    """Variables named by primes. True asks for residue 1, false for 0."""
    result = []
    base = 0
    for clause in formula:
        d = prod(p for p, _ in clause)
        if len(dict(clause)) != len(clause):
            raise ValueError("Simplify repeated variables first")
        a = base + (-combine(dict(clause))-base) % d
        result.append((a, a+d, True))
        base = a+d+1
    return result


def accepts(x, clues):
    return all((gcd(x+i,x+j)>1) == bit for i,j,bit in clues)


BASE = [(0,6,True), (2,8,True), (3,9,True)]
CASES = [BASE, BASE+[(5,11,True)], BASE+[(5,35,True)]]

PICK = abstract("fz", app("f", YES, app("f", NO, "z")))
GATE = abstract("btz", app("b", ("t","z"), "z"))
NEG = abstract("u", app("u", NO, YES))
OR = abstract("uv", app("u", YES, "v"))


def program(clues):
    """Compile positive rows using only residues 0 and 1. Try 1 first."""
    if any(not bit for _,_,bit in clues):
        raise ValueError("SK search expects positive pairs")
    rows, _ = alternatives(clues)
    if any(r > 1 for row in rows for _, r in row):
        raise ValueError("Only binary residue choices in this compiler")
    ps = sorted({p for row in rows for p,_ in row})
    names = {p:"v"+str(p) for p in ps}
    body = abstract("zcd", app("c", *names.values()))
    checks = defaultdict(list)
    for row in rows:
        if not row:
            return ps, NO
        bits = [names[p] if r else (NEG,names[p]) for p,r in row]
        test = bits[-1]
        for b in reversed(bits[:-1]):
            test = app(OR, b, test)
        checks[max(p for p,_ in row)].append(test)
    for p in reversed(ps):
        for test in reversed(checks[p]):
            body = app(GATE, test, body)
        body = (PICK, abstract([names[p]], body))
    return ps, (body, NO)


def run_sk(clues):
    ps, term = program(clues)
    ans, cost = reduce_both(app(term, "hit", "miss"), 500000)
    if ans == "miss":
        return None, cost
    phases = {}
    for p in reversed(ps):
        ans, bit = ans
        assert bit in (YES, NO)
        phases[p] = int(bit == YES)
    assert ans == "hit"
    return combine(phases), cost


def terms():
    result = []
    for clues in CASES:
        ps, term = program(clues)
        result.append(dict(primes=ps, pairs=[(i,j) for i,j,_ in clues],
                           term=fmt(term).upper()))
    return dict(examples=result)

def audit_basis():
    pool = [(i,i+d,True) for d in (6,10,15,30) for i in (0,1,2)]
    for mask in range(1 << len(pool)):
        c = [row for k,row in enumerate(pool) if mask >> k & 1]
        kept = thin(c)
        assert len(kept) <= 8
        assert all(accepts(n,c)==accepts(n,kept) for n in range(1,31))
    for k in range(1,6):
        primes = (2,3,5,7,11)[:k]
        rows = [tuple(zip(primes,b)) for b in product((0,1),repeat=k)]
        c = encode(rows)
        assert thin(c) == c and solve(c) is None
        for index,row in enumerate(rows):
            x = combine({p:1-b for p,b in row})
            assert [accepts(x,[t]) for t in c] == [j != index for j in range(len(c))]
    for k,x in enumerate((1,3,4,6)):
        c = CASES[1][:k]+CASES[1][k+1:]
        assert run_sk(c)[0] == x
    full = [(i,i+30,True) for i in range(30)]
    assert len(thin(full)) == 8
    print("basis systems", 1 << len(pool), "sharp through five primes")


def main():
    audit_basis()

    def check(c):
        x = solve(c)
        cycle = lcm(*(j-i for i,j,_ in c))
        witness = next((n for n in range(1,cycle+1) if accepts(n,c)), None)
        assert (x is None) == (witness is None)
        assert x is None or (1 <= x <= cycle and accepts(x,c))
        return witness

    # Independent gcd enumeration over complete periods. Include negative clues.
    pool = [(i,i+d) for d in (1,2,3,4,5,6,10,12,15,30) for i in range(4)]
    tested = 0
    for size in range(4):
        for pairs in combinations(pool, size):
            for signs in product((True,False), repeat=size):
                check([(i,j,s) for (i,j),s in zip(pairs,signs)])
                tested += 1
    assert solve([(0,2,False),(1,3,False)]) is None
    assert solve([(0,2,True),(0,2,False)]) is None
    print("signed cases", tested)

    triples = [tuple(zip((2,3,5), bits)) for bits in product((0,1),repeat=3)]
    costs = []
    for mask in range(256):
        clauses = [row for k,row in enumerate(triples) if mask >> k & 1]
        c = encode(clauses)
        assert all(t[1] < u[0] for t,u in zip(c,c[1:]))
        witness = check(c)
        bits = list(product((1,0), repeat=3))
        assignments = [dict(zip((2,3,5),b)) for b in bits]
        good = [a for a in assignments if all(any(a[p]==r for p,r in row)
                                              for row in clauses)]
        assert bool(good) == (witness is not None)
        for a in assignments:
            assert accepts(combine(a),c) == (a in good)
        y, cost = run_sk(c)
        assert y == (combine(good[0]) if c and good else witness)
        costs.append(cost)
    print("triple systems", len(costs), "max steps", max(costs))
    for c, expected in zip(CASES, (6,None,30)):
        x,cost = run_sk(c)
        assert x == expected == check(c)
        print("pairs",len(c),"start",x,"leaves",leaves(program(c)[1]),"steps",cost)
    for c in ([], [(0,1,True)], [(0,2,True)], [(0,2,True),(1,3,True)]):
        x, _ = run_sk(c)
        assert x == check(c)
    for c in ([(0,2,False)], [(1,4,True)]):
        try:
            program(c)
        except ValueError:
            continue
        raise AssertionError("unsupported input accepted")


if __name__ == "__main__":
    main()
