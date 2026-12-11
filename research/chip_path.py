"""Chip-firing on a path with absorbing ends. A stable board is its sorted holes."""
from functools import cache
from itertools import product

from analyze import fmt
from clock_bit import abstract
from consecutive_runs import PAIR
from divisor_levels import SUB
from natural_numbers import I, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_division import RIGHT
from number_remainder import REM
from number_steps import P, ZERO
from partitions import CONS, FOLD, NIL, convert, encode, number, reduce_both


# Keep a real pending hole. Index zero is the left sink.
KEEP = abstract("xz", app("x", (K, app(CONS, "x", "z")), "z"))
MIRROR = abstract("lri", app(PLUS, "l", app(SUB, "r", "i")))
# Walk with the last hole l pending, so a drop in its interval can consume it.
older = app(KEEP, "l", app("g", "g", "m", "i", "x", "u"))
inside = app(CONS, app(MIRROR, "l", "x", "i"), "u")
visit = abstract("xu", choose(V6, "x", "i", older, app(KEEP, "l", "u"), inside))
end = app(CONS, app(MIRROR, "l", "m", "i"), NIL)
WALK = abstract("gmilv", app("v", visit, end))
DROP = abstract("miv", app(WALK, WALK, "m", "i", ZERO, "v"))

# A word of sites is itself compiled to an action on stable boards.
ACT = abstract("mvz", app(FOLD, (DROP, "m"), "z", "v"))
DOWN = abstract("p", ("p", abstract("xt", app(PAIR, (P, "x"), app(CONS, (P, "x"), "t")))))
VACANT = abstract("n", app("n", DOWN, app(PAIR, (NEXT, "n"), NIL), RIGHT))
READ_ACTION = abstract("nf", ("f", (VACANT, "n")))


# From a full board the endpoint drive has period m. A zero remainder leaves it full.
FROM_FULL = abstract("mr", app("r", (K, app(CONS, app(SUB, "m", "r"), NIL)), NIL))
rest = app("g", "g", "m", app(SUB, "t", "x"), "u")
short = app(CONS, app(SUB, "x", "t"), "u")
take = abstract("xu", choose(V6, "t", "x", short, "u", rest))
RUN = abstract("gmtv", app("v", take, app(FROM_FULL, "m", app(REM, "t", "m"))))
SKIP = RUN, RUN
short_power = app(PLUS, "d", app(REM, app(SUB, "t", "d"), "m"))
CANON = abstract("dmt", choose(V6, "t", "d", "t", "t", short_power))

# Fold right. The flag b says whether a larger hole has already been seen.
WAIT_STEP = abstract("xp", ("p", abstract("bt", app(PAIR, I, app("b", (PLUS, "x"), "t")))))
WAIT = abstract("v", app(FOLD, WAIT_STEP, app(PAIR, ZERO, ZERO), "v", RIGHT))


def fire(row, j):
    after = list(row)
    after[j] -= 2
    if j:
        after[j-1] += 1
    if j+1 < len(row):
        after[j+1] += 1
    return tuple(after)


@cache
def all_orders(row):
    """Follow every legal first move and compare both the ending and firing counts."""
    finish = None
    for j, value in enumerate(row):
        if value < 2:
            continue
        stable, counts = all_orders(fire(row, j))
        full = list(counts)
        full[j] += 1
        result = (stable, tuple(full))
        assert finish is None or result == finish
        finish = result
    return finish or (row, (0,) * len(row))


def board(n, holes):
    return tuple(int(i not in holes) for i in range(1, n+1))


def holes_of(row):
    return tuple(i for i, value in enumerate(row, 1) if value == 0)


def drop(n, holes, i):
    if i in holes:
        return tuple(h for h in holes if h != i), (0,) * n
    left = max((h for h in holes if h < i), default=0)
    right = min((h for h in holes if h > i), default=n+1)
    new = sorted([h for h in holes if h not in (left, right)] + [left+right-i])
    counts = tuple(max(0, min(j-left, right-j, i-left, right-i)) for j in range(1, n+1))
    return tuple(new), counts


def skip(n, holes, t):
    for j, x in enumerate(holes):
        if t < x:
            return (x-t,) + holes[j+1:]
        t -= x
    h = -t % (n+1)
    return (h,) if h else ()


