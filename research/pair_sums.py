"""Pair sums with multiplicity. Recover symmetric eights by assigning three gaps."""
from collections import Counter, defaultdict
from itertools import combinations

from analyze import fmt
from circle_order import LE
from clock_bit import abstract
from divisor_levels import SUB
from factorial_marks import vector
from forward_steps import AT, RIGHT, series
from natural_numbers import K, NEXT, PLUS, TWO, app, numeral
from number_division import DIV
from partitions import CONS, FOLD, NIL, convert, number, reduce_both
from power_twins import MAKE, expanded


def plus(a, b):
    return app(PLUS, a, b)


def sub(a, b):
    return app(SUB, a, b)


# Pair each head with its entire tail before proceeding down that tail.
emit = abstract("yu", app(CONS, plus("x", "y"), "u"))
visit = abstract("xl", app(FOLD, emit, app("g", "g", "l"), "l"))
SCAN = abstract("gl", app("l", visit, NIL))
DECK = SCAN, SCAN

# The readings m,p,q,r,t are the middle value followed by the first four.
# The continuation receives the three gaps i,j,z in sorted order.
I_GAP = sub("r", "q")
J_GAP = sub("t", "q")
Z_GAP = sub(plus("m", "p"), plus("r", "t"))
GAPS = abstract("mpqrtf", app("f", I_GAP, J_GAP, Z_GAP))

READ_GAPS = abstract("mpqrt", app(GAPS, "m", "p", "q", "r", "t", abstract("ijz", vector("ijz"))))

# Pick b as the first gap. Leave u<v to straddle the central pair.
half = ["a", sub("p", "a"), sub("q", "a"), sub(plus("q", "u"), "a")]
MIRROR = abstract("mpqua", vector(half + [sub("m", x) for x in reversed(half)]))
on_division = abstract("ah", app("h", (K, NIL), app(MIRROR, "m", "p", "q", "u", "a")))
divide = app(DIV, sub("p", "b"), TWO, on_division)
PICK = abstract("mpqbuv", app(LE, (NEXT, "u"), "v",
                             app(LE, "b", "p", divide, NIL), NIL))


def branch(order):
    assign = abstract("ijz", app(PICK, "m", "p", "q", *order))
    return abstract("mpqrt", app(GAPS, "m", "p", "q", "r", "t", assign))


BRANCHES = tuple(branch(order) for order in ("ijz", "jiz", "zij"))
# Independently expand the five readings without recovering an original.
base = sub(plus("m", "p"), "q")
low = ["p", "q", base]
for gap in "ijz":
    low.extend([plus("q", gap), sub("m", gap), sub(base, gap)])
LOW = abstract("mpqijz", vector(low))
twins = abstract("xl", app(CONS, "x", app(CONS, sub(plus("m", "m"), "x"), "l")))
REFLECT = abstract("ml", app(FOLD, twins, vector(["m"] * 4), "l"))
EXPAND = abstract("mpqrt", app(REFLECT, "m",
                  app(GAPS, "m", "p", "q", "r", "t", app(LOW, "m", "p", "q"))))

# At index h count normalized three-way collisions of diameter 16+2h.
TRIPLES = series((1, 2, 2, 3))
EXAMPLES = ((16, 5, 6, 7, 9), (11, 3, 4, 5, 6), (7, 1, 2, 3, 3))


def build():
    terms = dict(deck=DECK, expand=EXPAND, gaps=READ_GAPS, first=BRANCHES[0],
                 second=BRANCHES[1], third=BRANCHES[2])
    return dict(terms={key: fmt(term).upper() for key, term in terms.items()}, examples=EXAMPLES)


def deck(row):
    return tuple(sorted(x + y for x, y in combinations(row, 2)))


def readings(sums):
    return (sums[13], *sums[:4])


def assign(m, p, q, r, t):
    """Invert valid readings, including ties. No search over subsets."""
    i, j, z = r - q, t - q, m + p - r - t
    rows = set()
    for b, u, v in ((i, j, z), (j, i, z), (z, i, j)):
        if u >= v or b > p or (p - b) % 2:
            continue
        a = (p - b) // 2
        left = a, p - a, q - a, q + u - a
        rows.add(left + tuple(m - x for x in reversed(left)))
    return sorted(rows)


