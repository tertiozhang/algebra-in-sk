"""Complete arithmetic cost comparison via candidate-dependent power towers."""
from itertools import permutations, product
from natural_numbers import B, I, NEXT, PLUS, app, numeral
from number_nested import small, TWO
from number_profiles import combine, stream, weighted
from number_weights import covers
from transfer.terms import size


def suffix_ok(delta, q):
    tail = 0
    for x in reversed(delta):
        tail = x + q*tail
        if tail < 0:
            return False
    return True


def cutoff(delta):
    # The last nonzero entry must be positive. All suffixes then reach >= 0.
    assert next(a for a in reversed(delta) if a) > 0
    lo, hi = 0, 1
    while not suffix_ok(delta, hi):
        lo, hi = hi, 2*hi
    while hi-lo > 1:
        mid = (lo+hi)//2
        if suffix_ok(delta, mid):
            hi = mid
        else:
            lo = mid
    return hi


def towers(bound, q=1, outer=()):
    """Prepend a base, stopping once all adjacent weights grow by at least bound."""
    if q >= bound:
        return
    yield outer
    for b in range(2, bound):
        growth = b
        if q > 1:
            growth = 1
            for _ in range(b-1):
                growth = 1 + q**b * growth
                if growth >= bound:
                    break
        if growth >= bound:
            break
        yield from towers(bound, growth, (b,)+outer)


def difference(delta, bases, limit=100000):
    # No need to expand the final result. Keep the actual length, even for
    # trailing zero differences, since a further power depends on it.
    if not bases:
        return sum(delta)
    for b in bases[:-1]:
        if len(delta) >= limit.bit_length() or b**len(delta) > limit:
            raise OverflowError("Unknown: intermediate profile exceeds limit")
        delta = combine(None, delta, (0,)*b)
    return weighted(delta, bases[-1])


def witness(delta, limit=100000):
    """Return a tower with negative cost difference, or None for safe replacement."""
    last = next((a for a in reversed(delta) if a), 0)
    if not last:
        return None
    if last < 0:
        return (max(2, 1+sum(a for a in delta if a > 0)),)
    for bases in towers(cutoff(delta)):
        if difference(delta, bases, limit) < 0:
            return bases
    return None


def expand(w, m, b):
    assert len(w) == b**m
    return tuple(sum(w[::b**(m-i)]) for i in range(m))


def check_slices():
    count = 0
    for m, b in product(range(1, 7), (1, 2, 3)):
        # Non-geometric weights test the stronger linear identity.
        w = tuple(1 + (37*i + i*i) % 101 for i in range(b**m))
        pulled = expand(w, m, b)
        for n, d in product(range(1, m+1), repeat=2):
            for a in range(m-d*n+1):
                stride = b**(m-a-d*n)
                blocks = (w[k*b**(m-a):(k+1)*b**(m-a):stride] for k in range(b**a))
                parts = [expand(block, n, b**d) for block in blocks]
                assert pulled[a:a+d*n:d] == tuple(map(sum, zip(*parts)))
                count += 1
    print("padded slices", count)


def check_growth():
    # Check the bound at several depths against actual pullbacks, and the
    # dual cost calculation against forward composition on each unit vector.
    for bases in [(2,), (3,), (2, 2), (2, 3), (3, 2), (2, 2, 2)]:
        lengths = [2]
        for b in bases:
            lengths.append(b**lengths[-1])
        w = (1,)*lengths[-1]
        q = 1
        for m, b in reversed(list(zip(lengths, bases))):
            w = expand(w, m, b)
            q = sum(q**(b*j) for j in range(b))
            assert all(y >= q*x for x, y in zip(w, w[1:]))
        assert w == tuple(difference(d, bases) for d in ((1, 0), (0, 1)))
        assert bases in set(towers(q+1)) and bases not in set(towers(q))


def realize(delta):
    # On a representation t of one, P and Q add 14 leaves and cost 12 or 13.
    def slot(x, side):
        t = I
        for _ in range(abs(x)):
            if (x > 0) == side:
                t = (TWO, I), (I, t)
            else:
                t = app(B, I, app(B, I, t))
        return t

    for side in (False, True):
        t = slot(delta[-1], side)
        for x in reversed(delta[:-1]):
            t = app(PLUS, slot(x, side), t)
        yield t


