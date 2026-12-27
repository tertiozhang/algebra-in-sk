"""Test the two-parameter classification directly on finite multiplication tables."""
import argparse
from collections import Counter
from itertools import product, permutations
from math import inf

from action_laws import waiting
from book_replay import BOOK, app
from check_waiting_numbers import check_raw
from sk_engine import reduce_both
from waiting_infinity import P, STILL
from waiting_theories import (Boundary, JOIN, RIGHT, cheapest, classify, difference,
                              extract, multiplicity, refute, shortest, theory)
from waiting_identities import H, ID, leaves, power, rename, render, value, x, y, z
from waiting_basis import counterexample, trees

ASSOC = (((x, y), z), (x, (y, z)))
ERASE = ((x, z), z)
COMMUTE = ((x, z), (z, x))


def models(n):
    """C makes each row a retraction, E makes the rows commute. Test H outright."""
    rows = [[] for _ in range(n)]
    for f in product(range(n), repeat=n):
        fixed = {i for i in range(n) if f[i] == i}
        if set(f) <= fixed:
            for i in fixed:
                rows[i].append(f)

    def extend(table, options):
        if not options:
            if holds(table):
                yield table
            return
        for f in options[0]:
            remaining = [[g for g in slot if all(f[g[i]] == g[f[i]] for i in range(n))]
                         for slot in options[1:]]
            if all(remaining):
                yield from extend(table+(f,), remaining)

    yield from extend((), rows)


def holds(table):
    """Directly test H for a table with idempotent diagonal."""
    for a in table:
        for j, b in enumerate(table):
            for k, c in enumerate(table):
                d, e = table[a[j]], table[a[k]]
                for i in range(len(table)):
                    if d[c[i]] != c[e[b[i]]]:
                        return False
    return True


def copies(table):
    n = len(table)
    for p in permutations(range(n)):
        q = [0]*n
        for i, k in enumerate(p):
            q[k] = i
        yield tuple(tuple(q[table[a][b]] for b in p) for a in p)


def diagonal(n):
    """Independent exhaustive enumeration without the C and E filters."""
    rows = [[r for r in product(range(n), repeat=n) if r[i] == i] for i in range(n)]
    return {t for t in product(*rows) if holds(t)}


def subtable(t, indices):
    assert len(set(indices)) == len(indices)
    return tuple(tuple(indices.index(t[i][j]) for j in indices) for i in indices)


def embeddings(t):
    """Try every possible injective labelling, without referring to the orbit proof."""
    def contains(s):
        for p in permutations(range(len(t)), len(s)):
            if all(t[a][b] == p[s[i][j]] for i, a in enumerate(p)
                   for j, b in enumerate(p)):
                return True
        return False

    sizes = [r for r in range(len(t)) if contains(Boundary(r, False).table())]
    assert sizes == list(range(len(sizes)))
    return Boundary(max(sizes), contains(JOIN.table()))


def closure(t, b, k=3):
    """Generate all k-ary operations from projections in two ways, in lockstep."""
    n = b.limit
    absent = n+int(b.join)
    grid = list(product(range(len(t)), repeat=k))
    maps, keys, todo = {}, {}, []

    def add(f, key):
        if f in maps or key in keys:
            assert maps[f] == key and keys[key] == f
        else:
            keys[key], maps[f] = f, key
            todo.append((f, key))

    for i in range(k):
        add(tuple(a[i] for a in grid), tuple(0 if j == i else absent for j in range(k)))
    processed = []
    while todo:
        current = todo.pop()
        processed.append(current)
        for other in processed:
            for (f, a), (g, c) in ((current, other), (other, current)):
                h = tuple(t[i][j] for i, j in zip(f, g))
                key = tuple(min(da+1 if da < n else da, dc) for da, dc in zip(a, c))
                add(h, key)
    expected = k*absent**(k-1) if n else (2**k-1 if b.join else 1)
    assert len(keys) == len(maps) == expected
    return len(maps)