def recover(sums, n):
    """All distinct integer solutions, even outside the original search interval."""
    if n < 3 or len(sums) != n * (n - 1) // 2:
        raise ValueError("supply all pair sums for n >= 3")
    sums = sorted(sums)
    p, q = sums[:2]
    answers = []
    for third in sorted(set(sums[2:n]), reverse=True):
        if (p + q - third) % 2:
            continue
        a = (p + q - third) // 2
        rest = Counter(sums)
        row = [a]
        while rest and len(row) < n:
            y = min(rest) - a
            if y <= row[-1] or any(rest[x + y] == 0 for x in row):
                break
            for x in row:
                rest[x + y] -= 1
                if not rest[x + y]:
                    del rest[x + y]
            row.append(y)
        if len(row) == n and not rest:
            answers.append(tuple(row))
    return answers


def check_exchange():
    for width in range(2, 9):
        left, right = expanded(tuple(2**i for i in range(width)))
        assert sorted(left + right) == list(range(2**width))
        assert deck(left) == deck(right)
    left, right = (Counter(row) for row in expanded((1, 2, 3)))
    assert left & right == Counter([3])
    x, y = [tuple(c.elements()) for c in (left - right, right - left)]
    assert deck(x) == (4, 5, 9) and deck(y) == (3, 7, 8)
    assert sum(x) == sum(y) and sum(t*t for t in x) == sum(t*t for t in y)
    rows = assign(*EXAMPLES[0])
    assert [len(set(sum(x**d for x in row) for row in rows)) for d in range(1, 5)] == [1, 1, 1, 3]


def check_inverse():
    assert recover([1, 2, 4], 3) == []
    assert recover([-6, -1, 3], 3) == [(-5, -1, 4)]
    tested = 0
    for n in range(3, 9):
        limit = 16 if n == 8 else 11
        groups = defaultdict(list)
        for row in combinations(range(limit + 1), n):
            groups[deck(row)].append(row)
        for sums, originals in groups.items():
            solutions = recover(sums, n)
            assert [row for row in solutions if 0 <= row[0] and row[-1] <= limit] == originals
            tested += len(originals)
            if len(solutions) > 1:
                assert n in (4, 8)
                if n == 4:
                    a, b = solutions
                    assert len(set(x + y for x, y in zip(a, reversed(b)))) == 1
                else:
                    assert assign(*readings(sums)) == [row for row in solutions if row[0] >= 0]
    print("distinct input sets checked by multiset subtraction", tested)


def check_diameters():
    counts, total, histogram = Counter(), 0, Counter()
    for m in range(7, 33):
        groups = defaultdict(list)
        for half_row in combinations(range((m + 1) // 2), 4):
            row = half_row + tuple(m - x for x in reversed(half_row))
            groups[deck(row)].append(row)
            total += 1
        for sums, originals in groups.items():
            inputs = readings(sums)
            assert inputs[0] == m and assign(*inputs) == originals
            histogram[len(originals)] += 1
            if len(originals) == 3 and originals[0][0] == 0:
                counts[m] += 1
    assert min(counts) == 16 and counts[16] == 1
    assert all(m % 2 == 0 for m in counts)
    print("symmetric sets, tables by number of inverses", total, dict(sorted(histogram.items())))
    print("normalized triples by diameter", dict(sorted(counts.items())))
    return counts


def check_sk(counts):
    costs = []

    def read(term):
        result, cost = convert(term)
        costs.append(cost)
        return result

    def encode(row):
        return vector([numeral(x) for x in row])

    for inputs, size in zip(EXAMPLES, (3, 2, 1)):
        args = tuple(map(numeral, inputs))
        sums = tuple(sorted(read(app(EXPAND, *args))))
        assert readings(sums) == inputs
        m, p, q, r, t = inputs
        assert read(app(READ_GAPS, *args)) == (r - q, t - q, m + p - r - t)
        rows = {read(app(op, *args)) for op in BRANCHES} - {()}
        assert len(rows) == size and sorted(rows) == assign(*inputs)
        assert sorted(rows) == [row for row in recover(sums, 8) if row[0] >= 0]
        for row in sorted(rows):
            assert sums == deck(row) == tuple(sorted(read((DECK, encode(row)))))
        print("middle and first four", inputs, "recover", sorted(rows))
    for shifts in ((1, 2, 3), (1, 2, 4, 8)):
        made = app(MAKE, encode(shifts))
        left, right = expanded(shifts)
        assert deck(left) == deck(right)
        for side in (K, RIGHT):
            assert tuple(sorted(read((DECK, app(made, side, CONS, NIL))))) == deck(left)
    for index in range(9):
        term, cost = reduce_both(app(AT, numeral(index), TRIPLES, "f", "x"))
        costs.append(cost)
        assert number(term) == counts[16 + 2 * index]
    print("dual reductions, maximum steps", len(costs), max(costs))


if __name__ == "__main__":
    check_exchange()
    check_inverse()
    check_sk(check_diameters())
