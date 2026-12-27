"""Present a finite closure operator by two families of closed SK terms.

The same program must work on both families. Answers are literal normal
forms on the corresponding carrier. See closure_presentations.md for why
no program can produce a missing label, independently of search limits.
"""
import argparse
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb, prod
from pathlib import Path

from book_replay import I, K, R, S, app, cell, parse
from clock_bit import abstract, leaves
from sk_engine import reduce_both


def subsets(items):
    items = tuple(items)
    return tuple(frozenset(row) for n in range(len(items) + 1)
                 for row in combinations(items, n))


def intersection_closed(family):
    return all(a & b in family for a, b in combinations(family, 2))


def systems(q):
    """All intersection-closed families, including the ground set."""
    *proper, whole = subsets(range(q))
    for part in subsets(proper):
        if intersection_closed(part):
            yield part | {whole}


def generated(labels, op, seeds=()):
    """All subsets closed under a supplied binary table and containing the seeds."""
    return frozenset(g for g in subsets(labels) if g.issuperset(seeds)
                     and all(op[x][y] in g for x, y in product(g, repeat=2)))


def irreducibles(family, ground):
    """Closed sets maximal among those omitting some label."""
    proper = family - {ground}
    result = []
    for g in sorted(proper, key=lambda row: (len(row), sorted(row))):
        if any(not any(g < h and x not in h for h in proper) for x in ground - g):
            result.append(g)
    return tuple(result)


def onto(n, k):
    """Number of length-n input tuples of support exactly a given k-set."""
    return sum((-1)**(k - i) * comb(k, i) * i**n for i in range(k + 1))


@cache
def selector(width, i):
    names = tuple(f"arg{j}" for j in range(width))
    return abstract(names, names[i])


def marker(index, side):
    """Opaque identities with different syntax, each of the form S K b."""
    b = (S, K)[side]
    for _ in range(index + 1):
        b = K, b
    return R, b


def bundle(fields):
    """Right-nested pairs, with a bare last field and K for the empty case."""
    if not fields:
        return K
    out = fields[-1]
    for t in reversed(fields[:-1]):
        out = cell(t, out)
    return out


def field(x, arity, i):
    assert 0 <= i < arity
    out = x, R
    for _ in range(i):
        out = out, R
    return out if i + 1 == arity else (out, K)


