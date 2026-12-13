"""Least common multiplier permitting distinct prime representatives."""
import sys
from itertools import combinations_with_replacement, permutations, product
from math import gcd, isqrt, prod

from analyze import fmt
from clock_bit import abstract, leaves
from distinct_representatives import SEEK
from factorial_marks import vector
from natural_numbers import B, I, K, app, numeral
from number_steps import ZERO
from partitions import CONS, NIL, FOLD, convert, number, reduce_both
from rational_paths import PAIR


# Offer (prime, slots) in descending order. On failure retain the map
# and push the prime onto a stack, so its top is always cheapest.
yes = abstract("v", app("t", "v", "w"))
no = abstract("v", app("t", "m", app(CONS, ("c", K), "w")))
OFFER = abstract("ctmw", app(SEEK, SEEK, "m", "c", NIL, yes, no))
# The last fold walks the card slots. A matched card pays 1.
owned = abstract("c", app("f", app("z", ("c", K), I), ("g", "w")))
buy = abstract("pt", app("f", "p", ("g", "t")))
FILL = abstract("zfmjgw", app(("m", "j"), owned, app("w", buy, NIL)))
FINISH = abstract("zfeamw", app(FOLD, app(FILL, "z", "f", "m"),
                               (K, "e"), "a", "w"))
RUN = abstract("zfear", app(FOLD, OFFER, app(FINISH, "z", "f", "e", "a"),
                            "r", (K, ZERO), NIL))
ASSIGN = app(RUN, K, CONS, NIL)
PRICE = app(RUN, ZERO, B, I)


def sk_inputs(n, offers):
    def labels(items):
        return vector([numeral(i) for i in items])
    return labels(range(1, n+1)), vector([
        app(PAIR, numeral(p), labels(slots)) for p, slots in offers])


def display(n, offers):
    a, r = sk_inputs(n, offers)
    labels, steps = convert(app(ASSIGN, a, r))
    tree, cost = reduce_both(app(PRICE, a, r, "f", "x"))
    return labels, number(tree), (steps, cost)

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def first(k):
    ps = []
    p = 2
    while len(ps) < k:
        if prime(p):
            ps.append(p)
        p += 1
    return tuple(ps)


