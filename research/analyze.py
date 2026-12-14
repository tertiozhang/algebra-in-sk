"""Replay the 2018 logs. Run from a new output directory, or use run.sh."""
from collections import Counter
from functools import lru_cache
from pathlib import Path

CODE = Path(__file__).resolve().parents[1] / "code"


def parse(s):
    tokens = iter(s.replace(" ", ""))

    def read():
        c = next(tokens)
        if c in "sk":
            return c
        if c != "(":
            raise ValueError(s)
        pair = read(), read()
        if next(tokens) != ")":
            raise ValueError(s)
        return pair

    result = read()
    if next(tokens, None) is not None:
        raise ValueError(s)
    return result


def fmt(t):
    return t if isinstance(t, str) else f"({fmt(t[0])} {fmt(t[1])})"


@lru_cache(maxsize=80000)
def step(t):
    """Match CMdCalculator::getPoint, including the S K y z shortcut."""
    if isinstance(t, str):
        return "", t
    a, z = t
    root = "", t
    if isinstance(a, tuple):
        b, y = a
        if b == "k":
            return "K", y
        if isinstance(b, tuple) and b[0] == "s":
            x = b[1]
            if x == "k":
                return "I", z
            root = "S", ((x, z), (y, z))
    r, z2 = step(z)
    if r in ("K", "I"):
        return r, (a, z2)
    l, a2 = step(a)
    if l in ("K", "I"):
        return l, (a2, z)
    if r:
        return r, (a, z2)
    if l:
        return l, (a2, z)
    return root


def replay(start):
    cur, hist = start, []
    for _ in range(20):
        op, cur = step(cur)
        if not op:
            break
        hist.append(cur)
        if cur == start:
            return hist
    return []


def core(seq):
    """Strip only an outer application whose same child stays fixed throughout."""
    while all(isinstance(t, tuple) for t in seq):
        a, b = zip(*seq)
        if len(set(a)) == 1:
            seq = b
        elif len(set(b)) == 1:
            seq = a
        else:
            break
    return seq


def canon(seq):
    # First return in a deterministic trajectory implies no repeated internal state.
    items = tuple(map(fmt, seq))
    i = items.index(min(items))
    return items[i:] + items[:i]


def next_sk(t):
    """All one-step ordinary SK rewrites, independent of the newer strategy."""
    # Only application nodes have children. Free symbols can be typed atoms.
    if not isinstance(t, tuple):
        return
    a, z = t
    if isinstance(a, tuple):
        b, y = a
        if b == "k":
            yield y
        if isinstance(b, tuple) and b[0] == "s":
            yield ((b[1], z), (y, z))
    for v in next_sk(a):
        yield (v, z)
    for v in next_sk(z):
        yield (a, v)


def audit_old():
    groups = []
    for i, line in enumerate((CODE / "project/monadic/circle.md").read_text().splitlines(), 1):
        if line.startswith("环："):
            groups.append((i, [parse(line[2:].split(" 长度为")[0])]))
        elif line.strip():
            groups[-1][1].append(parse(line.split(None, 1)[1]))
    opened, steps, closed, returned = [], 0, 0, 0
    for i, seq in groups:
        for t, u in zip(seq, seq[1:]):
            if u not in next_sk(t):
                raise ValueError(f"Invalid SK transition in group starting on line {i}")
            steps += 1
        if seq[-1] == seq[0]:
            closed += 1
        else:
            opened.append(i)
        returned += bool(replay(seq[0]))
    print(f"Old log: {len(groups)} traces, {steps} valid SK steps, {closed} closed.")
    print(f"Non-returning traces start on lines {opened}. Latest detector: {returned} returns.")


def analyze():
    periods, kernels = Counter(), Counter()
    seen, orbits = set(), set()
    for line in (CODE / "circle1.md").read_text().splitlines():
        s = line.strip()
        if not s:
            continue
        if s in seen:
            raise ValueError("Repeated start")
        seen.add(s)
        hist = replay(parse(s))
        if not hist or len(set(hist)) != len(hist):
            raise ValueError(s)
        # With a deterministic strategy, one common state identifies one orbit.
        orbits.add(min(map(fmt, hist)))
        kernels[canon(core(hist))] += 1
        periods[len(hist)] += 1
    for name in ("circle.md", "circle3.md"):
        subset = set((CODE / name).read_text().splitlines())
        if not subset <= seen:
            raise ValueError(name)
    print(f"Starts: {len(seen)}. Cycles up to rotation: {len(orbits)}. Stripped cycles: {len(kernels)}.")
    print("Period counts:", sorted(periods.items()))
    with Path("cycles.txt").open("x", encoding="utf-8") as out:
        print("起始式数量  周期  去掉固定外层后的完整循环（末项再回到首项）", file=out)
        for seq, count in kernels.most_common():
            i = min(range(len(seq)), key=lambda j: (len(seq[j]), seq[j]))
            print(f"{count:10}  {len(seq):4}  " + " → ".join(seq[i:] + seq[:i]), file=out)


if __name__ == "__main__":
    audit_old()
    analyze()
