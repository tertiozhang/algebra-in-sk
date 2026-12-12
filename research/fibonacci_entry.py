"""First Fibonacci multiples, with inverse search by prime-power thresholds."""
from itertools import combinations
from math import lcm, prod

from analyze import fmt
from carmichael import BACK, BOTH
from clock_bit import abstract
from degree_lists import IS_ZERO
from domino_strips import fibonacci
from factorial_marks import vector
from natural_numbers import B, I, K, NEXT, PLUS, TWO, app, numeral
from number_divisibility import TEST
from number_division import DIV
from number_steps import ZERO
from partitions import CONS, FOLD, NIL, convert, encode, number, reduce_both
from prime_readings import factors
from repetends import JOIN
from strong_divisibility import EQUAL
from unit_fractions import divisors

# The second argument of Hit is an index. Its result is an SK selector.
STEP = abstract("hxy", app("h", "y", app(PLUS, "x", "y")))
FIB = abstract("n", app("n", STEP, K, ZERO, I))
forward = abstract("qr", app("h", "y", "r"))
ADVANCE = abstract("mhxy", app(DIV, app(PLUS, "x", "y"), "m", forward))
residue = app("n", (ADVANCE, "m"), K, ZERO, app(EQUAL, "m", I, ZERO, I))
HIT = abstract("mn", (IS_ZERO, residue))
denied = abstract("it", app("h", "i", ZERO, "t"))
EXACT = abstract("hnv", app("h", "n", app(FOLD, denied, K, "v"), ZERO))

# Peel each supplied prime factor once, retaining a hit at every stage.
decide = abstract("qr", app("f", app("h", "q", "q", "x")))
PEEL = abstract("hpfx", app(DIV, "x", "p", decide))
SHRINK = abstract("hnv", app("h", "n", app(FOLD, (PEEL, "h"), I, "v", "n"), ZERO))

# Trial division produces the complete prime list, including repeated factors.
retry = app("g", "g", "x", (NEXT, "d"))
success = app(CONS, "d", app("g", "g", "q", "d"))
split = abstract("qr", app("r", (K, retry), success))
TRIAL = abstract("gxd", app(EQUAL, "x", I, NIL, app(DIV, "x", "d", split)))
FACTORS = abstract("n", app(TRIAL, TRIAL, "n", TWO))
quotient = app(DIV, "n", "p", K)
emit = abstract("pft", app(EQUAL, "p", "t", ("f", "p"), app(CONS, quotient, ("f", "p"))))
PROBES = abstract("n", app(FOLD, emit, (K, NIL), (FACTORS, "n"), I))
FIRST = abstract("mn", app(EXACT, (HIT, "m"), "n", (PROBES, "n")))
RANK = abstract("mn", app(SHRINK, (HIT, "m"), "n", (FACTORS, "n")))

# Replace enormous Fibonacci values by synchronized divisibility predicates.
attach = abstract("dt", app(BOTH, (BACK, "d"), "t"))
SYNC = app(FOLD, attach, (K, K))
TOGETHER = abstract("nvl", app(EXACT, (SYNC, "l"), "n", "v"))

# Insert x into a divisibility antichain. The first comparison can discard x
# without reducing the unexplored tail. The two cases use opposite divisibilities.
later = app("g", "g", "x", "t")
cell = abstract("yt", app(TEST, "x", "y", "v",
                app(TEST, "y", "x", later, app(CONS, "y", later))))
PLACE = abstract("gxv", app("v", cell, app(CONS, "x", NIL)))
INSERT = PLACE, PLACE
# Two thresholds are prime powers. They are comparable or coprime.
POWER_JOIN = abstract("xy", app(TEST, "x", "y", "x", app(TEST, "y", "x", "y", app(B, "x", "y"))))
extend = abstract("ya", app(INSERT, app("j", "x", "y"), "a"))
branch = abstract("xta", app(FOLD, extend, ("t", "a"), "v"))
LAYER = abstract("jrv", app(FOLD, branch, I, "r", NIL))
first_pair = abstract("rt", app("t", abstract("au", app(FOLD, (LAYER, JOIN), app(LAYER, POWER_JOIN, "r", "a"), "u")), "r"))
BASIS = abstract("w", app("w", first_pair, app(CONS, I, NIL)))


