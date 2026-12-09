"""Compare program libraries before revealing any of the extra input pairs."""
from collections import Counter, defaultdict
from itertools import product
from math import comb, fsum
import argparse
import json
from pathlib import Path

from terms import BOOL, forms, observe, show, size, symbolic, truth


def banks(ts, keys, budget):
    k = min(len(ts), budget)
    reps = {}
    for i, key in enumerate(keys):
        reps.setdefault(key, i)
    chosen = list(reps.values())[:k]
    if len(chosen) < k:
        used = set(chosen)
        chosen += [i for i in range(len(ts)) if i not in used][:k-len(chosen)]
    assert len(set(chosen)) == k and chosen[0] == 0
    return k, chosen


def expected(counts, n, k, anchor=None):
    """Sum exact marginal inclusion probabilities without random seeds."""
    if anchor is not None:
        n -= 1
        k -= 1
    denom = comb(n, k)
    return fsum(1.0 if anchor is not None and event in anchor
                else 1 - comb(n-count, k)/denom for event, count in counts.items())


def length_matched(patterns, lengths, chosen):
    """Uniform sampling without replacement within each chosen size stratum."""
    slots = Counter(lengths[i] for i in chosen)
    sizes = Counter(lengths)
    miss = defaultdict(lambda: 1.0)
    for length, k in slots.items():
        n = sizes[length]
        counts = Counter(e for i, row in enumerate(patterns) if lengths[i] == length for e in row)
        for e, count in counts.items():
            miss[e] *= comb(n-count, k)/comb(n, k)
    return fsum(1-p for p in miss.values())


def benchmark(limit, fuel, probe_size, budgets=(1, 2, 4, 8, 16), export=None):
    pool = forms(limit)
    groups = defaultdict(list)
    for t in pool:
        label = truth(t, fuel)
        if set(label) <= {"0", "1"}:
            groups[label].append(t)

    # The library sees only the four Boolean pairs and fresh neutral symbols x,y.
    keys = {m: [symbolic(t, fuel) for t in ts] for m, ts in groups.items()}
    selected = {m: {cap: banks(ts, keys[m], cap) for cap in budgets}
                for m, ts in groups.items()}
    if export:
        with Path(export).open("x", encoding="utf-8") as out:
            for m, ts in sorted(groups.items()):
                freq = Counter(keys[m])
                for i, key in enumerate(keys[m]):
                    if key in freq:
                        record = dict(table=m, term=show(ts[i]), leaves=size(ts[i]),
                                      normal=show(key) if key[0]!="?" else None,
                                      multiplicity=freq.pop(key))
                        print(json.dumps(record), file=out)
    probes = [ab for ab in product(forms(probe_size), repeat=2) if ab not in BOOL]
    totals = {cap: Counter() for cap in budgets}
    detail = {}
    witness = None
    for label, ts in sorted(groups.items()):
        patterns, unknown = [], 0
        for t in ts:
            events = set()
            for i, (a, b) in enumerate(probes):
                result = observe(t, a, b, fuel)
                if result == "?":
                    unknown += 1
                elif result in ("0", "1"):
                    events.add((i, result))
            patterns.append(events)
        counts = Counter(e for row in patterns for e in row)
        conflict = {i for i, bit in counts if (i, str(1-int(bit))) in counts}
        def coverage(indices):
            return set().union(*(patterns[i] for i in indices))
        reps = {}
        for i, key in enumerate(keys[label]):
            reps.setdefault(key, i)
        lengths = list(map(size, ts))
        stats = {"candidates": len(ts), "distinct_keys": len(reps),
                 "symbolic_timeouts": sum(key[0]=="?" for key in keys[label]),
                 "probe_timeouts": unknown, "tasks": len(counts),
                 "both_answers": len(conflict), "all_keys_coverage": len(coverage(reps.values()))}
        for cap in budgets:
            k, diverse = selected[label][cap]
            baseline, kept = coverage(range(k)), coverage(diverse)
            # Same maximum leaf count as the k shortest. Drop duplicates and stop
            # when the next distinct representative no longer fits.
            left = sum(lengths[:k])
            packed = []
            for j in reps.values():
                if lengths[j] > left:
                    break
                packed.append(j)
                left -= lengths[j]
            assert len(packed) <= k
            compact = coverage(packed)
            values = dict(slots=k, shortest=len(baseline), symbolic=len(kept),
                          gained=len(kept-baseline), lost=len(baseline-kept),
                          random=expected(counts, len(ts), k),
                          first_random=expected(counts, len(ts), k, patterns[0]),
                          length_matched=length_matched(patterns, lengths, diverse),
                          shortest_leaves=sum(lengths[:k]),
                          symbolic_leaves=sum(lengths[i] for i in diverse),
                          packed_leaves=sum(lengths[:k])-left,
                          packed_slots=len(packed), packed_score=len(compact),
                          packed_gained=len(compact-baseline), packed_lost=len(baseline-compact))
            stats[str(cap)] = values
            totals[cap].update(values)
            if cap == 4:
                for i, bit in sorted(kept-baseline):
                    if i not in conflict or (i, str(1-int(bit))) not in baseline:
                        continue
                    a, b = probes[i]
                    new = next(j for j in diverse if (i, bit) in patterns[j])
                    old = next(j for j in range(k) if (i, str(1-int(bit))) in patterns[j])
                    cost = size(ts[old])+size(ts[new])+size(a)+size(b)
                    if witness is None or cost < witness["leaves"]:
                        witness = dict(leaves=cost, label=label, extra=list(map(show,(a,b))),
                                       old=show(ts[old]), new=show(ts[new]), new_bit=bit,
                                       shortest=[show(t) for t in ts[:k]],
                                       symbolic=[show(ts[j]) for j in diverse])
        detail[label] = stats
    summary = {s:sum(row[s] for row in detail.values()) for s in
               ("candidates", "distinct_keys", "symbolic_timeouts", "probe_timeouts",
                "tasks", "both_answers", "all_keys_coverage")}
    return dict(limit=limit, fuel=fuel, probe_size=probe_size, pool=len(pool), probes=len(probes),
                classes=len(groups), **summary, comparison=totals, witness=witness, by_class=detail)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--limit", type=int, choices=range(6, 11), default=9)
    p.add_argument("--fuel", type=int, choices=(32, 64, 128, 256), default=64)
    p.add_argument("--probe-size", type=int, choices=(2, 3, 4), default=3)
    p.add_argument("--export", help="new JSONL file for the selected symbolic representatives")
    args = p.parse_args()
    print(json.dumps(benchmark(args.limit, args.fuel, args.probe_size, export=args.export), indent=2))
