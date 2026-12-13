"""Compare identical inputs and check the answers before reporting medians."""
import argparse
import json
import os
from pathlib import Path
import platform
import re
from statistics import median
import subprocess
from time import perf_counter_ns

from test_engine import I, app, cross13, down
from analyze import next_sk
from check_synthesis import upper
from sk_engine import native, reduce_both
from transfer.terms import step

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
BUDGET = 1_100_000


def original(t, budget):
    # Original partitions.reduce_both before the native dispatch.
    other = upper(t)
    for i in range(budget+1):
        u, v = next(next_sk(t), None), step(other)
        if u is None:
            assert v is None and upper(t) == other
            return t, i
        assert v is not None
        t, other = u, v
    raise RuntimeError("Unknown: partition budget exhausted")


def normal_forms():
    report = {}
    for name, t, loops in [("I x", (I, "x"), 4000), ("Cross13", cross13(), 1),
                           ("Down 4,3", down(4,3), 1)]:
        samples = {"python": [], "c_checked": []}
        for r in range(8):
            for key, fn in [("python", original), ("c_checked", reduce_both)]:
                start = perf_counter_ns()
                for _ in range(loops):
                    result = fn(t, BUDGET)
                elapsed = (perf_counter_ns()-start)/1e6/loops
                if key == "python":
                    expected = result
                else:
                    assert result == expected
                if r:
                    samples[key].append(elapsed)
        report[name] = dict(steps=expected[1], **{k: median(v) for k,v in samples.items()})
    return report


def archive():
    rows = subprocess.check_output([BUILD / "sk-2018"], text=True).splitlines()
    tag, count, steps = rows[0].split()
    assert tag == "screened" and len(rows) == 8
    fields = ("cpp_2018", "c_stack", "c_checked")
    samples = [list(map(float, line.split())) for line in rows[1:]]
    return dict(count=int(count), steps=int(steps),
                **{k: median(v) for k,v in zip(fields, zip(*samples))})


def search(metal, jobs):
    expected = (ROOT / "research/reuse/results.txt").read_bytes()
    runs = [("cpp_reuse", [BUILD / "sk-old-search"]),
            ("c_serial", [BUILD / "sk-search", "-j", "1"]),
            ("c_parallel", [BUILD / "sk-search", "-j", str(jobs)])]
    runs.append(("auto", [BUILD / "sk-search", "--auto"]))
    if metal:
        runs.append(("metal_rows", [BUILD / "sk-search", "--metal-rows"]))
        runs.append(("metal_grid", [BUILD / "sk-search", "--metal"]))
    samples = {k: [] for k,_ in runs}
    for r in range(8):
        for key, cmd in runs:
            start = perf_counter_ns()
            p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            wall = (perf_counter_ns()-start)/1e6
            if p.returncode:
                raise RuntimeError((key, p.stderr.decode()))
            assert p.stdout == expected, key
            values = {"wall_ms": wall}
            if key != "cpp_reuse":
                stats = dict(re.findall(r"(\w+)=([\d.]+)",p.stderr.decode()))
                assert int(stats["candidates"]) == 14656006
                for field in ("setup_ms","batch_ms","retries"):
                    values[field] = float(stats[field])
            if r:
                samples[key].append(values)
        runs = runs[1:]+runs[:1]
    return {k: {field: median(s[field] for s in v) for field in v[0]}
            for k,v in samples.items()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--metal", action="store_true")
    parser.add_argument("-j", type=int, default=min(os.cpu_count() or 1, 64))
    args = parser.parse_args()
    if not __debug__ or native is None:
        parser.error("Enable assertions and run make -C native all legacy first")
    print(json.dumps(dict(machine=platform.platform(), python=platform.python_version(),
                          workers=args.j, median_of=7, normal_ms=normal_forms(),
                          archive_ms=archive(), search=search(args.metal,args.j)), indent=2))
