"""How many alternative conclusions separate two divisibility predicates?"""
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod

from prime_readings import factors


def shape(n):
    if n < 2:
        raise ValueError("use a fixed divisor greater than one")
    return tuple(sorted(e for _, e in factors(n)))


def scale(a, b):
    """A threshold b simulates threshold a on rescaled integral inputs."""
    t = (b+a-1)//a
    return t if (a-1)*t < b else None


@cache
def matches(requests, target):
    if len(requests) > len(target):
        return False
    return any(all(scale(a, b) for a, b in zip(requests, image))
               for image in permutations(target, len(requests)))


def first_failure(source, target):
    """Shortest clause falsifiable on source and valid on target."""
    for r in range(1, len(source)+1):
        for request in combinations(source, r):
            if not matches(request, target):
                return request
    return None


def hall_cost(source, target):
    """Count eligible coordinates in the union for each set of requirements."""
    distinct = sorted(set(source))
    costs = []
    for r in range(1, len(distinct)+1):
        for labels in combinations(distinct, r):
            available = sum(any(scale(a,b) for a in labels) for b in target)
            if sum(a in labels for a in source) > available:
                costs.append(available+1)
    return min(costs) if costs else None


def observations(labels, w, z):
    """Lists of antecedent and consequent monomials, with no constants."""
    given = [u*v**a for a, u, v in zip(labels, w, z)]
    given.extend(a*b for a, b in combinations(w, 2))
    choices = [u*u*(u*v)**(a-1) for a, u, v in zip(labels, w, z)]
    return given, choices


def witness(n, labels):
    """Return an actual positive-integer substitution falsifying the clause."""
    fs = list(factors(n))
    for image in permutations(fs, len(labels)):
        weights = [scale(a,b) for a, (_,b) in zip(labels, image)]
        if all(weights):
            w = [n//p**b for p,b in image]
            z = [p**t for (p,_),t in zip(image,weights)]
            given, choices = observations(labels, w, z)
            assert all(v%n == 0 for v in given)
            assert all(v%n != 0 for v in choices)
            return w,z
    return None


@cache
def direct_masks(labels, b):
    """Exhaust local valuations capped at b. No matching argument here."""
    size = len(labels)
    masks = set()
    for row in product(range(b+1), repeat=2*size):
        w, z = row[:size], row[size:]
        if any(u+v < b for u,v in combinations(w,2)):
            continue
        if any(u+a*v < b for a,u,v in zip(labels,w,z)):
            continue
        mask = sum(1 << i for i,(a,u,v) in enumerate(zip(labels,w,z))
                   if 2*u+(a-1)*(u+v) < b)
        masks.add(mask)
    return masks


def direct(labels, target):
    possible = {0}
    for b in target:
        possible = {m|k for m in possible for k in direct_masks(labels,b)}
    return (1 << len(labels))-1 in possible


def profiles(top, width):
    return [row for k in range(1,width+1)
            for row in combinations_with_replacement(range(1,top+1), k)]


def audit():
    for a,b in product(range(1,51), repeat=2):
        assert bool(scale(a,b)) == any(a==(b+t-1)//t for t in range(1,b+1))
    rows = profiles(5, 3)
    for request, target in product(rows, repeat=2):
        assert direct(request, target) == matches(request, target)
    print("Independent capped-valuation decisions", len(rows)**2)

    rows = profiles(6, 4)
    dist = {}
    for a,b in product(rows, repeat=2):
        miss = first_failure(a,b)
        assert (len(miss) if miss else None) == hall_cost(a,b)
        assert (a==b) == (miss is None and first_failure(b,a) is None)
        size = len(miss) if miss else 0
        dist[size] = dist.get(size,0)+1
    print("Directional minimum widths (0 means no separator)", dist)

    for n in range(2, 121):
        for labels in profiles(4, 3):
            assert (witness(n,labels) is not None) == matches(labels, shape(n))
    for n,m in [(6,2), (30,6), (144,16), (432,16), (210,30)]:
        q = first_failure(shape(n),shape(m))
        print(n,m,q,witness(n,q) if q else None)
        assert q and witness(n,q) and not witness(m,q)
    assert first_failure(shape(30),shape(6)) == (1,1,1)
    assert first_failure(shape(144),shape(16)) == (2,4)
    assert first_failure(shape(432),shape(16)) == (3,)


if __name__ == "__main__":
    audit()
