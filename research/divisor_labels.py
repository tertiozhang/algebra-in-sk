"""Count divisors of proper divisors. Recover exponent tails by local SK rules."""
from collections import Counter
from functools import cache
from itertools import groupby, product
from math import isqrt, prod

from analyze import fmt
from clock_bit import abstract
from divisor_levels import SUB
from natural_numbers import B, I, NEXT, PLUS, app, numeral
from partitions import number, reduce_both

ZERO = numeral(0)
SECOND = abstract("ab", "b")


@cache
def choose(k):
    if k == 1:
        return I
    add = app(PLUS, "b", (choose(k-1), "a"))
    step = abstract("wab", app("w", (NEXT, "a"), add))
    return abstract("n", app("n", step, SECOND, ZERO, ZERO))


def splits(j, low=2):
    for d in range(low, isqrt(j)+1):
        if j % d == 0:
            for tail in splits(j//d, d):
                yield (d,)+tail
    yield (j,)


@cache
def circuit(j):
    # Arguments: H_j followed by earlier tail counts at proper factors.
    factors = tuple(d for d in range(2, j) if j%d == 0)
    names = {d: f"r{d}" for d in factors}
    answer = "h"
    for split in splits(j):
        if len(split) == 1:
            continue
        used = 0
        ways = I
        for d, group in groupby(reversed(split)):
            k = len(list(group))
            free = app(SUB, names[d], numeral(used)) if used else names[d]
            ways = app(B, ways, (choose(k), free))
            used += k
        answer = app(SUB, answer, ways)
    return factors, abstract(("h", *names.values()), answer)


def histogram(lengths):
    return Counter(prod(xs) for xs in product(*(range(1, b+1) for b in lengths)))


def solve(hist, k):
    tails, peak = {}, 0
    for j in range(2, k+1):
        ds, term = circuit(j)
        args = [hist[j]]+[tails[d] for d in ds]
        result, steps = reduce_both(app(term, *map(numeral, args), "f", "x"), 200000)
        tails[j] = number(result)
        peak = max(peak, steps)
    return tails, peak


def first(k):
    # For x <= y above ceil(sqrt(k)), reduce both to that ceiling.
    choices = []
    for x in range(1, isqrt(k-1)+2):
        y = max(x, (k+x-1)//x)
        a, b = (x*y, (x+1)*(y+1)), tuple(sorted((x*(y+1), (x+1)*y)))
        choices.append((prod(a), a, b))
    return min(choices)


def shapes(limit, prefix=(), size=1):
    if prefix:
        yield prefix
    for b in range(prefix[-1] if prefix else 2, limit//size+1):
        yield from shapes(limit, prefix+(b,), size*b)


def build():
    return dict(terms={j: dict(ds=circuit(j)[0], sk=fmt(circuit(j)[1]).upper())
                       for j in range(2, 7)}, examples=[first(k)[1:] for k in range(2, 6)])


def check():
    limit = first(12)[0]
    collisions = {}
    seen = set()
    peak = count = 0
    for lengths in shapes(limit):
        total = prod(lengths)
        hist = histogram(lengths)
        assert hist[total] == 1 and sum(hist.values()) == total
        # The missing top is known from the card count, so use the full histogram.
        tails, cost = solve(hist, 12)
        peak = max(peak, cost)
        count += 1
        assert all(v == sum(b >= j for b in lengths) for j, v in tails.items())
        for k in range(2, 13):
            key = (total, k, tuple(hist[j] for j in range(2, k+1)))
            if key in seen:
                collisions[k] = min(total, collisions.get(k, limit+1))
            seen.add(key)
    for k in range(2, 13):
        total, a, b = first(k)
        assert total == collisions[k] and a != b and prod(b) == total
        ha, hb = histogram(a), histogram(b)
        assert all(ha[j] == hb[j] for j in range(1, k+1))
        print(k, total, a, b)
    print("shapes, peak SK contractions", count, peak)


if __name__ == "__main__":
    check()
