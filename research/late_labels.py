"""Minimum memory for delayed prime labels. See late_labels.md."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, prod

from analyze import fmt
from clock_bit import leaves
from natural_numbers import I, app, numeral
from partitions import convert, encode
from prime_multiplier import allocate, factors, first, prime
from rational_paths import PAIR
from shared_picks import AT


@lru_cache(None)
def radical(n):
    return prod(factors(n))


@lru_cache(None)
def alphabet(m):
    return tuple(i for i in range(1, m+1) if radical(i) == i)


@lru_cache(None)
def minimum(sorted_cards):
    return prod(allocate([factors(x) for x in sorted_cards])[1])


def price(cards):
    return minimum(tuple(sorted(cards)))


@lru_cache(4096)
def possible(rows):
    # A complete matching needs no additional purchased primes.
    return not allocate(rows)[1]


@lru_cache(None)
def answer(cards):
    """Fix the least available label that still permits a completion."""
    d = price(cards)
    choices = [factors(x*d) for x in cards]
    labels = []
    for i, row in enumerate(choices):
        for p in sorted(row.difference(labels)):
            blocked = {*labels, p}
            if possible(tuple(frozenset(s - blocked) for s in choices[i+1:])):
                labels.append(p)
                break
        else:
            raise AssertionError("Minimum has no labeling")
    return (d, *labels)


@lru_cache(None)
def probes(m, remaining):
    ps = [i for i in range(2, m+1) if prime(i)]
    return tuple((1,)*(remaining-j)+s
                 for j in range(min(len(ps), remaining)+1)
                 for s in combinations(ps, j))


@lru_cache(None)
def signature(m, prefix, remaining):
    return tuple(price(prefix+s) for s in probes(m, remaining))


def deletions(prefix):
    for i, x in enumerate(prefix):
        for p in sorted(factors(x)):
            yield prefix[:i]+(x//p,)+prefix[i+1:]


@lru_cache(None)
def trim(m, prefix, remaining):
    target = signature(m, prefix, remaining)
    while True:
        for smaller in deletions(prefix):
            if signature(m, smaller, remaining) == target:
                prefix = smaller
                break
        else:
            return prefix


def follow(m, cards, k):
    state = ()
    for j, x in enumerate(cards, 1):
        state = trim(m, state+(radical(x),), k-j)
    return state


def table(m, delayed):
    rows = {}
    bank = []
    index = []
    for a in range(1, m+1):
        indices = []
        for b in range(1, m+1):
            raw = radical(a), radical(b)
            state = follow(m, raw, 3) if delayed else raw
            row = tuple(answer(state+(radical(x),)) for x in range(1, m+1))
            if row not in rows:
                rows[row] = len(bank)
                bank.append(row)
            indices.append(rows[row])
        index.append(tuple(indices))
    return tuple(index), tuple(bank)


def selector(items):
    # Church inputs start at 1. Put a dummy head at position zero.
    tail = I
    for child in reversed(items):
        tail = app(PAIR, child, tail)
    return AT, app(PAIR, I, tail)


def compile_table(index, bank):
    states = [selector([encode(out) for out in row]) for row in bank]
    return selector([selector([states[i] for i in row]) for row in index])


def sizes(t):
    nodes = set()

    def visit(u):
        if u not in nodes:
            nodes.add(u)
            if isinstance(u, tuple):
                visit(u[0])
                visit(u[1])

    visit(t)
    return leaves(t), len(nodes)


def build():
    return dict(at=fmt(AT).upper(), pair=fmt(PAIR).upper(),
                fixed=table(8, False), delayed=table(8, True))


def prune_last(prefix):
    """Keep one matching and one route to the best spare per matched prime."""
    rows = [factors(x) for x in prefix]
    _, _, owners = allocate(rows)
    rev = defaultdict(set)
    for slot, p in owners.items():
        for q in rows[slot-1] - {p}:
            rev[q].add(p)
    # Flood backwards from each spare, largest first. Each predecessor is
    # new at most once. Its chosen edge points to a previously reached node.
    next_prime = {}
    for spare in sorted(rev.keys() - set(owners.values()), reverse=True):
        todo = [spare]
        for q in todo:
            for p in sorted(rev[q] - next_prime.keys()):
                next_prime[p] = q
                todo.append(p)
    out = [1]*len(prefix)
    for slot, p in owners.items():
        out[slot-1] = p * next_prime.get(p, 1)
    return tuple(out)


def forest_counts(m):
    """For each j count labeled states on j given occupied slots."""
    vertices = [p for (p,) in probes(m, 1)[1:]]
    edges = [(p, q) for p, q in combinations(vertices, 2) if p*q <= m]
    coeff = [0]*(len(vertices)+1)

    def grow(i, comp, used, size):
        if i == len(edges):
            for j in range(len(vertices)-len(used)+1):
                coeff[size+j] += comb(len(vertices)-len(used), j)*factorial(size+j)
            return
        grow(i+1, comp, used, size)
        p, q = edges[i]
        if comp[p] != comp[q]:
            merged = {x: comp[p] if v == comp[q] else v for x, v in comp.items()}
            grow(i+1, merged, used | {p, q}, size+1)

    grow(0, {p:p for p in vertices}, set(), 0)
    return tuple(coeff)


def width(m, length):
    return sum(c*comb(length,j) for j,c in enumerate(forest_counts(m)))


def literal(cards):
    """Independent small oracle. Try every ordered label tuple in the pool."""
    ps = sorted(set(first(len(cards))).union(*(factors(n) for n in cards)))
    best = None
    out = set()
    for labels in permutations(ps, len(cards)):
        cost = prod(p for p, n in zip(labels, cards) if n % p)
        if best is None or cost < best:
            best, out = cost, set()
        if cost == best:
            out.add((cost, *labels))
    return frozenset(out)


def audit_small():
    cards = range(1, 9)
    prefixes = list(product(cards, repeat=2))
    all_answers = {p:tuple(literal(p+(x,)) for x in cards) for p in prefixes}
    costs = {tuple(min(s)[0] for s in row) for row in all_answers.values()}
    fixed = {tuple(map(min,row)) for row in all_answers.values()}
    assert len(costs) == 14 and len(fixed) == 29 and len(set(all_answers.values())) == 36
    minimal = sorted({follow(8, p, 3) for p in prefixes})
    assert len(minimal) == width(8, 2) == 27
    # Every pair of distinct forced states has a separating last card.
    gaps = [next(x for x in cards if row[x-1].isdisjoint(other[x-1]))
            for row, other in combinations([all_answers[p] for p in minimal], 2)]
    assert len(gaps) == comb(27, 2)
    for delayed in (False, True):
        idx, bank = table(8, delayed)
        t = compile_table(idx, bank)
        assert len(bank) == (27 if delayed else 29)
        work = []
        for (a, b), row in all_answers.items():
            for x, valid in enumerate(row, 1):
                result, steps = convert(app(t, numeral(a), numeral(b), numeral(x)))
                assert result == bank[idx[a-1][b-1]][x-1]
                assert result in valid and (delayed or result == min(valid))
                work.append(steps)
        print("delayed" if delayed else "lex", len(bank), "states, tree/DAG",
              sizes(t), "observations", len(work), "max", max(work))
    print("price profiles", len(costs), "full answer sets", len(set(all_answers.values())),
          "separating pairs", len(gaps))


def audit_layers(m, length, remaining):
    # Compare full futures with the smaller probe set and all reachable
    # online states with the irreducible histories at this cut.
    symbols = alphabet(m)
    futures = list(product(symbols, repeat=remaining))
    history = {}
    minimal = set()
    lex = set()
    online = set()
    for prefix in product(symbols, repeat=length):
        row = tuple(answer(prefix+s) for s in futures)
        lex.add(row)
        cost = tuple(r[0] for r in row)
        key = signature(m, prefix, remaining)
        assert history.setdefault(key, cost) == cost
        state = follow(m, prefix, length+remaining)
        assert all(a % b == 0 for a, b in zip(prefix, state))
        assert signature(m, state, remaining) == key
        online.add(state)
        if trim(m, prefix, remaining) == prefix:
            minimal.add(prefix)
        if remaining == 1:
            sparse = prune_last(prefix)
            assert all(a % b == 0 for a,b in zip(prefix, sparse))
            assert signature(m, sparse, 1) == key
            assert trim(m, sparse, 1) == sparse
    assert minimal == online
    if remaining == 1 or m < 30:
        assert len(minimal) == width(m, length)
    if m == 3:
        assert len(minimal) == 1 + length + length**2
        assert len(lex) == length**2 + 2*length
    return len(history), len(minimal), len(lex)


def audit_examples():
    for m, length, remaining in ((8,1,2), (8,2,1), (8,2,2), (8,3,1), (8,4,1),
                                 (10,3,2), (15,3,1), (30,2,1), (30,1,2)):
        counts = audit_layers(m, length, remaining)
        if (m, length, remaining) == (30,1,2):
            assert counts == (19,19,19)
        print("bound, past, future", m, length, remaining,
              "prices, flexible, lex", counts)
    for length in range(1, 6):
        for rest in (1, 2):
            audit_layers(3, length, rest)
    # Buying nine labels and delaying 3 to the last position rules out
    # full Cartesian enumeration of the ten rows in the regression suite.
    ps = first(10)
    assert answer((3,)+(1,)*8+(3,)) == (prod(ps)//3, 2, *ps[2:], 3)
    assert forest_counts(8) == (1,5,16,30,24)
    assert width(30, 1) == 18
    assert signature(30,(30,),1) == signature(30,(15,),1)
    assert price((30,3,5)) == 1 and price((15,3,5)) == 2
    # All pairs of histories work together, the triple does not.
    rows = [(1,2,2), (2,1,2), (2,2,1)]
    for x in range(1,9):
        choices = [literal(p+(x,)) for p in rows]
        assert all(s & t for s,t in combinations(choices,2))
        if x == 1:
            assert not frozenset.intersection(*choices)
    print("M=30 coefficients",forest_counts(30),"width after 100 cards",width(30,100))


if __name__ == "__main__":
    audit_small()
    audit_examples()
