"""A single recovery law, a checked equational derivation and four-slot SK models."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, app
from partitions import reduce_both
from permutation_roots import observe, router


def derivation():
    """Check each contextual substitution. A triple is M, a letter is a variable."""
    a, b, c, d, x, y, z, u, v = "abcdxyzuv"
    rules = {"L": ("abcd", (a, (a,c,d), (b,c,d)), b)}
    steps = 0

    def prove(name, variables, left, right, *chain):
        nonlocal steps
        def subst(t):
            if isinstance(t, str):
                return env[t]
            return tuple(map(subst, t))

        def rewrite(t, path):
            if not path:
                assert t == subst(src), (name, rule, t, subst(src))
                return subst(dst)
            i = path[0]
            assert isinstance(t, tuple) and 0 <= i < 3
            return t[:i] + (rewrite(t[i], path[1:]),) + t[i+1:]

        t = left
        for rule, path, args in chain:
            vs, src, dst = rules[rule.lstrip("-")]
            if rule.startswith("-"):
                src, dst = dst, src
            assert len(vs) == len(args)
            env = dict(zip(vs, args))
            t = rewrite(t, path)
            steps += 1
        assert t == right, (name, t, right)
        rules[name] = (variables, left, right)

    # D. A move sending x to y is available directly from L.
    p = (x,x,x), (y,x,x)
    prove("D", "xy", (x,y,y), x,
          ("-L", (1,), (x,y,x,x)), ("-L", (2,), (x,y,x,x)),
          ("L", (), (x,x,*p)))
    prove("U", "xy", (x,x,y), y,
          ("-D", (1,), (x,x)), ("-D", (2,), (y,x)),
          ("L", (), (x,y,x,x)))
    # R. A move is determined by where it sends one given point.
    pa, pb = (a,c,d), (b,c,d)
    prove("R", "abcd", (a,b,pb), pa,
          ("-L", (1,), (a,b,c,d)), ("-U", (2,), (pa,pb)),
          ("L", (), (a,pa,pa,pb)))
    prove("I", "xabcd", (x,pa,pb), (x,a,b),
          ("-R", (), (x,a,pa,pb)), ("L", (2,), (a,b,c,d)))
    prove("C", "abcd", (pa,a,b), pb,
          ("-I", (), (pa,a,b,c,d)), ("U", (), (pa,pb)))
    prove("S", "xyz", (x,y,z), (z,y,x),
          ("-C", (), (y,x,y,z)), ("U", (0,), (y,z)))
    prove("A", "xyzuv", ((x,y,z),u,v), (x,y,(z,u,v)),
          ("S", (0,), (x,y,z)), ("-R", (), ((z,y,x),z,u,v)),
          ("C", (), (z,(z,u,v),y,x)), ("S", (), ((z,u,v),y,x)))
    return steps


# The 16-leaf term composes three actions. Its arguments are also SK programs.
M = app(B, (B,B), B)
ADD = abstract("moxy", app("m","x","o","y"))
NEG = abstract("mox", app("m","o","x","o"))
MOVE = abstract("muvx", app("m","x","u","v"))


def compose(f, g):
    return tuple(f[j] for j in g)


def slots(n):
    return product(range(n), repeat=n)


def filtered(n):
    # From M(x,x,x)=x and the two cancellation laws. No permutation or
    # distinguished element is required in the input.
    buckets = defaultdict(list)
    for x in slots(n):
        xx = compose(x, x)
        if compose(xx, x) == x:
            buckets[xx].append(x)
    return buckets


def valid(rows, word):
    i, j, k = word
    t = {}
    for p in product(rows, repeat=3):
        r = compose(p[i], compose(p[j], p[k]))
        if r not in rows:
            return False
        t[p] = r
    return all(t[a,t[a,c,d],t[b,c,d]] == b for a,b,c,d in product(rows, repeat=4))


WORDS = tuple(permutations(range(3)))


def solutions(n, prune=True):
    groups = filtered(n).values() if prune else [tuple(slots(n))]
    return [(w, rows) for bucket in groups for rows in combinations(bucket, 4)
            for w in WORDS if valid(rows, w)]


def program(w):
    if w == (0,1,2):
        return M
    x, y, z = ("xyz"[i] for i in w)
    return abstract("xyz", app(B, x, app(B, y, z)))


def kind(rows):
    o = rows[0]
    count = sum(compose(x, compose(o, x)) == o for x in rows)
    return {2: "C4", 4: "V4"}[count]


def build():
    def code(t):
        return fmt(t).upper()
    examples = [{"kind": kind(rows), "slots": ["".join(map(str,p)) for p in rows],
                 "terms": [code(router(p)) for p in rows]}
                for w, rows in solutions(4) if w == (0,1,2)]
    return dict(op=code(M), add=code(ADD), neg=code(NEG), move=code(MOVE),
                examples=examples)


def evaluate(w, rows):
    op = program(w)
    items = [router(p) for p in rows]
    def get(t):
        return rows.index(observe(t, 4))
    indices = range(4)
    t = {}
    i, j, k = w
    for triple in product(indices, repeat=3):
        x, y, z = (items[a] for a in triple)
        v = get(app(op, x, y, z))
        f, g, h = (rows[triple[a]] for a in (i,j,k))
        assert rows[v] == compose(f, compose(g, h))
        t[triple] = v
    for a,b,c,d in product(indices, repeat=4):
        assert t[a,t[a,c,d],t[b,c,d]] == b
    # One nested example per model without reading the intermediate values.
    a,b,c,d = items
    assert get(app(op, a, app(op,a,c,d), app(op,b,c,d))) == 1
    if w != (0,1,2):
        return
    for o in indices:
        plus = {(x,y): get(app(ADD,M,items[o],items[x],items[y]))
                for x,y in product(indices, repeat=2)}
        assert sum(plus[x,x] == o for x in indices) == (2 if kind(rows) == "C4" else 4)
        for x in indices:
            neg = get(app(NEG,M,items[o],items[x]))
            assert neg == t[o,x,o] and plus[x,neg] == plus[neg,x] == o
            assert plus[x,o] == plus[o,x] == x
        for x,y,z in product(indices, repeat=3):
            assert plus[x,y] == plus[y,x] == t[x,o,y]
            assert plus[plus[x,y],z] == plus[x,plus[y,z]]
            assert plus[plus[x,t[o,y,o]],z] == t[x,y,z]
        for u in indices:
            move = [get(app(MOVE,M,items[o],items[u],x)) for x in items]
            assert sorted(move) == list(indices) and move[o] == u
            assert all(move[x] == t[x,o,u] for x in indices)
            for x,y in product(indices, repeat=2):
                assert move[plus[x,y]] == t[move[x],u,move[y]]


def short_laws():
    """Independent finite replay of the two obstructions in the lower bound."""
    bits = range(2)

    def flipped(x,y,z):
        return 1 ^ x ^ y ^ z

    def fork(x,y,z):
        return z if x == y else x

    def recovers(f):
        return all(f(a,f(a,c,d),f(b,c,d)) == b
                   for a,b,c,d in product(bits, repeat=4))

    assert not recovers(flipped) and not recovers(fork)
    assert all(fork(x,x,y) == fork(y,x,x) == y for x,y in product(bits, repeat=2))
    # Six leaves in a two-occurrence equation. Validity on the integers
    # gives matching alternating sums for each variable, also mod 2.
    def patterns(p=()):
        if len(p) == 6:
            yield p
        else:
            for x in range(max(p,default=-1)+2):
                yield from patterns(p+(x,))

    count = 0
    for p in patterns():
        if sorted(p[::2]) != sorted(p[1::2]):
            continue
        count += 1
        for values in product(bits, repeat=1+max(p)):
            a,b,c,d,e,f = (values[i] for i in p)
            assert flipped(flipped(a,b,c),d,e) == f
            assert flipped(a,flipped(b,c,d),e) == f
            assert flipped(a,b,flipped(c,d,e)) == f
            assert flipped(a,b,c) == flipped(d,e,f)
    assert count == 16
    print("16 balanced variable patterns checked in each of four two-occurrence shapes")


def audit():
    short_laws()
    assert derivation() == 19
    assert leaves(M) == 16
    assert reduce_both(app(M,"x","y","z","h"))[0] == ("x",("y",("z","h")))
    print("19 equational rewrites, M has 16 SK leaves")
    for n in (2,3):
        assert solutions(n) == solutions(n, False) == []
    buckets = filtered(4)
    sizes = Counter(map(len, buckets.values()))
    tested = sum(comb(len(xs),4) for xs in buckets.values())
    print(comb(256,4), "sets,", sum(map(len,buckets.values())), "maps left,",
          sizes, tested, "sets after pruning")
    assert tested == 222
    found = solutions(4)
    print(Counter(w for w, _ in found))
    assert [sum(w == v for v,_ in found) for w in WORDS] == [7,4,4,4,4,7]
    assert Counter(kind(r) for w,r in found if w == (0,1,2)) == {"C4":3, "V4":4}
    # Every surviving router turned out to be an involution on the four slots.
    involutions = buckets[tuple(range(4))]
    assert all(set(rows) <= set(involutions) for _,rows in found)
    assert {rows for _,rows in found} == {r for w,r in found if w == (0,1,2)}
    for w, rows in found:
        evaluate(w, rows)
    print(len(found), "word/carrier pairs,", len(found)*64, "SK triples,",
          len(found)*256, "recovery checks, 28 origins and 112 origin changes")


if __name__ == "__main__":
    audit()
