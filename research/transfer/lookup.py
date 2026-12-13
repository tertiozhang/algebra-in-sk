"""Find a short SK term matching a Boolean table and optional extra observations."""
import argparse
import json
from pathlib import Path
from terms import observe

LIBRARY = Path(__file__).with_name("library.jsonl")


def parse(s):
    chars = iter("".join(s.upper().split()))

    def read():
        ch = next(chars, None)
        if ch in ("S", "K"):
            return ch
        if ch == "(":
            a, b = read(), read()
            if next(chars, None) == ")":
                return a, b
        raise ValueError("Use S, K, or fully parenthesized pairs such as ((SS)K).")

    t = read()
    if next(chars, None) is not None:
        raise ValueError("Unexpected text after SK term.")
    return t


def classify(label, checks, library=LIBRARY, *, max_fuel=64):
    """Report every matching-table candidate, including unresolved checks."""
    if max_fuel < 64:
        raise ValueError("max_fuel must be at least 64")
    checks = tuple(checks)
    with library.open(encoding="utf-8") as stream:
        for line in stream:
            item = json.loads(line)
            if item["table"] != label:
                continue
            t = parse(item["term"])
            status = "match"
            for a, b, bit in checks:
                observed = observe(t, a, b, 64)
                if observed == "?" and max_fuel > 64:
                    observed = observe(t, a, b, max_fuel)
                if observed == "?":
                    status = "unknown"
                elif observed != bit:
                    status = "mismatch"
                    break
            yield status, item


def find(label, checks, library=LIBRARY, *, max_fuel=64):
    for status, item in classify(label, checks, library, max_fuel=max_fuel):
        if status == "match":
            yield item


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("table", help="four bits in FF, FT, TF, TT order")
    p.add_argument("--check", nargs=3, action="append", default=[], metavar=("A","B","BIT"),
                   help="require f A B L R to return bare L (1) or R (0), repeatable")
    p.add_argument("--limit", type=int, default=5)
    p.add_argument("--max-steps", type=int, default=64, help="retry only undecided observations")
    args = p.parse_args()
    if args.max_steps < 64:
        p.error("--max-steps must be at least 64")
    if len(args.table) != 4 or set(args.table) - set("01") or args.limit < 1:
        p.error("Table must be four bits. Limit must be positive.")
    if any(c not in ("0", "1") for _, _, c in args.check):
        p.error("A check ends with 0 or 1.")
    try:
        checks = [(parse(a), parse(b), c) for a,b,c in args.check]
    except (ValueError, RecursionError) as exc:
        p.error(str(exc))
    cases = list(classify(args.table, checks, max_fuel=args.max_steps))
    matches = [item for status,item in cases if status == "match"]
    unknown = sum(status == "unknown" for status,_ in cases)
    print(f"{len(matches)} matches, {unknown} unresolved within the library and {args.max_steps}-step budget")
    for row in matches[:args.limit]:
        print(f"{row['term']}   f x y -> {row['normal']}   leaves={row['leaves']}")
