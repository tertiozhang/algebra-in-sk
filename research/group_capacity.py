"""How many families of operations can the same SK program realize?

Run with --all for every possible unary family on every (carrier, multiplication).
An optional --jobs argument partitions this replay on multicore machines.
"""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from itertools import product
from pathlib import Path
import re

from book_replay import I, K, R, S, app, parse
from clock_bit import abstract, leaves
from joint_groups import lower, search
from sk_engine import reduce_both


# Two local names A and P. The group identity need not be the first entry.
C = ((R, R), R)
CARRIERS = (C, (I, (K, I)), ((R, S), (K, (R, S))))
NAMES = ("A", "P")
CODES = tuple(map("".join, product("ab", repeat=3)))
BOOK = Path(__file__).resolve().parents[1] / "book"


def read(x):
    return app(x, K, K, I)


def apply(term, *args):
    return reduce_both(app(term, *args), 5000)[0]


@cache
def definitions():
    """Read the SK definitions from both printed editions, using Lesson 1 syntax."""
    texts = [(BOOK / language / "group-operations.md").read_text(encoding="utf-8")
             for language in ("zh", "en")]
    blocks = [re.findall(r"```text\n(.*?)\n```", t, re.S) for t in texts]
    assert blocks[0] == blocks[1]
    names = {}
    for line in blocks[0][0].splitlines():
        head, body = line.split(" := ")
        assert head not in names
        names[head] = parse(body)
    assert names["I"] == I and names["R"] == R
    assert names["Read x"] == read("x") and names["E f x"] == app("f", "x", "x")
    assert names["Test f x"] == app("f", (K, "x"), "x", "x")
    unary = {name: names[name] for name in ("AA", "AP", "PA", "PP")}
    probes = tuple(abstract("f", names[f"Q{i} f"]) for i in (1, 2, 3))
    for term in (*probes, *unary.values()):
        assert leaves(term)
    check_examples(blocks[0][-1], names, probes)
    for carrier in CARRIERS:
        for label, x in zip("AP", carrier):
            assert apply(read(x), "a", "b") == ("a" if label == "A" else "b")
        for table, term in unary.items():
            values = [apply(term, x) for x in carrier]
            if "P" == table[0] and carrier == C:
                assert values[0] not in C
            else:
                assert "".join("AP"[carrier.index(v)] for v in values) == table
    return unary, probes


def check_examples(block, names, probes):
    program = abstract("fx", names["Test f x"])
    definitions, examples = block.split("\n\n")
    v, f, g = [line.split(" := ")[1] for line in definitions.splitlines()]
    first, second = (parse(source.replace("V", "(" + v + ")")) for source in (f, g))
    i, a = CARRIERS[1]
    assert (K, a) not in (i, a)
    for op, code, ans, line in zip((first, second), ("baa", "abb"), (a, i),
                                   examples.splitlines(), strict=True):
        assert [apply(op, u, w) for u, w in product((i, a), repeat=2)] == [i, a, a, i]
        assert "".join(apply(q, op, "a", "b") for q in probes) == code
        assert apply(program, op, a) == apply(op, (K, a), a, a) == ans
        assert line.endswith("→* " + ("g" if ans == a else "I"))


@cache
def catalog():
    """Recover all cases without assuming which programs work on a carrier."""
    _, qs = definitions()
    answers, _ = search()
    used = defaultdict(set)
    for points, op, inverse, _ in answers:
        order = tuple(map(lower, points))
        carrier, = (p for p in CARRIERS if set(order) == set(p))
        f = lower(op)
        for i, j in product(range(2), repeat=2):
            assert apply(f, order[i], order[j]) == order[(i + j) % 2]
        e = NAMES[carrier.index(order[0])]
        code = "".join(apply(q, f, "a", "b") for q in qs)
        assert code in CODES
        used[code, carrier, e, f].add(lower(inverse))
    assert len(answers) == 62 and len(used) == 31
    assert all(inverses == {I, (R, S)} for inverses in used.values())
    # Keep the multiplication term itself. Only the unused inverse is omitted.
    return tuple(used)


def audit(cases):
    by_code = defaultdict(set)
    identity = defaultdict(set)
    open_forms = defaultdict(set)
    tags = defaultdict(set)
    for code, carrier, e, f in cases:
        by_code[code].add(carrier)
        identity[code].add(e)
        open_forms[code].add(apply(f, "x"))
        tags[f].add(carrier)
        assert f[0][0] == S
    assert len(tags) == 14 and set(by_code) == set(CODES)
    assert all(len(v) == 1 for v in (*identity.values(), *open_forms.values()))
    assert len(set.union(*open_forms.values())) == 8
    fixed = {c for c in CODES if C in by_code[c]}
    assert fixed == {"aba", "abb", "bba"}
    for c in CODES:
        carriers = set(CARRIERS if c in fixed else CARRIERS[1:])
        assert by_code[c] == carriers
        # The same concrete f must occur on C and B, not just a related f.
        assert all(tags[f] == carriers for code, _, _, f in cases if code == c)
        if c in fixed:
            assert identity[c] == {"A"}
        print(c, "e =", *identity[c], "carriers", len(carriers),
              "multiplications", len({f for code, _, _, f in cases if code == c}))
    return fixed


def route(probes, leaves_by_code, prefix=""):
    """Return an SK term taking f first. Both continuations see the same f."""
    if not probes:
        return K, leaves_by_code[prefix]
    left, right = (route(probes[1:], leaves_by_code, prefix + b) for b in "ab")
    return app(S, app(S, probes[0], left), right)