def check_pair(delta):
    x, y = realize(delta)
    assert size(x) == size(y)
    g, h = tuple(stream(x)), tuple(stream(y))
    assert len(g) == len(h) == len(delta)
    assert tuple(b-a for a, b in zip(g, h)) == delta
    return g, h


def example():
    # Two compact terms. Nine nested identities each apply once.
    j = I
    for _ in range(8):
        j = I, j
    x = app(PLUS, j, app(PLUS, ((TWO, TWO), I), app(B, I, app(B, I, I))))
    y = app(PLUS, ((TWO, (TWO, TWO)), I),
            app(PLUS, (numeral(3), (I, I)), (I, (I, (TWO, I)))))
    rows = []
    for t in x, y:
        assert size(t) == 89
        costs = []
        for bases, n in [((), 3), ((2,), 8), ((2, 2), 256), ((2, 3), 6561)]:
            g = tuple(stream(app(t, *map(numeral, bases)), 100000))
            assert len(g) == n
            costs.append(sum(g))
        rows.append(costs)
    assert rows == [[96, 238, 4896, 66126], [260, 391, 4920, 65975]]
    delta = tuple(b-a for a, b in zip(stream(x), stream(y)))
    assert delta == (177, -14, 1) and cutoff(delta) == 14
    tests = list(towers(14))
    assert len(tests) == 15
    assert [t for t in tests if difference(delta, t) < 0] == [(2, 3)]
    assert witness(delta) == (2, 3)
    print("two threes", rows, "tests", tests)


def safe_example():
    x = NEXT, app(PLUS, (I, I), I)
    y = app(B, I, app(B, numeral(3), I))
    assert size(x) == size(y) == 27
    g, h = tuple(stream(x)), tuple(stream(y))
    assert g == (5, 17, 2) and h == (17, 7, 4) and not covers(g, h)
    delta = tuple(b-a for a, b in zip(g, h))
    assert cutoff(delta) == 5 and witness(delta) is None
    assert list(towers(5)) == [(), (2,), (3,), (4,)]
    for bases, expected in [((), (24, 28)), ((2,), (96, 96)), ((3,), (230, 230)),
                            ((4,), (462, 466)), ((2, 2), (3272, 3284))]:
        assert tuple(sum(stream(app(t, *map(numeral, bases)))) for t in (x, y)) == expected
        assert difference(delta, bases) == expected[1]-expected[0]


def audit():
    check_slices()
    check_growth()
    safe_example()
    example()
    g, h = check_pair((7, -5, 1))
    assert not covers(g, h) and witness((7, -5, 1)) is None
    assert witness((10, -6, 1)) == (2, 2)
    assert witness((0, 0)) is None and witness((1, -1)) == (2,)
    assert witness((0, 0, 1, -1, 0)) == (2,)
    assert difference((1, -1, 0), (2, 2)) == -16
    try:
        difference((1, -1, 0), (2, 2), 7)
    except OverflowError:
        pass
    else:
        raise AssertionError("A resource limit must not certify dominance")
    for t in (2, 3, 4, 10, 100):
        k = 1+t*t
        delta = k*k+1, -2*k, 1
        assert difference(delta, (2, t)) == k*k+1-k*(1+t**4) < 0
    for delta in product((-1, 0, 1), repeat=4):
        check_pair(delta)

    pairs = old = safe = 0
    for row in small(32):
        for g, h in permutations(row[3], 2):
            delta = tuple(b-a for a, b in zip(g, h))
            t = witness(delta)
            if t is not None:
                assert difference(delta, t) < 0
            if covers(g, h):
                old += 1
                assert t is None
            safe += t is None
            pairs += 1
    assert (pairs, old, safe) == (54336, 19515, 19544)
    print("ordered pairs, previous certificates, exact certificates", pairs, old, safe)


if __name__ == "__main__":
    audit()
