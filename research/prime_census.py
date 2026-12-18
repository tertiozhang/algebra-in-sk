"""Audit the prime interval above two million separately from the partner bound."""
import argparse
import ast
from functools import cache
from math import isqrt
from pathlib import Path

from natural_numbers import app
from prime_checksum import GROUPS, WEIGHTS, consume, edits, encoded, gaps, reader, total
from prime_crosscheck import partners
from prime_partners import WATCH, compare, exact, prefix_profile, prime, record, replay, specialize
from sk_engine import reduce_both

BOUNDS = (2000000,2520000,2960000,3330000,3360000,4880000,6000000,6900000,
          7730000,8510000,9040000,9540000,10000000)
NEW = {4188161: (4188161,8573165567)}


@cache
def pi(n):
    """Count primes by removing composites by least factor, using floor quotients."""
    if n < 2:
        return 0
    r = isqrt(n)
    values = sorted(set(range(1,r+1)) | {n//j for j in range(1,r+1)},reverse=True)
    counts = {v:v-1 for v in values}
    for p in range(2,r+1):
        before = counts[p-1]
        if counts[p] == before:
            continue
        for v in values:
            if v < p*p:
                break
            counts[v] -= counts[v//p] - before
    return counts[n]


def log_check(path, lo, hi, reference):
    rows = path.read_text().splitlines()
    count = pi(hi) - pi(lo-1)
    final = f"completed {hi} {count}" if reference else f"completed {lo} {hi} {count}"
    assert rows and rows[-1] == final, (path, final, rows[-1:])
    markers, positive = 0, {}
    for row in rows[:-1]:
        if row == "nice: setpriority: Operation not permitted":
            continue
        if row.startswith("through "):
            _, p, rank = row.split()
            p = int(p)
            markers += 1
            assert lo<=p<=hi and prime(p)
            assert pi(p)-pi(lo-1) == int(rank) == markers*2000
        else:
            key, group = row.split(maxsplit=1)
            key = int(key)
            assert lo<=key<=hi and key not in positive
            positive[key] = tuple(ast.literal_eval(group))
    assert markers == count//2000
    assert positive == {p:g for p,g in NEW.items() if lo<=p<=hi}
    return markers


def audit_logs(folder, reference=False):
    bounds = BOUNDS[:4] if reference else BOUNDS
    method = "check" if reference else "screen"
    checks = sum(log_check(folder/f"{method}{b}.log", a+1,b,reference)
                 for a,b in zip(bounds,bounds[1:]))
    print(method,"confirmed milestones",checks,"primes",pi(bounds[-1])-pi(bounds[0]))


def crosscheck(p):
    """Compare complete classes, including the predicted singleton ones."""
    from prime_crosscheck import factors
    from prime_screen import screened
    support = (*factors(p+1), p)
    original = tuple(n for n,d,k in exact(support))
    accelerated = tuple(screened(support))
    assert original == accelerated == NEW.get(p,(p,)), (p,original,accelerated)
    return p


def sample(workers):
    from concurrent.futures import ProcessPoolExecutor
    from itertools import islice
    from prime_crosscheck import sieve
    primes = (p for p in sieve(BOUNDS[-1]) if p>BOUNDS[0])
    rows = list(islice(primes,0,None,64))
    assert len(rows)==8057
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i,p in enumerate(pool.map(crosscheck,rows,chunksize=4),1):
            if i%500==0 or i==len(rows):
                print("cross-checked",i,p,flush=True)
    print("systematic sample",len(rows),"also included new class",bool(set(rows)&NEW.keys()))


def audit():
    counts = [pi(b)-pi(a) for a,b in zip(BOUNDS,BOUNDS[1:])]
    assert pi(BOUNDS[0]) == 148933 and pi(BOUNDS[-1]) == 664579
    print("interval sizes", counts, "sum", sum(counts))
    for p, group in NEW.items():
        support = tuple(sorted(record(p)))
        assert tuple(n for n,d,k in exact(support)) == group
        assert tuple(sorted(partners(support))) == group
        read = reader({total(record(p), WEIGHTS)%4})
        for n in group:
            word = encoded(record(n))
            for order in (word, word[::-1]):
                answer, _ = reduce_both(app(read, consume(order), "yes", "no"))
                assert answer == ("yes" if n==p else "no")
    old = prefix_profile(GROUPS)
    all_groups = {**GROUPS, **NEW}
    assert old == prefix_profile(all_groups)
    replay(all_groups)
    assert specialize(all_groups) == {1:16,3:1}
    pairs, forced, misses = compare(all_groups)
    assert len(pairs)==22 and len({p for p,n in pairs})==18 and len({n for p,n in pairs})==21
    assert sorted(forced)==list(WATCH) and not misses
    rows = gaps(all_groups)
    assert edits(rows,2) == [WEIGHTS, {2:2, 11:3}]
    assert next(m for m in range(2,8) if all(total(v,{})%m for v in rows)) == 7
    print("Saved positives only. Extra multiplicities",gaps(NEW))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--logs", type=Path, help="directory with complete screen*.log files")
    parser.add_argument("--reference", type=Path, help="three initial unscreened check*.log files")
    parser.add_argument("--sample", type=int, metavar="WORKERS", help="compare two routes at stride 64")
    args = parser.parse_args()
    audit()
    if args.logs:
        audit_logs(args.logs)
    if args.reference:
        audit_logs(args.reference, True)
    if args.sample is not None:
        sample(args.sample)