def factors(n):
    if n < 1:
        raise ValueError("Positive integers only")
    out = set()
    p = 2
    while p*p <= n:
        if n % p == 0:
            out.add(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.add(n)
    return out


def transpose(rows):
    pool = set(first(len(rows))).union(*rows)
    return [(p, [j for j, row in enumerate(rows, 1) if p in row])
            for p in sorted(pool, reverse=True)]


def allocate(rows):
    """Retain a maximum matching at every prime threshold."""
    offers = transpose(rows)
    eligible = dict(offers)
    owners = {}
    spare = []

    def place(p, visited):
        if p in visited:
            return False
        visited.add(p)
        for j in eligible[p]:
            if j not in owners or place(owners[j], visited):
                owners[j] = p
                return True
        return False

    for p, _ in offers:
        if not place(p, set()):
            spare.append(p)
    k = len(rows)
    answer = tuple(owners[j] if j in owners else spare.pop() for j in range(1, k+1))
    paid = sorted(set(answer)-set(owners.values()))
    return answer, paid, owners


def lower_bounds(rows, paid, owners):
    """For each purchased prime, recover a tight set of card positions."""
    slots = set(range(1, len(rows)+1))
    last = set()
    result = []
    for p in paid:
        owner = {q: j for j, q in owners.items() if q >= p}
        group = slots - set(owner.values())
        pending = list(group)
        large = set()
        while pending:
            j = pending.pop()
            for q in rows[j-1]:
                if q < p or q in large:
                    continue
                large.add(q)
                t = owner[q]  # a free large prime would give an augmenting path
                if t not in group:
                    pending.append(t)
                    group.add(t)
        assert last <= group
        last = group
        result.append((p, sorted(group), sorted(large)))
    return result


def strip(n, base):
    """Remove all factors supported on base without factoring n."""
    if n < 1:
        raise ValueError("Positive integers only")
    while (g := gcd(n, base)) > 1:
        n //= g
    return n


def certify(values, labels, cost, bounds):
    """Check just the arithmetic witnesses, without replaying any matching."""
    k = len(values)
    assert all(x >= 1 for x in values)
    assert len(labels) == len(set(labels)) == k
    assert all(prime(p) and cost*x % p == 0 for x, p in zip(values, labels))
    small = first(k)
    assert cost == prod(row[0] for row in bounds)
    assert [p for p, _, _ in bounds] == sorted(set(p for p, _, _ in bounds))
    for i, (p, group, high) in enumerate(bounds):
        assert p in small and len(group) == len(set(group))
        assert all(1 <= j <= k for j in group)
        assert all(q >= p and prime(q) for q in high)
        cover = prod(small[:small.index(p)]) * prod(high)
        assert strip(prod(values[j-1] for j in group), cover) == 1
        assert len(group)-small.index(p)-len(high) >= len(bounds)-i


def solve(values):
    rows = [factors(x) for x in values]
    labels, paid, owners = allocate(rows)
    bounds = lower_bounds(rows, paid, owners)
    certify(values, labels, prod(paid), bounds)
    return labels, prod(paid), bounds


def private(values):
    """Give a coprime-divisor witness even if private residuals are composite."""
    base = prod(first(len(values)))
    residual = [strip(x, base) for x in values]
    used = 1
    for r in residual:
        if gcd(used, r) != 1:
            return None
        used *= r
    core = [x for x, r in zip(values, residual) if r == 1]
    labels, cost, _ = solve(core)
    rest = iter(labels)
    return tuple(r if r > 1 else next(rest) for r in residual), cost

def build():
    return dict(run=fmt(RUN).upper(), primes=first(4))


def direct(values):
    """Try literal multipliers and factor the resulting products."""
    k = len(values)
    for d in range(1, prod(first(k))+1):
        menus = [factors(d*x) for x in values]
        if any(len(set(labels)) == k for labels in product(*menus)):
            return d
    raise AssertionError(values)


def audit_values():
    checked = private_cases = 0
    for k in range(1, 5):
        for values in combinations_with_replacement(range(1, 17), k):
            _, d, _ = solve(values)
            assert direct(values) == d, values
            reduced = private(values)
            if reduced is not None:
                labels, cost = reduced
                assert d == cost
                assert all(p > 1 and x*d % p == 0 for p, x in zip(labels, values))
                assert all(gcd(p, q) == 1 for j, p in enumerate(labels) for q in labels[:j])
                private_cases += 1
            checked += 1
    # Shared large factors must not be treated as two private labels.
    assert private((11, 121)) is None and solve((11, 121))[1] == 2
    example = (2, 4, 8, 15, 17**80*19**90)
    assert private(example) == ((2, 3, 7, 5, example[-1]), 21)
    print("direct value lists", checked, "private reductions", private_cases)


def audit_menus(k, n, sk):
    ps = first(n)
    menus = [{p for i, p in enumerate(ps) if mask >> i & 1} for mask in range(1 << n)]
    orders = list(permutations(ps, k))
    tested = worst = 0
    for rows in product(menus, repeat=k):
        values = tuple(prod(row) for row in rows)
        labels, paid, owners = allocate(rows)
        bounds = lower_bounds(rows, paid, owners)
        cost = prod(paid)
        certify(values, labels, cost, bounds)
        # For each injection, the only primes we must supply are the missing ones.
        best = min(prod(p for p, row in zip(order, rows) if p not in row)
                   for order in orders)
        assert cost == best
        if sk:
            v, d, steps = display(k, transpose(rows))
            assert (v, d) == (labels, cost), (rows, v, d)
            worst = max(worst, *steps)
        tested += 1
    print(k, "positions", n, "primes", tested, "graphs", "SK peak steps", worst if sk else "skipped")


EXAMPLES = [(2,4,8,15), (2,4,8,35), (15,5,6), (6,3,5,35), (2,4,8,16),
            (1,1,1,1), (35,35,35,35), (210,210,210,210), (2,4,8,11)]


if __name__ == "__main__":
    print("Run leaves", leaves(RUN))
    for values in EXAMPLES:
        a, d, cuts = solve(values)
        b, e, steps = display(len(values), transpose([factors(x) for x in values]))
        assert (b, e) == (a, d)
        print(values, a, d, cuts, steps)
    audit_values()
    audit_menus(3, 3, True)
    audit_menus(3, 5, False)
    audit_menus(4, 4, "--full" in sys.argv)
