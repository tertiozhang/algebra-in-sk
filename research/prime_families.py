"""Optimal anonymous prime supports for a cycle joined to a clique of hubs."""

from itertools import combinations, product
from math import gcd, isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from common_primes import FIVE, ORDER, TRIPLE, oracle, profile
from natural_numbers import B, I, K, NEXT, PLUS, TWO, app, numeral
from number_steps import ZERO
from prime_recovery import RECOVER, forall, from_answers, replay
from shared_primes import read


# State a,b,c,d = L_m - c_m, L_(m+1) - c_(m+1), c_m, c_(m+1).
# Here c_m is two for even m and zero for odd m.
SPIN = abstract("habcd", app("h", "b", app(PLUS, "a", app(PLUS, "b", "d")), "d", "c"))
free = app(PLUS, app(B, "a", "x"), app(B, "c", "y"))
fixed = app(B, (NEXT, "a"), "y")
TICK = abstract("achxy", app("h", free, fixed))
GROW = abstract("rabcd", app("r", app(TICK, "a", "c"), K, I, I))
RING = abstract("mr", app("m", SPIN, (GROW, "r"), ZERO, I, TWO, ZERO))
SQUARE = abstract("r", app(GROW, "r", numeral(5), ZERO, TWO, ZERO))
FIVES = ORDER, FIVE
RIM = (6, 10, 35, 21)
HUBS = (14, 15, 30, 42, 70, 105, 210)


def build():
    terms = dict(spin=SPIN, tick=TICK, grow=GROW, ring=RING, square=SQUARE,
                 fives=FIVES, recover=RECOVER, vertices=forall(5))
    return dict(terms={k: fmt(t).upper() for k, t in terms.items()}, rim=RIM, hubs=HUBS)


def count(m, r):
    assert m >= 4 and r >= 0
    a, b = 2, 1
    for _ in range(m):
        a, b = b, a+b
    return a**r if m % 2 else 2*(a-1)**r - (a-2)**r


def choices(m):
    full = (1 << m) - 1
    for edges in range(1 << m):
        touched = edges | (edges << 1) | (edges >> (m-1))
        if touched & full == full:
            yield edges


def direct(m, r):
    return sum(all(a & b for a, b in combinations(hubs, 2))
               for hubs in product(choices(m), repeat=r))


def divisors(n):
    return 2*sum(n % d == 0 for d in range(1, isqrt(n)+1)) - (isqrt(n)**2 == n)


def square_audit():
    # Use actual products, then independently check all three-input SK oracles.
    for h in HUBS:
        labels = (*RIM, h)
        pairs = [ij for ij in combinations(range(5), 2) if gcd(*(labels[i] for i in ij)) > 1]
        triples = set()
        for ijk in combinations(range(5), 3):
            x, y, z = ns = tuple(labels[i] for i in ijk)
            d = oracle(profile(ns))
            q = divisors(x*y*z*z)
            assert read(app(d, I, I, TWO))[0] == q
            shared = read((FIVES, numeral(q)))[0]
            assert read((TRIPLE, d))[0] == shared == int(gcd(*ns) > 1)
            if shared:
                triples.add(ijk)
        rows = from_answers(5, pairs, triples)
        blocks = sorted(sum(1 << i for i, x in enumerate(labels) if x % p == 0)
                        for p in (2, 3, 5, 7))
        assert replay(5, rows)[0] == replay(5, rows[::-1])[0] == blocks
    left, right = (*RIM, 14), (*RIM, 15)
    for i, j in combinations(range(5), 2):
        assert profile((left[i], left[j])) == profile((right[i], right[j]))
    assert (divisors(6*10*14**2), divisors(6*10*15**2)) == (60, 48)
    print("Seven hub labels, 70 triples and two orders of each recovery")


def hub_profiles(stars, graph):
    """List the degrees at the old vertices for every possible single hub."""
    part = graph
    while part:
        degrees = tuple((part & star).bit_count() for star in stars)
        if all(degrees):
            yield degrees
        part = (part-1) & graph


def double_pentagon(shared):
    # Compare touching at one vertex with joining disjoint cycles by a bridge.
    second = [0 if shared else 9, 5, 6, 7, 8]
    edges = [] if shared else [(0, 9)]
    for ring in [list(range(5)), second]:
        edges.extend(zip(ring, ring[1:] + ring[:1]))
    stars = [sum(1 << k for k, e in enumerate(edges) if i in e) for i in range(max(second)+1)]
    profiles = list(hub_profiles(stars, (1 << len(edges))-1))
    assert (len(set(profiles)) != len(profiles)) == shared
    print("shared vertex, covers, distinct profiles:", shared, len(profiles), len(set(profiles)))


def hub_profile_audit(n):
    """Triangle-free bases without isolates. Compare cycles with profile collisions."""
    edges = list(combinations(range(n), 2))
    stars = [sum(1 << k for k, e in enumerate(edges) if i in e) for i in range(n)]
    cycles = {}
    for mask in range(1, 1 << len(edges)):
        if not all((mask & star).bit_count() in (0, 2) for star in stars):
            continue
        # A connected 2-regular subgraph is a simple cycle.
        seen = mask & -mask
        before = 0
        while before != seen:
            before = seen
            for star in stars:
                if seen & star:
                    seen |= mask & star
        if seen == mask:
            cycles[mask] = sum(1 << i for i, star in enumerate(stars) if star & mask)

    total = ties = 0
    for graph in range(1 << len(edges)):
        if not all(graph & star for star in stars):
            continue
        present = [c for c in cycles if c & graph == c]
        if any(c.bit_count() == 3 for c in present):
            continue
        ambiguous = (any(c.bit_count() % 2 == 0 for c in present)
                     or any(cycles[c] & cycles[d] for c, d in combinations(present, 2)))
        profiles = list(hub_profiles(stars, graph))
        assert ambiguous == (len(profiles) != len(set(profiles)))
        total += 1
        ties += ambiguous
    print("vertices, triangle-free bases, ambiguous with exact pairs:", n, total, ties)


def audit():
    square_audit()
    for n in range(2, 7):
        hub_profile_audit(n)
    double_pentagon(True)
    double_pentagon(False)
    sizes = []
    for m, limit in [(4, 3), (5, 3), (6, 3), (7, 2), (8, 2), (9, 2), (10, 1)]:
        for r in range(limit+1):
            value, steps = read(app(RING, numeral(m), numeral(r)))
            assert value == count(m, r) == direct(m, r)
            sizes.append(steps)
    for r in range(6):
        value, _ = read((SQUARE, numeral(r)))
        assert value == count(4, r) == direct(4, r)
    print("General ring inputs, peak steps:", len(sizes), max(sizes))
    print("Square:", [count(4, r) for r in range(6)])
    print("RING and SQUARE leaves:", leaves(RING), leaves(SQUARE))


if __name__ == "__main__":
    audit()
