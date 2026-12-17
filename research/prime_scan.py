"""Recover anonymous prime profiles from weighted divisor counts."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from math import lcm, prod

from analyze import fmt
from clock_bit import abstract, leaves
from common_primes import ORDER, oracle, profile, shapes
from natural_numbers import app, numeral
from partitions import number, reduce_both
from prime_readings import factors
from shared_primes import read


def tags(weights):
    sums = [0]
    for w in weights:
        sums += [x+w for x in sums]
    return tuple(x+1 for x in sums[1:])


@cache
def primes(n):
    return frozenset(p for p, e in factors(n))


def viable(labels):
    # Any dependence among a prefix's columns survives every extension.
    return (len(set(labels)) == len(labels)
            and len(frozenset().union(*map(primes, labels))) >= len(labels))


def candidates(total, left, prefix=()):
    if left == 1:
        if viable(tags((*prefix, total))):
            yield (*prefix, total)
        return
    lo = prefix[-1]+1 if prefix else 1
    # Increasing, since equal weights cannot distinguish singletons.
    hi = (total-left*(left-1)//2)//left
    for w in range(lo, hi+1):
        part = (*prefix, w)
        if viable(tags(part)):
            yield from candidates(total-w, left-1, part)


def pivots(labels):
    """Sufficient full-rank certificate. No rejection if this gets stuck."""
    pending = dict(enumerate(labels))
    steps = []
    while pending:
        counts = Counter(p for x in pending.values() for p in primes(x))
        p = next((p for p in sorted(counts, reverse=True) if counts[p] == 1), None)
        if p is None:
            raise ValueError("unresolved rank, needs exact elimination")
        i = next(i for i, x in pending.items() if p in primes(x))
        steps.append((i, p, dict(factors(pending.pop(i)))[p]))
    return steps


def unpack(q, labels, steps):
    out = [0]*len(labels)
    for i, p, degree in steps:
        v, rest = 0, q
        while rest % p == 0:
            v += 1
            rest //= p
        out[i], rem = divmod(v, degree)
        assert rem == 0
        q, rem = divmod(q, labels[i]**out[i])
        assert rem == 0
    assert q == 1
    return tuple(out)


def shortest(r):
    total = r*(r+1)//2
    while True:
        winners = list(candidates(total, r))
        if winners:
            for w in winners:
                pivots(tags(w))
            return total, winners
        total += 1


def weight_audit():
    for r, minimum in [(2, 5), (3, 22), (4, 70)]:
        total, winners = shortest(r)
        assert total == minimum
        # Check the pruning by independently allowing repeated weights and
        # applying the two necessary tests only to complete candidates.
        tried = 0
        for size in range(r, total+1):
            unpruned = []
            for w in shapes(size, r):
                tried += 1
                if viable(tags(w)):
                    unpruned.append(w)
            assert unpruned == (winners if size == total else [])
        print(r, "inputs, sorted tuples checked:", tried, "minimum:", total, winners)
        for w in winners:
            codes = tags(w)
            steps = pivots(codes)
            for counts in product(range(2), repeat=len(codes)):
                q = prod(a for a, bit in zip(codes, counts) if bit)
                assert unpack(q, codes, steps) == counts


WEIGHTS = (4, 6, 12)
MARKERS = tags(WEIGHTS)
ASK = abstract("d", app("d", *map(numeral, WEIGHTS)))
SCAN = abstract("nh", app("h", *(app(ORDER, numeral(p), "n") for p in MARKERS)))
SHOW = abstract("uvxabcdefg", app("u", *(app(i, "v", "x") for i in "abcdefg")))
EXAMPLES = [(6, 10, 15), (6, 10, 14), (6, 6, 6), (6, 3, 1), (1, 1, 1)]


def build():
    return dict(terms={k: fmt(t).upper() for k, t in
                       dict(ask=ASK, scan=SCAN, show=SHOW).items()},
                examples=[dict(xs=xs, term=fmt(oracle(profile(xs))).upper()) for xs in EXAMPLES],
                markers=MARKERS)


def replay(d):
    display = app(SHOW, "emit", "f", "x")
    out, steps = reduce_both(app(SCAN, (ASK, d), display), 2_500_000)
    counts = []
    for _ in MARKERS:
        out, arg = out
        counts.append(number(arg))
    assert out == "emit"
    return tuple(reversed(counts)), steps


def sk_audit():
    assert shortest(3)[1] == [WEIGHTS]
    assert MARKERS == (5, 7, 11, 13, 17, 19, 23)
    print("Ask, Scan, Show leaves:", *(leaves(t) for t in (ASK, SCAN, SHOW)))
    for xs in EXAMPLES:
        rows = profile(xs)
        d = oracle(rows)
        q = read((ASK, d), 500000)[0]
        # These examples have only small prime factors, even for large products.
        actual = prod(x**w for x, w in zip(xs, WEIGHTS))
        assert q == prod(e+1 for _, e in factors(actual))
        counts, steps = replay(d)
        expected = Counter(sum(x << i for i, x in enumerate(row)) for row in rows)
        assert counts == tuple(expected[i] for i in range(1, 8))
        print(xs, q, counts, steps)
    # Every multiset of at most two supports, including two identical ones.
    for size in range(3):
        for ids in combinations_with_replacement(range(1, 8), size):
            rows = [tuple(mask >> i & 1 for i in range(3)) for mask in ids]
            assert replay(oracle(rows))[0] == tuple(ids.count(i) for i in range(1, 8))


def answer(rows, weights):
    return prod(1+sum(a*b for a, b in zip(row, weights, strict=True)) for row in rows)


def adaptive(r, ask):
    """No prior bound. The second query may be extremely large."""
    base = ask((1,)*r)
    if base == 1:
        return []
    limit = base**r
    scale = lcm(*range(1, limit-1))
    q = ask(tuple(scale*base**i for i in range(r)))
    out = []
    for index in range(1, limit):
        marker = 1 + scale*index
        while q % marker == 0:
            out.append(tuple(index//base**i % base for i in range(r)))
            q //= marker
        if q == 1:
            return sorted(out)
    raise ValueError("inconsistent answers")


def adaptive_audit():
    # Two identical fixed transcripts with different multiplicity lists.
    twins = [[(x,) for x in seq] for seq in ((1, 8, 12), (2, 2, 25))]
    for rows in twins:
        assert [answer(rows, (w,)) for w in (1, 2)] == [234, 1275]
    # A square is outside the promise of the three-input scan.
    assert answer([(3, 0, 0)], WEIGHTS) == answer([(0, 0, 1)], WEIGHTS) == 13
    for r, high in [(1, 24), (2, 8), (3, 4)]:
        for xs in product(range(1, high+1), repeat=r):
            rows = profile(xs)
            assert adaptive(r, lambda w: answer(rows, w)) == rows
        print("adaptive profiles:", r, high**r)
    for rows in twins:
        assert adaptive(1, lambda w: answer(rows, w)) == rows


if __name__ == "__main__":
    weight_audit()
    sk_audit()
    adaptive_audit()
