"""Cyclic complements of m * {0,4,8,9,13,17} in Z/(36m)."""
from itertools import product
from math import gcd

from analyze import fmt
from clock_bit import abstract
from natural_numbers import I, PLUS, app, layers, numeral
from sk_engine import reduce_both

TILE = frozenset((0, 4, 8, 9, 13, 17))


def covers(free, placed=frozenset()):
    """Exact cover of one layer. Every next translate must hit the first gap."""
    if not free:
        yield placed
        return
    for a in TILE:
        start = (min(free) - a) % 36
        block = {(start + b) % 36 for b in TILE}
        if block <= free:
            yield from covers(free - block, placed | {start})


def point(x, y):
    return (4*x + 9*y) % 36


def rows(d, offsets):
    return frozenset(point(3*i + offsets[j], 2*j + d)
                     for i in range(3) for j in range(2))


def columns(c, offsets):
    return frozenset(point(3*i + c, 2*j + offsets[i])
                     for i in range(3) for j in range(2))


def periods(box, n):
    return {h for h in range(1, n) if all((x+h) % n in box for x in box)}


def projection(m, box):
    left = {(m*a+b) % (36*m): m*a for a in TILE for b in box}
    assert len(left) == 6*len(box) == 36*m
    return left


def mix(m):
    return 36**m - 24**m - 18**m + 6**m


def count(m):
    """Partition mixed complements by the exact size of their period subgroup."""
    return mix(m) - sum(count(m//d) for d in range(2, m+1)
                        if m % d == 0 and gcd(d, 36) == 1)


def join(even, odd):
    return frozenset(2*t for t in even) | frozenset(2*t+1 for t in odd)


ROW = rows(0, (0, 1))
COLUMN = columns(0, (0, 0, 1))


def check_boxes():
    r = {rows(d, a) for d in range(2) for a in product(range(3), repeat=2)}
    c = {columns(i, b) for i in range(3) for b in product(range(2), repeat=3)}
    found = set(covers(set(range(36))))
    assert (len(r), len(c), len(r & c)) == (18, 24, 6)
    assert found == r | c and len(found) == 36
    assert not periods({2*a for a in TILE}, 72)
    good = set()
    for x, y in product(found, repeat=2):
        box = join(x, y)
        projection(2, box)
        mixed = (x in r-c and y in c-r) or (y in r-c and x in c-r)
        assert mixed == (not periods(box, 72))
        if mixed:
            good.add(box)
    assert len(good) == count(2) == 432 and join(ROW, COLUMN) in good
    assert periods(join(ROW, ROW), 72) == {24, 48}
    orbits = {min(tuple(sorted((x-h) % 72 for x in b)) for h in b) for b in good}
    assert len(orbits) == 6
    # In Z/360 the left box reduces mod 72 to five times the old left box.
    lifts = {frozenset((5*b) % 72 + 72*i for b in box for i in range(5))
             for box in good}
    assert len(lifts) == mix(10) - count(10) == 432
    for box in lifts:
        projection(10, box)
        assert periods(box, 360) == {72, 144, 216, 288}
    print("36 layer covers, 1296 complements, 432 aperiodic, 6 rotation classes")
    print("B =", sorted(join(ROW, COLUMN)), "V(10) =", count(10))
    return found


def selectors(n):
    names = "abcdefghi"[:n]
    return [abstract(names, x) for x in names]


def rotate(n, offset):
    if not offset:
        return I
    args = "abc"[:n]
    return abstract("v" + args, app("v", *(args[-offset:] + args[:-offset])))


E, X, Y = map(selectors, (2, 9, 4))
LOW3 = abstract("xabc", app("x", *"abcabcabc"))
LOW2 = abstract("yab", app("y", *"abab"))
VALUE = abstract("uv", app(PLUS, app("u", numeral(0), numeral(8), numeral(16)),
                           app("v", numeral(0), numeral(18))))
GRID = abstract("abxy", app(VALUE, app("a", "y", (LOW3, "x")),
                            app("b", "x", (LOW2, "y"))))


def reader(box):
    """Compile row and column phases. The selected corrections are SK functions."""
    xs = [set() for _ in Y]
    ys = [set() for _ in X]
    for x, y in product(range(9), range(4)):
        if point(x, y) in box:
            for j in range(2):
                xs[(y+j) % 4].add(x % 3)
            for i in range(3):
                ys[(x+i) % 9].add(y % 2)

    def corrections(n, offsets):
        assert all(len(s) == 1 for s in offsets)
        if all(s == {0} for s in offsets):
            return abstract("w", I)
        return abstract("w", app("w", *(rotate(n, min(s)) for s in offsets)))

    return app(GRID, corrections(3, xs), corrections(2, ys))


def replay(found):
    costs = []
    # Cycle through the 36 possible layers on each side, so every layer
    # is checked at every input in each role. Also replay both worked cases.
    order = sorted(found, key=sorted)
    pairs = list(zip(order, order[1:] + order[:1])) + [(ROW, ROW), (ROW, COLUMN)]
    for even, odd in pairs:
        left = projection(2, join(even, odd))
        r, c = reader(even), reader(odd)
        for e, x, y in product(range(2), range(9), range(4)):
            t = app(E[e], r, c, X[x], Y[y], "f", "x")
            result, cost = reduce_both(t, 5000)
            assert result == layers(left[e + 2*point(x, y)])
            costs.append(cost)
    print("SK observations", len(costs), "max steps", max(costs))


def build():
    def show(t):
        return fmt(t).upper()

    return dict(row=show(reader(ROW)), column=show(reader(COLUMN)),
                e=list(map(show, E)), x=list(map(show, X)), y=list(map(show, Y)))


if __name__ == "__main__":
    replay(check_boxes())
