"""Short-circuit composition of SK searches, with two different bracketings."""
from functools import lru_cache
from itertools import product

from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import abstract, leaves
from diophantine_squares import HIT, MISS, READ, SEARCH, branch, observe, reference
from natural_numbers import I, PLUS, S, app, numeral
from number_remainder import send, wrap
from square_covers import cover
from square_grids import decode
from transfer.terms import step


def cut(gap):
    # Use the returned fields directly. Reusing the old expression would run it again.
    old, new = app(HIT, "x", "y"), app(HIT, "u", "v")
    less, greater = (new, old) if gap else (old, new)
    better = abstract("xyuv", branch("x", "u", less, old, greater))
    more = app("q", app(better, "x", "y"), old)
    # y - x <= b iff y <= x + b. Both pairs have the same squared norm.
    left, right = ("y", app(PLUS, "x", "b")) if gap else ("x", "b")
    keep = abstract("bqxy", branch(left, right, old, old, more))
    return abstract("bpq", app("p", app(keep, "b", "q"), "q"))


CUT = cut(False), cut(True)
D = app(S, I, I)
LOOP = D, D


def order(r, gap):
    return sorted(cover(8, r)[0], key=lambda g: g[3 if gap else 1])


def combine(rows, gap, right, slots):
    if not rows:
        return MISS
    if len(rows) == 1:
        return slots[0]
    k = 1 if right else len(rows)-1
    bound = rows[k][3 if gap else 1]
    return app(CUT[gap], numeral(bound),
               combine(rows[:k], gap, right, slots[:k]),
               combine(rows[k:], gap, right, slots[k:]))


def plan(gap, right):
    cases = []
    for r in range(8):
        rows = order(r, gap)
        slots = [app("j", decode(g, gap), "n") for g in rows]
        cases.append(abstract("jn", combine(rows, gap, right, slots)))
    state = wrap(7, I)
    arms = [wrap(i, cases[i]) for i in reversed(range(8))]
    return abstract("jn", app("n", send(state), state, *arms, "j", "n"))


PLANS = tuple(tuple(plan(gap, right) for right in range(2)) for gap in range(2))


def run(n, gap, right, limit=250000):
    return observe(app(PLANS[gap][right], SEARCH, numeral(n), READ, "m"), limit)


def sample(n, gap, right, last=None, marked=()):
    rows = order(n % 8, gap)
    slots = [app(SEARCH, decode(g, gap), numeral(n)) for g in rows]
    if last is not None:
        slots[-1] = last
    for i in marked:
        slots[i] = I, slots[i]
    return app(combine(rows, gap, right, slots), READ, "m")

def first_head(t):
    """Observe the first exposed answer, miss or hole, before reducing its fields."""
    other = upper(t)
    for i in range(250001):
        h = t
        while isinstance(h, tuple):
            h = h[0]
        if h in ("p", "m", "hole"):
            assert other == upper(t)
            return h, i
        if i < 250000:
            t, other = next(next_sk(t)), step(other)
    raise RuntimeError("Unknown: head budget exhausted")


@lru_cache(None)
def trees(lo, hi):
    if hi-lo == 1:
        return (lo,)
    return tuple((l, r) for k in range(lo+1, hi)
                 for l in trees(lo, k) for r in trees(k, hi))


def rotations(t):
    if isinstance(t, tuple):
        a, b = t
        if isinstance(a, tuple):
            yield a[0], (a[1], b)
        for u in rotations(a):
            yield u, b
        for v in rotations(b):
            yield a, v


@lru_cache(None)
def first(t):
    return t if isinstance(t, int) else first(t[0])


def vector(t):
    if isinstance(t, int):
        return ()
    l, r = t
    return vector(l) + (first(l),) + vector(r)


def demand(t, keys, bounds):
    if isinstance(t, int):
        return keys[t], 1 << t
    l, r = t
    old, mask = demand(l, keys, bounds)
    if old <= bounds[first(r)]:
        return old, mask
    new, seen = demand(r, keys, bounds)
    return min(old, new), mask | seen


