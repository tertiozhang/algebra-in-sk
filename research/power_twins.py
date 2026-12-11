"""Prouhet translation and exchange, cancellation, and recognition of the shifts."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod

from analyze import fmt
from clock_bit import abstract
from consecutive_runs import PAIR
from factorial_marks import vector
from forward_steps import ALLOW, AT, RIGHT, TAIL, ZEROS
from natural_numbers import I, K, NEXT, PLUS, TIMES, app, numeral
from number_choice import V6, choose
from number_steps import ZERO
from partitions import FOLD, number, reduce_both


# A multiset is a fold: a handler consumes each value and the remaining result.
EMPTY = ZERO
POINT = abstract("xfz", app("f", "x", "z"))
CAT = abstract("abfz", app("a", "f", app("b", "f", "z")))
SHIFT = abstract("hlfz", app("l", abstract("xt", app("f", app(PLUS, "h", "x"), "t")), "z"))
new_pair = app(PAIR, app(CAT, "a", app(SHIFT, "h", "b")), app(CAT, "b", app(SHIFT, "h", "a")))
MIX = abstract("hp", ("p", abstract("ab", new_pair)))
SEED = app(PAIR, (POINT, ZERO), EMPTY)
MAKE = app(FOLD, MIX, SEED)
WEIGH = abstract("pl", app("l", abstract("xt", app(PLUS, ("p", "x"), "t")), ZERO))
POWER = abstract("ex", app("e", (TIMES, "x"), I))
AS_BAG = abstract("lfz", app(FOLD, "f", "z", "l"))
next_gap = abstract("rg", app(PAIR, (NEXT, "r"), app(TIMES, app(TIMES, (NEXT, "r"), "h"), "g")))
GAP_STEP = abstract("hp", ("p", next_gap))
GAP = app(FOLD, GAP_STEP, app(PAIR, ZERO, I))
MARK = abstract("mabxt", app("m", app("x", "a", "b"), "t"))

# Look for the first differing positive-degree coefficient. The left count must be smaller.
later = app("f", (NEXT, "i"), (TAIL, "a"), (TAIL, "b"))
visit = abstract("fiab", choose(V6, ("a", K), ("b", K), "i", later, ZERO))
stop = abstract("iab", ZERO)
LEAD = abstract("dab", app("d", visit, stop, I, (TAIL, "a"), (TAIL, "b")))
# ALLOW multiplies a stream by 1 + X^h + X^(2h) + ... . Read one quotient coefficient.
QUOT = abstract("hia", app(AT, "i", app(ALLOW, "h", "a")))
END = ZEROS, ZEROS


def signed_row(left, right):
    counts = Counter(left)
    counts.subtract(right)
    end = max((i for i, v in counts.items() if v), default=-1)
    return tuple(counts[i] for i in range(end+1))


def expanded(shifts):
    left, right = (0,), ()
    for h in shifts:
        left, right = left + tuple(x+h for x in right), right + tuple(x+h for x in left)
    return left, right


def factor_row(coeffs):
    """Recognize an oriented discrepancy from the fixed seed at zero."""
    row = list(coeffs)
    while row and row[-1] == 0:
        row.pop()
    if not row or row[0] != 1:
        return None
    factors = []
    while len(row) > 1:
        h = next(i for i in range(1, len(row)) if row[i])
        if row[h] > 0:
            return None
        quotient = row.copy()
        for i in range(h, len(row)):
            quotient[i] += quotient[i-h]
        if any(quotient[-h:]):
            return None
        factors.append(h)
        row = quotient[:-h]
    return tuple(factors)


def read(t):
    out, cost = reduce_both(app(t, "f", "x"))
    return number(out), cost


def as_stream(coeffs):
    out = END
    for c in reversed(coeffs):
        out = app(PAIR, numeral(c), out)
    return out


def sk_factors(row, costs):
    row = list(row)
    while row and row[-1] == 0:
        row.pop()
    if not row or row[0] != 1:
        return None
    shifts = []
    def observe(term):
        value, cost = read(term)
        costs.append(cost)
        return value
    while len(row) > 1:
        left = as_stream([max(v, 0) for v in row])
        right = as_stream([max(-v, 0) for v in row])
        h = observe(app(LEAD, numeral(len(row)-1), left, right))
        if not h:
            return None
        coeff = QUOT, numeral(h)
        q = [observe(app(coeff, numeral(i), left)) - observe(app(coeff, numeral(i), right))
             for i in range(len(row))]
        if any(q[-h:]):
            return None
        shifts.append(h)
        row = q[:-h]
    return tuple(shifts)


def audit():
    count = 0
    for r in range(7):
        for shifts in combinations_with_replacement(range(1, 7), r):
            left, right = expanded(shifts)
            row = signed_row(left, right)
            # Independent subset enumeration, preserving labelled occurrences.
            ref = Counter()
            for signs in product((0, 1), repeat=r):
                ref[sum(h*s for h,s in zip(shifts, signs))] += (-1)**sum(signs)
            assert not any(row[i] != ref[i] for i in range(len(row)))
            assert factor_row(row) == shifts
            gap = (-1)**r * factorial(r) * prod(shifts)
            moments = [sum(v*i**k for i,v in enumerate(row)) for k in range(r+2)]
            assert moments[:r] == [0]*r and moments[r] == gap
            assert 2*moments[r+1] == (r+1)*sum(shifts)*gap
            if r == 3:
                assert sum(max(v, 0) for v in row) == (3 if shifts[2] == shifts[0]+shifts[1] else 4)
            count += 1
    # Every accepted short signed row has a construction, even among arbitrary inputs.
    arbitrary = 0
    for d in range(7):
        for tail in product(range(-2, 3), repeat=d):
            if tail and not tail[-1]:
                continue
            row = (1, *tail)
            shifts = factor_row(row)
            if shifts is not None:
                assert signed_row(*expanded(shifts)) == row
            arbitrary += 1
    buckets = defaultdict(list)
    for triple in combinations(range(13), 3):
        buckets[sum(triple), sum(x*x for x in triple)].append(triple)
    found = []
    for candidates in buckets.values():
        for a in candidates:
            if a[0] != 0:
                continue
            for b in candidates:
                if not set(a).isdisjoint(b):
                    continue
                span = max(a[-1], b[-1])
                shifts = factor_row(signed_row(a, b))
                reflected = tuple(span-x for x in reversed(a)) == b
                assert (shifts is not None) == reflected
                found.append((span, a, b, shifts))
    missed = sorted((span,a,b) for span,a,b,shifts in found if shifts is None)
    assert min(row[0] for row in found) == 6 and len(found) == 8
    assert missed == [(12,(0,6,11),(2,3,12)), (12,(0,9,10),(1,6,12))]
    print("Distinct normalized triple pairs through span 12:", len(found), "unrecognized:", missed)
    print("Shift multisets / arbitrary normalized coefficient rows:", count, arbitrary)


def audit_sk():
    costs = []
    for shifts in ((), (1,), (2,2), (1,2,3), (1,1,2), (1,2,4), (2,3,5)):
        made = MAKE, vector([numeral(h) for h in shifts])
        left, right = expanded(shifts)
        for side, values in ((K, left), (RIGHT, right)):
            bag = made, side
            out, cost = reduce_both(app(bag, app(MARK, "item", "f", "x"), "end"))
            costs.append(cost)
            items = []
            while out != "end":
                (tag, value), out = out
                assert tag == "item"
                items.append(number(value))
            assert sorted(items) == sorted(values)
            # Expanding a large answer as a Church numeral is a separate cost from the identity.
            last = 3 if sum(shifts) <= 6 else 2
            for degree in range(last+1):
                got, cost = read(app(WEIGH, (POWER, numeral(degree)), bag))
                assert got == sum(x**degree for x in values)
                costs.append(cost)
        for reader, expected in ((K, len(shifts)), (RIGHT, factorial(len(shifts))*prod(shifts))):
            got, cost = read(app(GAP, vector([numeral(h) for h in shifts]), reader))
            assert got == expected
            costs.append(cost)
        assert sk_factors(signed_row(left,right), costs) == shifts
    for h, k in ((1,2), (2,1)):
        pair = app(MIX, numeral(k), app(MIX, numeral(h), SEED))
        first, cost = read(app(pair, RIGHT, K, ZERO))
        assert first == h
        costs.append(cost)
    for side in ((0,4,5), (1,2,6), (0,5,8), (2,2,9)):
        bag = AS_BAG, vector([numeral(x) for x in side])
        for degree in range(4):
            got, cost = read(app(WEIGH, (POWER, numeral(degree)), bag))
            assert got == sum(x**degree for x in side)
            costs.append(cost)
    for row in ((), (2,), (1,1,-2), (1,-1,1), signed_row((0,6,11),(2,3,12))):
        assert sk_factors(row, costs) is None
    print("Two-reducer observations / peak steps:", len(costs), max(costs))


def build():
    terms = dict(make=MAKE, weigh=WEIGH, power=POWER, mark=MARK, left=K, right=RIGHT,
                 lead=LEAD, quot=QUOT, end=END, pair=PAIR, bag=AS_BAG, gap=GAP)
    return {key:fmt(term).upper() for key,term in terms.items()}


if __name__ == "__main__":
    audit()
    audit_sk()
