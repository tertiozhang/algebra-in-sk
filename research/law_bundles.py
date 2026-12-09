"""Count maps satisfying any subset of five laws on an m by n splice."""
from itertools import product
from math import comb, factorial

from clock_bit import F, T, K, abstract, app, leaves
from first_last import PAIR, normalize
from square import rectangle


NAMES = ("Idempotence", "Involution law", "Reversibility",
         "Homomorphism", "Anti-homomorphism")
I, T2, R, H, A = (1 << i for i in range(len(NAMES)))
TARGETS = range(1 << len(NAMES))


def ordinary(n, laws):
    """Endofunctions on n points, ignoring the splice."""
    if laws & I:
        if laws & (T2 | R):
            return 1  # Injective and idempotent forces identity.
        return sum(comb(n, k) * k**(n-k) for k in range(1, n+1))
    if laws & T2:
        # A chosen point is fixed or paired with one of the other points.
        prev, cur = 1, 1
        for k in range(2, n+1):
            prev, cur = cur, cur + (k-1)*prev
        return cur
    return factorial(n) if laws & R else n**n


def count(m, n, laws):
    """Exact number of different tables, independent of SK program length."""
    assert m > 0 and n > 0 and laws in TARGETS
    if laws & A:
        if laws & (I | H):
            # The image commutes, hence consists of just one point.
            return int(m*n == 1) if laws & (T2 | R) else m*n
        if laws & (T2 | R):
            if m != n:
                return 0
            return factorial(n) ** (1 if laws & T2 else 2)
        return m**n * n**m
    if laws & H:
        return ordinary(m, laws) * ordinary(n, laws)
    return ordinary(m*n, laws)


def boundary(counts):
    """Minimal impossible targets and maximal possible targets under inclusion."""
    bad = [q for q in TARGETS if not counts[q] and
           all(counts[q ^ bit] for bit in (I, T2, R, H, A) if q & bit)]
    good = [q for q in TARGETS if counts[q] and
            all(not counts[q | bit] for bit in (I, T2, R, H, A) if not q & bit)]
    for q in TARGETS:
        assert bool(counts[q]) == (not any(q & b == b for b in bad))
        assert bool(counts[q]) == any(q & g == q for g in good)
    return bad, good


def profile(m, n):
    counts = [count(m, n, q) for q in TARGETS]
    bad, good = boundary(counts)
    return dict(names=list(NAMES), counts=counts, conflicts=bad, maximal=good)


def signature(p, table):
    """Direct audit from the five definitions, without coordinate factorization."""
    xs = range(len(table))
    pairs = list(product(xs, repeat=2))
    return sum(bit for bit, holds in (
        (I, all(p[p[x]] == p[x] for x in xs)),
        (T2, all(p[p[x]] == x for x in xs)),
        (R, len(set(p)) == len(table)),
        (H, all(p[table[x][y]] == table[p[x]][p[y]] for x, y in pairs)),
        (A, all(p[table[x][y]] == table[p[y]][p[x]] for x, y in pairs)),
    ) if holds)


def audit(m, n):
    table = rectangle(m, n)
    observed = [0] * len(TARGETS)
    for p in product(range(m*n), repeat=m*n):
        observed[signature(p, table)] += 1
    result = profile(m, n)
    for q in TARGETS:
        assert sum(observed[s] for s in TARGETS if s & q == q) == result["counts"][q]
    print((m, n), "maps", sum(observed), "feasible targets",
          sum(c > 0 for c in result["counts"]), "minimal conflicts", result["conflicts"])


def sk_witnesses():
    """Three hand-chosen closed terms certify every feasible four-point target."""
    points = [normalize(app(PAIR, a, b)) for a, b in product((F, T), repeat=2)]
    assert len(set(points)) == 4
    programs = {
        "identity": abstract("p", "p"),
        "constant": (K, points[0]),
        "transpose": abstract("p", app(PAIR, ("p", F), ("p", T))),
    }
    observed = set()
    for name, term in programs.items():
        p = tuple(points.index(normalize((term, x))) for x in points)
        mask = signature(p, rectangle(2, 2))
        print(name, leaves(term), "leaves", p, "signature", mask)
        observed.add(mask)
    assert observed == set(profile(2, 2)["maximal"])


if __name__ == "__main__":
    for dims in ((1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 2)):
        audit(*dims)
    assert set(profile(2, 2)["conflicts"]) == {
        A | x | y for x in (I, H) for y in (T2, R)
    }
    assert set(profile(2, 3)["conflicts"]) == {A | T2, A | R}
    sk_witnesses()
