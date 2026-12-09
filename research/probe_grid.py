"""Recover free-group words by associativity queries and splice two answers."""
from functools import cache
from itertools import combinations, product

from analyze import fmt
from associativity_probe import JUDGE, YES, NO, measure
from clock_bit import abstract, app, leaves
from free_products import classify, inverse, reduced
from quadratic_words import ADD, LETTERS, word


# A reader receives only this oracle, with no argument for the hidden word.
ASK = abstract("xpq", (JUDGE, app(ADD, "p", app(ADD, "x", "q"))))


def grid(m, n):
    return ["B"*i + "A" + "B"*j for i in range(m) for j in range(n)]


def row(i):
    return "a" + "b"*i, ""


def col(j):
    return "", "b"*j + "a"


def point(x):
    return "A" + inverse(x), ""


def choose(probes, answers):
    """Use the last remaining answer when all previous queries were negative."""
    assert len(answers) == len(probes)+1
    out = answers[-1]
    for (p, q), yes in reversed(list(zip(probes, answers[:-1]))):
        out = app("o", word(p), word(q), yes, out)
    return out


def readers(m, n):
    cells = grid(m, n)
    rows = [row(i) for i in range(m-1)]
    cols = [col(j) for j in range(n-1)]
    choices = []
    for i in range(m):
        line = cells[i*n:(i+1)*n]
        choices.append(choose([point(x) for x in line[:-1]], list(map(word, line))))
    adaptive = abstract("o", choose(rows, choices))
    left = abstract("o", choose(rows, [word("B"*i+"A") for i in range(m)]))
    right = abstract("o", choose(cols, [word("B"*j) for j in range(n)]))
    splice = abstract("xy", app(ADD, (left, (ASK, "x")), (right, (ASK, "y"))))
    return adaptive, left, right, splice


def observe(t, expected):
    out = "z"
    for c in reversed(expected):
        out = c, out
    return measure(app(t, *LETTERS, "z"), out)


def yes_set(cells, probe):
    p, q = probe
    return frozenset(i for i, x in enumerate(cells) if classify(p+x+q))


def costs(cells, probes):
    """Search distinct answer sets, merging repeats and skipping constant tests."""
    all_ids = frozenset(range(len(cells)))
    tests = set(yes_set(cells, t) for t in probes) - {frozenset(), all_ids}

    @cache
    def depth(ids):
        if len(ids) <= 1:
            return 0
        splits = {ids & t for t in tests} - {frozenset(), ids}
        return 1 + min(max(depth(y), depth(ids-y)) for y in splits)

    for k in range(len(cells)):
        for selected in combinations(tests, k):
            if len({tuple(i in t for t in selected) for i in all_ids}) == len(cells):
                return k, depth(all_ids)
    raise AssertionError("indistinguishable inputs")


def audit():
    for m, n in product(range(1, 4), repeat=2):
        cells = grid(m, n)
        prefix = [row(i) for i in range(m)] + [point(x) for x in cells]
        both = prefix + [col(j) for j in range(n)]
        assert costs(cells, prefix) == (m*n-1, m+n-2)
        assert costs(cells, both) == (m+n-2, m+n-2)
    cells = grid(4, 4)
    p = list(reduced(4))
    masks = {yes_set(cells, t) for t in product(p, repeat=2)}
    basic = [row(i) for i in range(4)] + [col(i) for i in range(4)] + [point(x) for x in cells]
    allowed = {yes_set(cells, t) for t in basic} | {frozenset()}
    assert masks == allowed and len(masks) == 25
    print(len(p)**2, "contexts on the 4 by 4 grid,", len(masks), "distinct answer sets")


def build():
    m = n = 4
    cells = grid(m, n)
    adaptive, left, right, splice = readers(m, n)
    tests = [row(i) for i in range(m)] + [col(j) for j in range(n)] + [point(x) for x in cells]
    answers = []
    for p, q in tests:
        mask = yes_set(cells, (p, q))
        for i, x in enumerate(cells):
            measure(app(ASK, word(x), word(p), word(q)), YES if i in mask else NO)
        answers.append(dict(p=p, q=q, yes=sorted(mask)))
    steps = []
    table = []
    for i, x in enumerate(cells):
        oracle = ASK, word(x)
        steps.append(observe((adaptive, oracle), x))
        observe((left, oracle), "B"*(i//n)+"A")
        observe((right, oracle), "B"*(i%n))
        values = []
        for j, y in enumerate(cells):
            target = i//n*n + j%n
            observe(app(splice, word(x), word(y)), cells[target])
            values.append(target)
        table.append(values)
    ops = dict(Ask=ASK, Adaptive=adaptive, Row=left, Column=right, Splice=splice)
    return dict(words=cells, answers=answers, table=table, steps=steps,
                terms={k: fmt(t).upper() for k, t in ops.items()},
                sizes={k: leaves(t) for k, t in ops.items()})


if __name__ == "__main__":
    audit()
    data = build()
    print(data["sizes"], "adaptive steps", data["steps"])