def by_identity(left, right):
    """The only use of multiplication is f x x on an actual carrier element."""
    which = read(app("f", "x", "x"))
    return abstract("fx", app(which, (left, "x"), (right, "x")))


def counts(n):
    assert n > 0
    rows = 2 ** n
    return 2 ** (rows - 1), 2 ** (2 * rows - 1), 2 ** (8 * rows - 3)


def table_term(names, table):
    """One operation. A first output P is permitted only on the two B carriers."""
    rows = tuple(map("".join, product("AP", repeat=len(names))))
    values = dict(zip(rows, table, strict=True))

    def choose(prefix):
        if len(prefix) < len(names):
            return app(read(names[len(prefix)]), choose(prefix + "A"), choose(prefix + "P"))
        if values[prefix] == "A":
            return names[0], names[0]
        if "P" in prefix:
            return names[prefix.index("P")]
        return K, names[0]

    return abstract(names, choose(""))


def binary_replays(cases, fixed):
    _, probes = definitions()
    programs = {"".join(row): table_term("xy", row) for row in product("AP", repeat=4)}
    rows = tuple(product(range(2), repeat=2))
    checks = Counter()

    def check(h, label, target):
        for code, pair, e, f in cases:
            table = target(code, e)
            for (i, j), value in zip(rows, table, strict=True):
                assert apply(h, f, pair[i], pair[j]) == pair[NAMES.index(value)]
                checks[label] += 1

    for u, v in product(programs, repeat=2):
        if u[0] == "A":
            h = by_identity(programs[u], programs[v])
            check(h, "invariant", lambda code, e: u if e == "A" else v)

    # Probe each of the 29 independently assignable outputs once. This does
    # not enumerate all 2**29 possible combinations.
    for code, pos in product(CODES, range(4)):
        if pos == 0 and code in fixed:
            continue
        spike = "A" * pos + "P" + "A" * (3 - pos)
        ops = {c: programs[spike if c == code else "AAAA"] for c in CODES}
        h = route(probes, ops)
        check(h, "one P", lambda c, e: spike if c == code else "AAAA")
    assert checks == {"invariant": 128 * 31 * 4, "one P": 29 * 31 * 4}
    print("binary applications", checks)


def short_replays(cases):
    unary, probes = definitions()
    for left, right in product(("AA", "AP"), unary):
        term = by_identity(unary[left], unary[right])
        for _, pair, e, f in cases:
            t = left if e == "A" else right
            assert tuple(apply(term, f, x) for x in pair) == tuple(pair["AP".index(s)] for s in t)
    for q in probes:
        for _, _, _, f in cases:
            assert apply(q, f, "a", "b") in ("a", "b")
    print("identity-dependent families", 8, "applications", 8 * len(cases) * 2)


def replay(work):
    cases, families = work
    unary, probes = definitions()
    costs = Counter()
    sizes = Counter()
    for family in families:
        ops = {c: unary[t] for c, t in zip(CODES, family, strict=True)}
        h = route(probes, ops)
        sizes[leaves(h)] += 1
        lookup = dict(zip(CODES, family, strict=True))
        for code, pair, _, f in cases:
            for x, label in zip(pair, lookup[code], strict=True):
                end, steps = reduce_both(app(h, f, x), 5000)
                assert end == pair["AP".index(label)]
                costs[steps] += 1
    return costs, sizes


def verify(all_families=False, jobs=1):
    cases = catalog()
    fixed = audit(cases)
    short_replays(cases)
    binary_replays(cases, fixed)
    choices = tuple(("AA", "AP") if c in fixed else ("AA", "AP", "PA", "PP") for c in CODES)
    families = list(product(*choices))
    assert len(families) == len(set(families)) == 8192
    tags = {(code, e) for code, _, e, _ in cases}
    invariant = []
    for row in families:
        by_code = dict(zip(CODES, row, strict=True))
        if len({(e, by_code[c]) for c, e in tags}) == 2:
            invariant.append(row)
    assert len(invariant) == 8 and sum(len(set(r)) == 1 for r in invariant) == 2
    assert counts(1) == (2, 8, 8192) and counts(2) == (8, 128, 2**29)
    if not all_families:
        # Include every one-slot mutation of the all-AA family and a mixed one.
        families = [row for row in families if row.count("AA") >= 7] + [families[-1]]
    work = [(cases, families[i::jobs]) for i in range(min(jobs, len(families)))]
    costs, sizes = Counter(), Counter()
    if jobs == 1:
        result = [replay(work[0])]
    else:
        with ProcessPoolExecutor(max_workers=len(work)) as pool:
            result = list(pool.map(replay, work))
    for steps, widths in result:
        costs.update(steps)
        sizes.update(widths)
    assert sum(costs.values()) == len(families) * len(cases) * 2
    print("families, applications, S/K contractions", len(families), sum(costs.values()),
          sum(n * count for n, count in costs.items()))
    print("leaf range", min(sizes), max(sizes), "step range", min(costs), max(costs))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="check every unary assignment")
    parser.add_argument("-j", "--jobs", type=int, default=1)
    opts = parser.parse_args()
    if not __debug__ or opts.jobs < 1:
        parser.error("Enable assertions and use a positive job count")
    verify(opts.all, opts.jobs)
