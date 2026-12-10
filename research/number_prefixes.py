"""Compare every stopping point in positive arithmetic, including nested powers."""
from itertools import accumulate, permutations, product

from analyze import fmt
from natural_numbers import B, I, NEXT, PLUS, app, numeral
from number_nested import TWO, small
from number_profiles import combine, stream
from number_towers import cutoff, towers, witness as full_witness
from transfer.terms import size


def direct(delta):
    return min((cost, k) for k, cost in enumerate(accumulate(delta), 1))


def minimum(delta, bases, limit=100000):
    """Least nonempty prefix cost difference and first position attaining it."""
    if not bases:
        return direct(delta)
    for b in bases[:-1]:
        if len(delta) >= limit.bit_length() or b**len(delta) > limit:
            raise OverflowError("Unknown: intermediate profile exceeds limit")
        delta = combine(None, delta, (0,)*b)
    b = bases[-1]
    cost, k = sum(delta), 1
    suffix, place = 0, 1
    # Each digit of k-1 is independent. The units digit has no effect.
    for x in reversed(delta[1:]):
        suffix = x + b*suffix
        place *= b
        if suffix < 0:
            cost += (b-1)*suffix
            k += (b-1)*place
    return cost, k


def witness(delta, limit=100000):
    """A tower, prefix length and signed difference, or None if all are safe."""
    cost, k = direct(delta)
    if cost < 0:
        return (), k, cost
    last = next((x for x in reversed(delta) if x), 0)
    if not last:
        return None
    if last < 0:
        tasks = [(max(2, 1+sum(x for x in delta if x > 0)),)]
    else:
        tasks = towers(cutoff(delta))
    for bases in tasks:
        if bases:
            cost, k = minimum(delta, bases, limit)
            if cost < 0:
                return bases, k, cost
    return None


def build():
    # Same two threes as the full-read example in number_towers.
    p = NEXT, app(PLUS, (I, I), I)
    q = app(B, I, app(B, numeral(3), I))
    rows = []
    for t in p, q:
        costs = list(accumulate(stream((t, TWO))))
        assert len(costs) == 8 and size(t) == 27
        rows.append(dict(term=fmt(t).upper(), costs=costs))
    assert [r["costs"] for r in rows] == [
        [39, 41, 50, 52, 83, 85, 94, 96], [43, 45, 56, 58, 81, 83, 94, 96]]
    delta = tuple(b-a for a, b in zip(stream(p), stream(q)))
    assert full_witness(delta) is None and witness(delta) == ((2,), 5, -2)
    return rows


def nested():
    # Three slots of equal size on both sides, each representing one.
    three = numeral(3)
    x = app(PLUS, (I, (three, I)), app(PLUS, (three, I), app(B, I, app(B, I, I))))
    y = app(PLUS, ((TWO, TWO), I),
            app(PLUS, app(B, I, (I, (I, I))), (I, (I, (TWO, I)))))
    assert size(x) == size(y) == 78
    g, h = tuple(stream(x)), tuple(stream(y))
    assert g == (33, 31, 14) and h == (51, 25, 15)
    delta = tuple(b-a for a, b in zip(g, h))
    assert full_witness(delta) is None
    assert [minimum(delta, (b,)) for b in range(2, 6)] == [(9, 5), (7, 19), (7, 49), (9, 101)]
    assert cutoff(delta) == 6 and witness(delta) == ((2, 2), 241, -2)
    rows = [list(accumulate(stream(app(t, TWO, TWO)))) for t in (x, y)]
    assert all(len(r) == 256 for r in rows)
    assert [(r[240], r[-1]) for r in rows] == [(4394, 4558), (4392, 4559)]
    assert min((b-a, k) for k, (a, b) in enumerate(zip(*rows), 1)) == (-2, 241)
    print("two layers", [(k, a, b) for k, (a, b) in enumerate(zip(*rows), 1) if a > b])


def audit():
    print("eight actions", [r["costs"] for r in build()])
    nested()
    assert witness((-1, 2)) == ((), 1, -1)  # All suffix sums pass, first prefix fails.
    assert witness((1, -1, 1)) is None
    assert witness((0, 0)) is None
    # Append the same 1021 actions to the two threes before exponentiation.
    assert minimum((12, -10, 2) + (0,)*1021, (2,)) == (-2, 2**1023 + 1)
    try:
        minimum((1, 0, 0), (2, 2), 7)
    except OverflowError:
        pass
    else:
        raise AssertionError("A resource limit must remain unknown")

    tests = positions = 0
    for n in range(1, 6):
        for delta in product((-2, 0, 1), repeat=n):
            for bases in [(), (2,), (3,), (4,), (5,), (2, 2), (2, 3), (3, 2)]:
                row = delta
                for b in bases:
                    if b**len(row) > 4096:
                        break
                    row = combine(None, row, (0,)*b)
                else:
                    assert minimum(delta, bases) == direct(row)
                    tests += 1
                    positions += len(row)
    assert (tests, positions) == (1878, 1174923)
    print("tower comparisons and individual stops", tests, positions)

    pairs = pointwise = exact = complete = raw_and_complete = 0
    for row in small(32):
        for g, h in permutations(row[3], 2):
            delta = tuple(b-a for a, b in zip(g, h))
            result = witness(delta)
            full = full_witness(delta) is None
            if result is not None:
                bases, k, cost = result
                assert minimum(delta, bases) == (cost, k) and cost < 0
            else:
                assert full and direct(delta)[0] >= 0
            if min(delta) >= 0:
                pointwise += 1
                assert result is None
            pairs += 1
            exact += result is None
            complete += full
            raw_and_complete += full and direct(delta)[0] >= 0
    assert (pairs, pointwise, exact, raw_and_complete, complete) == (
        54336, 3292, 4957, 5003, 19544)
    print("ordered, pointwise, prefix, direct+full, full", pairs, pointwise,
          exact, raw_and_complete, complete)


if __name__ == "__main__":
    audit()
