"""Decide one associativity query on every x = B^i A B^j, i,j in Z."""
from itertools import product

from analyze import fmt
from associativity_probe import JUDGE, NO, YES, measure
from clock_bit import abstract, app, leaves
from copy_grid import check, comm, plug
from free_products import INV, classify, inverse
from quadratic_words import ADD, NEG, decode, reduce_free as nf, word


def power(k):
    return "B" * k if k >= 0 else "b" * (-k)


def point(i, j):
    return power(i) + "A" + power(j)


# Each cell (i,j) is a point, a line or the entire plane. None is a free coordinate.
def covers(cells, i, j):
    return any(r in (i, None) and c in (j, None) for r, c in cells)


def collect(s, row, col):
    """Store the affine B-height before each surviving A or a."""
    letters = []
    h = [0, 0, 0]

    def shift(axis, value, sign):
        if value is None:
            h[axis] += sign
        else:
            h[0] += sign * value

    def emit(c):
        if letters and letters[-1] == (c.swapcase(), tuple(h)):
            letters.pop()
        else:
            letters.append((c, tuple(h)))

    for c in s:
        if c == "x":
            shift(1, row, 1)
            emit("A")
            shift(2, col, 1)
        elif c == "X":
            shift(2, col, -1)
            emit("a")
            shift(1, row, -1)
        elif c in "Aa":
            emit(c)
        else:
            h[0] += 1 if c == "B" else -1
    return letters, tuple(h)


def solve(pattern):
    """Return a canonical finite union of complete lines and isolated points."""
    assert set(pattern) <= set("ABabxX")
    degree = sum(1 if c in "Ax" else -1 if c in "aX" else 0 for c in pattern)
    if degree not in (0, 1):
        return set()
    s = nf(pattern + ("a" if degree else ""))
    seen, accepted = set(), set()

    def branch(i, j):
        if (i, j) in seen:
            return
        seen.add((i, j))
        letters, end = collect(s, i, j)
        if not letters:
            if not degree or end == (0, 0, 0):
                accepted.add((i, j))
                return
            gaps = {end}
        else:
            # Any successful specialization must allow a first cancellation.
            gaps = {tuple(a-b for a, b in zip(h, k))
                    for (c, h), (d, k) in zip(letters, letters[1:]) if c != d}
        for const, r, c in gaps:
            # At the root, consecutive opposite variable letters have
            # cancelling coordinate contributions. Later only one axis is free.
            assert not (r and c)
            if r and const % r == 0:
                assert i is None
                branch(-const // r, j)
            if c and const % c == 0:
                assert j is None
                branch(i, -const // c)

    branch(None, None)
    lines = {p for p in accepted if None in p}
    return lines | {(i, j) for i, j in accepted if not covers(lines, i, j)}


def join(u, v, k):
    return comm(u, "A"*k + v + "a"*k)


def union(cells):
    """Build zero tests, separating nonzero factors by their A-heights."""
    level = []
    for i, j in cells:
        if (i, j) == (None, None):
            return ""
        if i is None:
            level.append(comm("x" + power(-j) + "a", "B"))
        elif j is None:
            level.append(comm("a" + power(-i) + "x", "B"))
        else:
            level.append("x" + inverse(point(i, j)))
    if not level:
        return "a"
    while len(level) > 1:
        pairs = zip(level[::2], level[1::2])
        level = [join(u, v, 1 + sum(c in "AaxX" for c in u+v))
                 for u, v in pairs] + (level[-1:] if len(level) % 2 else [])
    # With net A-count one, the only accepted output is A.
    return nf(level[0] + "A")


def judge_with(transform):
    return abstract("x", (JUDGE, app(ADD, "x", app(ADD, (transform, "x"), word("A")))))


def build():
    """Evaluate the same input as a word program on a second alphabet."""
    ops = [judge_with(t) for t in (INV, NEG)]
    steps = []
    for i, j in product(range(-3, 4), repeat=2):
        x = point(i, j)
        row = []
        for transform, op, expected in zip((INV, NEG), ops, (True, i == j)):
            other = decode((transform, word(x)))
            assert other == (inverse(x) if transform == INV else x.swapcase())
            value = nf(x + other + "A")
            assert classify(value) == expected
            cost = measure((op, word(x)), YES if expected else NO)
            row.append(dict(other=other, value=value, yes=expected, steps=cost))
        steps.append(dict(i=i, j=j, x=x, cases=row))
    return dict(samples=steps, terms=[fmt(t).upper() for t in ops],
                leaves=[leaves(t) for t in ops])


def audit():
    # Direct enumeration checks the solver, including inverse cancellations.
    square = [(i, j, point(i, j)) for i, j in product(range(-3, 4), repeat=2)]
    total = 0
    for n in range(6):
        for raw in product("ABabxX", repeat=n):
            s = "".join(raw)
            cells = solve(s)
            for i, j, w in square:
                assert covers(cells, i, j) == classify(plug(s, w)), (s, i, j)
            total += 1
    print("Raw patterns and direct comparisons:", total, total*len(square))

    # Exercise both directions, including negative and distant coordinates.
    atoms = [(1, None), (None, -2), (0, 0), (-3, 5), (4, 7)]
    for mask in product((False, True), repeat=len(atoms)):
        target = {p for p, ok in zip(atoms, mask) if ok}
        assert solve(union(sorted(target, key=str))) == target
    assert solve(union([(None, None)])) == {(None, None)}
    far = [(137, None), (None, -201), (7, 49)]
    assert solve(union(far)) == set(far)
    assert solve(union([(1, None), (1, 5)])) == {(1, None)}
    print("Verified 32 unions, the plane, distant coordinates and redundancy")

    # Two targets on the same row. Without a shift the entire row passes.
    pool = [w for _, _, w in square]
    want = {(0, 0), (0, 1)}
    for k in (0, 1, 5):
        s = join("xa", "xba", k)
        expected = want if k else {(0, None)}
        assert solve(s) == expected
        ids = [n for n, (i, j, _) in enumerate(square) if covers(expected, i, j)]
        data = check(s, ids, pool)
        print(s, len(ids), data["leaves"], sum(data["costs"]))


if __name__ == "__main__":
    audit()
    result = build()
    print("Whole inverse and letterwise inversion:", result["leaves"])
    for k in range(2):
        print(sum(s["cases"][k]["steps"] for s in result["samples"]), "steps")
