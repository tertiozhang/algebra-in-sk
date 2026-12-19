"""All possible top corrections after duplicate divisibility hits are merged."""
from functools import lru_cache
from itertools import combinations, product
from math import comb, lcm, prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import app, numeral
from sk_engine import reduce_both


def layer(n, j):
    for indices in combinations(range(n), j):
        yield sum(1 << i for i in indices)


def edge(n, k):
    return (-1)**k * comb(n-1, k)


def levels(n):
    """Add one face at a time. Its proper subsets are already present."""
    faces = {0, *layer(n, 1)}
    yield faces.copy()
    for j in range(2, n):
        for mask in layer(n, j):
            faces.add(mask)
            yield faces.copy()


def primes():
    known = []
    x = 2
    while True:
        if all(x % d for d in known if d*d <= x):
            known.append(x)
            yield x
        x += 1


def realize(n, faces):
    # Singleton omissions separate the tests even at intermediate levels.
    facets = {f for f in faces if all(f | (1 << i) not in faces
                                      for i in range(n) if not f >> i & 1)}
    if any(not any(f >> i & 1 and not f >> j & 1 for f in facets)
           for i in range(n) for j in range(n) if i != j):
        facets.update(layer(n, 1))
    labels = list(zip(sorted(facets), primes()))
    return tuple(prod(p for f, p in labels if not f >> i & 1) for i in range(n))


def subset_lcms(xs):
    values = [1]
    for x in xs:
        values += [lcm(d, x) for d in values]
    return values


def merged(xs):
    # Incremental union. Discard zero terms, including cancelled intersections.
    terms = {}
    for a in xs:
        old = tuple(terms.items())
        terms[a] = terms.get(a, 0) + 1
        for d, w in old:
            key = lcm(a, d)
            terms[key] = terms.get(key, 0) - w
        terms = {d: w for d, w in terms.items() if w}
    return terms


YES, NO = "k", ("k", (("s", "k"), "k"))
LEAF = abstract("buvz", app("b", ("u", "z"), "z"))
FORK = abstract("ghuvz", app("g", ("h", NO), "u", "v",
                              app("g", ("h", YES), "v", "u", "z")))


def predicate(xs):
    """Compile the test for reaching the final lcm. No sign is supplied."""
    target = lcm(*xs)

    @lru_cache(None)
    def visit(i, d):
        if i == len(xs):
            return YES if d == target else NO
        low, high = visit(i+1, d), visit(i+1, lcm(d, xs[i]))
        return ("k", low) if low == high else abstract("x", app("x", high, low))

    return visit(0, 1)


CASES = ((6, 10, 15), (4, 6, 9), (2, 3, 5), (105, 70, 42, 30),
         (1001, 195, 110, 42))


def terms():
    return dict(leaf=fmt(LEAF).upper(), fork=fmt(FORK).upper(),
                cases=[dict(xs=xs, hit=fmt(predicate(xs)).upper()) for xs in CASES])


def signs(xs):
    hit = predicate(xs)
    for bits in product((False, True), repeat=len(xs)):
        selected = [x for x, b in zip(xs, bits) if b]
        expected = lcm(*selected) == lcm(*xs)
        term = app(hit, *(YES if b else NO for b in bits), "yes", "no")
        assert reduce_both(term, 2000)[0] == ("yes" if expected else "no")
    term = app(numeral(len(xs)), FORK, LEAF, hit, "minus", "plus", "stop")
    word, steps = reduce_both(term, 50000)
    result = []
    while word != "stop":
        sign, word = word
        result.append({"minus": -1, "plus": 1}[sign])
    direct = []
    for bits in product((False, True), repeat=len(xs)):
        if lcm(*(x for x, b in zip(xs, bits) if b)) == lcm(*xs):
            direct.append(1 if sum(bits) % 2 else -1)
    assert result == direct and sum(result) == merged(xs).get(lcm(*xs), 0)
    return result, steps


def all_complexes(n):
    # Independent check. Decide freely only if every predecessor is present.
    masks = [m for j in range(2, n) for m in layer(n, j)]

    def visit(i, faces):
        if i == len(masks):
            yield faces
            return
        m = masks[i]
        yield from visit(i+1, faces)
        if all(m ^ (1 << k) in faces for k in range(n) if m >> k & 1):
            yield from visit(i+1, faces | {m})

    yield from visit(0, {0, *layer(n, 1)})


def verify():
    for n in range(2, 9):
        values = set()
        limits = [edge(n, k) for k in range(1, n)]
        for faces in levels(n):
            xs = realize(n, faces)
            assert all(a % b and b % a for a, b in combinations(xs, 2))
            ds = subset_lcms(xs)
            assert {i for i, d in enumerate(ds) if d != ds[-1]} == faces
            weights = merged(xs)
            c = sum((-1)**i.bit_count() for i in faces)
            assert c == weights.get(ds[-1], 0)
            values.add(c)
            if n <= 6:
                for d in set(ds):
                    assert sum(w for v, w in weights.items() if d % v == 0) == int(d > 1)
        assert values == set(range(min(limits), max(limits)+1))
        if n <= 5:
            checked = set()
            for faces in all_complexes(n):
                c = sum((-1)**i.bit_count() for i in faces)
                checked.add(c)
                if abs(c) == max(map(abs, limits)):
                    k = max(map(int.bit_count, faces))
                    assert len(faces) == sum(comb(n, j) for j in range(k+1))
                    xs = realize(n, faces)
                    assert lcm(*xs) == prod(p for _, p in zip(range(comb(n, k)), primes()))
            assert checked == values
        print("rules, interval", n, min(values), max(values))
    for xs in CASES:
        word, steps = signs(xs)
        print(xs, lcm(*xs), sum(word), steps, word)


if __name__ == "__main__":
    verify()
