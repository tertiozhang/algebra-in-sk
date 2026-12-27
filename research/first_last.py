"""Infer identities from two SK programs, search tiny models, and realize the hybrid."""
from collections import defaultdict
from itertools import combinations, permutations, product

from clock_bit import S, K, T, F, abstract, app, leaves
from analyze import next_sk
from check_synthesis import upper
from transfer.terms import step


def normalize(t):
    limit = 500
    for used in range(limit + 1):
        u = next(next_sk(t), None)
        if u is None:
            return t
        if used == limit:
            break
        assert step(upper(t)) == upper(u)
        t = u
    raise RuntimeError("reduction budget exceeded")


def evaluate(t, op):
    if isinstance(t, str):
        return t
    return normalize(app(op, evaluate(t[0], op), evaluate(t[1], op)))


def symbols(t):
    return t if isinstance(t, str) else symbols(t[0]) + symbols(t[1])


def contract(t, rules):
    if isinstance(t, str):
        return t
    t = tuple(contract(child, rules) for child in t)
    for lhs, rhs in rules:
        env = {}

        def match(pattern, value):
            if isinstance(pattern, str):
                return env.setdefault(pattern, value) == value
            return (isinstance(value, tuple) and match(pattern[0], value[0])
                    and match(pattern[1], value[1]))

        def replace(e):
            return env[e] if isinstance(e, str) else tuple(map(replace, e))

        if match(lhs, t):
            return contract(replace(rhs), rules)
    return t


def contractions(groups):
    # Try smaller left sides first, preferring more distinct variables at equal size.
    candidates = [(t, group[0]) for group in groups for t in group[1:]]
    rules = []
    def priority(eq):
        names = symbols(eq[0])
        return len(names), -len(set(names)), names

    for lhs, rhs in sorted(candidates, key=priority):
        if contract(lhs, rules) == contract(rhs, rules):
            continue
        # Require strict decrease even after substituting arbitrary trees.
        a, b = symbols(lhs), symbols(rhs)
        if len(a) > len(b) and all(a.count(x) >= b.count(x) for x in set(b)):
            rules.append((lhs, rhs))
    return rules


def infer():
    variables = list("xyz")
    pairs = list(product(variables, repeat=2))
    triples = list(product(pairs, variables)) + list(product(variables, pairs))
    classes = defaultdict(list)
    for t in variables + pairs + triples:
        signature = tuple(evaluate(t, op) for op in (K, (S,K)))
        classes[signature].append(t)
    shared = [(a,b) for group in classes.values() for a,b in combinations(group,2)]
    laws = contractions(classes.values())
    assert all(contract(a, laws) == contract(b, laws) for a,b in shared)
    # The specialized table search below implements exactly these inferred rules.
    x,y,z = variables
    assert laws == [((x,x),x), (((x,y),z),(x,z)), ((x,(y,z)),(x,z))]
    print("terms, signatures, shared equations:", sum(map(len,classes.values())),
          len(classes), len(shared))
    print("inferred contractions:", laws)
    return shared


def models(n, omit=None, first_violation=False):
    """Generic tables with no imposed symmetry, unit, coordinates or projection."""
    a = range(n)
    t = [[None]*n for _ in a]
    if omit != 0:
        for x in a:
            t[x][x] = x
    cells = [(x,y) for x,y in product(a,repeat=2) if t[x][y] is None]

    def consistent():
        for x,z in product(a,repeat=2):
            target = t[x][z]
            if target is None:
                continue
            for y in a:
                u,v = t[x][y], t[y][z]
                if omit != 1 and u is not None and t[u][z] not in (None,target):
                    return False
                if omit != 2 and v is not None and t[x][v] not in (None,target):
                    return False
        return True

    def fill(i):
        if i == len(cells):
            violations = [any(t[x][x]!=x for x in a),
                          any(t[t[x][y]][z]!=t[x][z] for x,y,z in product(a,repeat=3)),
                          any(t[x][t[y][z]]!=t[x][z] for x,y,z in product(a,repeat=3))]
            assert not any(v for j,v in enumerate(violations) if j!=omit)
            if not first_violation or violations[omit]:
                yield tuple(map(tuple,t))
            return
        x,y = cells[i]
        for v in a:
            t[x][y] = v
            if consistent():
                yield from fill(i+1)
        t[x][y] = None
    yield from fill(0)


def canonical(t):
    return min(tuple(p.index(t[x][y]) for x in p for y in p)
               for p in permutations(range(len(t))))


def grid(t):
    # Recover coordinates only after enumeration, by equality of rows and columns.
    rows = list(dict.fromkeys(t))
    cols = list(dict.fromkeys(zip(*t)))
    pairs = [(rows.index(r), cols.index(c)) for r,c in zip(t,zip(*t))]
    assert len(set(pairs)) == len(t) == len(rows)*len(cols)
    for i,j in product(range(len(t)),repeat=2):
        assert pairs[t[i][j]] == (pairs[i][0],pairs[j][1])
    return len(rows),len(cols)


def check_small(shared):
    for n in range(1,5):
        found = list(models(n))
        types = {canonical(t):grid(t) for t in found}
        print("size, labelled, up to isomorphism, grids:",n,len(found),len(types),sorted(types.values()))
        assert len(found) == (1,2,2,8)[n-1]
        for t in found:
            for values in product(range(n), repeat=3):
                env = dict(zip("xyz",values))
                def val(e):
                    return env[e] if isinstance(e,str) else t[val(e[0])][val(e[1])]
                assert all(val(a)==val(b) for a,b in shared)
        if n == 4:
            hybrid = next(t for t in found if grid(t)==(2,2))
            print("hybrid:",hybrid)
    for i in range(3):
        for n in range(1,5):
            counter = next(models(n,omit=i,first_violation=True),None)
            if counter is not None:
                print("omit law",i+1,"first counterexample:",counter)
                break
        else:
            raise AssertionError("no independence certificate")


# The finite elements are represented by normal forms of closed SK pairs.
PAIR = abstract("abu",app("u","a","b"))
JOIN = abstract("pq",app(PAIR,("p",T),("q",F)))


def check_sk():
    # Stronger than 16 ground checks: x,y,z,w are fresh, irreducible symbols.
    a,b,c,d = "xyzw"
    for vals in [(a,b,c,d), *product((F,T), repeat=4)]:
        x,y,z,w = vals
        lhs = app(JOIN,app(PAIR,x,y),app(PAIR,z,w))
        rhs = app(PAIR,x,w)
        assert normalize(lhs) == normalize(rhs)
    print("pure SK verified: all 16 entries and open pair law; leaves:",leaves(JOIN))


if __name__ == "__main__":
    check_small(infer())
    check_sk()
