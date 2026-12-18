"""Count compatible labeled moves without enumerating n^n candidates."""
from collections import Counter, deque
from itertools import product
from math import comb

from clock_bit import abstract, leaves
from natural_numbers import I, NEXT, PLUS, TIMES, app, numeral
from number_steps import ZERO
from partitions import reduce_both
from missing_step import EXAMPLES, analyze, observe


def merge(p, q, limit):
    """Allocate disjoint labeled sets to two groups of children."""
    totals = [0] * (min(limit, len(p) + len(q) - 2) + 1)
    for i, a in enumerate(p):
        if not a:
            continue
        for j in range(min(len(q), len(totals) - i)):
            totals[i + j] += comb(i + j, j) * a * q[j]
    return totals


def finish(p, slots, centers):
    """Slots left after direct arrows choose independently among the centers."""
    return sum(comb(slots, i) * w * centers**(slots-i)
               for i, w in enumerate(p) if i <= slots and w)


def multiply(left, right):
    assert len(left[0]) == len(right)
    cols = list(zip(*right))
    return [[sum(a*b for a, b in zip(row, col)) for col in cols] for row in left]


def reserve(plan, hints):
    """Pin arrows and propagate x -> t -> A(x) when t is an outsider."""
    h = plan.step
    n = len(plan.a)
    fixed = dict(hints)
    for x, t in hints.items():
        if x not in range(n) or t not in range(n):
            raise ValueError("hint outside the state set")
        if x not in h and t not in h and fixed.setdefault(t, plan.a[x]) != plan.a[x]:
            return None
    sizes = {y: len(plan.outside[y]) for y in h}
    base = Counter()
    for x, t in fixed.items():
        if x in h:
            if t != h[x]:
                return None
        else:
            sizes[plan.a[x]] -= 1
            if t in h:
                if h[t] != plan.a[x]:
                    return None
                base[t] += 1
    return sizes, base


def count(plan, hints=None):
    if not plan:
        return 0
    h = plan.step
    reserved = reserve(plan, hints or {})
    if reserved is None:
        return 0
    sizes, base = reserved
    pending = {y: len(plan.parents[y]) for y in h}
    ready = deque(y for y in h if not pending[y])
    polys = {y: [1] for y in h}
    while ready:
        y = ready.popleft()
        z = h[y]
        msg = [finish(polys[y], sizes[y], base[y]+t) for t in range(sizes[z]+1)]
        polys[z] = merge(polys[z], msg, sizes[z])
        pending[z] -= 1
        if not pending[z]:
            ready.append(z)

    total = 1
    for start in h:
        if not pending[start]:
            continue
        y = start
        acc = None
        while pending[y]:
            pending[y] = 0
            m = sizes[y]
            # i slots feed the previous cycle vertex, t arrows feed y.
            block = [[comb(m, i) * finish(polys[y], m-i, base[y]+t)
                      for t in range(sizes[h[y]]+1)] for i in range(m+1)]
            acc = block if acc is None else multiply(acc, block)
            y = h[y]
        assert y == start and len(acc) == len(acc[0])
        total *= sum(row[i] for i, row in enumerate(acc))
    return total


def unrank(plan, index):
    """Return one compatible table by zero-based lexicographic rank."""
    if not 0 <= index < count(plan):
        raise IndexError(index)
    fixed = {}
    for x in range(len(plan.a)):
        for t in sorted(plan.choices(x)):
            fixed[x] = t
            size = count(plan, fixed)
            if index < size:
                break
            index -= size
        else:
            raise AssertionError("missing branch")
    return tuple(fixed.values())


def rank(plan, row):
    if (not plan or len(row) != len(plan.a) or any(x not in range(len(row)) for x in row)
            or observe(row) != (plan.a, plan.b)):
        raise ValueError("incompatible action")
    fixed = {}
    index = 0
    for x, t in enumerate(row):
        for earlier in plan.choices(x):
            if earlier < t:
                fixed[x] = earlier
                index += count(plan, fixed)
        fixed[x] = t
    return index


def maximum(n):
    if n < 1:
        raise ValueError("nonempty set required")
    return sum(comb(n-1, k) * k**(n-1-k) for k in range(n))


# A state passes m, E_m and E_(m-1) to its reader. E_(-1) is unused.
BASE = abstract("g", app("g", ZERO, abstract("x", I), abstract("x", ZERO)))
UPDATE = abstract("mfpx", app(PLUS, ("f", (NEXT, "x")),
                              app(PLUS, app(TIMES, "x", ("f", "x")),
                                  app(TIMES, "m", ("p", (NEXT, "x"))))))
SHIFT = abstract("tg", ("t", abstract("mfp", app("g", (NEXT, "m"), app(UPDATE, "m", "f", "p"), "f"))))
BOUND = abstract("mx", app("m", SHIFT, BASE, abstract("ifp", ("f", "x"))))


def sk_value(m, k):
    out, steps = reduce_both(app(BOUND, numeral(m), numeral(k), "f", "x"), 10_000_000)
    value = 0
    while out != "x":
        f, out = out
        assert f == "f"
        value += 1
    return value, steps


def collapsed(plan, f):
    """Injection into moves reaching one fixed root within two steps."""
    h = plan.step
    root = min(h)
    default = {z: ys[0] for z, ys in plan.parents.items() if ys}
    used = set(f) - h.keys()
    return tuple(root if x in h or x in used or t == default.get(plan.a[x]) else t
                 for x, t in enumerate(f))


def audit():
    for n in range(1, 7):
        seen = Counter()
        codes = set()
        for f in product(range(n), repeat=n):
            pair = observe(f)
            plan = analyze(*pair)
            code = collapsed(plan, f)
            assert observe(code)[0] == (min(plan.step),)*n and (pair, code) not in codes
            codes.add((pair, code))
            if n <= 5:
                i = seen[pair]
                assert rank(plan, f) == i and unrank(plan, i) == f
            seen[pair] += 1
        for pair, v in seen.items():
            plan = analyze(*pair)
            assert count(plan) == v
            if n >= 3:
                assert (v == maximum(n)) == (len(plan.step) == 1)
        print("States, distinct pairs, largest fiber:", n, len(seen), max(seen.values()))

    for n in range(1, 5):
        rows = list(product(range(n), repeat=n))
        for pair in set(map(observe, rows)):
            plan = analyze(*pair)
            fs = [row for row in rows if observe(row) == pair]
            for hint in product(range(-1, n), repeat=n):
                known = {i: t for i, t in enumerate(hint) if t >= 0}
                expected = sum(all(f[x] == t for x, t in known.items()) for f in fs)
                assert count(plan, known) == expected

    for a, b in EXAMPLES:
        print("Example", a, b, count(analyze(a, b)))
    plan = analyze((0,)*30, (0,)*30)
    assert count(plan) == maximum(30)
    i = 10**20
    row = unrank(plan, i)
    assert rank(plan, row) == i
    print("Among", count(plan), "solutions, rank", i, "gives", row)

    print("Bound SK leaves:", leaves(BOUND))
    for k in range(4):
        for m in range(9 if k == 0 else 6):
            actual, steps = sk_value(m, k)
            expected = sum(comb(m, j) * (k+j)**(m-j) for j in range(m+1))
            assert actual == expected
            if not k:
                print("SK states, maximum, steps:", m+1, actual, steps)


if __name__ == "__main__":
    audit()
