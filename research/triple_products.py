"""Which sums admit two different unordered positive triples with the same product?"""
from collections import defaultdict
from itertools import combinations
from math import isqrt, prod

from analyze import fmt
from clock_bit import abstract
from divisor_levels import SUB
from forward_steps import AT
from midpoints import READER, TRIPLE
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from partitions import number, reduce_both
from rational_paths import PAIR
from ruler_distances import read

DOUBLE = abstract("a", app(PLUS, "a", "a"))
TREBLE = abstract("a", app(PLUS, "a", (DOUBLE, "a")))
left = app(TRIPLE, "u", (DOUBLE, "v"), (TREBLE, "z"))
right = app(TRIPLE, (DOUBLE, "u"), (TREBLE, "v"), "z")
TURN = abstract("uvzh", app("h", left, right))
# Three equally spaced factors u, z=u+t, v=z+t. Rotate coefficients 1,2,3.
place = abstract("utz", app(TURN, "u", app(PLUS, "z", "t"), "z"))
FORGE = abstract("ut", app(place, "u", "t", app(PLUS, "u", "t")))
pick = abstract("qt", app(FORGE, app(SUB, "q", "t"), "t"))
split = abstract("qr", app(pick, "q", (NEXT, "r")))
AUTO = abstract("n", app(DIV, (P, "n"), numeral(6), split))
VOLUME = abstract("x", ("x", abstract("abc", app(B, "a", app(B, "b", "c")))))
GROW = abstract("x", ("x", abstract("abc", app(TRIPLE, (NEXT, "a"), (NEXT, "b"), (NEXT, "c")))))


def catalogue(s):
    groups = defaultdict(list)
    for a in range(1, s//3+1):
        for b in range(a, (s-a)//2+1):
            c = s-a-b
            groups[a*b*c].append((a,b,c))
    return groups


def recover(s, p):
    """Independently reconstruct by testing the smallest factor and a perfect square."""
    result = []
    for a in range(1, s//3+1):
        if p % a:
            continue
        disc = (s-a)**2 - 4*(p//a)
        if disc < 0:
            continue
        root = isqrt(disc)
        b, odd = divmod(s-a-root, 2)
        if not odd and root*root == disc and b >= a:
            result.append((a,b,s-a-b))
    return result


def witness(u, t):
    assert u > 0 and t > 0
    z, v = u+t, u+2*t
    return (u,2*v,3*z), (2*u,3*v,z)


def parameters(s):
    """Every z with s/7 < z < s/6 gives one, in increasing product order."""
    return [(7*z-s, s-6*z) for z in range(s//7+1, (s-1)//6+1)]


# A base rule either replaces the general answer with a checked small outcome,
# or passes it through. The infinite tail always uses the general construction.
SOME = abstract("vyn", ("y", "v"))
again = abstract("gh", app("h", I, ("g", "g")))
ASK = abstract("nr", app(AT, "n", "r", (SOME, (AUTO, "n"))))


def base_rules():
    rules = again, again
    for n in reversed(range(43)):
        rule = I
        if not parameters(n):
            pair = next((v[:2] for v in catalogue(n).values() if len(v)>1), None)
            if pair:
                rows = [app(TRIPLE, *(numeral(x) for x in row)) for row in pair]
                rule = K, (SOME, app(PAIR, *rows))
            else:
                rule = K, ZERO
        rules = app(PAIR, rule, rules)
    return rules


def unpack(pair, side):
    # Read three Church actions together. No host rearrangement inside the SK run.
    term = app(pair, side, app(READER, "tag", "f", "x"))
    out, cost = reduce_both(term)
    ((tag,a),b),c = out
    assert tag == "tag"
    return (number(a),number(b),number(c)), cost


def audit():
    ties = {}
    queried = 0
    for s in range(1, 101):
        groups = catalogue(s)
        for p, rows in groups.items():
            assert recover(s,p) == rows
            assert len({prod(x+1 for x in row) for row in rows}) == len(rows)
            queried += 1
        ties[s] = {p: rows for p,rows in groups.items() if len(rows)>1}
        products = []
        for u,t in parameters(s):
            x,y = witness(u,t)
            p = prod(x)
            assert p==prod(y) and min(x)<min(y) and sum(x)==sum(y)==s
            assert {tuple(sorted(x)),tuple(sorted(y))} <= set(ties[s][p])
            products.append(p)
        assert all(a<b for a,b in zip(products,products[1:]))
        assert len(parameters(s+42)) == len(products)+1
    assert [s for s in range(1,43) if not ties[s]] == [*range(1,13),15,18]
    assert ties[13] == {36:[(1,6,6),(2,2,9)]}
    print("reconstructed sum/product queries:", queried)
    print("small sums needing witnesses outside this family:",
          [s for s in range(1,43) if ties[s] and not parameters(s)])
    templates = [(a,b,c) for a,b,c in combinations(range(1,13),3)
                 if a+3*b+2*c == b+3*c+2*a]
    assert templates == [(a,b,c) for a,b,c in combinations(range(1,13),3) if a+c == 2*b]
    print("coefficient triples out of 220:", len(templates), "first:", templates[0])


def audit_sk():
    costs = []
    for u in range(1,5):
        for t in range(1,5):
            pair = app(FORGE,numeral(u),numeral(t))
            for side,row in zip((K,ZERO),witness(u,t)):
                got,steps = unpack(pair,side)
                assert got == row
                costs.append(steps)
    for s in (13,19,43,44,48,49):
        pair = app(AUTO,numeral(s))
        for side,row in zip((K,ZERO),witness(*parameters(s)[-1])):
            got,steps = unpack(pair,side)
            assert got == row
            costs.append(steps)
    for side,expected in ((K,98),(ZERO,90)):
        triple = app(FORGE,I,I,side)
        for term,target in ((triple,36),((GROW,triple),expected)):
            got,steps = read((VOLUME,term))
            assert got == target
            costs.append(steps)
    rules = base_rules()
    for n in range(51):
        option = app(ASK, numeral(n), rules)
        value, steps = read(app(option, (K,I), ZERO))
        expected = {p: rows for p, rows in catalogue(n).items() if len(rows)>1}
        assert value == bool(expected)
        costs.append(steps)
        if expected:
            pair = app(option, I, ZERO)
            a, c1 = unpack(pair, K)
            b, c2 = unpack(pair, ZERO)
            assert sum(a)==sum(b)==n and prod(a)==prod(b)
            assert sorted(a)!=sorted(b) and tuple(sorted(a)) in expected[prod(a)]
            costs.extend((c1,c2))
    print("two-reducer observations and peak steps:", len(costs), max(costs))


def build():
    return {name:fmt(term).upper() for name,term in
            (("forge",FORGE),("ask",ASK),("rules",base_rules()),("grow",GROW),("volume",VOLUME))}


if __name__ == "__main__":
    audit()
    audit_sk()
