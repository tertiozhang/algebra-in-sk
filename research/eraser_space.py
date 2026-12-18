"""Minimal extra states for alternating two square-zero transformations."""
from collections import Counter, defaultdict
from itertools import product, permutations

from missing_step import action, points, then
from partitions import reduce_both
from permutation_roots import extend, missing, roots


def ordinary(g):
    """At rank cost we can even make the two arrows isomorphic."""
    n = len(g)
    image = sorted(set(g))
    token = {y:n+i for i,y in enumerate(image)}
    sink = n + len(image)
    u = [sink]*(sink+1)
    v = u.copy()
    spare = iter(sorted(set(range(n)) - set(image)))
    seen = set()
    for x, y in enumerate(g):
        u[x] = token[y]
        source = next(spare) if y in seen else token[y]
        v[source] = y
        seen.add(y)
    return tuple(u), tuple(v)


def reflect(g, h):
    """Given a half step on the enlarged domain, make a reflected pair."""
    assert then(h,h)[:len(g)] == g
    m = len(h)
    targets = sorted(set(h))
    sink = m+len(targets)
    j = list(range(sink+1))
    for a,b in enumerate(targets, m):
        j[a], j[b] = b,a
    j = tuple(j)
    u = then(h,j) + (sink,)*(len(targets)+1)
    v = then(then(j,u),j)
    return u,v,j


def partial(g):
    """Mark each original input as taking an internal or external first step.
    Internal choices force a chain of further choices, with no branching.
    """
    n = len(g)
    row = [None]*n

    def visit():
        if None not in row:
            yield tuple(row)
            return
        first = row.index(None)
        row[first] = -1
        yield from visit()
        row[first] = None
        for y in range(n):
            x = first
            trail = []
            while row[x] is None:
                row[x] = y
                trail.append(x)
                x,y = y,g[x]
            if row[x] == y:
                yield from visit()
            for x in trail:
                row[x] = None
    yield from visit()


def cost(g, row):
    outer = {y for z,y in zip(row,g) if z < 0}
    inner = {z for z in row if z >= 0}
    return len(inner.union(g)) + 2*len(outer)


def complete(g, row):
    outer = sorted({y for z,y in zip(row,g) if z < 0})
    k = {y:i for i,y in enumerate(outer, len(g))}
    return tuple(z if z >= 0 else k[y] for z,y in zip(row,g)) + tuple(outer)


def best(g):
    row = min(partial(g), key=lambda t:cost(g,t))
    h = complete(g,row)
    assert len(h)-len(g) + len(set(h)) == cost(g,row)
    return h


def check(g,u,v,j=None):
    sink = len(u)-1
    assert u[sink] == v[sink] == sink and then(u,v)[:len(g)] == g
    assert then(u,u) == then(v,v) == (sink,)*len(u)
    if j is not None:
        assert j[sink] == sink and then(j,j) == tuple(range(len(j)))
        assert then(then(j,u),j) == v
    else:
        assert sorted(Counter(u).values()) == sorted(Counter(v).values())
    return sink-len(g)

def cores(g):
    """Only branch on image points. Match one outside point per uncovered target."""
    ys = sorted(set(g))
    labels = {y:i for i,y in enumerate(ys)}
    inside = tuple(labels[g[y]] for y in ys)
    free = defaultdict(list)
    for x,z in enumerate(g):
        if x not in labels:
            free[z].append(x)
    for row in partial(inside):
        w = {x:ys[i] for x,i in zip(ys,row) if i >= 0}
        available = set(w.values())
        used = Counter()
        for a in sorted(w.keys()-available):
            z = w[a]
            if used[z] < len(free[z]):
                w[free[z][used[z]]] = a
                used[z] += 1
        parent = {b:a for a,b in w.items()}
        k = len(ys)-len(parent)
        q = len(ys)+sum(used.values())+2*k
        yield k,q,w,parent


def pack(g, minimize_added=False):
    k,q,w,parent = min(cores(g), key=lambda c:c[:2] if minimize_added else (c[1],c[0]))
    row = tuple(w[x] if x in w else parent.get(y,-1) for x,y in enumerate(g))
    h = complete(g,row)
    assert then(h,h)[:len(g)] == g
    assert (len(h)-len(g),cost(g,row)) == (k,q)
    return h


def scores(g):
    pairs = [(k,q) for k,q,_,_ in cores(g)]
    return min(pairs), min(pairs,key=lambda c:c[::-1])

