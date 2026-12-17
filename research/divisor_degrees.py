"""Recover prime exponents and one erased support from anonymous coprime degrees."""
from collections import Counter
from itertools import product
from math import gcd, isqrt, prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import I, K, NEXT, PLUS, TIMES, app, numeral
from number_division import DIV
from number_steps import P, ZERO
from partitions import FOLD, encode
from strong_divisibility import EQUAL, GCD, observe

# The second argument of DEGREE is the list of *other* surviving cards.
HIT = abstract("xy", app(EQUAL, app(GCD, "x", "y"), I))
BUMP = abstract("xyc", app(app(HIT, "x", "y"), (NEXT, "c"), "c"))
DEGREE = abstract("xl", app(FOLD, (BUMP, "x"), ZERO, "l"))


def extend(counts, t):
    """Add one prime with t possible exponents. Keys are support products."""
    for r, weight in list(counts.items()):
        counts[r*t] += weight*(t-1)


def weights(widths):
    counts = Counter({1: 1})
    for t in widths:
        extend(counts, t)
    return counts


def degrees(widths, lost=None):
    """No deletion (None), lost unit (()), or multiset of widths hit by lost card."""
    n = prod(widths)
    hist = Counter({n-1: 1})
    for r, weight in weights(widths).items():
        if r > 1:
            hist[n//r] += weight
    if lost is None:
        return hist
    rest = Counter(widths)
    rest.subtract(lost)
    assert min(rest.values(), default=0) >= 0
    if not lost:
        hist[n-1] -= 1
        return +Counter({d-1: c for d, c in hist.items()})
    hist[n//prod(lost)] -= 1
    for r, weight in weights(rest.elements()).items():
        d = n//r if r > 1 else n-1
        hist[d] -= weight
        hist[d-1] += weight
    assert min(hist.values()) >= 0
    return +hist


def peel(counts):
    """Recover a multiset of widths from its complete support counts."""
    made = Counter({1: 1})
    out = []
    for t in sorted(counts):
        if t > 1:
            copies, rem = divmod(counts[t]-made[t], t-1)
            if rem or copies < 0:
                return None
            for _ in range(copies):
                out.append(t)
                extend(made, t)
    return tuple(out) if counts == made else None


def intact(hist):
    n = sum(hist.values())
    rest = hist.copy()
    rest[n-1] -= 1
    counts = Counter({1: 1})
    for d, c in rest.items():
        if c:
            if d <= 0 or n % d or c < 0:
                return None
            counts[n//d] += c
    return peel(counts) if n else None


def candidates(n, rest):
    """Only width two may vanish completely in an isolated pair of bins."""
    b = (isqrt(4*n-3)-1)//2  # largest t with t(t+1) < n
    for hidden_two in range(2 if b >= 2 and n % 2 == 0 else 1):
        known = Counter({1: 1})
        widths = []
        left = n
        for t in range(2, b+1):
            if n % t:
                continue
            d = n//t
            count = rest[d] + rest[d-1] - known[t]
            # One missing occurrence cannot hide a block of size t-1 >= 2.
            copies = count + hidden_two if t == 2 else (count+t-2)//(t-1)
            if copies < 0 or copies > left.bit_length()-1 or left % t**copies:
                break
            left //= t**copies
            for _ in range(copies):
                widths.append(t)
                extend(known, t)
        else:
            if left == 1:
                yield tuple(widths)
            elif left > b:
                yield (*widths, left)
                a = b+1
                if left >= a*a and left % a == 0:
                    yield (*widths, a, left//a)


def find_lost(widths, rest):
    """Recover the support up to permutation of primes of equal exponent."""
    n = prod(widths)
    full = degrees(widths)
    full[n-1] -= 1
    # Work only on nonunits. The erased card loses its own entry and
    # each of its d-1 remaining nonunit neighbors moves down one bin.
    twice = sum(k*(full[k]-rest[k]) for k in full.keys() | rest.keys()) + 1
    if twice <= 0 or twice % 2:
        return None
    full[twice//2] -= 1
    untouched = Counter({1: 1})
    shifted = 0
    for k in range(n-2, 0, -1):
        shifted = full[k] + shifted - rest[k]
        if shifted:
            if shifted < 0 or shifted > full[k] or n % k:
                return None
            untouched[n//k] = shifted
    free = peel(untouched)
    if free is not None and Counter(free) <= Counter(widths):
        return tuple(sorted((Counter(widths)-Counter(free)).elements()))
    return None


def recover(hist):
    """All (widths, lost support) explanations given exactly one deletion."""
    n = sum(hist.values())+1
    if n == 1:
        return {((), ())}
    if n == 2:
        return {((2,), ()), ((2,), (2,))} if hist == {0: 1} else set()
    if hist[0]:
        restored = Counter({k+1: v for k, v in hist.items()})
        restored[n-1] += 1
        widths = intact(restored)
        return {(widths, ())} if widths and degrees(widths, ()) == hist else set()
    if not hist[n-2]:
        return set()
    rest = hist.copy()
    rest[n-2] -= 1
    answers = set()
    for widths in candidates(n, rest):
        lost = find_lost(widths, rest)
        if lost and degrees(widths, lost) == hist:
            answers.add((widths, lost))
    return answers


def profiles(bound, start=2):
    """Test oracle only. Generate every sorted width list of product <= bound."""
    yield ()
    for t in range(start, bound+1):
        for tail in profiles(bound//t, t):
            yield (t,)+tail


def direct(widths):
    """Independent oracle with one vertex per divisor, including repeats of supports."""
    masks = [sum(1 << i for i, e in enumerate(row) if e)
             for row in product(*(range(t) for t in widths))]
    rows = [[int(i != j and not (a & b)) for j, b in enumerate(masks)]
            for i, a in enumerate(masks)]
    full = list(map(sum, rows))
    assert Counter(full) == degrees(widths)
    for j, mask in enumerate(masks):
        lost = tuple(t for i, t in enumerate(widths) if mask >> i & 1)
        hist = Counter(d-rows[j][i] for i, d in enumerate(full) if i != j)
        assert hist == degrees(widths, lost)


def audit(bound=512):
    profiles_seen = erased = ambiguous = direct_cases = 0
    for w in profiles(bound):
        n = prod(w)
        if n <= 64:
            direct(w)
            direct_cases += n
        profiles_seen += 1
        assert intact(degrees(w)) == w
        types = Counter(w)
        for flags in product(*(range(c+1) for c in types.values())):
            lost = tuple(t for t, c in zip(types, flags) for _ in range(c))
            hist = degrees(w, lost)
            answers = recover(hist)
            expected = {(w, lost)}
            if n == 2:
                expected = {((2,), ()), ((2,), (2,))}
            if n >= 4 and n % 2 == 0 and hist == {n-2: 1, 1: n-2}:
                expected = {((n,), (n,)), ((2, n//2), (2,))}
                ambiguous += 1
            assert answers == expected, (w, lost, hist, answers)
            erased += 1
    print("Profiles, missing support types, ambiguous star inputs, direct deletions:",
          profiles_seen, erased, ambiguous, direct_cases)


# Full degree sum is the product of (2t-1) minus the loop at 1.
FACTOR = abstract("wp", app(TIMES, app(PLUS, "w", (P, "w")), "p"))
TOTAL = app(FOLD, FACTOR, I)
SUM = app(FOLD, PLUS, ZERO)
difference = app((NEXT, (SUM, "l")), P, (TOTAL, "w"))
MISSING = abstract("wl", app(DIV, difference, numeral(2), K))


EXAMPLES = {12: (2, 3), 32: (6,), 24: (2, 4), 30: (2, 2, 2), 36: (3, 3), 60: (2, 2, 3)}


def deck_of(value):
    return [d for d in range(1, value+1) if value % d == 0]


def build():
    """Atlas lookup keys contain exactly the anonymous surviving counts."""
    decks = {v: deck_of(v) for v in EXAMPLES}
    lookup = {}
    for deck in decks.values():
        for gone in deck:
            cards = [x for x in deck if x != gone]
            counts = [sum(gcd(x, y) == 1 for y in cards if x != y) for x in cards]
            key = ",".join(map(str, sorted(counts, reverse=True)))
            lookup[key] = sorted(recover(Counter(counts)))
            assert lookup[key]
    return dict(decks=decks, lookup=lookup, degree=fmt(DEGREE).upper(),
                missing=fmt(MISSING).upper())


def replay():
    readings = losses = 0
    for value, widths in EXAMPLES.items():
        deck = deck_of(value)
        for gone in [None]+deck:
            cards = [x for x in deck if x != gone]
            results = []
            for x in cards:
                peers = [y for y in cards if y != x]
                count, _ = observe(app(DEGREE, numeral(x), encode(peers)))
                assert count == sum(gcd(x, y) == 1 for y in peers)
                results.append(count)
                readings += 1
            hist = Counter(results)
            if gone is None:
                assert intact(hist) == widths
                continue
            answers = recover(hist)
            assert widths in {w for w, _ in answers}
            # Scott lists in partitions.encode take positive entries. Omit
            # zeros for this sum only, after running the inverse on all bins.
            visible = encode([d for d in results if d])
            for w, support in sorted(answers):
                d, _ = observe(app(MISSING, encode(w), visible))
                assert d == (prod(w)//prod(support) if support else prod(w)-1)
                if w == widths:
                    assert d == sum(gcd(x, gone) == 1 for x in cards)
                if value == 12 and gone == 3:
                    print("Surviving degrees, widths, erased degree:", results, w, d)
                losses += 1
    print("SK degree readings and inverse degree checks:", readings, losses)


if __name__ == "__main__":
    audit()
    replay()
