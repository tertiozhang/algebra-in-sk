"""Decide exact covers and equality of residue-count streams by a finite prefix."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm

from analyze import fmt
from clock_bit import abstract
from cyclotomic_streams import exact as cyclotomic
from forward_steps import ALLOW, PAD, TAIL, UNIT, ZEROS, ZIP
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_division import RIGHT
from number_steps import P, ZERO
from partitions import number, reduce_both
from prime_readings import factors
from rational_paths import PAIR
from strong_divisibility import EQUAL

EMPTY = ZEROS, ZEROS
ADD = ZIP, ZIP
ones_step = abstract("gh", app("h", I, ("g", "g")))
ONES = ones_step, ones_step
ROW = abstract("am", app("a", PAD, app(ALLOW, "m", UNIT)))
START = app(PAIR, I, EMPTY)
insert = abstract("amdt", app(PAIR, app(PLUS, "d", (P, "m")),
                              app(ADD, app(ROW, "a", "m"), "t")))
INSERT = abstract("amu", ("u", app(insert, "a", "m")))
advance = abstract("mdbu", app(PAIR, app(PLUS, "b", "m"), app(INSERT, "b", "d", "u")))
ADVANCE = abstract("mdv", ("v", app(advance, "m", "d")))
SPLIT = abstract("ampu", app("p", app(ADVANCE, "m", app(B, "m", "p")), app(PAIR, "a", "u"), RIGHT))
STOP = abstract("uviyf", "y")
continue_at = app("g", (TAIL, "u"), (TAIL, "v"), (NEXT, "i"), "y", "f")
walk = abstract("ab", app(EQUAL, "a", "b", continue_at, app("f", "i", "a", "b")))
WALK = abstract("guviyf", app(walk, ("u", K), ("v", K)))
SAME = abstract("duv", app("d", WALK, STOP, "u", "v", ZERO))
TEST = abstract("u", ("u", abstract("dt", app(SAME, "d", "t", ONES))))
REPORT = abstract("iab", app("report", app("i", "f", "x"),
                             app("a", "f", "x"), app("b", "f", "x")))


def package(rows):
    out = START
    for a, m in rows:
        assert 0 <= a < m
        out = app(INSERT, numeral(a), numeral(m), out)
    return out


def horizon(periods):
    """Number of distinct reduced frequencies; include the constant frequency."""
    return len({Fraction(0)} | {Fraction(j, m) for m in set(periods) for j in range(m)})


def count(rows, t):
    return sum(t % m == a for a, m in rows)


def mismatch(rows, other, bound):
    for t in range(bound):
        a, b = count(rows, t), count(other, t)
        if a != b:
            return t, a, b
    return None


def separate(m, n, *, gap=False):
    """Construct binary classes agreeing with exact coverage until the last test."""
    width = m + n - gcd(m, n)
    graph = [set() for _ in range(m + n)]
    for t in range(width - 1):
        a, b = t % m, m + t % n
        graph[a].add(b)
        graph[b].add(a)
    last = width - 1
    component = set()
    todo = [m + last % n if gap else last % m]
    while todo:
        v = todo.pop()
        if v not in component:
            component.add(v)
            todo.extend(graph[v] - component)
    return ([(a, m) for a in range(m) if a in component]
            + [(b, n) for b in range(n) if m + b not in component])


ONE_CLASS = ((0, 1),)
DYADIC = ((0, 2), (1, 4), (3, 8), (7, 8))
MERGED = ((0, 2), (1, 4), (3, 4))
MIXED = ((0, 4), (2, 4), (1, 6), (3, 6), (5, 6))
EXAMPLES = (
    ("Even and two odd classes", MERGED),
    ("A gap after three matches", ((0, 2), (1, 3))),
    ("Correct density, overlapping classes", ((0, 2), (1, 4), (2, 4))),
    ("Merge the last two eighths", DYADIC),
    ("Two maximal moduli, 4 and 6", MIXED),
    ("Last possible overlap, periods 4 and 5", tuple(separate(4, 5))),
)


def read_check(term):
    result, steps = reduce_both(app(term, "yes", REPORT))
    if result == "yes":
        return None, steps
    ((tag, i), a), b = result
    assert tag == "report"
    return (number(i), number(a), number(b)), steps


def covers(period):
    """Place a class over the first free residue, with no repeated ordering."""
    by_residue = [[] for _ in range(period)]
    for m in range(1, period + 1):
        if period % m:
            continue
        for a in range(m):
            slots = range(a, period, m)
            mask = sum(1 << x for x in slots)
            for x in slots:
                by_residue[x].append(((a, m), mask))

    def visit(free, rows):
        if not free:
            yield rows
            return
        first = (free & -free).bit_length() - 1
        for row, mask in by_residue[first]:
            if (free & mask) == mask:
                yield from visit(free ^ mask, (*rows, row))

    return visit((1 << period) - 1, ())


def check_maximal(rows, m, period):
    phases = {a for a, n in rows if n == m}
    assert len(phases) >= 2
    # Evaluate at a primitive m-th root by taking an exact polynomial remainder.
    polynomial = cyclotomic(m)
    coeff = [int(j in phases) for j in range(m)]
    degree = len(polynomial) - 1
    for j in range(m - 1, degree - 1, -1):
        lead = coeff[j]
        for i, c in enumerate(polynomial):
            coeff[j - degree + i] -= lead * c
    assert not any(coeff)
    primes = list(factors(m))
    if len(primes) == 1:
        h = m // primes[0][0]
        bases = {a % h for a in phases}
        assert phases == {j for j in range(m) if j % h in bases}
        coarser = [(a, n) for a, n in rows if n != m] + [(a, h) for a in bases]
        assert mismatch(rows, coarser, period) is None
        return True
    return False


def shared_period_merge(rows, m):
    """In an exact cover the rows at m share a period with all the other rows."""
    other = [(a, n) for a, n in rows if n != m]
    h = gcd(m, lcm(*(n for _, n in other)))
    phases = {a for a, n in rows if n == m}
    bases = {a % h for a in phases}
    assert phases == {a for a in range(m) if a % h in bases}
    return h, other + [(a, h) for a in sorted(bases)]


def audit_subsets():
    pool = [(a, m) for m in range(1, 5) for a in range(m)]
    checked = 0
    for mask in range(1 << len(pool)):
        rows = tuple(row for i, row in enumerate(pool) if mask >> i & 1)
        periods = [m for _, m in rows]
        first = mismatch(rows, ONE_CLASS, lcm(*periods))
        assert mismatch(rows, ONE_CLASS, horizon(periods)) == first
        disjoint = all((a - b) % gcd(m, n) for (a, m), (b, n) in combinations(rows, 2))
        density = sum(Fraction(1, m) for m in periods)
        assert (first is None) == (disjoint and density == 1)
        if first is None:
            multiplicities = Counter(periods)
            for m in set(periods) - {1}:
                if not any(n != m and n % m == 0 for n in periods):
                    assert multiplicities[m] >= 2
        checked += 1
    print("Class subsets, complete-period and density checks:", checked)


def audit_partitions():
    lists = maximal = merged = shared = 0
    for period in (6, 8, 9, 12, 16, 18):
        for rows in covers(period):
            lists += 1
            moduli = {m for _, m in rows}
            for m in moduli - {1}:
                if not any(n != m and n % m == 0 for n in moduli):
                    maximal += 1
                    merged += check_maximal(rows, m, period)
                    h, compressed = shared_period_merge(rows, m)
                    if h < m:
                        assert mismatch(rows, compressed, period) is None
                        shared += 1
    print("Partitions by period / maximal modulus checks / prime-power merges:", lists, maximal, merged)
    print("Direct reductions using the other rows’ period:", shared)


def audit_two_periods():
    attained = 0
    for m, n in product(range(1, 31), repeat=2):
        width = m + n - gcd(m, n)
        assert width == horizon((m, n))
        for gap in (False, True):
            rows = separate(m, n, gap=gap)
            assert mismatch(rows, ONE_CLASS, lcm(m, n)) == (width - 1, 0 if gap else 2, 1)
            attained += 1
    print("Sharp two-period examples (gap or overlap):", attained)
    for m, n in ((101, 103), (64, 81)):
        width = m + n - gcd(m, n)
        for gap in (False, True):
            rows = separate(m, n, gap=gap)
            assert mismatch(rows, ONE_CLASS, lcm(m, n)) == (width - 1, 0 if gap else 2, 1)
        print("Periods, exact test width, common period:", m, n, width, lcm(m, n))


def audit_sk():
    costs = []
    for name, rows in (*EXAMPLES, ("Empty", ()), ("Single class", ONE_CLASS)):
        periods = [m for _, m in rows]
        h = horizon(periods)
        expected = mismatch(rows, ONE_CLASS, lcm(*periods))
        pack = package(rows)
        for term in ((TEST, pack), app(SAME, numeral(h), (pack, RIGHT), ONES)):
            actual, steps = read_check(term)
            assert actual == expected, (name, actual, expected)
            costs.append(steps)
        print(name, h, expected)
    # Compare the two infinite count streams directly, before and after merging.
    for left, right in ((DYADIC, MERGED), (MIXED, ONE_CLASS),
                         (((0, 2), (1, 3)), ((0, 1),)), ((), ()),
                         (((0, 2), (1, 8), (3, 8), (5, 8), (7, 8)), ((0, 2), (1, 2)))):
        periods = [m for rows in (left, right) for _, m in rows]
        h = horizon(periods)
        term = app(SAME, numeral(h), (package(left), RIGHT), (package(right), RIGHT))
        actual, steps = read_check(term)
        assert actual == mismatch(left, right, lcm(*periods))
        costs.append(steps)
    for a, m, p in ((0, 1, 2), (1, 2, 2), (1, 2, 3), (3, 4, 2)):
        coarse = package(((a, m),))
        fine = app(SPLIT, numeral(a), numeral(m), numeral(p), START)
        term = app(SAME, numeral(m * p), (coarse, RIGHT), (fine, RIGHT))
        actual, steps = read_check(term)
        assert actual is None
        costs.append(steps)
    print("Two-reducer observations and peak steps:", len(costs), max(costs))


def build():
    terms = dict(start=START, insert=INSERT, test=TEST, same=SAME, ones=ONES)
    examples = []
    for name, rows in EXAMPLES:
        periods = sorted({m for _, m in rows})
        width = horizon(periods)
        merges = []
        if mismatch(rows, ONE_CLASS, width) is None:
            for m in periods:
                h, _ = shared_period_merge(rows, m)
                if h < m:
                    phases = sorted(a for a, d in rows if d == m)
                    merges.append(dict(m=m, h=h, phases=phases, bases=sorted({a % h for a in phases})))
        examples.append(dict(name=name, rows=rows, width=width, merges=merges))
    return dict(terms={k: fmt(v).upper() for k, v in terms.items()}, examples=examples)


if __name__ == "__main__":
    audit_subsets()
    audit_partitions()
    audit_two_periods()
    audit_sk()
