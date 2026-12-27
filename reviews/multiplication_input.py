"""How much more can a fixed program tell when it receives multiplication?

Use --discover to repeat the bounded search for three simultaneous questions.
The ordinary run only needs the three witnesses and checks every input.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, product

from group_extensions import CARRIERS, I, K, R, S, app, groups, lower, reduce_sk, show
from clock_bit import abstract, leaves
from sk_engine import reduce_both, try_reduce
from transfer.terms import forms, size

# Each row is fed to the multiplication term, followed by two fresh symbols.
QUESTIONS = (
    (K, K, K, (R, S)),
    ((K, (K, S)), S, K, R, K),
    (S, (S, R), R, R, S, K),
)


def example(answers):
    """Keep the carrier and every product fixed, changing just the multiplier."""
    w = app(S, (K, S), S)
    f, g = app(S, w, (K, K)), app(S, app(S, S, w), K)
    x = K, I
    order = I, x
    assert (K, x) not in order
    for term, result in ((f, x), (g, I)):
        assert any(points == order and op == term for points, op, _, _ in answers)
        assert [reduce_sk(app(term, u, v), replay=True)[0]
                for u, v in product(order, repeat=2)] == [I, x, x, I]
        assert reduce_sk(app(term, (K, x), x, x), replay=True)[0] == result


def questions(width, budget, alphabet):
    if not width:
        yield ()
        return
    for t in alphabet:
        left = budget - size(t)
        if left >= width - 1:
            for suffix in questions(width - 1, left, alphabet):
                yield (t,) + suffix


def answer(mul, question):
    return try_reduce(app(mul, *question, "a", "b"), 128)


def discover(muls):
    """Keep one inexpensive representative per nonconstant response vector."""
    alphabet = tuple(map(lower, forms(3)))
    ops = tuple(map(lower, muls))
    stats = Counter()
    probes = {}
    for width in range(1, 7):
        for row in questions(width, 10, alphabet):
            bits = []
            for mul in ops:
                result = answer(mul, row)
                if result.status == "unknown":
                    stats["unresolved first"] += 1
                    break
                if result.value not in ("a", "b"):
                    stats["other result first"] += 1
                    break
                bits.append(result.value)
            else:
                stats["total selectors"] += 1
                code = "".join(bits)
                if len(set(code)) < 2:
                    continue
                item = (sum(map(size, row)), row)
                if code not in probes or probes[code][0] > item[0]:
                    probes[code] = item
    print("candidate rows, first stopping conditions", sum(stats.values()), stats)
    assert sum(stats.values()) == 395918 and len(probes) == 89
    separating = [combo for combo in combinations(probes, 3)
                  if len(set(zip(*combo))) == 8]
    assert separating
    cost = min(sum(probes[c][0] for c in combo) for combo in separating)
    print(len(probes), "vectors,", len(separating), "separating triples, best observed cost", cost)
    # Every saved question is an actual member of the grammar. Check the
    # responses independently of how ties were resolved during enumeration.
    saved = []
    for row in QUESTIONS:
        assert 1 <= len(row) <= 6 and all(lower(t) in alphabet for t in row)
        assert sum(map(size, row)) <= 10
        saved.append("".join(answer(m, tuple(map(lower, row))).value for m in ops))
    assert frozenset(saved) in {frozenset(t) for t in separating}
    assert cost == sum(size(t) for row in QUESTIONS for t in row) == 24


def build():
    """One closed operator H. H F x y returns an element of the same group."""
    k, i = lower(K), lower(I)

    def read(x):
        return app(x, k, k, i)

    def same(x, y):
        return app(read(x), read(y), app(read(y), (k, i), k))

    def choose(j, other):
        return app("f", *map(lower, QUESTIONS[j]), "e", other)

    body = app(same("x", "e"),
               app(same("y", "e"), "e", choose(0, "y")),
               app(same("y", "e"), choose(1, "x"), choose(2, "x")))
    return abstract("fxy", (abstract("e", body), app("f", "x", "x")))


def classify(answers, muls):
    # The open normal form with one fresh input controls the upper bound.
    code_by_mul = {}
    signature = {}
    for mul in muls:
        assert mul[0][0] == S
        form, _, _ = reduce_sk((mul, "X"), replay=True)
        assert form is not None
        assert reduce_both((lower(mul), "x"))[0] == lower(form)
        bits = []
        for params in QUESTIONS:
            value, count = reduce_both(app(lower(mul), *map(lower, params), "a", "b"), 128)
            assert value in ("a", "b")
            assert step_replay(app(mul, *params, "A", "B"), count) == value.upper()
            bits.append(value)
        code = "".join(bits)
        assert signature.setdefault(code, form) == form
        code_by_mul[mul] = code
    assert len(set(signature.values())) == len(signature) == 8
    identities = defaultdict(set)
    counts = Counter()
    costs = []
    simple = abstract("fx", app("f", (lower(K), "x"), "x", "x"))
    simple_counts = Counter()
    h = build()
    for order, mul, _, _ in answers:
        code = code_by_mul[mul]
        pair = next(c for c in CARRIERS if set(c) == set(order))
        identities[code].add(pair.index(order[0]))
        counts[code] += 1
        operands = tuple(map(lower, order))
        simple_row = tuple(operands.index(reduce_both(app(simple, lower(mul), x))[0])
                           for x in operands)
        simple_counts[code, simple_row] += 1
        table = []
        for x, y in product(operands, repeat=2):
            result, steps = reduce_both(app(h, lower(mul), x, y), 5000)
            table.append("ab"[operands.index(result)])
            costs.append(steps)
        assert "".join(table) == "a" + code
    assert all(len(es) == 1 for es in identities.values())
    assert all(row == ((0, 0) if code == "abb" else (0, 1))
               for code, row in simple_counts)
    assert [counts[c] for c in sorted(counts)] == [12, 4, 6, 6, 8, 12, 6, 8]
    for code in sorted(counts):
        e, = identities[code]
        print(code, "AP"[e], counts[code], show(signature[code]))
    print("binary operator leaves, cells, step range", leaves(h), len(costs), min(costs), max(costs))
    assert (leaves(h), len(costs), min(costs), max(costs)) == (390, 248, 175, 292)


def step_replay(term, steps):
    # Questions can take more than the original group's 32 contractions.
    from transfer.terms import step
    for _ in range(steps):
        term = step(term)
        assert term is not None
    assert step(term) is None
    return term


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--discover", action="store_true")
    options = parser.parse_args()
    cases = groups()
    example(cases)
    operators = list(dict.fromkeys(mul for _, mul, _, _ in cases))
    assert len(operators) == 14
    classify(cases, operators)
    if options.discover:
        discover(operators)