def census(n):
    actual, orbits, functions = Counter(), Counter(), 0
    seen = set()
    tables = set(models(n))
    for t in tables:
        if t in seen:
            continue
        orbit = set(copies(t))
        assert seen.isdisjoint(orbit)
        seen.update(orbit)
        assert counterexample(H, t) is None
        b = theory(t)
        assert b == embeddings(t)
        chain, join = extract(t)
        assert subtable(t, chain) == Boundary(b.limit, False).table()
        if join:
            assert subtable(t, join) == JOIN.table()
        assert len(b.elements()) <= n
        for rule in (ID, COMMUTE, ASSOC, ERASE, b.law()):
            assert (counterexample(rule, t) is None) == difference(*rule).bound.permits(b)
        functions += closure(t, b)
        actual[b.limit, b.join] += len(orbit)
        orbits[b.limit, b.join] += 1
    assert seen == tables
    assert sum(actual.values()) == len(seen) == (1, 3, 25, 393, 9776)[n-1]
    assert sum(orbits.values()) == (1, 2, 6, 25, 121)[n-1]
    print("size", n, "labelled", len(seen), "orbits", sum(orbits.values()),
          "ternary operations", functions, "orbits by type", sorted(orbits.items()), flush=True)


def partitions(m):
    """Restricted growth words give one spelling per variable renaming."""
    def visit(word, used):
        if len(word) == m:
            yield word
            return
        for i in range(used+1):
            yield from visit(word+str(i), max(used, i+1))
    yield from visit("", 0)


def canonical(eq):
    def key(a, b):
        letters = dict.fromkeys((*leaves(a), *leaves(b)))
        env = {v: str(i) for i, v in enumerate(letters)}
        return render((rename(a, env), rename(b, env)))
    return min(key(*eq), key(*eq[::-1]))