def audit():
    avalanche = drives = arbitrary = 0
    for n in range(1, 9):
        for row in product(range(2), repeat=n):
            holes = holes_of(row)
            delay = sum(holes[:-1])
            for i in range(1, n+1):
                source = list(row)
                source[i-1] += 1
                stable, counts = all_orders(tuple(source))
                assert drop(n, holes, i) == (holes_of(stable), counts)
                avalanche += 1
            current = holes
            for t in range(n*(n-1)//2 + 2*(n+1) + 1):
                assert current == skip(n, holes, t)
                assert (len(current) <= 1) == (t >= delay)
                if len(current) <= 1:
                    assert sum(current) == (sum(holes)-t) % (n+1)
                current, _ = drop(n, current, 1)
                drives += 1
        assert sum(range(1, n)) == n*(n-1)//2
    for n in range(1, 6):
        for row in product(range(4), repeat=n):
            stable, counts = all_orders(row)
            holes = tuple(range(1, n+1))
            for i, amount in enumerate(row, 1):
                for _ in range(amount):
                    holes, _ = drop(n, holes, i)
            assert board(n, holes) == stable
            weights = [i*(n+1-i) for i in range(1, n+1)]
            assert sum(w*(a-b) for w,a,b in zip(weights, row, stable)) == 2*sum(counts)
            arbitrary += 1
    checks = 0
    for n in range(1, 6):
        rows = list(product(range(2), repeat=n))
        empty = rows[0]
        def stabilize_word(row, sites):
            src = list(row)
            for i in sites:
                src[i-1] += 1
            return all_orders(tuple(src))[0]
        words = {tuple(i for i,x in enumerate(row, 1) if x) for row in rows}
        for k in range(4):
            words.update(product(range(1, n+1), repeat=k))
        seen = set()
        for sites in words:
            base = stabilize_word(empty, sites)
            representative = tuple(i for i,x in enumerate(base, 1) if x)
            for row in rows:
                assert stabilize_word(row, sites) == stabilize_word(row, representative)
                checks += 1
            seen.add(base)
        assert seen == set(rows)
    print("Single arrivals / endpoint prefixes / general configurations:", avalanche, drives, arbitrary)
    print("Word actions versus their empty-board representatives:", checks)


def audit_sk():
    costs = []
    for n in range(1, 5):
        for row in product(range(2), repeat=n):
            holes = holes_of(row)
            m, v = numeral(n+1), encode(holes)
            delay, steps = reduce_both(app(WAIT, v, "f", "x"))
            assert number(delay) == sum(holes[:-1])
            costs.append(steps)
            for i in range(1, n+1):
                actual, steps = convert(app(DROP, m, numeral(i), v))
                assert actual == drop(n, holes, i)[0]
                costs.append(steps)
            for t in sorted({0, 1, sum(holes[:-1]), sum(holes)+1, sum(holes)+n+1}):
                actual, steps = convert(app(SKIP, m, numeral(t), v))
                assert actual == skip(n, holes, t)
                costs.append(steps)
        threshold = n*(n-1)//2
        images = {}
        for t in range(threshold+3*(n+1)):
            normal = t if t < threshold else threshold+(t-threshold)%(n+1)
            got, steps = reduce_both(app(CANON, numeral(threshold), numeral(n+1), numeral(t), "f", "x"))
            assert number(got) == normal
            costs.append(steps)
            signature = tuple(skip(n, holes_of(r), t) for r in product(range(2), repeat=n))
            assert images.setdefault(signature, normal) == normal
        assert len(images) == threshold+n+1
    # Composition is checked before reading or re-encoding the intermediate state.
    n, holes = 4, (1, 3)
    for i, j in [(2, 4), (4, 2)]:
        m = numeral(n+1)
        call = app(DROP, m, numeral(j), app(DROP, m, numeral(i), encode(holes)))
        actual, steps = convert(call)
        assert actual == drop(n, drop(n, holes, i)[0], j)[0] == (3,)
        costs.append(steps)
    for n in range(1, 5):
        actual, steps = convert((VACANT, numeral(n)))
        assert actual == tuple(range(1, n+1))
        costs.append(steps)
    for sites in [(), (1,1), (2,), (1,3), (2,2)]:
        action = app(ACT, numeral(5), encode(sites))
        actual, steps = convert(app(READ_ACTION, numeral(4), action))
        expected = (1,2,3,4)
        for i in sites:
            expected = drop(4, expected, i)[0]
        assert actual == expected
        costs.append(steps)
    print("Two-reducer list and numeral observations / peak steps:", len(costs), max(costs))


def build():
    return {k: fmt(v).upper() for k,v in dict(drop=DROP, skip=SKIP, wait=WAIT, canon=CANON, act=ACT, readAction=READ_ACTION).items()}


if __name__ == "__main__":
    audit()
    audit_sk()
