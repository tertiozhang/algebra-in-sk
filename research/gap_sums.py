"""Gap-restricted sums, formal pair collisions and their SK witnesses."""
from itertools import combinations
from analyze import fmt
from natural_numbers import I, NEXT, PLUS, app, layers, numeral
from partitions import reduce_both


def prefix(forbidden, n):
    """Positive mex using legal words, with the latest digit in bit zero."""
    if min(forbidden) < 1:
        raise ValueError("positive gaps required")
    blocked = sum(1 << (d-1) for d in forbidden)
    words = [(0, 0)]
    a = [0]  # dummy entry, positions start at one
    rows = []
    for i in range(1, n+1):
        values = {v for _, v in words}
        w = next(j for j in range(a[-1]+1, len(values)+2) if j not in values)
        rows.append((w, sum(v < w for _, v in words), len(words)))
        a.append(w)
        if i < n:
            words = ([(2*b, v) for b, v in words] +
                     [(2*b+1, v+w) for b, v in words if not b & blocked])
    return a, rows


def first_collision(k, forbidden):
    """Bucket pairs by formal coefficients, in order of increasing right end."""
    vectors = [tuple(int(i == j) for j in range(k+1)) for i in range(k+1)]
    buckets = {}
    for j in range(1, 2*k+2):
        if j > k:
            vectors.append(tuple(map(int.__add__, vectors[j-1], vectors[j-k-1])))
        for i in range(j):
            if j-i in forbidden:
                continue
            key = tuple(map(int.__add__, vectors[i], vectors[j]))
            if key in buckets:
                return buckets[key], (i, j)
            buckets[key] = (i, j)
    return None


def examples():
    for k in (3, 4, 6, 12):
        forbidden = set(range(1, k+1)) - {k-1}
        a, _ = prefix(forbidden, 2*k+3)
        pairs = first_collision(k, forbidden)
        assert pairs == ((k+1, 2*k), (0, 2*k+1))
        yield dict(k=k, weights=a[1:], pairs=[[2+i, 2+j] for i, j in pairs])


def terms():
    return dict(add=fmt(PLUS).upper(), one=fmt(I).upper(), next=fmt(NEXT).upper(),
                cases=list(examples()))


def both(x, y, z):
    return app(PLUS, z, app(PLUS, y, x)), app(PLUS, app(PLUS, z, y), x)


def replay():
    for t in both("p", "q", "r"):
        want = app("r", "f", app("q", "f", app("p", "f", "u")))
        got, steps = reduce_both(app(t, "f", "u"), 500)
        assert got == want
        print("symbolic", steps)
    for row in examples():
        k = row["k"]
        a = [0] + row["weights"]
        x, y, z = (a[2+i*k] for i in range(3))
        assert a[k+3] == y+x and a[2*k+3] == z+y
        for term, pair in zip(both(*map(numeral, (x, y, z))), row["pairs"]):
            got, steps = reduce_both(app(term, "f", "x"), 5000)
            assert got == layers(sum(a[j] for j in pair)) == layers(x+y+z)
            print(k, pair, x+y+z, steps)


def check_counts():
    # Independent exhaustive subset sums, including the empty representation.
    tests = 0
    for size in range(1, 6):
        for ds in combinations(range(1, 6), size):
            a, rows = prefix(set(ds), 12)
            for n, (w, below, total) in enumerate(rows, 1):
                sums = [sum(a[j] for j in pick)
                        for r in range(n) for pick in combinations(range(1, n), r)
                        if all(j-i not in ds for i, j in combinations(pick, 2))]
                assert set(range(w)) <= set(sums) and w not in sums
                assert (sum(v < w for v in sums), len(sums)) == (below, total)
                if n > max(ds)+1:
                    assert w >= a[n-1] + a[n-1-max(ds)]
                if len(ds) == max(ds):
                    assert total == below == w
                tests += 1
    print("independent counts", tests)
    a, _ = prefix({1, 5}, 8)
    assert a[8] == 21 > a[7]+a[2] == 16
    for k in range(2, 41):
        full = set(range(1, k+1))
        assert first_collision(k, full) is None
        assert first_collision(k, full-{k-1}) == ((k+1, 2*k), (0, 2*k+1))
    a, rows = prefix(set(range(1, 13))-{11}, 60)
    assert all(a[j+1] == a[j]+a[j-12] for j in range(14, 60))
    for j in (27, 40, 50, 60):
        print(j, *rows[j-1])
    assert rows[-1] == (17457, 28584, 29440)
    # Two separated copies can be switched independently.
    pairs = [[(t, t+25), (t+13, t+24)] for t in (2, 40)]
    while len(a) <= 65:
        a.append(a[-1]+a[-13])
    choices = {left+right for left in pairs[0] for right in pairs[1]}
    assert len(choices) == 4
    assert all(j-i == 11 or j-i > 12 for p in choices for i, j in combinations(p, 2))
    assert len({sum(a[i] for i in p) for p in choices}) == 1
    print("four sums", sum(a[i] for i in min(choices)))


if __name__ == "__main__":
    replay()
    check_counts()
