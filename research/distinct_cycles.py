"""Exact distinct cycle lengths at Landau's maximum. Run from the repo root."""
from math import isqrt, lcm, prod

from partitions import PACK, convert, encode, partitions


def maxima(limit):
    # One choice per prime, with an optional unused budget.
    best = [(1, ())] * (limit + 1)
    for p in range(2, limit + 1):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        before = best.copy()
        q = p
        while q <= limit:
            for n in range(q, limit + 1):
                m, core = before[n - q]
                if q * m > best[n][0]:
                    best[n] = q * m, core + (q,)
            q *= p
    return best


def construct(n, core, forbid_one, pads):
    rest = n - sum(core)
    m = prod(core)
    d = m & -m
    assert 0 <= rest < max(2, d)
    parts = list(core)
    rule = "carry"
    if forbid_one and rest % 2:
        p = next((i for i in range(3, rest + 1, 2) if m % i == 0), None)
        if p is not None:
            if p in parts:
                parts.remove(p)
                parts.append(2 * p)
                rule = "double"
            else:
                parts.append(p)
                rule = "insert"
            rest -= p
        elif d == 2 and 3 in parts:
            parts.remove(2)
            parts.remove(3)
            parts.append(6)
            rest -= 1
            rule = "merge"
        else:
            return None, "blocked"
    if rest not in pads:
        out, _ = convert((PACK, encode((1,) * rest)))
        assert out == tuple(1 << i for i in range(rest.bit_length()) if rest >> i & 1)
        pads[rest] = out
    parts.extend(pads[rest])
    assert len(parts) == len(set(parts)) and sum(parts) == n and lcm(*parts) == m
    assert not forbid_one or 1 not in parts
    return tuple(sorted(parts)), rule


def main():
    pads, examples = {}, {}
    count = 0
    for n, (m, core) in enumerate(maxima(1000)[1:], 1):
        parts, _ = construct(n, core, False, pads)
        assert max(parts) == max(core, default=1)
        free, rule = construct(n, core, True, pads)
        examples.setdefault(rule, (n, m, core, free))
        if n - sum(core) >= 2:
            examples.setdefault("padding", (n, m, core, parts))
        if n <= 40:
            best = [0] * 4
            for lengths in partitions(n):
                count += 1
                order = lcm(*lengths)
                flags = int(len(set(lengths)) == len(lengths)) + 2 * (1 not in lengths)
                for mask in range(4):
                    if flags & mask == mask:
                        best[mask] = max(best[mask], order)
            assert best[:2] == [m, m]
            assert (best[2] == m) == (free is not None) == (best[3] == m)
    print("partitions through 40:", count, "SK padding sizes:", sorted(pads))
    for rule, sample in examples.items():
        print(rule, sample)


if __name__ == "__main__":
    main()