def check_order(n):
    ts = trees(0, n)
    vs = {t: vector(t) for t in ts}
    # Strict lower bounds i. n denotes a miss. Bit (i*n+j) records a skipped j.
    signatures = {}
    for t in ts:
        tests = 0
        for j in range(1, n):
            for i in range(j):
                keys = [n]*n
                keys[i] = j
                value, used = demand(t, keys, range(n))
                assert value == j
                if not used & (1 << j):
                    tests |= 1 << (i*n+j)
        signatures[t] = tests
    count = 0
    for t in ts:
        todo, seen = [t], set()
        while todo:
            u = todo.pop()
            if u not in seen:
                seen.add(u)
                todo.extend(rotations(u))
        for u in ts:
            le = all(a <= b for a, b in zip(vs[t], vs[u]))
            assert le == (u in seen) == (signatures[u] & ~signatures[t] == 0)
        count += len(seen)
    return len(ts), count


DISPLAY = (65, 1, 9, 25, 33, 41)


def example(n):
    runs = []
    for right in (0, 1):
        pair, cost = observe(sample(n, True, right))
        head, steps = first_head(sample(n, True, right, "hole"))
        erased = head != "hole"
        if erased:
            assert observe(sample(n, True, right, LOOP)) == (pair, cost)
        assert observe(sample(n, True, right, marked=(2,))) == (pair, cost+2*(not erased))
        runs.append(dict(pair=pair, cost=cost, head=head, steps=steps))
    assert runs[0]["pair"] == runs[1]["pair"]
    return dict(n=n, runs=runs)


def build():
    rows = order(1, True)
    assert [g[3] for g in rows] == [1, 1, 3]
    return dict(cut=fmt(CUT[1]).upper(), decoders=[fmt(decode(g, True)).upper() for g in rows],
                examples=[example(n) for n in DISPLAY])


def audit():
    print("Cut leaves and plan leaves", [leaves(t) for t in CUT],
          [[leaves(t) for t in row] for row in PLANS])
    print("trees and ordered intervals", [check_order(n) for n in range(1, 9)])
    # A separate exhaustive check of possible outcomes, including tied bounds.
    checked = 0
    for n in range(2, 7):
        for bounds in (range(n), [i//2 for i in range(n)]):
            for keys in product(*(range(b, n+1) for b in bounds)):
                seen = {t: demand(t, keys, bounds) for t in trees(0, n)}
                for t, (value, mask) in seen.items():
                    assert value == min(keys)
                    for u in rotations(t):
                        assert not mask & ~seen[u][1]
                checked += 1
    print("scalar cases", checked)
    totals = [[0, 0, 0, 0, 0] for _ in range(2)]
    for n in range(66):
        pairs = reference(n)
        for gap in (0, 1):
            best = min(pairs, key=lambda z: z[1]-z[0] if gap else z[0], default=None)
            (p, l), (q, r) = [run(n, gap, side) for side in range(2)]
            assert p == q == best
            for j, amount in enumerate((l, r, l < r, l == r, l > r)):
                totals[gap][j] += amount
    print("steps L/R, L wins, ties, R wins", totals)
    assert totals == [[581366, 579750, 0, 58, 8], [652421, 661468, 2, 57, 7]]
    for side in (0, 1):
        answer, base = observe(sample(65, True, side))
        for i in range(3):
            expected = base + (2 if i < 2 or side else 0)
            assert observe(sample(65, True, side, marked=(i,))) == (answer, expected)
    for ex in build()["examples"]:
        print(ex)
    assert run(65, 1, 0) == ((4, 7), 31902)
    assert run(65, 1, 1) == ((4, 7), 43176)
    assert first_head(sample(65, True, True, "hole")) == ("hole", 29498)
    assert observe(sample(65, True, False, LOOP)) == ((4, 7), 31148)
    try:
        run(65, 1, 0, 10)
    except RuntimeError as exc:
        assert "Unknown" in str(exc)
    else:
        raise AssertionError("Exhaustion must remain unknown")


if __name__ == "__main__":
    audit()
