"""Commutative semigroups without a distinguished element, up to renaming."""
from itertools import combinations_with_replacement, permutations, product
from math import factorial
from collections import Counter
import json
import sys


def tables(n):
    """Fill a symmetric table. Reject early as soon as a triple is decidable."""
    t = [[None]*n for _ in range(n)]
    pairs = list(combinations_with_replacement(range(n), 2))
    def partial():
        for x, y in pairs:
            if x == y:
                continue
            for z in range(n):
                a, b = t[y][z], t[x][z]
                if a is None or b is None:
                    continue
                l, r = t[x][a], t[y][b]
                if l is not None and r is not None and l != r:
                    return False
        return True
    def visit(i):
        if i == len(pairs):
            yield tuple(map(tuple, t))
            return
        x, y = pairs[i]
        for value in range(n):
            t[x][y] = t[y][x] = value
            if partial():
                yield from visit(i+1)
        t[x][y] = t[y][x] = None
    yield from visit(0)


def classify(n):
    a = range(n)
    representatives = set()
    labelled = 0
    for t in tables(n):
        assert all(t[t[x][y]][z] == t[x][t[y][z]] for x,y,z in product(a, repeat=3))
        labelled += 1
        def rename(p):
            inv = tuple(p.index(i) for i in a)
            return tuple(tuple(inv[t[p[x]][p[y]]] for y in a) for x in a)
        representatives.add(min(rename(p) for p in permutations(a)))
    types = Counter()
    out = []
    for t in sorted(representatives):
        identity = next((x for x in a if all(t[x][y]==y for y in a)), None)
        group = identity is not None and all(identity in row for row in t)
        idem = [x for x in a if t[x][x]==x]
        kind = "group" if group else "monoid_only" if identity is not None else "no_identity"
        types[kind] += 1
        out.append(dict(table=t, identity=identity, idempotents=idem, group=group))
    return dict(n=n, labelled=labelled, classes=len(out), types=types, representatives=out)


if __name__ == "__main__":
    results = [classify(n) for n in range(1,5)]
    if "--json" in sys.argv:
        print(json.dumps(results, ensure_ascii=False))
    else:
        for r in results:
            print(r["n"], r["labelled"], r["classes"], dict(r["types"]))
