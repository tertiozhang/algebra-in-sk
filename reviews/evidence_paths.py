"""Reproduce the call-path counts in the December 2026 research review.

Run in a checkout with CPython 3.12+ and its normal test dependencies.
Every experiment runs in a fresh subprocess. Only the first call matters.
"""
import argparse
import contextlib
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"

WATCH = {
    "shared engine": {"sk_engine._attempt"},
    "open SK step": {"analyze.next_sk"},
    "uppercase step": {"transfer/terms.step"},
    "other observation": {"clock_bit.reduce_one", "paradox.rewrite",
                          "transfer/terms.observe", "sk_engine._batch"},
    "bracket abstraction": {"clock_bit.abstract"},
    "equation solver": {"synthesize.solve"},
    "hole search": {"equation_holes.search"},
    "annotated proof check": {"sk_evidence.check"},
    "shortcut planner": {"shortcut_rules.optimize"},
}


def probe(name):
    path = RESEARCH / (name + ".py")
    prefix = str(RESEARCH) + os.sep
    seen = set()
    monitor = sys.monitoring
    slot = monitor.PROFILER_ID
    monitor.use_tool_id(slot, "SK review")

    def start(code, offset):
        source = code.co_filename
        if source.startswith(prefix) and source.endswith(".py"):
            seen.add(source[len(prefix):-3] + "." + code.co_qualname)
        return monitor.DISABLE

    sys.path[0] = str(path.parent)
    sys.argv = [str(path)]
    monitor.register_callback(slot, monitor.events.PY_START, start)
    monitor.set_events(slot, monitor.events.PY_START)
    try:
        with contextlib.redirect_stdout(sys.stderr):
            runpy.run_path(str(path), run_name="__main__")
    except SystemExit as end:
        if end.code not in (0, None):
            raise
    finally:
        monitor.set_events(slot, 0)
        monitor.free_tool_id(slot)
    print(json.dumps(sorted(seen)))


def launch(name):
    result = subprocess.run(
        [sys.executable, "-B", str(Path(__file__).resolve()), "--probe", name],
        cwd=ROOT, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(name + "\n" + result.stderr[-1000:])
    return set(json.loads(result.stdout.strip().splitlines()[-1]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-j", type=int, default=1)
    parser.add_argument("--probe", help=argparse.SUPPRESS)
    parser.add_argument("--list", action="store_true", help="also list matching entries")
    args = parser.parse_args()
    if not __debug__ or not hasattr(sys, "monitoring"):
        parser.error("Use CPython 3.12 or later with assertions enabled")
    entries = runpy.run_path(str(ROOT / "verify.py"))["EXPERIMENTS"]
    if args.probe is not None:
        if args.probe not in entries:
            parser.error("unknown verification entry")
        probe(args.probe)
        return
    with ThreadPoolExecutor(max_workers=args.j) as pool:
        results = dict(zip(entries, pool.map(launch, entries), strict=True))
    assert len(results) == len(entries)
    print("Passed", len(results), "entries")
    hits = {}
    for label, functions in WATCH.items():
        hits[label] = {name for name, calls in results.items() if functions & calls}
    backends = ("shared engine", "open SK step", "uppercase step", "other observation")
    hits["no listed evaluator"] = set(entries).difference(*(hits[k] for k in backends))
    for label, names in hits.items():
        print(label, len(names))
        if args.list or len(names) < 50:
            print(" ", ", ".join(sorted(names)))


if __name__ == "__main__":
    main()
