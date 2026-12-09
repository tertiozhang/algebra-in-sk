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


def find(label, checks, library=LIBRARY):
    with library.open(encoding="utf-8") as stream:
        for line in stream:
            item = json.loads(line)
            if item["table"] != label:
                continue
            t = parse(item["term"])
            if all(observe(t, a, b, 64) == bit for a, b, bit in checks):
                yield item


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("table", help="four bits in FF, FT, TF, TT order")
    p.add_argument("--check", nargs=3, action="append", default=[], metavar=("A","B","BIT"),
                   help="require f A B L R to return bare L (1) or R (0), repeatable")
    p.add_argument("--limit", type=int, default=5)
    args = p.parse_args()
    if len(args.table) != 4 or set(args.table) - set("01") or args.limit < 1:
        p.error("Table must be four bits. Limit must be positive.")
    if any(c not in ("0", "1") for _, _, c in args.check):
        p.error("A check ends with 0 or 1.")
    try:
        checks = [(parse(a), parse(b), c) for a,b,c in args.check]
    except (ValueError, RecursionError) as exc:
        p.error(str(exc))
    matches = list(find(args.table, checks))
    print(f"{len(matches)} matching representatives within the library and 64-step budget")
    for row in matches[:args.limit]:
        print(f"{row['term']}   f x y -> {row['normal']}   leaves={row['leaves']}")