def involutions(m):
    row = list(range(m))

    def extendable(i):
        if i == m:
            yield tuple(row)
            return
        yield from extendable(i+1)
        if row[i] == i:
            for j in range(i+1,m):
                if row[j] == j:
                    row[i], row[j] = j,i
                    yield from extendable(i+1)
                    row[i], row[j] = i,j
    yield from extendable(0)


def direct(g,q):
    """Independent feasibility by assigning the actual mirror and U on X.
    The last point, sink, is fixed by the mirror. Unused arrows go to it.
    """
    n = len(g)
    sink = n+q
    for mirror in involutions(sink):
        j = mirror+(sink,)
        if any(j[y] < n for y in g):
            continue  # U must vanish at j(g(x)), yet is nonzero on X.
        for choices in product(range(n,sink),repeat=n):
            u = list(choices)+[sink]*(q+1)
            for t,y in zip(choices,g):
                z = j[t]
                if u[z] not in (sink,j[y]):
                    break
                u[z] = j[y]
            else:
                if all(u[t]==sink for t in u):
                    u = tuple(u)
                    v = then(then(j,u),j)
                    assert check(g,u,v,j)==q
                    return True
    return False

def spectrum(n,r):
    """All attainable surcharges at size n, image size r."""
    assert 1 <= r <= n
    if r == 1:
        return {0}
    if r == n:
        return set(range(0,2*r+1,4))
    values = set(range(0,2*r+1,2))
    if n >= r+2:
        values.update(range(1,2*r-2,2))
    return values


def example(n,r,d):
    """A map realizing surcharge d. The image is 0,...,r-1."""
    assert d in spectrum(n,r)
    if n == r:
        size = d//2
        return tuple((i+1)%size if i < size else i for i in range(r))
    if d == 2*r:
        # One even cycle and a possibly empty incoming path.
        return (1,0)+tuple(i-1 for i in range(2,r))+(r-1,)*(n-r)
    k = (d+1)//2
    row = tuple(i-1 if 1 <= i <= k else i for i in range(r))
    return row+(k,)*(n-r-d%2)+(0,)*(d%2)

def sk(g, rows):
    """Compile the action tables. Check compositions on every closed point."""
    u,v = rows[:2]
    cells = points(len(u))
    a,b = action(u),action(v)
    eqs = 0
    peak = 0
    def replay(t, y):
        nonlocal eqs,peak
        out,steps = reduce_both(t,5000)
        assert out == cells[y]
        eqs += 1
        peak = max(steps,peak)
    if len(rows)==3:
        j = action(rows[2])
    for i,p in enumerate(cells):
        replay((a,p),u[i])
        replay((b,p),v[i])
        replay((a,(a,p)),-1)
        replay((b,(b,p)),-1)
        if i < len(g):
            replay((b,(a,p)),g[i])
        if len(rows)==3:
            replay((j,p),rows[2][i])
            replay((j,(j,p)),i)
            replay((j,(a,(j,p))),v[i])
    return eqs,peak


def audit(limit=5):
    total = eqs = peak = cases = 0
    for n in range(1,limit+1):
        found = defaultdict(set)
        for g in product(range(n),repeat=n):
            total += 1
            r = len(set(g))
            plain = ordinary(g)
            assert check(g,*plain)==r
            h = pack(g)
            reflected = reflect(g,h)
            q = check(g,*reflected)
            found[r].add(q-r)
            # Control without the image reduction or the leaf allocation.
            assert q == check(g,*reflect(g,best(g)))
            assert scores(g)[0] == min((len(complete(g,t))-n,cost(g,t)) for t in partial(g))
            if n <= 3:
                assert direct(g,q) and not direct(g,q-1)
            if n <= 4:
                for rows in (plain,reflect(g,h)):
                    count,steps = sk(g,rows)
                    eqs += count
                    peak = max(peak,steps)
                    cases += 1
            if n == r:
                assert q == n+2*sum(missing(g))
        for r in found:
            assert found[r] == spectrum(n,r)
        print("Size, spectra by rank:",n,[sorted(found[r]) for r in sorted(found)])
    print("Original maps:",total,"SK realizations, tests, maximum steps:",cases,eqs,peak)
    count = 0
    for n in range(1,10):
        for r in range(1,n+1):
            for d in spectrum(n,r):
                g = example(n,r,d)
                assert len(g)==n and len(set(g))==r
                assert check(g,*reflect(g,pack(g)))==r+d
                count += 1
    print("Constructed spectrum entries:",count)
    for n in range(1,8):
        for p in permutations(range(n)):
            h = next(roots(extend(p)))
            assert check(p,*reflect(p,h)) == n+2*sum(missing(p))
    print("Swapping two points:", reflect((1,0),pack((1,0))))


if __name__ == "__main__":
    audit()
