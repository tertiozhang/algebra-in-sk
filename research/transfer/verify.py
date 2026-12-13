"""Check the main experiment independently via head rewrites on nested pairs."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from pathlib import Path
from math import isclose

from bench import expected, length_matched
from lookup import LIBRARY, classify, find, parse
from terms import BOOL, forms, show, size, step


def rewrite(t):
    if not isinstance(t, tuple):
        return None
    a, b = t
    if isinstance(a, tuple):
        c, d = a
        if c == "K":
            return d
        if isinstance(c, tuple) and c[0] == "S":
            return ((c[1], b), (d, b))
    v = rewrite(a)
    if v is not None:
        return v, b
    return None


def answer(t, u, v):
    x = ((((t, u), v), "L"), "R")
    for i in range(65):
        if x == "L":
            return "1"
        if x == "R":
            return "0"
        nxt = rewrite(x)
        if nxt is None:
            return "-"
        if i == 64:
            return "?"
        x = nxt


def small_checks():
    rows = [{1, 2}, {2, 4}, {3}, {4, 5}, {2, 3}]
    counts = Counter(x for row in rows for x in row)
    def avg(groups):
        return sum(len(set().union(*(rows[i] for i in g))) for g in groups) / len(groups)
    for k in range(1, 6):
        subsets = list(combinations(range(5), k))
        assert isclose(expected(counts, 5, k), avg(subsets))
        assert isclose(expected(counts, 5, k, rows[0]), avg([g for g in subsets if 0 in g]))
    assert isclose(length_matched(rows, [1, 1, 2, 2, 2], [0, 2]),
                   avg(list(product([0, 1], [2, 3, 4]))))
    for bad in ["", "KSS", "()", "((SK)", "(SK))", "S+K", "(Sx)"]:
        try:
            parse(bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    checks = [(("K", "S"), "K", "0")]
    for fuel,unknown in [(64,4),(256,3)]:
        statuses = Counter(s for s,_ in classify("0101", checks, max_fuel=fuel))
        assert statuses["match"] == 44 and statuses["unknown"] == unknown
    for bit, term in [("1", "(SK)"), ("0", "((SS)(SK))")]:
        assert next(find("0101", [(("K", "S"), "K", bit)]))["term"] == term


def verify():
    small_checks()
    report = json.loads(Path(__file__).with_name("report.json").read_text())
    raw = forms(9)
    assert len(set(raw)) == len(raw) == report["pool"] == 46426
    assert all(step(t) is None for t in raw)
    keys, shortest, full, counts = {}, defaultdict(list), defaultdict(list), Counter()
    for t in raw:
        m = "".join(answer(t, *ab) for ab in BOOL)
        if set(m) - {"0","1"}:
            continue
        full[m].append(t)
        if len(shortest[m]) < 16:
            shortest[m].append(t)
        expr = ((t, "x"), "y")
        for _ in range(65):
            nxt = step(expr)
            if nxt is None:
                break
            expr = nxt
        else:
            raise AssertionError("unresolved open term")
        key = m, show(expr)
        keys.setdefault(key, t)
        counts[key] += 1
    saved = defaultdict(list)
    for line in LIBRARY.read_text().splitlines():
        item = json.loads(line)
        m = item["table"]
        key = m, item["normal"]
        t = keys.pop(key)
        assert show(t) == item["term"] and item["multiplicity"] == counts[key]
        assert size(t) == item["leaves"]
        saved[m].append(t)
    assert not keys and sum(counts.values()) == report["candidates"]
    probes = [a for a in product(forms(3),repeat=2) if a not in BOOL]
    assert len(probes) == report["probes"] == 320
    metrics = Counter()
    for m, terms in full.items():
        cap = sum(map(size, shortest[m]))
        used, packed = 0, []
        for t in saved[m]:
            if used + size(t) > cap:
                break
            used += size(t)
            packed.append(t)
        all_tasks, retained, base, restricted = set(), set(), set(), set()
        targets = [(set(saved[m]), retained), (set(shortest[m]), base), (set(packed), restricted)]
        for t in terms:
            results = [answer(t, *ab) for ab in probes]
            outcomes = {(i, b) for i,b in enumerate(results) if b in ("0","1")}
            metrics["timeouts"] += results.count("?")
            all_tasks.update(outcomes)
            for bank, events in targets:
                if t in bank:
                    events.update(outcomes)
        assert all_tasks == retained
        metrics.update(tasks=len(all_tasks), shortest=len(base), packed_score=len(restricted),
                       packed_lost=len(base-restricted), packed_gained=len(restricted-base),
                       shortest_leaves=cap, packed_leaves=used, packed_slots=len(packed))
    key16=report["comparison"]["16"]
    assert metrics.pop("timeouts")==report["probe_timeouts"]
    assert metrics.pop("tasks")==report["tasks"]==report["all_keys_coverage"]
    assert all(key16[k]==value for k,value in metrics.items())
    print("PASS. Independent head reduction verified every main task and packed comparison.", metrics)


if __name__ == "__main__":
    verify()
