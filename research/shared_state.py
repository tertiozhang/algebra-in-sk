"""Minimize a shared representation, with and without future splices."""
from collections import Counter
from itertools import product

from atlas import programs
from clock_bit import F, T, NOT, abstract, app, leaves
from first_last import PAIR, normalize
from folds import shortest
from merge_cost import gates
from square import rectangle


def labels(sequence):
    seen = {}
    return tuple(seen.setdefault(v, len(seen)) for v in sequence)


def quotient(n, tasks):
    # Two points may be identified exactly when their full rows and columns
    # have identical observations for every requested task.
    observation = tuple(zip(*tasks))
    assert len(observation) == n*n
    rows = [observation[i:i+n] for i in range(0, n*n, n)]
    row, col = labels(rows), labels(zip(*rows))
    return labels(product(row, col))


def refine(table, tasks):
    # Independent check: repeatedly distinguish states by every left/right
    # translation. This route is given no coordinates.
    code = labels(zip(*tasks))
    while True:
        new = labels((code[x], tuple(code[j] for j in table[x]),
                      tuple(code[row[x]] for row in table)) for x in range(len(code)))
        if new == code:
            return code
        code = new


def check_all():
    for n, expected in [(2, {1: 2, 2: 4, 4: 10}),
                        (3, {1: 2, 2: 12, 4: 90, 6: 144, 9: 264})]:
        table, counts = rectangle(n, n), Counter()
        for h in product(range(2), repeat=n*n):
            code = quotient(n, [h])
            assert code == refine(table, [h])
            counts[len(set(code))] += 1
        assert counts == expected
        print(n, "binary observations by minimum composable states:", sorted(counts.items()))


def check_pairs():
    s, t, e, _ = gates(2)
    gates4 = dict(s=s, t=t, e=e, d=(0, 0, 3, 3), h=(0, 1, 1, 2))
    words = shortest(gates4)
    assert len(words) == 144
    # The two-point twist negates the row, and the merge fixes it at 1.
    sk = programs()
    a, b = ("p", T), ("p", F)
    terms = dict(s=sk["swap"][2], t=abstract("p", app(PAIR, (NOT, a), b)),
                 e=abstract("p", app(PAIR, T, b)), d=sk["copy"][2], h=sk["half"][2])
    pts = [normalize(app(PAIR, a, b)) for a, b in product((F, T), repeat=2)]
    assert len(set(pts)) == 4 and all(leaves(t) > 0 for t in terms.values())
    replay = {(letter, p): normalize(app(term, p))
              for letter, term in terms.items() for p in pts}
    for expected, word in words.items():
        for p, y in zip(pts, expected):
            for letter in word:
                p = replay[letter, p]
            assert p == pts[y]
    table = rectangle(2, 2)
    tasks = list(product(range(2), repeat=4))
    counts = Counter()
    for f, g in product(tasks, repeat=2):
        answers = tuple(zip(f, g))
        q = quotient(2, (f, g))
        assert q == refine(table, (f, g))
        valid = [p for p in words if len(set(zip(p, answers))) == len(set(p))]
        best = min(valid, key=lambda p: (len(set(p)), len(words[p])))
        decode = dict(zip(best, answers))
        assert tuple(decode[p] for p in best) == answers
        # The quotient itself must be realizable up to renaming of the codes.
        assert any(labels(p) == q for p in valid)
        counts[len(set(answers)), len(set(best)), len(set(q))] += 1
    assert counts == {(1,1,1): 4, (2,2,2): 24, (2,2,4): 60,
                      (3,3,4): 48, (3,4,4): 96, (4,4,4): 24}
    print("read once, serial encoder, composable:", sorted(counts.items()))


if __name__ == "__main__":
    check_all()
    check_pairs()
