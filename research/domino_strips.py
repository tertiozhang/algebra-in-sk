"""Two-row domino strips as composable SK actions on four boundary counts."""
from functools import lru_cache
from itertools import combinations, product

from analyze import fmt
from clock_bit import abstract
from divisor_levels import SUB
from four_squares import QUAD
from natural_numbers import B, I, PLUS, app
from number_steps import ZERO
from partitions import number, reduce_both


def column(*outputs):
    return abstract("v", ("v", abstract("abcd", app(QUAD, *outputs))))


CLEAN = column(app(PLUS, "a", "d"), "c", "b", "a")
TOP_HOLE = column("c", ZERO, "a", ZERO)
BOTTOM_HOLE = column("b", "a", ZERO, ZERO)
GONE = column("a", ZERO, ZERO, ZERO)
COLUMNS = (CLEAN, TOP_HOLE, BOTTOM_HOLE, GONE)

READERS = tuple(abstract("abcd", name) for name in "abcd")
SEEDS = tuple(app(QUAD, *(I if i == j else ZERO for i in range(4))) for j in range(4))
OPEN = abstract("t", app("t", SEEDS[0], READERS[0]))

corners = [app("t", seed, end) for seed, end in zip(SEEDS, (READERS[0], "i", "j", READERS[3]))]
CLOSE = abstract("ijt", app(PLUS, app(PLUS, *corners[:2]), app(PLUS, *corners[2:])))
RING = app(CLOSE, READERS[1], READERS[2])
TWIST = app(CLOSE, READERS[2], READERS[1])

# A full column used as a physical probe supplies empty + both. Subtract empty.
EXTRACT = abstract("f", app(QUAD, ("f", I), ("f", BOTTOM_HOLE), ("f", TOP_HOLE),
                            app(SUB, ("f", CLEAN), ("f", I))))
MEASURE = abstract("tlr", app("r", ("t", ("l", SEEDS[0])), READERS[0]))
right_entry = app(EXTRACT, abstract("r", app(MEASURE, "t", "l", "r")), "j")
ENTRY = abstract("tij", app(EXTRACT, abstract("l", right_entry), "i"))


def strip(word):
    action = I
    for holes in word:
        action = app(B, COLUMNS[holes], action)
    return action


def read(term):
    out, steps = reduce_both(app(term, "f", "x"))
    return number(out), steps


def matchings(word, seam="open"):
    """Count labelled perfect matchings directly on the remaining individual cells."""
    width = len(word)
    assert seam == "open" or width >= 3
    neighbors = [set() for _ in range(2 * width)]
    def link(a, b):
        neighbors[a].add(b)
        neighbors[b].add(a)

    available = 0
    for i, holes in enumerate(word):
        link(2*i, 2*i+1)
        for row in range(2):
            cell = 2*i+row
            if not holes & (1 << row):
                available |= 1 << cell
            if i:
                link(cell, cell-2)
            if seam != "open" and i == width-1:
                link(cell, row if seam == "ring" else 1-row)

    @lru_cache(None)
    def count(mask):
        if not mask:
            return 1
        cell = (mask & -mask).bit_length()-1
        rest = mask ^ (1 << cell)
        return sum(count(rest ^ (1 << other)) for other in neighbors[cell] if rest & (1 << other))
    return count(available)


def direct_entry(word, incoming, outgoing):
    # Remove the cells already reserved for incoming and outgoing dominoes.
    if not word:
        return int(incoming == outgoing)
    holes = list(word)
    for col, mask in ((0, incoming), (-1, outgoing)):
        if holes[col] & mask:
            return 0
        holes[col] |= mask
    return matchings(holes)


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a+b
    return a


def audit_geometry():
    # Reconstruct all boundary counts from physical open-board experiments.
    probes = ((), (2,), (1,), (0,))
    checked = 0
    for size in range(5):
        for word in product(range(4), repeat=size):
            table = [[matchings(left + word + right) for right in probes] for left in probes]
            for row in table:
                row[3] -= row[0]
            for j in range(4):
                table[3][j] -= table[0][j]
            assert table == [[direct_entry(word, i, j) for j in range(4)] for i in range(4)]
            if size >= 3:
                assert sum(table[i][i] for i in range(4)) == matchings(word, "ring")
                assert sum(table[i][j] for i, j in enumerate((0,2,1,3))) == matchings(word, "twist")
            checked += 1
    cases = 0
    for n in range(1, 13):
        clean = (0,) * n
        assert matchings(clean) == fibonacci(n+1)
        if n >= 3:
            lucas = fibonacci(n-1) + fibonacci(n+1)
            assert matchings(clean, "ring") == lucas + 1 + (-1)**n
            assert matchings(clean, "twist") == lucas + 1 - (-1)**n
        for u, v in combinations(range(2*n), 2):
            i, a = divmod(u, 2)
            j, b = divmod(v, 2)
            holes = list(clean)
            holes[i] |= 1 << a
            holes[j] |= 1 << b
            opposite = (i + a - j - b) % 2
            assert matchings(holes) == opposite * fibonacci(i+1) * fibonacci(n-j)
            cases += 1
    print("Reconstructed strip tables / two-hole boards checked:", checked, cases)


def audit_sk():
    costs = []
    for word in ((), (0,), (1,), (2,), (3,), (0,1,0,2), (0,0,0), (0,0,0,0),
                 (0,0,0,0,0), (0,0,0,0,0,0), (1,0,1,0,0), (3,0,0),
                 (0,0,1,1,0,0), (0,0,1,2,0,0)):
        action = strip(word)
        for op, seam in ((OPEN, "open"), (RING, "ring"), (TWIST, "twist")):
            if seam != "open" and len(word) < 3:
                continue
            value, steps = read((op, action))
            assert value == matchings(word, seam)
            costs.append(steps)
        for i, j in product(range(4), repeat=2):
            term = app(ENTRY, action, READERS[i], READERS[j])
            value, steps = read(term)
            assert value == direct_entry(word, i, j)
            costs.append(steps)
    print("Two-reducer observations / highest steps:", len(costs), max(costs))


def build():
    terms = dict(clean=CLEAN, top=TOP_HOLE, bottom=BOTTOM_HOLE, gone=GONE, open=OPEN,
                 ring=RING, twist=TWIST, entry=ENTRY, compose=B, identity=I)
    terms.update(zip(("empty", "upper", "lower", "both"), READERS))
    return {key: fmt(term).upper() for key, term in terms.items()}


if __name__ == "__main__":
    audit_geometry()
    audit_sk()