def probes(n):
    return [n // p for p, _ in factors(n)]


def clauses(n):
    top = dict(factors(fibonacci(n)))
    rows = []
    for k in probes(n):
        low = dict(factors(fibonacci(k)))
        rows.append([p ** (low.get(p, 0) + 1) for p, e in top.items() if e > low.get(p, 0)])
    return rows


def basis(rows):
    kept = [1]
    for row in rows:
        candidates = sorted({lcm(x, y) for x in kept for y in row})
        kept = []
        for x in candidates:
            if all(x % y for y in kept):
                kept.append(x)
    return kept


def read(t):
    result, steps = reduce_both(app(t, "f", "x"))
    return number(result), steps


def known_hit(m):
    """An index guaranteed by prime bounds and lifting, not necessarily first."""
    bound = 1
    for p, e in factors(m):
        if p == 2:
            index = 3
        elif p == 5:
            index = 5
        else:
            index = p - 1 if pow(5, (p - 1) // 2, p) == 1 else p + 1
        bound = lcm(bound, index * p**(e - 1))
    return bound


def fib_pair_mod(n, m):
    if not n:
        return 0, 1 % m
    a, b = fib_pair_mod(n // 2, m)
    even = a * (2*b - a) % m
    odd = (a*a + b*b) % m
    return (odd, (even + odd) % m) if n % 2 else (even, odd)


def rank(m):
    n = known_hit(m)
    assert fib_pair_mod(n, m)[0] == 0
    for p, e in factors(n):
        for _ in range(e):
            if fib_pair_mod(n // p, m)[0]:
                break
            n //= p
    return n


def first_by_addition(m):
    a, b = 0, 1
    for i in range(1, m*m+1):
        a, b = b % m, (a + b) % m
        if not a:
            return i
    raise AssertionError("invertible pair did not return")


def build():
    terms = dict(fib=FIB, probes=PROBES, first=FIRST, rank=RANK, basis=BASIS, together=TOGETHER)
    labels = [(p, rank(p)) for p, _ in factors(fibonacci(105))]
    return dict(labels=labels, terms={key: fmt(term).upper() for key, term in terms.items()},
                rows={str(n): clauses(n) for n in (6, 8, 10, 12, 15)})


def subsets(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def audit_inverse():
    checked = 0
    for n in [*range(1, 51), 105]:
        top = fibonacci(n)
        ds = [1, *divisors(top)]
        seeds = basis(clauses(n))
        good = [d for d in ds if first_by_addition(d) == n]
        assert good == [d for d in ds if any(d % b == 0 for b in seeds)]
        assert seeds == [d for d in good if all(d // p not in good for p, _ in factors(d))]
        checked += len(ds)
        if n in (12, 105):
            print("index, divisors, first here, minimal:", n, len(ds), len(good), seeds)
    print("Inverse comparisons:", checked)
    assert basis(clauses(12)) == [6, 9, 16]
    assert basis(clauses(105)) == [130, 793, 2105, 25681, 283922, 8659621, 59765581, 8288823481]

    # Each nonempty subset of {3,5,7} occurs exactly once among these ranks.
    labels = build()["labels"]
    assert prod(p for p, _ in labels) == fibonacci(105)
    assert [d for _, d in labels] == divisors(105)
    assert all(first_by_addition(p) == d for p, d in labels)
    covers = {}
    for selected in subsets(labels):
        value = prod(p for p, _ in selected)
        covered = {q for _, d in selected for q in (3, 5, 7) if d % q == 0}
        covers[value] = len(covered) == 3
        assert covers[value] == (first_by_addition(value) == 105)
    # Restrict the carrier to any subfamily of the seven available labels.
    tests = 0
    for family in subsets(labels):
        for selected in subsets(family):
            value = prod(p for p, _ in selected)
            assert covers[value] == (lcm(*(d for _, d in selected)) == 105)
            tests += 1
    assert tests == 3**7 and sum(covers.values()) == 109
    print("Restricted families and choices:", tests)


def audit_sk():
    peak = count = 0
    for n in (1, 2, 3, 4, 6, 8, 10, 12, 15, 105):
        indices, cost = convert((PROBES, numeral(n)))
        assert indices == tuple(probes(n))
        peak = max(peak, cost)
    for n in (1, 2, 3, 4, 6, 8, 10, 12, 15):
        rows = clauses(n)
        answers, cost = convert((BASIS, vector([encode(row) for row in rows])))
        assert sorted(answers) == basis(rows)
        peak = max(peak, cost)
        print("SK basis", n, answers, cost)
    assert convert((BASIS, vector([encode([p]) for p in (2, 3, 5)])))[0] == (30,)
    for m, n in [(m, 12) for m in (1, 2, 3, 4, 6, 8, 9, 11, 16)] + [
            (1, 1), (2, 6), (7, 8), (5, 10), (10, 15), (7, 16), (10, 30), (13, 14), (3, 24)]:
        expected = first_by_addition(m)
        ok, steps = read(app(FIRST, numeral(m), numeral(n), I, ZERO))
        actual, cost = read(app(RANK, numeral(m), numeral(n)))
        assert ok == (expected == n)
        assert actual == (expected if fibonacci(n) % m == 0 else 0)
        peak = max(peak, steps, cost)
        count += 1
    assert read((FIB, numeral(12)))[0] == 144
    assert read(app(HIT, numeral(3), numeral(240), I, ZERO))[0] == 1
    # One earlier hit is enough, whatever continuation fills the hole.
    partial = app(CONS, numeral(6), "unread")
    assert read(app(EXACT, (HIT, numeral(4)), numeral(12), partial, I, ZERO))[0] == 0
    print("SK first/rank pairs:", count, "peak over pairs, probes and bases:", peak)
    selected = ((15, 21), (3, 5, 7), (3, 5), (105,), (15, 35), (15, 21, 35), ())
    for ranks in selected:
        term = app(TOGETHER, numeral(105), (PROBES, numeral(105)), encode(ranks), I, ZERO)
        assert read(term)[0] == (lcm(*ranks) == 105)
    print("SK synchronized predicates:", len(selected))


if __name__ == "__main__":
    for modulus in range(1, 2001):
        assert rank(modulus) == first_by_addition(modulus)
    print("Prime bounds and stripping checked through 2000")
    audit_inverse()
    audit_sk()