def shortest_check(full):
    # No comb or depth restriction on candidate shapes. Search the full
    # variable partitions through cost five. Above that test equal supports.
    best, count = {}, 0
    for cost in range(8 if full else 5):
        for word in partitions(cost+2):
            for i in range(1, (cost+2)//2+1):
                left, right = word[:i], word[i:]
                if cost > 5 and set(left) != set(right):
                    continue
                for a in trees(left):
                    for b in trees(right):
                        count += 1
                        key = difference(a, b).bound
                        if key.limit == inf:
                            continue
                        opt, laws = best.setdefault(key, (cost, set()))
                        if opt == cost:
                            laws.add(canonical((a, b)))
    for key, (opt, laws) in best.items():
        assert cheapest(key) == opt and len(laws) == multiplicity(key)
        assert laws == {canonical(p) for p in shortest(key)}
    assert len(best) == (10 if full else 7)
    sizes = (1, 1, 3, 14, 89, 737, 7696, 98093, 1490687, 26542518, 545598045)
    for i, size in enumerate(sizes):
        key = Boundary(i, True)
        assert multiplicity(key) == size
        if i <= (6 if full else 3):
            seq = set(shortest(key))
            assert len(seq) == size
            for eq in seq:
                assert classify((eq,)) == key
                assert sum(len(list(leaves(t)))-1 for t in eq) == cheapest(key)
    print("extra law candidates", count, "optima", len(best), flush=True)


def textbook():
    import re
    from book_replay import parse

    def lesson(lang):
        text = (BOOK / lang / "which-laws.md").read_text(encoding="utf-8")
        blocks = [s.split("\n```", 1)[0] for s in text.split("```text\n")[1:]]
        rows = [s.split("|")[2:-1] for s in text.splitlines() if s.startswith("| **")]
        return blocks, rows

    blocks, rows = lesson("zh")
    assert lesson("en") == (blocks, rows)
    definitions, example = blocks[:2]
    known = {}

    def expand(source):
        return re.sub("[IM012∞]", lambda m: "("+known[m.group()]+")", source)

    for line in definitions.splitlines():
        for part in re.split(r"  +", line):
            name, rhs = part.split(" = ")
            known[name] = expand(rhs)
    nums = {str(i): waiting(i) for i in range(3)}
    assert {s: parse(known[s]) for s in (*nums, "∞")} == {**nums, "∞": P}
    assert example == "(2 0) 0  ≈  1 0  ≈  0\n2 (0 0)  ≈  2 0  ≈  1"
    for row, expected in zip(example.splitlines(), (0, 1), strict=True):
        for side in row.split("≈"):
            assert check_raw(parse(expand(side.strip())), expected) == "read"
    table = tuple(tuple("01∞".index(v.strip()) for v in row) for row in rows)
    assert table == Boundary(1, True).table()
    assert counterexample(ASSOC, table) is None and table[2][0] == 2


def controls():
    for attempt in (lambda: Boundary(-1), lambda: Boundary(True),
                    lambda: Boundary(1.0), lambda: Boundary(1, 0),
                    lambda: Boundary(inf, False), lambda: Boundary().elements(),
                    lambda: extract(())):
        try:
            attempt()
        except ValueError:
            pass
        else:
            raise AssertionError("invalid finite generator")
    assert classify((ID, H)) == Boundary()
    assert classify((ASSOC,)) == Boundary(1, True)
    assert classify((COMMUTE,)) == JOIN
    assert classify((ERASE,)) == RIGHT
    assert refute([ASSOC], ERASE).model == JOIN
    assert refute([ASSOC], COMMUTE).model == RIGHT
    assert refute([ERASE], ASSOC) is None
    assert refute([COMMUTE], ASSOC) is None
    assert refute([COMMUTE, ERASE], (x, y)) is None
    a = refute([], ASSOC)
    assert a.model == Boundary(2, False) and a.variable == x
    for k in range(1, 9):
        # A deep erasure + an earlier stabilization forces the earlier erasure.
        late = (power(x, z, k+4), z)
        early = Boundary(k, True).law()
        assert refute([late, early], (power(x, z, k), z)) is None


def sk_product(a, c, goal):
    term = (P if a == inf else waiting(a)), (P if c == inf else waiting(c))
    if goal == inf:
        # Expose the right input even after a long finite delay on the left.
        probes = tuple(f"letter{i}" for i in range(1 if a == inf else a+1))
        assert reduce_both(app(term, *probes), 2048)[0] == STILL
        return "infinite"
    assert check_raw(term, goal) == "read"
    return "finite"


def examples(full):
    limits = range(13 if full else 4)
    reps = [Boundary(i, j) for i in limits for j in (False, True)]
    labels = (x, y, z)
    tests, sk = 0, Counter()
    for b in reps:
        t = b.table()
        assert extract(t)[0] and theory(t) == b
        assert classify([b.law()]) == b
        assert counterexample(H, t) is None and counterexample(ID, t) is None
        values = b.elements()
        for i, a in enumerate(values):
            for j, c in enumerate(values):
                sk[sk_product(a, c, values[t[i][j]])] += 1
        for law in [v.law() for v in reps]+[H, ID, ASSOC, (x, (x, y))]:
            w = refute([b.law()], law)
            assert (w is None) == (counterexample(law, t) is None)
            if w is not None:
                assert counterexample(b.law(), w.model.table()) is None
                env = {name: w.input(name) for name in labels}
                assert value(law[0], env) != value(law[1], env)
                assert not any(b.permits(smaller) and counterexample(law, smaller.table())
                               is not None for smaller in reps
                               if len(smaller.elements()) < len(w.model.elements()))
            tests += 1
    print("implications", tests, "SK products", sk, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    controls()
    textbook()
    examples(args.all)
    shortest_check(args.all)
    for size in range(1, 6 if args.all else 5):
        if size <= (4 if args.all else 3):
            assert diagonal(size) == set(models(size))
        census(size)