class Presentation:
    def __init__(self, q, family):
        self.labels = tuple(range(q))
        ground = frozenset(self.labels)
        if q < 1 or ground not in family or any(not g <= ground for g in family):
            raise ValueError("expected a nonempty finite ground set and a family including it")
        self.closed = frozenset(family)
        if not intersection_closed(self.closed):
            raise ValueError("expected a family closed under intersection")
        self.cuts = irreducibles(self.closed, ground)
        self.needs = tuple(tuple(i for i, g in enumerate(self.cuts) if a not in g)
                           for a in self.labels)
        self.closure = {s: frozenset.intersection(*(g for g in self.closed if s <= g))
                        for s in subsets(self.labels)}
        self.worlds = tuple(tuple(self.pack(a, [marker(j, w) for j in self.needs[a]])
                                  for a in self.labels) for w in (0, 1))

    def pack(self, a, fields):
        assert len(fields) == len(self.needs[a])
        return cell(selector(len(self.labels), a), bundle(fields))

    def missing(self, inputs, target):
        """Return one absent marker's closed set, or None when reachable."""
        return next((self.cuts[j] for j in self.needs[target]
                     if all(j not in self.needs[x] for x in inputs)), None)

    def body(self, variables, labels, target):
        fields = []
        for j in self.needs[target]:
            for x, a in zip(variables, labels, strict=True):
                indices = self.needs[a]
                if j in indices:
                    fields.append(field(x, len(indices), indices.index(j)))
                    break
            else:
                raise ValueError("missing marker", self.cuts[j], labels, target)
        return self.pack(target, fields)

    def witness(self, labels, target):
        """A term required to work for this tuple on both carriers."""
        names = tuple(f"x{i}" for i in range(len(labels)))
        return abstract(names, self.body(names, labels, target))

    def compile(self, n, table):
        """Case analysis by the label reader. No presentation identifier is supplied."""
        names = tuple(f"x{i}" for i in range(n))

        def visit(prefix):
            if len(prefix) == n:
                return self.body(names, prefix, table[prefix])
            return app(names[len(prefix)], K,
                       *(visit(prefix + (a,)) for a in self.labels))

        return abstract(names, visit(()))

    def capacity(self, n):
        return prod(len(allowed)**onto(n, len(s)) for s, allowed in self.closure.items())

    def operations(self, n):
        """Enumerate only tables allowed by the available inputs on every row."""
        inputs = tuple(product(self.labels, repeat=n))
        for values in product(*(sorted(self.closure[frozenset(r)]) for r in inputs)):
            yield dict(zip(inputs, values, strict=True))

    def check_term(self, term, inputs, goal, budget=10000):
        steps = []
        for world in self.worlds:
            tree = app(term, *(world[i] for i in inputs))
            end, used = reduce_both(tree, budget)
            assert end == world[goal], (inputs, goal, used)
            steps.append(used)
        return steps

    def check_table(self, n, table):
        term = self.compile(n, table)
        costs = [step for row in product(self.labels, repeat=n)
                 for step in self.check_term(term, row, table[row])]
        return leaves(term), min(costs), max(costs)

    def audit(self, replay=False):
        """Cross-check direct intersection with independent marker accounting."""
        stats = Counter()
        # Each selected cut must be indispensable. An omitted cut must be
        # recoverable as an intersection of the selected ones.
        ground = frozenset(self.labels)
        for g in self.closed:
            above = [h for h in self.cuts if g < h]
            assert (ground.intersection(*above) != g) == (g in self.cuts)
        for support, expected in self.closure.items():
            row = tuple(sorted(support))
            for target in self.labels:
                missing = self.missing(row, target)
                assert (missing is None) == (target in expected)
                if missing is not None:
                    assert support <= missing and target not in missing and missing in self.closed
                    stats["excluded"] += 1
                    continue
                stats["reachable"] += 1
                if replay:
                    term = self.witness(row, target)
                    costs = self.check_term(term, row, target)
                    stats["applications"] += 2
                    stats["contractions"] += sum(costs)
                    stats["peak steps"] = max(stats["peak steps"], *costs)
        for n in (0, 1, 2):
            direct = prod(len(self.closure[frozenset(row)])
                          for row in product(self.labels, repeat=n))
            assert direct == self.capacity(n)
        if replay:
            self.check_encoding()
        return stats

    def check_encoding(self):
        # No identities of the form R (K^j S) are built into the bare skeleton.
        slots = tuple(marker(i, 0) for i in range(len(self.cuts)))

        def descendants(t):
            yield t
            if isinstance(t, tuple):
                yield from descendants(t[0])
                yield from descendants(t[1])

        for side, world in enumerate(self.worlds):
            assert len(set(world)) == len(self.labels)
            for a, t in enumerate(world):
                assert reduce_both(t, 0) == (t, 0)
                labels = tuple(f"fresh{i}" for i in self.labels)
                assert reduce_both(app(t, K, *labels))[0] == labels[a]
                found = Counter(v for v in descendants(t) if v in slots)
                assert found == (Counter(slots[i] for i in self.needs[a]) if side == 0 else {})
                for i, tag in enumerate(self.needs[a]):
                    assert reduce_both(field(t, len(self.needs[a]), i))[0] == marker(tag, side)


