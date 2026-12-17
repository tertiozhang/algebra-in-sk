"""Finite certificates for prime-label rules on consecutive composite numbers."""
from functools import cache
from itertools import product
from math import lcm, prod

from analyze import fmt
from clock_bit import abstract, leaves
from distinct_representatives import MEMBER
from factorial_zeros import factors
from natural_numbers import B, I, TWO, app, numeral
from partitions import CONS, NIL, convert
from prime_multiplier import prime


def divisors(n):
    return (prod(ds) for ds in product(*[[p**i for i in range(e+1)] for p, e in factors(n)]))


@cache
def row(n):
    return tuple(sorted(((p**e, p) for p, e in factors(n)), reverse=True))


def collisions(width):
    pairs = set()
    for x in divisors(lcm(*range(1, width))):
        if x < 4 or prime(x):
            continue
        power, p = row(x)[0]
        for step in range(power, width, power):
            for y in (x-step, x+step):
                if y >= 4 and row(y)[0][1] == p:
                    a, b = sorted((x, y))
                    if not any(prime(i) for i in range(a, b+1)):
                        pairs.add((a,b))
    return pairs

def windows(width, pairs):
    found = set()
    for a, b in pairs:
        i = a
        while i >= 4 and b-i < width and not prime(i):
            j = b
            while j-i < width and not prime(j):
                found.add((j-i+1, i, j))
                j += 1
            i -= 1
    return sorted(found)


def labels(n):
    return tuple(p for _, p in row(n))


def greedy(rows):
    taken = []
    for r in rows:
        p = next((p for p in r if p not in taken), None)
        if p is None:
            return None
        taken.append(p)
    return tuple(taken)


def peel(rows):
    """A first choice absent from every other row always succeeds."""
    active = dict(enumerate(rows))
    while True:
        fixed = [i for i, r in active.items()
                 if all(i == j or r[0] not in s for j, s in active.items())]
        if not fixed:
            return tuple(active)
        for i in fixed:
            del active[i]


def compact(rows):
    primes = sorted(set().union(*rows))
    return tuple(tuple(primes.index(p)+1 for p in r) for r in rows)

# Each row is an operator on the rest of a scan. Failure returns n.
EMPTY = abstract("tun", "n")
PUSH = abstract("pgtun", app(MEMBER, "p", "u", app("g", "t", "u", "n"),
                              app("t", app(CONS, "p", "u"), "n")))
BACK = abstract("rtg", ("t", ("r", "g")))
DONE = abstract("iun", app(CONS, "i", "u"))
SCAN = abstract("widn", app("w", "d", I, (DONE, "i"), NIL, "n"))
BOTH = abstract("w", app(SCAN, "w", I, B, app(SCAN, "w", TWO, BACK, NIL)))


def word(rows):
    t = "z"
    for r in reversed(rows):
        g = EMPTY
        for p in reversed(r):
            g = app(PUSH, numeral(p), g)
        t = app("h", g, t)
    return abstract("hz", t)


def observe(rows):
    w = word(rows)
    for term, ordered, i in [(app(SCAN, w, I, B, NIL), rows, 1),
                             (app(SCAN, w, TWO, BACK, NIL), rows[::-1], 2),
                             ((BOTH, w), rows if greedy(rows) else rows[::-1],
                              1 if greedy(rows) else 2)]:
        result, cost = convert(term)
        wanted = greedy(ordered)
        assert result == (() if wanted is None else (i, *wanted[::-1])), (rows, result)
        yield cost

NODE = abstract("rwhz", app("h", "r", app("w", "h", "z")))


def build():
    return {key: fmt(t).upper() for key, t in
            [("push", PUSH), ("empty", EMPTY), ("node", NODE),
             ("back", BACK), ("scan", SCAN), ("both", BOTH)]}


def sieve_check(width):
    """Independent scan for small widths. No divisor enumeration."""
    bound = lcm(*range(1, width)) + width
    power = [1]*(bound+1)
    top = [0]*(bound+1)
    for p in range(2, bound+1):
        if top[p]:
            continue
        q = p
        while q <= bound:
            for j in range(q, bound+1, q):
                if q > power[j]:
                    power[j], top[j] = q, p
            q *= p
    found = set()
    start = 4
    for j in range(4, bound+1):
        if top[j] == j:
            start = j+1
        else:
            for i in range(max(start, j-width+1), j):
                if top[i] == top[j]:
                    found.add((i, j))
    assert found == collisions(width)
    print("Sieve through", bound, "agrees on", len(found), "pairs")


def audit():
    pairs = collisions(30)
    runs = windows(30, pairs)
    assert len(pairs) == 65 and len(runs) == 782
    assert min((b-a+1, a, b) for a, b in pairs) == (8, 140, 147)
    fail = [[], []]
    programs = set()
    for n, a, b in runs:
        rows = [labels(i) for i in range(a, b+1)]
        assert all(len(r) == len(set(r)) and all(prime(p) and i % p == 0 for p in r)
                   for i, r in enumerate(rows, a))
        kept = peel(rows)
        data = tuple(rows[i] for i in kept)
        programs.add(compact(data))
        for side in (0, 1):
            ans = greedy(rows[::-1] if side else rows)
            reduced = greedy(data[::-1] if side else data)
            if ans is None:
                fail[side].append((n, a, b))
                assert reduced is None
            else:
                order = reversed(kept) if side else kept
                assert reduced == tuple(ans[n-i-1 if side else i] for i in order)
                assert len(set(ans)) == n
    assert [len(f) for f in fail] == [41, 4]
    assert [f[0] for f in fail] == [(14, 2184, 2197), (18, 3740, 3757)]
    assert set(fail[0]).isdisjoint(fail[1])
    print(len(pairs), "pairs,", len(runs), "runs", [len(f) for f in fail])
    print("First failures:", [f[0] for f in fail])
    costs = [c for case in sorted(programs) for c in observe(case)]
    assert len(programs) == 69 and max(map(len, programs)) == 5
    print(len(programs), "cores,", len(costs), "SK reads, max", max(costs))
    print("PUSH, SCAN, BOTH leaves:", *(leaves(t) for t in (PUSH, SCAN, BOTH)))


if __name__ == "__main__":
    sieve_check(14)
    audit()
