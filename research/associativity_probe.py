"""Recognize associative square rules with an SK stack and recover word equality."""
from itertools import product

from analyze import fmt, next_sk
from check_synthesis import upper
from transfer.terms import step
from clock_bit import I, K, S, abstract, app, leaves
from free_products import INV, classify, inverse, reduced
from observable_states import normalize, selector
from quadratic_words import ADD, LETTERS, reduce_free, word, words
from stream_equality import cell


YES, NO = K, (S, K)
# A bare capital A and pure B/b powers pass. A star denotes a rejecting head.
LABELS = ("", "A", "B", "b", "A*", "B*", "a*", "b*")
TAG = {s: selector(len(LABELS), i) for i, s in enumerate(LABELS)}
EMPTY = cell(TAG[""], I)
POP = (K, I)


def next_label(c, old):
    if c == "A" and not old:
        return c
    if c in "Bb" and old in ("", c):
        return c
    return c + "*"


def make_step(c):
    # The handler receives the old tag and tail once. A push reconstructs
    # the old node from those fields, without re-running the input word.
    branches = []
    for old in LABELS:
        if old.startswith(c.swapcase()):
            branches.append(POP)
        else:
            new = TAG[next_label(c, old)]
            branches.append(abstract("dt", cell(new, cell("d", "t"))))
    handler = abstract("d", app("d", *branches, "d"))
    return abstract("p", ("p", handler))


STEPS = {c: make_step(c) for c in LETTERS}
RUN = abstract("w", app("w", *STEPS.values(), EMPTY))
READ = abstract("p", app("p", K, *(YES if "*" not in s else NO for s in LABELS)))
JUDGE = abstract("w", (READ, (RUN, "w")))
# Both equality tests receive the judge as a parameter and cannot read the stack.
BOTH = abstract("jd", app("j", "d", ("j", app(ADD, word("A"), "d")), NO))
ONCE = abstract("jd", ("j", app(ADD, "d", app(ADD, "d", word("A")))))
DIFF = abstract("uv", app(ADD, (INV, "u"), "v"))
EQUAL = abstract("uv", app(ONCE, JUDGE, app(DIFF, "u", "v")))
TWICE = abstract("uv", app(BOTH, JUDGE, app(DIFF, "u", "v")))
IS_EMPTY = abstract("p", app("p", K, YES, *([NO] * 7)))
DIRECT = abstract("uv", (IS_EMPTY, (RUN, app(DIFF, "u", "v"))))


def stack(s):
    t = EMPTY
    label = ""
    for c in reversed(s):
        label = next_label(c, label)
        t = cell(TAG[label], t)
    return t


def measure(t, goal):
    other = upper(t)
    for n in range(12000):
        u, v = next(next_sk(t), None), step(other)
        assert (u is None) == (v is None)
        if u is None:
            assert t == goal and other == upper(goal)
            return n
        t, other = u, v
    raise RuntimeError("unknown beyond reduction budget")


def check_pair(u, v):
    d = inverse(u) + v
    goal = YES if reduce_free(u) == reduce_free(v) else NO
    assert classify(d+d+"A") == (goal == YES)
    a, b = word(u), word(v)
    return tuple(measure(app(op, a, b), goal) for op in (EQUAL, TWICE, DIRECT))


def search():
    # A template is a concatenation of constants, d and D = inverse(d).
    # Stop testing a candidate as soon as one counterexample excludes it.
    pool = list(reduced(5))
    for n in range(4):
        candidates = ["".join(t) for t in product("dD" + LETTERS, repeat=n)]
        for d in pool:
            candidates = [p for p in candidates if classify(instantiate(p, d)) == (not d)]
            if not candidates:
                break
        if candidates:
            return n, candidates
    raise AssertionError("no candidate in budget")


def instantiate(pattern, d):
    return "".join(d if c == "d" else inverse(d) if c == "D" else c for c in pattern)


def symbolic():
    for label, tag in TAG.items():
        node = cell(tag, "t")
        assert normalize((READ, node)) == (NO if "*" in label else YES)
        for c, op in STEPS.items():
            expected = "t" if label.startswith(c.swapcase()) else cell(TAG[next_label(c, label)], node)
            assert normalize((op, node), limit=1000) == expected
    for s in words(4):
        assert normalize((RUN, word(s)), limit=12000) == stack(reduce_free(s))
        assert normalize((JUDGE, word(s)), limit=12000) == (YES if classify(s) else NO)


def build():
    pool = words(2) + ["ABb", "AaB", "ABa", "bAA"]
    costs = []
    for u in pool:
        row = []
        for v in pool:
            d = inverse(u) + v
            q = reduce_free(d+d+"A")
            assert normalize((RUN, word(d+d+"A")), limit=12000) == stack(q)
            row.append("/".join(map(str, (reduce_free(d), q, *check_pair(u, v)))))
        costs.append(",".join(row))
    ops = dict(Judge=JUDGE, Once=EQUAL, Adaptive=TWICE, Direct=DIRECT)
    return dict(words=pool, costs=costs, terms={k: fmt(t).upper() for k, t in ops.items()},
                sizes={k: leaves(t) for k, t in ops.items()})


def audit():
    n, hits = search()
    assert n == 3 and hits == ["ddA", "dAd", "DDA", "DAD", "Add", "ADD"]
    print("Shortest templates, D means inverse(d):", hits)
    symbolic()
    ball = list(reduced(4))
    assert len(ball) == 2 * 3**4 - 1
    for u, v in product(ball, repeat=2):
        if u != v:
            p = inverse(u)
            if classify(p+v):
                p = "A" + p
            assert classify(p+u) and not classify(p+v)
    print(len(ball), "distinct stack states, all ordered unequal pairs separated")
    data = build()
    costs = [tuple(map(int, item.split("/")[2:])) for row in data["costs"] for item in row.split(",")]
    totals = tuple(map(sum, zip(*costs)))
    assert totals == (554469, 332769, 249468)
    assert sum(x < y for x, y, z in costs) == 150
    assert all(x != y and z < min(x, y) for x, y, z in costs)
    print(data["sizes"], len(costs), "pairs, total steps", totals)


if __name__ == "__main__":
    audit()
