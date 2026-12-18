"""Can a single four-state SK counter separate prime support partners?"""
from itertools import combinations, product
from math import gcd, prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import I, K, app
from number_remainder import wrap
from prime_partners import OBSERVED, compare, record
from prime_readings import factors
from prime_staircase import compile_row
from sk_engine import reduce_both

GROUPS = {**OBSERVED, 1051649: (1051649, 1077940224)}
WEIGHTS = {2: 2, 11: 0}


def gaps(groups):
    rows = []
    for p, n in compare(groups)[0]:
        x, y = record(p), record(n)
        rows.append({q: y[q]-e for q, e in x.items() if y[q] != e})
    return rows


def total(row, weights):
    return sum(weights.get(p, 1)*e for p, e in row.items())


def edits(rows, budget):
    """Exceptions to a default step of 1. A missing column cannot help."""
    columns = sorted(set().union(*rows))
    for k in range(budget+1):
        answers = []
        for names in combinations(columns, k):
            for choices in product((0, 2, 3), repeat=k):
                rule = dict(zip(names, choices))
                if all(total(row, rule) % 4 for row in rows):
                    answers.append(rule)
        if answers:
            return answers
    return []


def lower_bound():
    """After the common 5, rename the current state 0. Allow arbitrary maps."""
    maps = list(product(range(3), repeat=3))
    remaining = list(product(maps, repeat=2))

    def run(actions, word):
        state = 0
        for letter in word:
            state = actions[letter == "B"][state]
        return state

    yes = ("AB", "BA")
    for n, word in ((5, "AB"), (5, "BA"), (9, "ABB"), (15, "AAABA"), (80, "ABBAABBA")):
        assert n*(n+1) == 5 * 2**word.count("A") * 3**word.count("B")
    counts = [len(remaining)]
    for word in ("ABB", "AAABA", "ABBAABBA"):
        remaining = [m for m in remaining if run(m, word) not in {run(m, w) for w in yes}]
        counts.append(len(remaining))
    assert counts == [729, 210, 54, 0]
    return counts


def large_pair():
    t = 2**37 + 1
    p = t*(t+1)-1
    n = t*p - 1
    # The order of 3 modulo p is exactly p-1. All factors are small.
    parts = {2: 37, 5: 2, 35573: 1, 154543: 1}
    assert prod(q**e for q, e in parts.items()) == p-1
    assert pow(3, p-1, p) == 1
    for q in parts:
        assert list(factors(q)) == [(q, 1)]
        assert gcd(pow(3, (p-1)//q, p)-1, p) == 1
    assert n == (t-1)*(t+1)**2
    delta = {2: 38, 17: 1, 241: 1, 433: 1, 38737: 1}
    assert all(list(factors(q)) == [(q, 1)] for q in delta)
    assert all((p+1) % q == 0 for q in delta)
    assert n*(n+1) == p*(p+1)*prod(q**e for q, e in delta.items())
    assert total(delta, {}) == 42 and total(delta, WEIGHTS) == 80
    return p, n, delta

WHEEL = tuple(wrap(3-r, I) for r in range(4))
ACTIONS = (I, abstract("x", ("x", WHEEL[0])), abstract("x", app("x", WHEEL[0], WHEEL[0])))


def encoded(r):
    return [p for p in sorted(r) for _ in range(r[p])]


def consume(word):
    t = WHEEL[0]
    for p in word:
        t = (ACTIONS[WEIGHTS.get(p, 1)], t)
    return t


def reader(residues):
    return compile_row([K if r in residues else (K, I) for r in reversed(range(4))])


def check_sk():
    for i, action in enumerate(ACTIONS):
        for r, state in enumerate(WHEEL):
            assert reduce_both((action, state))[0] == WHEEL[(r+i) % 4]
    calls = steps = 0
    for p, group in GROUPS.items():
        targets = {p, 2} if p == 3 else {p}
        read = reader({total(record(n), WEIGHTS) % 4 for n in targets})
        for n in group:
            word = encoded(record(n))
            for order in (word, word[::-1]):
                outcome, cost = reduce_both(app(read, consume(order), "yes", "no"))
                assert outcome == ("yes" if n in targets else "no")
                calls += 1
                steps += cost
    p, n, delta = large_pair()
    base = dict(factors(p+1))
    base[p] = 1
    other = {q: e + delta.get(q, 0) for q, e in base.items()}
    assert prod(q**e for q, e in other.items()) == n*(n+1)
    left, right = (reduce_both(consume(encoded(v)))[0] for v in (base, other))
    assert left == right and left in WHEEL
    return calls, steps


def build():
    def example(p, n, base, other, label):
        assert prod(q**e for q, e in base.items()) == p*(p+1)
        assert prod(q**e for q, e in other.items()) == n*(n+1)
        assert base.keys() == other.keys()
        return dict(title=label, names=[str(p), str(n)],
                    words=[list(map(str, encoded(x))) for x in (base, other)])

    pairs = [(5, 80), (11, 242), (5, 15), (17, 288), (65537, 4295098368)]
    examples = [example(p, n, record(p), record(n), f"{p:,} and {n:,}") for p, n in pairs]
    p, n, delta = large_pair()
    base = dict(factors(p+1))
    base[p] = 1
    other = {q: e+delta.get(q, 0) for q, e in base.items()}
    examples.append(example(p, n, base, other, "Counterexample"))
    return dict(examples=examples, actions=[fmt(t).upper() for t in ACTIONS],
                states=[fmt(t).upper() for t in WHEEL])


if __name__ == "__main__":
    print("Three-state pairs remaining", lower_bound())
    rows = gaps(GROUPS)
    assert edits(rows, 2) == [WEIGHTS, {2: 2, 11: 3}]
    assert next(m for m in range(2, 8) if all(total(r, {}) % m for r in rows)) == 7
    p, n, delta = large_pair()
    repaired = edits(rows+[delta], 3)
    assert len(repaired) == 20 and min(map(len, repaired)) == 3
    print("SK decisions and cost, two orders", check_sk())
    print("Collision", p, n, "additional weights", repaired[0])
