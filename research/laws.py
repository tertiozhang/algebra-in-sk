"""From laws to structures on four names. No numeric operations on the elements."""
from itertools import combinations_with_replacement, product

A = ("o", "e", "a", "b")  # additive and multiplicative identities o and e
pairs = tuple(product(A, repeat=2))
triples = tuple(product(A, repeat=3))


def symmetric(fixed, free):
    slots = list(combinations_with_replacement(free, 2))
    for entries in product(A, repeat=len(slots)):
        t = fixed.copy()
        for (x, y), v in zip(slots, entries):
            t[x, y] = t[y, x] = v
        yield t


def associative(t):
    return all(t[t[x,y],z] == t[x,t[y,z]] for x,y,z in triples)


def distributes(p, m):
    return all(m[x,p[y,z]] == p[m[x,y],m[x,z]] for x,y,z in triples)


def canonical(*tables):
    # Identity names are fixed; only a and b may be exchanged.
    def key(order):
        swap = dict(zip(A, order))
        return tuple(swap[t[swap[x],swap[y]]] for t in tables for x,y in pairs)
    return min(key(A), key(("o","e","b","a")))


def orbit(p, x):
    current = "o"
    visited = []
    while current not in visited:
        visited.append(current)
        current = p[current,x]
    return visited


def endomorphisms(p, image):
    for u,v in pairs:
        f = dict(zip(A, ("o",image,u,v)))
        if all(f[p[x,y]] == p[f[x],f[y]] for x,y in pairs):
            yield f


def run():
    groups, rings, marked = [], {}, set()
    fixed = {(x,"o"): x for x in A} | {("o",x): x for x in A}
    mul = {(x,"e"): x for x in A} | {("e",x): x for x in A}
    mul.update({(x,"o"): "o" for x in A} | {("o",x): "o" for x in A})
    for p in symmetric(fixed, A[1:]):
        if not associative(p) or not all(any(p[x,y]=="o" for y in A) for x in A):
            continue
        groups.append(p)
        brute = {tuple(m[i] for i in pairs) for m in symmetric(mul, A[2:])
                 if distributes(p,m) and associative(m)}
        via_maps = set()
        for a,b in product(endomorphisms(p,"a"),endomorphisms(p,"b")):
            m = mul | {(x,y):f[y] for x,f in (("a",a),("b",b)) for y in A}
            # L_x L_y(z) = L_y L_x(z). No multiplication axioms tested here.
            if all(m[x,m[y,z]] == m[y,m[x,z]] for x,y,z in triples):
                via_maps.add(tuple(m[i] for i in pairs))
                rings[canonical(p,m)] = (p,m)
                marked.add((tuple(p[i] for i in pairs),tuple(m[i] for i in pairs)))
        assert brute == via_maps
    types = set()
    for p,m in rings.values():
        tag = ("e generates" if len(orbit(p,"e"))==4 else
               "nonzero square zero" if any(m[x,x]=="o" for x in A[1:]) else
               "nontrivial idempotent" if any(m[x,x]==x for x in A[2:]) else
               "field" if all(any(m[x,y]=="e" for y in A) for x in A[1:]) else "other")
        types.add(tag)
        print(tag, " | e orbit:", orbit(p,"e"), "| a*a =",m["a","a"])
    assert (len(groups),len(marked),len(rings),len(types)) == (4,6,4,4)
    print("4 additive tables; 6 labelled ring tables; 4 up to renaming.")


if __name__ == "__main__":
    run()
