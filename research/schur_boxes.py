"""Sum-free colorings, with independent choices left open wherever possible."""
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import sys

from analyze import fmt
from clock_bit import F, T, abstract
from natural_numbers import PLUS, app, layers, numeral
from sk_engine import reduce_both

ALPHABET = "ABCD"
CERTIFICATE = Path(__file__).with_suffix(".txt")


def canonical(row):
    names = {}
    return tuple(names.setdefault(c, len(names)) for c in row)


def search(n, k):
    """Return all solutions up to relabeling. One bit per *position* in each set."""
    rows = set()
    colors = [0] * k
    back = [0] * k
    free = [(1 << (n+1)) - 2] * k
    doubles = [(1 << (2*i)) | (0 if i%2 else 1 << (i//2)) for i in range(n+1)]
    calls = forced = 0

    def visit(todo, used):
        nonlocal calls, forced
        calls += 1
        if not todo:
            row = canonical(next(c for c, mask in enumerate(colors) if mask >> i & 1)
                            for i in range(1, n+1))
            assert row not in rows
            rows.add(row)
            return
        seen = several = 0
        for mask in free:
            several |= seen & mask
            seen |= mask
        if todo & ~seen:
            return
        single = todo & ~several
        forced += bool(single)
        positions = single or todo
        bit = positions & -positions
        i = bit.bit_length()-1
        for c in range(min(k, used+1)):
            if not free[c] & bit:
                continue
            a, rev, allowed = colors[c], back[c], free[c]
            # Block i+i, i/2, i+j, j-i and i-j for j already in this class.
            free[c] &= ~(doubles[i] | (a << i) | (a >> i) | (rev >> (n-i)))
            colors[c] |= bit
            back[c] |= 1 << (n-i)
            visit(todo ^ bit, max(used, c+1))
            colors[c], back[c], free[c] = a, rev, allowed

    visit(free[0], 0)
    return rows, calls, forced

def components(rows, k):
    """Check that a legal single change never needs to rename our colors."""
    rest = set(rows)
    while rest:
        todo = [min(rest)]
        group = set()
        while todo:
            r = todo.pop()
            rest.remove(r)
            group.add(r)
            for i in range(len(r)):
                for c in range(k):
                    s = r[:i] + (c,) + r[i+1:]
                    if canonical(s) in rows:
                        assert s in rows
                        if s in rest and s not in todo:
                            todo.append(s)
        yield sorted(group)


def columns(rows):
    return tuple(tuple(sorted(set(col))) for col in zip(*rows))


def rectangles(group):
    # An allowed change must work by itself, with all other cells held fixed.
    boxes = set()
    for row in group:
        changes = [(i, b) for other in group if other != row
                   and sum(a != b for a, b in zip(row, other)) == 1
                   for i, b in enumerate(other) if row[i] != b]
        for flags in product((False, True), repeat=len(changes)):
            cols = [[c] for c in row]
            for take, (i, b) in zip(flags, changes):
                if take:
                    cols[i].append(b)
            box = frozenset(product(*cols))
            if box.issubset(group):
                boxes.add(box)
    return sorted(boxes, key=lambda b: (-len(b), sorted(b)))


def partition(group):
    boxes = rectangles(group)
    maximal = [b for b in boxes if not any(b < other for other in boxes)]
    pairs = {pair for box in maximal for pair in combinations(sorted(box), 2)}

    def cover(rest, slots):
        if not rest:
            return []
        fits = [box for box in boxes if box <= rest]
        if len(fits[0])*slots < len(rest):
            return None
        pivot = min(sorted(rest), key=lambda r: sum(r in box for box in fits))
        for box in fits:
            if pivot in box:
                tail = cover(rest - box, slots-1)
                if tail is not None:
                    return [box] + tail
        return None

    for count in range(1, len(maximal)+1):
        result = cover(set(group), count)
        if result is not None:
            # A matching lower bound even if overlaps are allowed.
            witnesses = next(w for w in combinations(group, count)
                             if all(pair not in pairs for pair in combinations(w, 2)))
            return [(columns(box), next(r for r in witnesses if r in box))
                    for box in result], len(maximal)
    raise AssertionError("no matching disjoint cover and packing")


def certificate(rows, k):
    groups = list(components(rows, k))
    records = []
    count = 0
    for group in groups:
        cover, size = partition(group)
        count += size
        records.extend(cover)
    print("components", len(groups), "maximal boxes", count, "cover", len(records))
    return records


def line(cols, witness):
    def cell(col):
        s = "".join(ALPHABET[i] for i in col)
        return s if len(s) == 1 else "["+s+"]"
    return "".join(cell(col) for col in cols) + "  " + "".join(ALPHABET[c] for c in witness)

# A flag means that the color is available, even if it is not currently chosen.
SAFE = abstract("xyz", app("x", app("y", app("z", F, T), T), T))


def conflicts(cols, k):
    """Direct arithmetic for the packing check, independent of the search."""
    for c in range(k):
        support = {i for i, cell in enumerate(cols, 1) if c in cell}
        if any(a+b in support for a in support for b in support):
            return True
    return False


def packing(records, k):
    # A single rectangle cannot contain both witnesses under ANY alignment.
    for (_, u), (_, v) in combinations(records, 2):
        for perm in permutations(range(k)):
            mixed = tuple((x, perm[y]) for x, y in zip(u, v))
            assert conflicts(mixed, k)


def replay(records, n, k):
    additions = []
    for a in range(1, n//2+1):
        for b in range(a, n-a+1):
            out, _ = reduce_both(app(PLUS, numeral(a), numeral(b), "f", "x"))
            assert out == layers(a+b)
            additions.append((a-1, b-1, a+b-1))
    # The eight distinct SK calls are shared across all table cells.
    table = {}
    for flags in product((False, True), repeat=3):
        t = app(SAFE, *(T if f else F for f in flags), "ok", "bad")
        result, _ = reduce_both(t)
        assert result == ("bad" if all(flags) else "ok")
        table[flags] = result
    for cols, _ in records:
        assert not conflicts(cols, k)
        for a, b, c in additions:
            for color in range(k):
                assert table[color in cols[a], color in cols[b], color in cols[c]] == "ok"
    return len(additions)*k*len(records)


def parse(s):
    raw, marks = s.split()
    cols = []
    while raw:
        if raw.startswith("["):
            j = raw.index("]")
            letters, raw = raw[1:j], raw[j+1:]
        else:
            letters, raw = raw[0], raw[1:]
        cols.append(tuple(map(ALPHABET.index, letters)))
    return tuple(cols), tuple(map(ALPHABET.index, marks))


def build():
    rows = {}
    cases = {2: (4, 1), 3: (13, 1), 4: (44, 42)}
    records = list(map(parse, CERTIFICATE.read_text().splitlines()))
    assert len(records) == 44
    for k, (n, count) in cases.items():
        group = [(cols,w) for cols,w in records if len(cols) == n]
        assert len(group) == count
        for cols, w in group:
            assert len(w) == n and all(c in col and max(col) < k for c, col in zip(w, cols))
        checks = replay(group, n, k)
        rows[k] = dict(n=n, checks=checks, boxes=[["".join(ALPHABET[c] for c in col)
                                                 for col in cols] for cols, _ in group])
    return dict(safe=fmt(SAFE).upper(), cases=rows)


def prefix(n, k):
    """Independent baseline. Append the next position in order."""
    masks = [0]*k
    reverse = [0]*k
    rows = set()
    calls = 0

    def visit(i, used):
        nonlocal calls
        calls += 1
        if i > n:
            rows.add(tuple(next(c for c, m in enumerate(masks) if m >> p & 1)
                           for p in range(1, n+1)))
            return
        for c in range(min(k, used+1)):
            if masks[c] & (reverse[c] >> (n-i)):
                continue
            masks[c] |= 1 << i
            reverse[c] |= 1 << (n-i)
            visit(i+1, max(used, c+1))
            masks[c] ^= 1 << i
            reverse[c] ^= 1 << (n-i)

    visit(1, 0)
    return rows, calls


def audit():
    lines = []
    for k, n, size, lower in ((2,4,1,1), (3,13,3,1), (4,44,273,42)):
        rows, calls, single = search(n, k)
        assert len(rows) == size
        print(k, n, len(rows), "calls", calls, "singletons", single)
        if k < 4 or "--prefix" in sys.argv:
            other, cost = prefix(n, k)
            assert rows == other
            print("prefix", cost)
        # Any valid coloring of n+1 restricts to one already found.
        for row in rows:
            assert {x for x,y in zip(row, reversed(row)) if x == y} == set(range(k))
        records = certificate(rows, k)
        assert len(records) == lower
        expanded = Counter(r for cols, _ in records for r in product(*cols))
        assert expanded == Counter({r: 1 for r in rows})
        packing(records, k)
        lines.extend(line(*record) for record in records)
    data = "\n".join(lines)+"\n"
    if "--write" in sys.argv:
        CERTIFICATE.write_text(data)
    assert data == CERTIFICATE.read_text()
    for k, case in build()["cases"].items():
        print("colors", k, "SK table uses", case["checks"])


if __name__ == "__main__":
    audit()
