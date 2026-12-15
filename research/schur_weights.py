"""Sum and product constraints on [2,n]. See schur_weights.md for the bounds."""
from collections import Counter
from itertools import product

from book_replay import cell
from clock_bit import F, T
from factorial_marks import TOTAL, vector
from forward_steps import AT
from natural_numbers import I, app, numeral
from observable_states import selector
from prime_readings import factors
from schur_boxes import SAFE, canonical, search
from sk_engine import reduce_both


def sums(n):
    return [(a, b, a+b) for a in range(2, n//2+1) for b in range(a, n-a+1)]


def products(n):
    return [(a, b, a*b) for a in range(2, n+1) for b in range(a, n//a+1)]


def prefix(n, k, edges):
    """Keep valid prefixes, breaking color symmetry in order of introduction."""
    rows = [""]
    for z in range(2, n+1):
        pairs = [(a-2, b-2) for a, b, c in edges if c == z]
        rows = [r+x for r in rows for x in "ABC"[:min(k, len(set(r))+1)]
                if not any(r[a] == x == r[b] for a, b in pairs)]
    return rows


def propagated(n, k, edges):
    """Independent domain search. Forbid a color as soon as it forces a bad edge."""
    incident = {x: [] for x in range(2, n+1)}
    for triple in edges:
        edge = frozenset(triple)
        for x in edge:
            incident[x].append(edge)
    out = set()
    row = {}

    def visit(domains):
        if not domains:
            r = canonical(row[i] for i in range(2, n+1))
            out.add("".join("ABC"[c] for c in r))
            return
        i = min(domains, key=lambda x: (len(domains[x]), -len(incident[x]), x))
        for c in sorted(domains[i]):
            if c > len(set(row.values())):
                break
            row[i] = c
            rest = domains.copy()
            del rest[i]
            for edge in incident[i]:
                if any(row[x] != c for x in edge if x in row):
                    continue
                pending = edge - row.keys()
                if not pending:
                    break
                if len(pending) == 1:
                    j, = pending
                    rest[j] = rest[j] - {c}
                    if not rest[j]:
                        break
            else:
                visit(rest)
            del row[i]

    visit(dict.fromkeys(incident, frozenset(range(k))))
    return out


def boundary(k, n):
    trials = sums(n)
    mul = products(n)
    add = prefix(n, k, trials)
    failures = Counter(tuple((a, b) for a, b, c in mul if r[a-2] == r[b-2] == r[c-2])
                       for r in add)
    assert () not in failures and set(add) == propagated(n, k, trials)
    assert not propagated(n, k, trials + mul)
    rows = prefix(n-1, k, trials + mul)
    assert rows and set(rows) == propagated(n-1, k, sums(n-1)+products(n-1))
    print("first obstruction", n, "previous rows", len(rows), "product violations", failures)
    return rows, failures


def supports(rows, limit):
    """Project the 21-position problem to primes 2,3,5,7 and their products."""
    small = (2, 3, 5, 7)
    fs = {i: dict(factors(i)) for i in range(2, 22)}
    fs = {i: r for i, r in fs.items() if set(r) <= set(small)}
    counts = Counter()
    possible = set()
    bounds = [limit // max(r.get(p, 0) for r in fs.values()) for p in small]
    for weights in product(*(range(1, cap+1) for cap in bounds)):
        w = dict(zip(small, weights))
        labels = {i: sum(e*w[p] for p, e in r.items()) for i, r in fs.items()}
        end = max(labels.values())
        if end > limit:
            continue
        counts[end] += 1
        for r in rows:
            t = {j: r[i-2] for i, j in labels.items()}
            if any(t[j] != r[i-2] for i, j in labels.items()):
                continue
            if any(t[i] == t[j] == t[i+j] for i in t for j in t if i+j in t):
                continue
            possible.add((weights, "".join(t.get(i, "-") for i in range(1, end+1))))
    return counts, possible

def replay(n, palette, weights):
    primes = [i for i in range(2, n+1) if list(factors(i)) == [(i, 1)]]
    w = dict(zip(primes, weights, strict=True))
    colors = "-ABC"
    stream = I
    for letter in reversed("-"+palette):
        stream = cell(selector(len(colors), colors.index(letter)), stream)
    terms, row, used, costs = {}, "", set(), []

    def read(term):
        r, steps = reduce_both(term, 500000)
        costs.append(steps)
        return r

    for i in range(2, n+1):
        parts = [w[p] for p, e in factors(i) for _ in range(e)]
        index = sum(parts)
        assert 1 <= index <= len(palette)
        used.add(index)
        t = app(AT, (TOTAL, vector(list(map(numeral, parts)))), stream)
        letter = read(app(t, *colors))
        assert letter == palette[index-1] and letter != "-"
        terms[i] = t
        row += letter

    def check(a, b, c):
        for letter in sorted(set(row)):
            flags = [T if x == letter else F for x in colors]
            # Keep the three lookups inside the SK call, without reading colors first.
            test = app(SAFE, *(app(terms[i], *flags) for i in (a, b, c)), "ok", "bad")
            assert read(test) == "ok"

    for edge in sums(n) + products(n):
        check(*edge)
    assert all("-" in (palette[a-1], palette[b-1], palette[a+b-1])
               or not palette[a-1] == palette[b-1] == palette[a+b-1]
               for a in range(1, len(palette)) for b in range(1, len(palette)-a+1))
    print("through", n, palette, row, "SK calls", len(costs), "peak", max(costs))
    return row, used


def audit():
    two, fails = boundary(2, 9)
    assert len(two) == 2 and fails == {((3, 3),): 1}
    rows, fails = boundary(3, 22)
    assert len(rows) == 33 and fails == {
        ((3, 3),): 44, ((4, 5),): 81, ((3, 3), (4, 5)): 86, ((3, 7), (4, 5)): 10}

    # Complete tables with all 13 positions fail already on powers of two.
    full = search(13, 3)[0]
    assert len(full) == 3 and not search(14, 3)[0]
    for t in full:
        for h in (1, 2, 3):
            assert any(t[j*h-1] == t[(j+1)*h-1] for j in (2, 3))
    counts, possible = supports(rows, 12)
    assert counts == dict(enumerate((6, 15, 15, 35, 100, 95, 129, 156, 408), 4))
    assert sum(counts.values()) == 959
    assert possible == {((2, 5, 1, x), "BACBAABCCC-B") for x in (1, 7)}
    print("candidate weight tuples by largest index", sorted(counts.items()))
    row, _ = replay(8, "ABA", (1, 1, 2, 2))
    assert row in two
    replay(15, "ABBACCACCABBA", (2, 1, 3, 5, 5, 1))
    replay(20, "ABCCABBA", (2, 1, 3, 4, 1, 2, 1, 2))
    gap = "BACBAABCCC-B"
    for letter, i in zip("ABC", (5, 4, 3)):
        assert gap[i-1] == gap[11-i-1] == letter
    row, used = replay(21, gap, (2, 5, 1, 1, 3, 3, 1, 1))
    assert row in rows and used == set(range(1, 13)) - {11}


if __name__ == "__main__":
    audit()
