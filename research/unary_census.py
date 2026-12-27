"""Enumerate all raw unary SK expressions through a given leaf count."""
import argparse
from collections import Counter, defaultdict
from itertools import combinations
from math import comb, inf

from analyze import fmt
from book_replay import I, K, S, app
from check_waiting_numbers import check_raw, substitute
from head_cover import Cover, check, find
from head_prefix import check_loop, search
from number_contexts import trees
from sk_engine import reduce_both
from waiting_extensions import EmptyExtension, from_analysis
from waiting_infinity import P, STILL
from waiting_numbers import Profile, analyze, waiting


def follow_up(t):
    """Return an exact resolution, or keep the expression unknown."""
    zero = substitute(t, {"m": I})
    cert = find(zero)
    if cert:
        check(zero, cert)
        return ("cover" if isinstance(cert.body, Cover) else "absorber"), None
    r = analyze(t, "m", 512, trace=True)
    if r.status == "proved":
        p = r.profile
        if check_raw(zero, p(0), budget=2048) != "read":
            raise ValueError("extended analysis did not replay")
        return "late", r
    if r.status == "empty":
        return "delayed exclusion", r
    cert = find(zero, probes=0, steps=0, plans=((8, 5),))
    if cert:
        check(zero, cert)
        return "deep cover", None
    loop = search(zero)
    if loop:
        check_loop(zero, loop)
        return "prefix", None
    cert = find(zero, probes=0, steps=2048, plans=())
    if cert:
        check(zero, cert)
        return "late absorber", None
    return "unknown", None


def size(t):
    return 1 if isinstance(t, str) else size(t[0]) + size(t[1])


def predictions(t, ext):
    """Ordinary SK tests on finite readings and the absorbing input."""
    for n in range(6):
        u = substitute(t, {"m": waiting(n)})
        assert check_raw(u, ext(n), cutoff=7, budget=4096) != "unknown"
    v = substitute(t, {"m": P})
    out, _ = reduce_both(app(v, "a", "b", "c", "d", "e", "f"), 4096)
    if ext(inf) == inf:
        assert out == STILL
    else:
        assert ext(inf) is None and out != app(*"abcdef")
        while isinstance(out, tuple):
            out = out[0]
        assert out == "a"


def census(limit):
    counts, extra, empty = Counter(), Counter(), Counter()
    total, partial = set(), defaultdict(list)
    for t in trees((S, K, "m"), limit):
        r = analyze(t, "m", 128, trace=True)
        if r.status == "unknown":
            kind, r = follow_up(t)
            extra[kind] += 1
            if kind == "unknown":
                counts[kind] += 1
                continue
            if kind == "late":
                print("late success", fmt(t), r)
        if not r or not r.profile:
            counts["empty"] += 1
            if r is None:
                empty[EmptyExtension(1, None)] += 1
            else:
                assert r.status == "empty" and r.visits is not None
                empty[EmptyExtension(1, {v.index for v in r.visits if not v.child})] += 1
        elif r.profile.total:
            counts["total"] += 1
            total.add(r.profile)
        else:
            counts["partial"] += 1
            ext = from_analysis(r)
            predictions(t, ext)
            partial[r.profile].append((t, ext))

    assert sum(counts.values()) == sum(3**n * comb(2*n-2, n-1)//n for n in range(1, limit+1))
    print("through", limit, counts, "total profiles", len(total))
    print("follow-up after 128", sum(extra.values()), extra)
    print("empty finite maps by extension", empty)
    pairs = Counter()
    for profile, group in partial.items():
        counts_by_size = Counter((size(t), bool(e.root)) for t, e in group)
        print(profile, counts_by_size, "example", fmt(group[0][0]))
        for (u, e), (v, f) in combinations(group, 2):
            if e != f:
                assert e(inf) != f(inf)
                pairs[tuple(sorted((size(u), size(v))))] += 1
    print("distinct extensions of identical partial maps, unordered pairs by size", pairs)
    return counts, extra, total, partial, pairs, empty


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    counts, extra, total, partial, pairs, empty = census(8 if args.all else 6)
    if args.all:
        assert counts == {"empty": 2650769, "total": 487038, "partial": 37}
        assert extra == {"cover": 3887, "absorber": 621, "prefix": 14, "deep cover": 2,
                         "late absorber": 2, "late": 1}
        assert empty == {EmptyExtension(1, None): 4526, EmptyExtension(1, set()): 478030,
                         EmptyExtension(1, {0}): 2168213}
        assert len(total) == 32
        assert {p: len(group) for p, group in partial.items()} == {
            Profile(1, (None,), (u,)): n for u, n in [(0, 31), (2, 4), (3, 2)]}
        assert pairs == {(7, 8): 42, (8, 8): 168}
    else:
        assert counts == {"empty": 28916, "total": 5575}
        assert extra == {"cover": 6, "absorber": 2}
        assert len(total) == 19 and not partial and not pairs
