"""One SK term as a binary right projection and a unary operation on programs."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product

from analyze import fmt
from clock_bit import abstract, app, leaves
from cube_certificate import SHORT
from first_last import normalize
from joint_groups import lower
from paradox import I
from program_group import CUBE, candidates, synthesize


E = abstract("t", ("t", I))


def programs():
    cubes = sorted(map(lower, candidates(CUBE)[0]), key=fmt)
    assert len(cubes) == 10 and all(leaves(c) == 11 for c in cubes)
    classes = defaultdict(list)
    opened = {}
    for c in cubes:
        partial = normalize((c, "f"))
        point = normalize((E, c))
        assert opened.setdefault(partial, point) == point
        assert normalize((partial, "x")) == CUBE[1]
        classes[point].append(c)
    assert len(opened) == len(set(opened.values())) == 3
    mids = sorted(classes, key=lambda t: (-len(classes[t]), leaves(t), fmt(t)))
    assert [len(classes[m]) for m in mids] == [8, 1, 1]
    # The shorter raw witness and the particular atlas iterator agree after one input.
    assert normalize((SHORT, "f")) == normalize((synthesize(CUBE), "f"))
    pool = [I, *mids] + [c for m in mids for c in classes[m]]
    assert len(set(pool)) == 14 and all(normalize(t) == t for t in pool)
    assert all(normalize(app(E, t, "y")) == "y" for t in pool)
    action = [pool.index(normalize((E, t))) for t in pool]
    assert action == [0]*4 + [1]*8 + [2, 3]
    return pool, action


def closed_sets(action):
    # Every orbit reaches 0. Include every intermediate needed by a chosen cube.
    for n in range(1, 4):
        for mids in combinations((1, 2, 3), n):
            available = [j for j in range(4, len(action)) if action[j] in mids]
            for cubes in combinations(available, 4-n):
                yield (0, *mids, *cubes)


def restricted(action, subset):
    return tuple(subset.index(action[i]) for i in subset)


def canonical(p):
    # Independent unary isomorphism check. All bijections preserve right projection.
    return min(tuple(perm.index(p[i]) for i in perm) for perm in permutations(range(len(p))))


def build():
    pool, action = programs()
    examples = [(0, 1, 2, 4, 5), (0, 1, 2, 4, 12)]
    for indices in examples:
        for i, j in product(indices, repeat=2):
            assert normalize(app(E, pool[i], pool[j])) == pool[j]
    maps = [restricted(action, subset) for subset in examples]
    assert [len(set(p)) for p in maps] == [2, 3]
    assert canonical(maps[0]) != canonical(maps[1])
    return dict(term=fmt(E).upper(), maps=maps,
                elements=[fmt(pool[i]).upper() for i in (0, 1, 2, 4, 5, 12)])


def audit():
    pool, action = programs()
    sets = list(closed_sets(action))
    brute = [s for s in combinations(range(len(pool)), 5) if all(action[i] in s for i in s)]
    assert len(sets) == len(set(sets)) == len(brute) == 139 and set(sets) == set(brute)
    counts, codes = Counter(), {}
    for subset in sets:
        p = restricted(action, subset)
        profile = tuple(sorted((p.count(i) for i in range(1, 5) if p[i] == 0), reverse=True))
        counts[profile] += 1
        code = canonical(p)
        assert codes.setdefault(profile, code) == code
    assert len(set(codes.values())) == 4
    assert counts == {(3,): 56, (2, 0): 56, (1, 1): 17, (1, 0, 0): 10}
    print("Closed subsets", len(sets), "extension classes", dict(counts))


if __name__ == "__main__":
    audit()
    print("One argument", build()["maps"], "two arguments always return the second")
