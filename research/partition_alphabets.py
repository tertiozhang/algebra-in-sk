"""Recover allowed part sizes from coefficients and classify forbidden repetition caps."""
from itertools import combinations, product
from math import isqrt

from analyze import fmt
from clock_bit import abstract
from degree_lists import IS_ZERO
from distinct_representatives import MEMBER
from factorial_marks import vector
from forward_steps import ALLOW, AT, PAD, UNIT, ZEROS, ZIP
from least_divisor_counts import TAKE_STEP, next_prime
from natural_numbers import B, I, K, NEXT, app, numeral
from number_division import DIV
from number_steps import ZERO
from partitions import CONS, FOLD, NIL, convert, partitions, reduce_both
from strong_divisibility import EQUAL

# Add a part of size d with 0 through r-1 copies to a counting stream.
layer = abstract("u", app(ZIP, ZIP, "t", app("d", PAD, "u")))
CAP = abstract("rdt", app("r", layer, (ZEROS, ZEROS)))

COUNTS = abstract("hv", app(FOLD, "h", UNIT, "v"))
TAKE = abstract("nt", app("n", (TAKE_STEP, CONS), (K, NIL), "t"))


BAD = abstract("dlua", vector((ZERO, "d", "l", "u", "a")))
skip = app("g", "g", "h", (NEXT, "d"), "t", "w", "c")
keep = app("g", "g", "h", (NEXT, "d"), app("h", "d", "t"), "w",
           app(B, "c", (CONS, "d")))
decide = abstract("l", app(EQUAL, "a", "l", skip,
                     app(EQUAL, "a", (NEXT, "l"), keep, app(BAD, "d", "l", (NEXT, "l"), "a"))))
cell = abstract("aw", (decide, app(AT, "d", "t")))
WALK = abstract("ghdtvc", app("v", cell, app(CONS, I, ("c", NIL))))
start = abstract("av", app(EQUAL, "a", I, app(WALK, WALK, "h", I, UNIT, "v", I),
                           app(BAD, ZERO, I, I, "a")))
DECODE = abstract("hv", app("v", start, vector((I,))))

SAMPLE = abstract("nv", app(TAKE, (NEXT, "n"), app(COUNTS, ALLOW, "v")))
COMPARE = abstract("rnv", app(DECODE, (CAP, "r"), app(SAMPLE, "n", "v")))

# Walk down the r-multiples of a part. Stop at the nearest allowed ancestor.
quotient = abstract("qu", app(IS_ZERO, "u",
                    app("m", "q", ("y", "q"), app("g", "g", "r", "m", "q", "y", "z")), "z"))
UP = abstract("grmnyz", app(DIV, "n", "r", quotient))
hit = abstract("a", vector(("a", "b")))
PROBE = abstract("rmbt", app(UP, UP, "r", "m", "b", hit, "t"))
in_source = abstract("a", app(MEMBER, "a", "v"))
CLASH = abstract("rv", app(FOLD, app(PROBE, "r", in_source), NIL, "v"))
ancestor_hit = app(UP, UP, "r", in_source, "n", (K, K), ZERO)
REACH = abstract("rvn", app(IS_ZERO, "n", ZERO, app(MEMBER, "n", "v", K, ancestor_hit)))


def as_list(items):
    return vector([numeral(n) for n in items])


