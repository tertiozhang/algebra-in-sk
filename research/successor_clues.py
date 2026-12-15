"""Recover anonymous numbers from products and selected successor facts."""
from itertools import combinations, permutations, product
from math import factorial, prod

from natural_numbers import NEXT, TIMES, app, numeral
from sk_engine import reduce_both
from strong_divisibility import EQUAL


def structure(n):
    by_size = {}
    for p in range(2, n+1):
        if all(p % d for d in range(2, p)):
            by_size.setdefault(n//p, set()).add(p)
    blocks = [b for b in by_size.values() if len(b) > 1]
    owner = {p*i: p for b in blocks for p in b for i in range(1, n//p+1)}
    touches = {x: {owner[y] for y in (x, x+1) if y in owner} for x in range(1, n)}
    return blocks, owner, touches


def matchings(blocks, touches):
    """Each double saving uses two different primes. Leave one free per block."""
    pairs = [x for x, s in touches.items() if len(s) == 2]
    for k in range(len(pairs), -1, -1):
        for edges in combinations(pairs, k):
            used = set().union(*(touches[x] for x in edges))
            if len(used) == 2*k and all(b-used for b in blocks):
                yield edges, used


def possible(n, blocks, owner):
    """Possible numerical images under a change of name within the block."""
    domain = {p: b for b in blocks for p in b}
    return {x: {x//owner[x]*q for q in domain[owner[x]]} if x in owner else {x}
            for x in range(1, n+1)}


def forced(blocks, owner, touches, images, clues):
    # An overestimate of residual choices suffices for a uniqueness certificate.
    fixed = set()
    while True:
        old = len(fixed)
        for b in blocks:
            if len(b-fixed) == 1:
                fixed.update(b)
        for x in clues:
            if touches[x] & fixed or not any(
                    y != x and y+1 in images[x+1] and
                    owner.get(y) not in fixed and owner.get(y+1) not in fixed
                    for y in images[x]):
                fixed.update(touches[x])
        if len(fixed) == old:
            return all(b <= fixed for b in blocks)


def certify(n):
    blocks, owner, touches = structure(n)
    images = possible(n, blocks, owner)
    single = {next(iter(s)): x for x, s in touches.items() if len(s) == 1}
    need = sum(len(b)-1 for b in blocks)
    lower = None
    for edges, used in matchings(blocks, touches):
        if lower is None:
            lower = need-len(edges)
        for skip in product(*(sorted(b-used) for b in blocks)):
            extra = set(owner.values())-used-set(skip)
            if not extra <= single.keys():
                continue
            clues = tuple(sorted((*edges, *(single[p] for p in extra))))
            if forced(blocks, owner, touches, images, clues):
                return lower, clues
    raise AssertionError("No forcing certificate found")


def rename(n, changes):
    table = list(range(n+1))
    for p, q in changes.items():
        for i in range(1, n//p+1):
            table[i*p] = i*q
    assert sorted(table) == list(range(n+1))
    assert all(table[x]*table[y] == table[x*y]
               for x in range(1, n+1) for y in range(1, n//x+1))
    return tuple(table)


def names(n):
    blocks = structure(n)[0]
    for choices in product(*(permutations(sorted(b)) for b in blocks)):
        yield rename(n, {p: q for b, image in zip(blocks, choices)
                         for p, q in zip(sorted(b), image)})


def small_oracle():
    for n in range(1, 13):
        tables = list(names(n))
        if n <= 8:
            # Test all bijections, with no prime or block assumptions.
            raw = {(0, *t) for t in permutations(range(1, n+1))
                   if all(t[i-1]*t[j-1] == t[i*j-1]
                          for i in range(1, n+1) for j in range(1, n//i+1))}
            assert set(tables) == raw
        m = next(k for k in range(n) if any(
            sum(all(t[x]+1 == t[x+1] for x in c) for t in tables) == 1
            for c in combinations(range(1, n), k)))
        assert m == certify(n)[0]


# Each number x in a clue means the directed pair of cards (x,x+1).
# The printed numbers are for the reader. Only adjacency is disclosed.
EIGHT = (47, 53, 58, 61, 67, 71, 73, 79)
NINE = EIGHT + (72,)
BOTH = {31: 37, 37: 31, 61: 73, 73: 61}


def obstruction():
    blocks, owner, touches = structure(82)
    assert blocks == [{17, 19}, {29, 31, 37, 41}, {43, 47, 53, 59, 61, 67, 71, 73, 79}]
    assert prod(factorial(len(b)) for b in blocks) == 17418240
    # Eight clues must each touch one of the nine largest primes.
    # To reach three middle primes, every available mixed pair is required.
    big, middle = blocks[-1], blocks[1]
    assert all(len(s & big) <= 1 for s in touches.values())
    mixed = {x: s & middle for x, s in touches.items() if s & big and s & middle}
    assert mixed == {58: {29}, 61: {31}, 73: {37}}
    # No second occurrence of a moved prime is possible among those eight.
    assert [x for x, s in touches.items() if s & big and s & BOTH.keys()
            and x not in mixed] == [60, 72]
    assert owner[61] == 61 and owner[73] == 73
    t = rename(82, BOTH)
    assert t[61:63] == (73, 74) and t[73:75] == (61, 62)
    assert all(t[x]+1 == t[x+1] for x in EIGHT) and t[72]+1 != t[73]
    assert forced(blocks, owner, touches, possible(82, blocks, owner), NINE)
    return [rename(82, {}), t] + [rename(82, {p: q, q: p})
                                  for b in blocks for p, q in combinations(sorted(b), 2)]


def audit():
    small_oracle()
    for n in range(1, 83):
        lower, clues = certify(n)
        assert len(clues) == lower + (n == 82)
        if n in (21, 26, 59, 81, 82):
            print(n, "lower", lower, "forcing clues", clues)
    assert certify(21)[0] == 3 and certify(26)[0] == 2 and certify(82)[0] == 8
    return obstruction()


def replay(n, clues, tables):
    """Keep the product and successor computations inside the SK equality test."""
    owner = structure(n)[1]
    costs, survivors = [], []

    def card(x, t):
        p = owner.get(x, x)
        if p == x:
            return numeral(t[x])
        return app(TIMES, numeral(x//p), numeral(t[p]))

    for t in tables:
        holds = []
        for x in clues:
            lhs = (NEXT, card(x, t))
            rhs = card(x+1, t)
            result, steps = reduce_both(app(EQUAL, lhs, rhs, "yes", "no"), 500000)
            costs.append(steps)
            assert result == ("yes" if t[x]+1 == t[x+1] else "no")
            holds.append(result == "yes")
        survivors.append(all(holds))
        if n == 82:
            assert all(holds[:-1]) == (t in tables[:2])
    assert sum(survivors) == 1 and survivors[0]
    print(n, "tables replayed", len(tables), "SK readings", len(costs), "peak", max(costs))


if __name__ == "__main__":
    sample = audit()
    replay(26, (19, 22), list(names(26)))
    replay(82, NINE, sample)
