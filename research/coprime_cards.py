"""What can a product be when only coprimality is visible? See coprime_cards.md."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, permutations
from math import factorial, gcd, prod
from random import Random

from natural_numbers import TIMES, app, numeral
from number_choice import V6, choose
from partitions import NIL, convert, encode
from prime_readings import factors


def graph(row):
    """Only distinct cards are compared. The card named i is row[i-1]."""
    return {x: frozenset(y for j,y in enumerate(row,1) if x != y and gcd(i,j) == 1)
            for i,x in enumerate(row,1)}


def universal(adj):
    return {x for x in adj if len(adj[x]) == len(adj)-1}


def support(i):
    return frozenset(p for p,_ in factors(i))


def recover(adj, one):
    """Given one legal choice of the unit, align anonymous prime classes by size."""
    assert one in universal(adj)
    n = len(adj)
    vertices = frozenset(adj)
    rows = {x: vertices-nbrs if x != one else frozenset() for x,nbrs in adj.items()}
    nonempty = set(rows.values()) - {frozenset()}
    atoms = [r for r in nonempty if not any(s < r for s in nonempty)]
    values = defaultdict(list)
    for i in range(1,n+1):
        values[support(i)].append(i)
    primes = sorted(next(iter(s)) for s in values if len(s) == 1)
    # Ties can be broken arbitrarily. They only permute prime names.
    names = dict(zip(sorted(atoms, key=len, reverse=True), primes, strict=True))
    assert all(n//p == len(r) for r,p in names.items())
    sig = {x: frozenset(p for r,p in names.items() if x in r) for x in adj}
    groups = defaultdict(set)
    for x,s in sig.items():
        groups[s].add(x)
    assert groups.keys() == values.keys()
    assert all(len(groups[s]) == len(v) for s,v in values.items())
    return sig, dict(values), dict(groups)


def plan(deck, word):
    """Least possible product as a list of factors and possible result cards."""
    sig, values, groups = deck
    counts = Counter(x for x in word if sig[x])
    assert sum(counts.values()) >= 2
    powers = defaultdict(list)
    for x,k in counts.items():
        powers[sig[x]].append(k)
    least = []
    for s,exps in powers.items():
        for base,k in zip(values[s], sorted(exps, reverse=True)):
            least.extend([base]*k)
    targets = groups.get(frozenset().union(*powers), set()) - counts.keys()
    return least, targets


def answers(deck, one, word):
    """None is overflow. Repeated occurrences must keep the same name."""
    rest = [x for x in word if x != one]
    if len(rest) < 2:
        return set(rest or [one])
    least, targets = plan(deck, rest)
    if prod(least) > len(deck[0]):
        return {None}
    assert targets
    return targets | {None}


def numberings(adj):
    """Independent oracle. Match degrees first, then check each assigned pair."""
    vertices = list(adj)
    ref = graph(range(1,len(adj)+1))
    domains = {i: [x for x in vertices if len(adj[x]) == len(ref[i])] for i in ref}
    order = sorted(ref, key=lambda i: len(domains[i]))
    chosen = {}

    def extend():
        if len(chosen) == len(order):
            yield tuple(chosen[i] for i in ref)
            return
        i = order[len(chosen)]
        for x in domains[i]:
            if x not in chosen.values() and all((y in adj[x]) == (j in ref[i])
                                                for j,y in chosen.items()):
                chosen[i] = x
                yield from extend()
                del chosen[i]

    yield from extend()


def queries(row):
    for length in range(1,5):
        yield from combinations_with_replacement(sorted(row), length)


def audit(n):
    row = list(range(1,n+1))
    Random(n).shuffle(row)
    original = graph(row)
    adj = {x: original[x] for x in sorted(row)}
    decks = {one: recover(adj,one) for one in universal(adj)}
    known = decks[row[0]]
    assert all((not (known[0][x] & known[0][y])) == (gcd(i,j)==1)
               for i,x in enumerate(row,1) for j,y in enumerate(row,1))
    if n > 12:
        return
    solutions = set(numberings(adj))
    if n <= 8:
        assert solutions == {t for t in permutations(row) if graph(t) == adj}
    words = list(queries(row))
    expected = defaultdict(set)
    tables = defaultdict(set)
    for t in solutions:
        pos = {x:i for i,x in enumerate(t,1)}
        def read(w):
            z = prod(pos[x] for x in w)
            return t[z-1] if z <= n else None
        tables[t[0]].add(tuple(read((x,y)) for x in adj for y in adj))
        for w in words:
            expected[t[0],w].add(read(w))
    count = prod(factorial(len(g)) for g in known[2].values())
    assert set(tables) == set(decks)
    for one,deck in decks.items():
        assert len(tables[one]) == count
        for w in words:
            assert answers(deck,one,w) == expected[one,w]
    print(n, "numberings", len(solutions), "tables (marked, unmarked)",
          count, count*len(decks), "queries per unit", len(words))


def examples():
    four = recover(graph(range(1,5)), 1)
    assert answers(four,1,(2,2)) == {4,None}
    assert answers(four,1,(4,4)) == {2,None}
    assert answers(four,1,(2,2,2,2)) == {None}
    eight = recover(graph(range(1,9)), 1)
    assert answers(eight,1,(2,2,2)) == {4,8,None}
    assert answers(eight,1,(2,2,4)) == {None}
    twelve = recover(graph(range(1,13)), 1)
    assert answers(twelve,1,(2,3)) == {6,12,None}
    assert answers(twelve,1,(2,2,3)) == {6,12,None}
    assert answers(twelve,1,(2,4,3)) == {None}


def replay(n):
    """Choose the entire list of possible in-deck cards with one SK comparison."""
    deck = recover(graph(range(1,n+1)), 1)
    costs = []
    for w in queries(range(2,n+1)):
        if len(w) < 2:
            continue
        least, targets = plan(deck, w)
        value = numeral(least[0])
        for base in least[1:]:
            value = app(TIMES, value, numeral(base))
        hit = encode(sorted(targets))
        out, steps = convert(choose(V6, value, numeral(n), hit, hit, NIL))
        expected = answers(deck,1,w)
        assert None in expected and out == tuple(sorted(expected-{None}))
        costs.append(steps)
    print(n, "SK list readings", len(costs), "peak", max(costs))


if __name__ == "__main__":
    examples()
    for size in [*range(1,13), 16, 20, 32, 64, 100, 128]:
        audit(size)
    for size in (4,8,12):
        replay(size)
