"""Count and enumerate two-square targets certified near both top squares."""
from collections import defaultdict
from math import isqrt

from diophantine_squares import GAP, XY, solve
from square_moduli import cutoff, tight
from square_rewind import advance, power


def depth(n, first, close):
    """Number of positions needed in the longer of the two descending scans."""
    return 1 + max(isqrt(n)-first[1], isqrt(2*n)-sum(close))


def box(cap, h):
    """Choose one inverse Pell power for the entire interval 0 <= n <= cap."""
    if cap < 0 or h < 1:
        raise ValueError("Expected a nonnegative cap and positive width")
    root = isqrt(cap)
    a, b = 1, 0
    best = None
    while best is None or h*a-1 < best[0]:
        width = max(h*a-1, root//(a+b)+h*b)
        if best is None or width < best[0]:
            best = width, a, b
        a, b = power(a, b)
    width, a, b = best
    return isqrt(2*h*root), width, a, b


def compressed(cap, h=1):
    """Enumerate exactly. The inverse image may have negative coordinates."""
    xmax, width, a, b = box(cap, h)
    limit = xmax*xmax + width*width
    pairs = defaultdict(list)
    for p in range(-isqrt(limit), isqrt(limit//2)+1):
        hi = isqrt(limit-p*p)
        for q in range(max(p, -hi), hi+1):
            pairs[p*p+q*q].append((p, q))
    out = {}
    for x in range(xmax+1):
        for y in range(-width, width+1):
            for p, q in pairs[x*x+y*y]:
                _, v, r, s = advance((x, y, p, q), a, b)
                if v < x or r < 0:
                    continue
                n = x*x + v*v
                if n > cap or depth(n, (x, v), (r, s)) > h:
                    continue
                # Several pairs can pass a wider test. Keep each optimum.
                first, close = out.get(n, ((x, v), (r, s)))
                out[n] = min(first, (x, v)), max(close, (r, s))
    return out


def full(cap):
    """Independent reference by sorted lattice points, with no window."""
    out = {}
    for x in range(isqrt(cap//2)+1):
        for y in range(x, isqrt(cap-x*x)+1):
            n = x*x + y*y
            out[n] = out.get(n, ((x, y), None))[0], (x, y)
    return out


def descending(n, h):
    """Check top squares directly. A miss in a short window is inconclusive."""
    def pair(t):
        top = isqrt(t)
        for y in range(top, max(-1, top-h), -1):
            x = isqrt(t-y*y)
            if x <= y and x*x+y*y == t:
                return x, y
        return None

    first, rotated = pair(n), pair(2*n)
    if first is None or rotated is None:
        return None
    d, s = rotated
    assert (s-d) % 2 == 0
    return first, ((s-d)//2, (s+d)//2)


def requests(rows, m):
    results = {}
    for n, (first, close) in rows.items():
        key = tuple(t % m for t in first+close)
        if key not in results or n < results[key]:
            results[key] = n
    return results


def edges(rows):
    return sorted((n, a, b) for n, (a, b) in rows.items() if a != b)


def build():
    rows = []
    for n in (169, 9, 18, 25, 36):
        xy, gap = solve(n, XY), solve(n, GAP)
        h = depth(n, xy[0], gap[0])
        assert descending(n, h) == (xy[0], gap[0])
        assert h == 1 or descending(n, h-1) is None
        rows.append(dict(n=n, xy=xy, gap=gap, depth=h))
    return rows


def audit():
    for cap in (0, 1, 9, 58, 169, 999, 10000):
        ref = full(cap)
        for h in (1, 2, 3, 4, 8, 11):
            found = compressed(cap, h)
            assert all(descending(n, h) == found.get(n) for n in range(cap+1))
            assert found == {n: z for n, z in ref.items() if depth(n, *z) <= h}
    for args in ((-1, 1), (1, 0)):
        try:
            box(*args)
        except ValueError:
            continue
        raise AssertionError("Invalid window accepted")
    assert advance((3, -1, -1, 3), 17, 12) == (3, 7, 3, 7)
    ref = full(10**6)
    firsts = requests(ref, 12)
    assert len(firsts) == 1782
    for h in (1, 2, 3, 4, 8, 16, 32, 64, 100, 101):
        valid = {n: z for n, z in ref.items() if depth(n, *z) <= h}
        if h <= 8:
            assert valid == compressed(10**6, h)
        hits = sum(n in valid for n in firsts.values())
        print("width / targets / exact first requests / cutoff", h, len(valid),
              hits, cutoff(12, edges(valid)))
    narrow = compressed(10**9)
    small = {n: z for n, z in narrow.items() if n <= 10**6}
    assert small == {n: z for n, z in ref.items() if tight(z[0]+z[1])}
    assert (len(ref), len(small), len(narrow)) == (216342, 3044, 131522)
    assert min(n for n, a, b in edges(ref) if n not in narrow) == 169
    print("one position through a billion", len(narrow), box(10**9, 1))
    for m in (4, 8, 12, 16):
        all_first, limited = requests(ref, m), requests(narrow, m)
        assert all_first.keys() == limited.keys()
        kept = sum(limited[k] == v for k, v in all_first.items())
        print("modulus / requests / kept / last full / last narrow",
              m, len(limited), kept, max(all_first.values()), max(limited.values()))
    worst = requests(narrow, 12)
    key = max(worst, key=worst.get)
    assert key == (10, 9, 6, 11) and (firsts[key], worst[key]) == (5245, 100835605)
    assert descending(5245, 4) == ((22, 69), (42, 59))
    assert descending(5245, 3) is None
    assert descending(worst[key], 1) == ((118, 10041), (7074, 7127))
    rows = build()
    assert [r["depth"] for r in rows] == [2, 2, 2, 1, 3]
    for r in rows:
        assert (r["xy"][0], r["gap"][0]) == ref[r["n"]]
    print("SK readings", rows)


if __name__ == "__main__":
    audit()
