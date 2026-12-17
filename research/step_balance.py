"""Balance homogeneous products using only distances in a prime-step graph."""
from itertools import combinations_with_replacement, product
from math import gcd, lcm, prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, I, K, S, app, numeral
from partitions import FOLD, number, reduce_both
from shared_primes import scott
from step_origins import box_roots, decode, distances, steps
from strong_divisibility import EQUAL

L = S, (K, S)
PHI = app(S, (K, L), B)


def lift(g):
    """Precompute the four SK steps common to PHI g, for arbitrary g."""
    return L, (S, (K, g))


ADD = lift(B)
MERGE = lift(ADD)
SAME = abstract("vxy", ("v", app(lift(EQUAL), "x", "y")))
BALANCE = abstract("vxyzt", app(SAME, "v", app(MERGE, "x", "y"), app(MERGE, "z", "t")))
SOME = abstract("uab", ("a", "u"))
NONE = abstract("ab", "b")
take = abstract("tr", app(BALANCE, "v", "x", "y", "z", "t", (SOME, "t"), "r"))
FILL = abstract("vdxyz", app(FOLD, take, NONE, "d"))


def cards(dist):
    return [abstract("h", app("h", *map(numeral, row))) for row in dist]


def selectors(size):
    names = "abcdefghijlmnopqrtuvwxyz"[:size]
    assert len(names) == size
    return [abstract(names, x) for x in names]


def every(probes):
    out = K
    for t in reversed(probes):
        out = app("p", t, out, (K, I))
    return abstract("p", out)


def show(probes):
    return abstract("u", app("emit", *(app("u", t, "f", "x") for t in probes)))


def observe(term, probes):
    out, count = reduce_both(app(term, show(probes), "none"))
    if out == "none":
        return None, count
    answer = []
    while isinstance(out, tuple):
        out, t = out
        answer.append(number(t))
    assert out == "emit" and len(answer) == len(probes)
    return tuple(reversed(answer)), count


def compare(v, a, b, c, d):
    out, count = reduce_both(app(BALANCE, v, a, b, c, d, "yes", "no"))
    assert out in ("yes", "no")
    return out == "yes", count


def grid(n):
    deck = [i for i in range(1, n+1) if n % i == 0]
    adj = steps(deck)
    dist = [tuple(distances(adj, i)) for i in range(len(deck))]
    return deck, adj, dist


DEMO = [1, 2, 4, 3, 6, 12]


def example():
    adj = steps(DEMO)
    rows = [tuple(distances(adj, i)) for i in range(6)]
    ts = selectors(6)
    return adj, rows, ts, every([ts[i] for i in sorted(box_roots(adj))]), every(ts)


def build():
    adj, rows, ts, corners, all_points = example()
    deck = cards(rows)
    terms = dict(phi=PHI, add=ADD, merge=MERGE, same=SAME, balance=BALANCE,
                 fill=FILL, corners=corners, all=all_points, deck=scott(deck))
    # The readings are illustrative labels for the UI, never used by Balance.
    readings = []
    for r in range(6):
        vals = [(5 if r % 3 == 1 and i % 3 == 2 else 2**abs(r % 3-i % 3))
                * (3 if i//3 != r//3 else 1) for i in range(6)]
        assert steps(vals) == adj
        readings.append(vals)
    return dict(edges=[[i, j] for i, row in enumerate(adj) for j in sorted(row) if i < j],
                readings=readings, cards=[fmt(t).upper() for t in deck],
                selectors=[fmt(t).upper() for t in ts],
                terms={k: fmt(t).upper() for k, t in terms.items()})


def tips(labels):
    for row in zip(*labels):
        height = max(row)
        yield next(i for i, x in enumerate(row) if x == height and sum(labels[i]) == height)


def key(rows, factors, probes):
    return tuple(sum(rows[x][i] for x in factors) for i in probes)


def audit_boxes():
    count = 0
    for n in range(1, 121):
        deck, g, rows = grid(n)
        corners = sorted(box_roots(g))
        axes = list(zip(*decode(g, deck.index(1))))
        for k in (2, 3):
            forward, reverse = {}, {}
            for xs in combinations_with_replacement(range(len(deck)), k):
                a = [deck[i] for i in xs]
                signature = tuple(tuple(sorted(row[i] for i in xs)) for row in axes)
                keys = key(rows, xs, corners), key(rows, xs, range(len(deck)))
                for j, target in enumerate((prod(a), signature)):
                    assert forward.setdefault((j, keys[j]), target) == target
                    assert reverse.setdefault((j, target), keys[j]) == keys[j]
                if k == 2:
                    assert forward.setdefault((2, signature), (gcd(*a), lcm(*a))) == (gcd(*a), lcm(*a))
                    assert reverse.setdefault((2, gcd(*a), lcm(*a)), signature) == signature
                count += 1
    print("Box pair/triple multisets:", count)


def audit_ideals():
    from step_origins import ideals
    count = 0
    for n in range(1, 7):
        for ideal in ideals(n):
            vectors = sorted(ideal)
            adj = [{j for j, y in enumerate(vectors) if sum(abs(a-b) for a, b in zip(x, y)) == 1}
                   for x in vectors]
            rows = [distances(adj, i) for i in range(n)]
            models = {i: labels for i in range(n) if (labels := decode(adj, i)) is not None}
            probes = set(models)
            for labels in models.values():
                probes.update(tips(labels))
            forward, reverse = {}, {}
            for a, b in combinations_with_replacement(range(n), 2):
                target = tuple(tuple(x+y for x, y in zip(labels[a], labels[b]))
                               for labels in models.values())
                sig = key(rows, (a, b), sorted(probes))
                assert forward.setdefault(sig, target) == target
                assert reverse.setdefault(target, sig) == sig
                count += 1
    print("Arbitrary ideals, pair multisets:", count)


def audit():
    assert reduce_both((PHI, "g")) == (lift("g"), 4)
    assert reduce_both(app(PHI, "u", "a", "b", "t")) == (app("u", ("a", "t"), ("b", "t")), 9)
    assert reduce_both(app(ADD, "a", "b", "f", "x")) == (app("a", "f", app("b", "f", "x")), 9)
    assert reduce_both(app(MERGE, "a", "b", "t", "f", "x")) == (
        app("a", "t", "f", app("b", "t", "f", "x")), 14)
    audit_boxes()
    audit_ideals()
    readings = build()["readings"]
    adj, rows, ts, corners, all_points = example()
    deck = cards(rows)
    for x, y, z, w in product(range(6), repeat=4):
        for v, origins in [(corners, box_roots(adj)), (all_points, range(6))]:
            want = all(r[x]*r[y] == r[z]*r[w] for r in (readings[i] for i in origins))
            got, _ = compare(v, deck[x], deck[y], deck[z], deck[w])
            assert got == want
    for x, y, z in product(range(6), repeat=3):
        for v, origins in [(corners, box_roots(adj)), (all_points, range(6))]:
            found = [rows[w] for w in range(6)
                     if all(r[x]*r[y] == r[z]*r[w] for r in (readings[i] for i in origins))]
            assert len(found) <= 1
            got, _ = observe(app(FILL, v, scott(deck), deck[x], deck[y], deck[z]), ts)
            assert got == next(iter(found), None)
    print("SK comparisons 2592, missing cards 432")


if __name__ == "__main__":
    audit()