def extend(row, d, radix):
    """Multiply a truncated counting series by a single part-size factor."""
    out = row.copy()
    if radix is None:
        for n in range(d, len(row)):
            out[n] += out[n - d]
    else:
        for j in range(1, min(radix, (len(row) - 1) // d + 1)):
            for n in range(j * d, len(row)):
                out[n] += row[n - j * d]
    return out


def counts(parts, limit, radix=None):
    row = [1] + [0] * limit
    for d in parts:
        row = extend(row, d, radix)
    return tuple(row)


def decode(data, radix):
    if not data:
        return (1,)
    if data[0] != 1:
        return (0, 0, 1, 1, data[0])
    row = [1] + [0] * (len(data) - 1)
    allowed = []
    for d, actual in enumerate(data[1:], 1):
        lo = row[d]
        if actual == lo + 1:
            allowed.append(d)
            row = extend(row, d, radix)
        elif actual != lo:
            return (0, d, lo, lo + 1, actual)
    return (1, *allowed)


def clash(parts, radix):
    allowed = set(parts)
    if radix < 2 or any(a < 1 for a in allowed):
        raise ValueError("positive part sizes and radix at least two required")
    for b in sorted(allowed):
        a = b
        while a % radix == 0:
            a //= radix
            if a in allowed:
                return a, b
    return ()


def roots(t):
    """Every integer r >= 2 for which t is a positive power of r."""
    if t < 2:
        raise ValueError("a ratio must be at least two")
    out = {t}
    for r in range(2, isqrt(t) + 1):
        q = t
        while q % r == 0:
            q //= r
        if q == 1:
            out.add(r)
    return out


def forbidden(parts):
    out = set()
    for a, b in combinations(sorted(set(parts)), 2):
        if b % a == 0:
            out.update(roots(b // a))
    return out


def realize(radices):
    """Give each maximal ratio a private prime marker."""
    if not radices:
        return ()
    below = set().union(*(roots(x) - {x} for x in radices))
    if not below <= radices:
        raise ValueError("forbidden radices must include their exact roots")
    parts = []
    marker = max(radices)
    for ratio in sorted(radices - below):
        marker = next_prime(marker)
        parts.extend((marker, marker * ratio))
    return tuple(sorted(parts))


def build():
    return {name: fmt(term).upper() for name, term in
            (("decode", DECODE), ("cap", CAP), ("allow", ALLOW), ("clash", CLASH), ("reach", REACH), ("sample", SAMPLE), ("compare", COMPARE))}


def audit():
    modes = (None, 2, 3, 4)
    direct = [list(partitions(n)) for n in range(10)]
    comparisons = collisions = 0
    for flags in product(range(2), repeat=9):
        allowed = tuple(i for i, flag in enumerate(flags, 1) if flag)
        unlimited = counts(allowed, 9)
        bad_radices = forbidden(allowed)
        for radix in modes:
            data = counts(allowed, 9, radix)
            brute = tuple(sum(all(x in allowed and (radix is None or part.count(x) < radix)
                                  for x in part) for part in row) for row in direct)
            assert data == brute and decode(data, radix) == (1, *allowed)
            comparisons += 1
        for r in range(2, 11):
            pair = clash(allowed, r)
            assert bool(pair) == (r in bad_radices)
            observed = decode(unlimited, r)
            if pair:
                assert observed[0] == 0 and observed[1] == pair[1] and observed[4] == observed[2] + 2
                collisions += 1
            else:
                chain = set()
                for a in allowed:
                    while a <= 18:
                        chain.add(a)
                        a *= r
                assert decode(counts(allowed, 18), r) == (1, *sorted(chain))
    # Prefix membership and the first impossible coefficient by exhaustive lookup.
    targets = 0
    for r in modes:
        valid = [set() for _ in range(7)]
        for flags in product(range(2), repeat=5):
            data = counts([i for i, bit in enumerate(flags, 1) if bit], 5, r)
            for j in range(7):
                valid[j].add(data[:j])
        for target in product(range(4), repeat=6):
            first = next((j - 1 for j in range(1, 7) if target[:j] not in valid[j]), None)
            report = decode(target, r)
            assert (None if report[0] else report[1]) == first
            targets += 1
    realizations = 0
    for flags in product(range(2), repeat=11):
        wanted = {r for r, flag in enumerate(flags, 2) if flag}
        closed = all(roots(r) <= wanted for r in wanted)
        if closed:
            assert forbidden(realize(wanted)) == wanted
            realizations += 1
        else:
            try:
                realize(wanted)
            except ValueError:
                pass
            else:
                raise AssertionError("accepted a missing root")
    assert forbidden((7, 11, 14, 66)) == {2, 6}
    assert forbidden((1, 64)) == {2, 4, 8, 64}
    sk_costs, clash_costs = [], []
    for r in modes:
        rule = ALLOW if r is None else (CAP, numeral(r))
        for data in ((), (0,), (2,), (1,), (1, 1, 2), (1, 1, 0), (1, 1, 1, 2),
                     (1, 1, 1, 2, 2), (1, 0, 1, 0, 1), (1, 1, 2, 9)):
            observed, steps = convert(app(DECODE, rule, as_list(data)))
            assert observed == decode(data, r)
            sk_costs.append(steps)
    for r in (2, 3, 4):
        for allowed in ((), (1,), (1, 3), (1, 4), (2, 6), (1, 2, 4), (2, 3, 8)):
            pair, steps = convert(app(CLASH, numeral(r), as_list(allowed)))
            assert pair == clash(allowed, r)
            clash_costs.append(steps)
    query_steps = []
    for r in (2, 3, 4):
        for parts in ((1, 3), (1, 4), (2, 3)):
            limit = 24
            chain = set()
            for a in parts:
                while a <= limit:
                    chain.add(a)
                    a *= r
            belongs = app(REACH, numeral(r), as_list(parts))
            for n in (0, 1, 2, 3, 5, 8, 12, 24):
                answer, steps = reduce_both(app(belongs, numeral(n), "yes", "no"))
                assert answer == ("yes" if n in chain else "no")
                query_steps.append(steps)
    print("SK membership queries and peak steps:", len(query_steps), max(query_steps))
    composed = []
    for r in (2, 3, 4):
        for n, parts in ((0, ()), (3, (1, 3)), (4, (1, 3)), (4, (1, 4)), (5, (2, 3))):
            result, steps = convert(app(COMPARE, numeral(r), numeral(n), as_list(parts)))
            assert result == decode(counts(parts, n), r)
            composed.append(steps)
    unfinished = "unread"
    for n in reversed((1, 1, 1, 2)):
        unfinished = app(CONS, numeral(n), unfinished)
    result, tail_steps = convert(app(DECODE, (CAP, numeral(3)), unfinished))
    assert result == (0, 3, 0, 1, 2)
    print("Composed readings, peak steps, and rejection on an open tail:", len(composed), max(composed), tail_steps)
    print("Direct coefficient profiles, arbitrary prefixes, first collisions:", comparisons, targets, collisions)
    print("Realizable spectra among all subsets of 2 through 12:", realizations)
    print("SK decoding and collision observations with peak steps:",
          len(sk_costs), max(sk_costs), len(clash_costs), max(clash_costs))


if __name__ == "__main__":
    audit()
