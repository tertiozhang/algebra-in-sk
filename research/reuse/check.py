"""Independently verify the witness terms printed by search.cpp with tree rewrites."""
from itertools import product
from pathlib import Path
from sys import argv

F, T = ("S", "K"), "K"


def parse(s, macro=None):
    it = iter(s)
    def read():
        c = next(it)
        if c == "(":
            t = read(), read()
            assert next(it) == ")"
            return t
        if c == "M":
            assert macro
            return macro
        assert c in "SK"
        return c
    t = read()
    assert next(it, None) is None
    return t


def head_step(t):
    a, z = t
    if isinstance(a, tuple):
        b, y = a
        if b == "K":
            return y
        if isinstance(b, tuple) and b[0] == "S":
            return ((b[1], z), (y, z))
    return head_step(a), z


def table(t):
    mask = 0
    for a, b in product((F, T), repeat=2):
        x = ((((t, a), b), "L"), "R")
        for _ in range(64):
            if x in ("L", "R"):
                break
            x = head_step(x)
        assert x in ("L", "R")
        mask = mask * 2 + int(x == "L")
    return mask


def check(path):
    first, work, budgets = {}, {}, {}
    for row in path.read_text().splitlines():
        kind, name, *fields = row.split()
        if kind == "hit":
            mask, rank, steps, raw, full = fields
            m = None if name == "base" else parse(name)
            assert parse(raw, m) == parse(full)
            assert table(parse(full)) == int(mask)
            assert int(mask) not in first.setdefault(name, {})
            first[name][int(mask)] = int(rank)
            work.setdefault(name, {})[int(mask)] = int(steps)
        else:
            assert kind == "budget"
            n, steps, unknown, invalid = map(int, fields)
            assert unknown + invalid <= n
            budgets.setdefault(name, {})[n] = steps
    assert len(first) == len(budgets) == 17
    assert first["base"][1] == 16 and first["((SS)K)"][1] == 3
    print("Verified", sum(map(len, first.values())), "witnesses. AND excluded from coverage.")
    print("Macro        1k   10k  100k  862118  total_reductions")
    for m, ranks in first.items():
        assert list(budgets[m]) == [1000, 10000, 100000, 862118]
        counts = [sum(i != 1 and rank <= n for i, rank in ranks.items()) for n in budgets[m]]
        print(f"{m:10}", *(f"{v:4}" for v in counts), f"{budgets[m][862118]:13}")
    print("OR ranks", {m:first[m][7] for m in ("base", "((SS)K)", "((SK)K)")})
    print("OR costs", {m:work[m][7] for m in ("base", "((SS)K)", "((SK)K)")})


if __name__ == "__main__":
    check(Path(argv[1]) if len(argv) > 1 else Path(__file__).with_name("results.txt"))
