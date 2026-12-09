"""Test the unordered product law without assuming maps are invertible."""
from collections import Counter, deque
from itertools import product

from clock_bit import F, T, NOT, abstract, app, leaves
from first_last import PAIR, normalize
from square import compose, rectangle


def allowed(t, f):
    return all(f[z] in (t[f[x]][f[y]], t[f[y]][f[x]])
               for x, row in enumerate(t) for y, z in enumerate(row))


def search(t):
    # Check a constraint as soon as all three images have been assigned.
    n = len(t)
    checks = [[] for _ in t]
    for x, row in enumerate(t):
        for y, z in enumerate(row):
            checks[max(x, y, z)].append((x, y, z))
    f = [None] * n

    def fill(i):
        if i == n:
            yield tuple(f)
            return
        for v in range(n):
            f[i] = v
            if all(f[z] in (t[f[x]][f[y]], t[f[y]][f[x]])
                   for x, y, z in checks[i]):
                yield from fill(i + 1)

    yield from fill(0)


def separated(m, n, reverse):
    points = list(product(range(m), range(n)))
    for left in product(range(m), repeat=n if reverse else m):
        for right in product(range(n), repeat=m if reverse else n):
            yield tuple(left[b if reverse else a] * n + right[a if reverse else b]
                        for a, b in points)


def check(m, n):
    t = rectangle(m, n)
    found = set(search(t))
    if m * n <= 6:
        assert found == {f for f in product(range(m*n), repeat=m*n) if allowed(t, f)}
    same = set(separated(m, n, False))
    opposite = set(separated(m, n, True))
    assert found == same | opposite
    assert same & opposite == {(v,) * (m*n) for v in range(m*n)}
    assert len(found) == m**m * n**n + m**n * n**m - m*n
    print((m, n), "same, opposite, union:", len(same), len(opposite), len(found),
          "by image size:", sorted(Counter(len(set(f)) for f in found).items()))
    return found


def shortest(generators):
    identity = tuple(range(len(next(iter(generators.values())))))
    words = {identity: ""}
    queue = deque([identity])
    while queue:
        f = queue.popleft()
        for letter, g in generators.items():
            h = compose(g, f)
            if h not in words:
                words[h] = words[f] + letter
                queue.append(h)
    return words


def check_generators(found):
    # The two permutations are certificates from square.py. Try every extra map.
    base = {"r": (1, 3, 0, 2), "s": (0, 2, 1, 3)}
    assert len(shortest(base)) == 8
    winners = {e for e in found if set(shortest(dict(base, e=e))) == found}
    assert winners == {e for e in found if len(set(e)) == 2}
    words = shortest(dict(base, e=(0, 1, 0, 1)))
    assert set(words) == found
    print("successful third generators:", len(winners),
          "shortest lengths:", sorted(Counter(map(len, words.values())).items()))
    return words


def check_sk(words):
    a, b = ("p", T), ("p", F)
    programs = {letter: abstract("p", app(PAIR, x, y))
                for letter, x, y in [("r", b, (NOT, a)), ("s", b, a), ("e", F, b)]}
    assert all(leaves(p) > 0 for p in programs.values())
    points = [normalize(app(PAIR, u, v)) for u, v in product((F, T), repeat=2)]
    assert len(set(points)) == 4
    for f, word in words.items():
        for term, target in zip(points, f):
            for letter in word:
                term = app(programs[letter], term)
            assert normalize(term) == points[target]
    print("pure SK composite checks:", len(points) * len(words))


if __name__ == "__main__":
    for dims in [(1, 1), (1, 3), (2, 2), (2, 3), (3, 3)]:
        found = check(*dims)
        if dims == (2, 2):
            check_sk(check_generators(found))