def textbook(p, op):
    """Parse the displayed terms, then compare them with the table found by search."""
    book = Path(__file__).resolve().parents[1] / "book"
    blocks = [(book / lang / "generating-objects.md").read_text(encoding="utf-8")
              .split("```text\n", 1)[1].split("\n```", 1)[0] for lang in ("zh", "en")]
    assert blocks[0] == blocks[1]
    rows = [line.split(" := ") for line in blocks[0].splitlines()]
    assert [name for name, _ in rows] == [
        "I", "R", "C[p,q]", "a v", "b v", "c v", "Mix x y", "Choose m x y"]
    i, r, pair, *objects, mix, choose = [parse(body) for _, body in rows]
    assert (i, r, pair) == (I, R, cell("p", "q"))
    for body, values in zip(objects, zip(*p.worlds), strict=True):
        for v, answer in zip((S, K), values, strict=True):
            assert reduce_both((abstract("v", body), v))[0] == answer
    combine = abstract("xy", mix)
    assert leaves(combine) == 61 and p.check_term(combine, (0, 1), 2) == [60, 60]
    join = abstract("mxy", choose), combine
    costs = [steps for x, y in product(p.labels, repeat=2)
             for steps in p.check_term(join, (x, y), op[x][y])]
    assert (leaves(join), min(costs), max(costs)) == (170, 43, 146)
    print("textbook join", leaves(join), min(costs), max(costs))


def implication():
    a, b, c = range(3)
    family = frozenset(g for g in subsets(range(3)) if not ({a, b} <= g and c not in g))
    p = Presentation(3, family)
    assert p.capacity(0) == 0 and p.capacity(1) == 1 and p.capacity(2) == 144
    assert p.cuts == tuple(map(frozenset, [{a}, {b}, {a, c}, {b, c}]))
    print("needs for a,b,c", p.needs)
    stats = p.audit(True)
    print("one implication", stats)
    counts = Counter()
    answers = []
    for table in p.operations(2):
        # Test all 144 SK implementations before filtering by the laws.
        size, low, high = p.check_table(2, table)
        counts["joint"] += 1
        assert all(table[x, x] == x for x in p.labels)
        if any(table[x, y] != table[y, x] for x, y in table):
            continue
        counts["commutative"] += 1
        if any(table[table[x, y], z] != table[x, table[y, z]]
               for x, y, z in product(p.labels, repeat=3)):
            continue
        counts["both laws"] += 1
        op = [[table[x, y] for y in p.labels] for x in p.labels]
        if generated(p.labels, op) == family:
            counts["same closure"] += 1
            answers.append((op, size, low, high))
    assert counts == {"joint": 144, "commutative": 12, "both laws": 7, "same closure": 1}
    assert answers == [([[a, c, c], [c, b, c], [c, c, c]], 597, 105, 115)]
    print(counts, answers)
    textbook(p, answers[0][0])
    for x in (a, b):
        try:
            p.witness((x,), c)
        except ValueError as exc:
            assert exc.args[1] == {x}
        else:
            raise AssertionError("expected an impossibility certificate")
    return p


def census(q, replay):
    total = Counter()
    by_cuts = Counter()
    for family in systems(q):
        p = Presentation(q, family)
        by_cuts[len(p.cuts)] += 1
        stats = p.audit(replay)
        total["peak steps"] = max(total["peak steps"], stats.pop("peak steps", 0))
        total.update(stats)
    count = sum(by_cuts.values())
    assert count == (0, 2, 7, 61, 2480)[q]
    assert total["reachable"] + total["excluded"] == count * q * 2**q
    if q == 4:
        assert (total["reachable"], total["excluded"]) == (106212, 52508)
        assert tuple(by_cuts[i] for i in range(8)) == (1, 15, 105, 400, 803, 782, 340, 34)
        if replay:
            assert (total["applications"], total["contractions"], total["peak steps"]) == (
                212424, 14880560, 287)
    print("size, systems, by cuts", q, count, sorted(by_cuts.items()))
    print(total)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="also replay all four-label witnesses")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Enable assertions")
    implication()
    for m in range(1, 5):
        census(m, args.all or m < 4)
