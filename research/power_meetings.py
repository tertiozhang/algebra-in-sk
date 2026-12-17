"""Same destinations and arrival times, different mergers on residues mod 2^a."""
from collections import defaultdict

from analyze import fmt
from circle_order import LE
from clock_bit import abstract
from common_primes import ORDER
from divisor_levels import SUB
from natural_numbers import B, I, PLUS, TWO, app, numeral
from number_remainder import REM
from partitions import CONS, convert, encode, number, reduce_both


def twos(d):
    assert d > 0
    return (d & -d).bit_length()-1


def clock_key(a, d):
    """Compressed form of the two fixed-point indegrees for a >= 3."""
    assert a >= 3 and d >= 2 and d % 2 == 0
    return (a+d-1)//d, min(twos(d), a-2)


def classes(a):
    # At d >= a all even inputs vanish immediately. One representative
    # per capped valuation suffices for that entire infinite range.
    groups = defaultdict(list)
    for d in range(2, a, 2):
        groups[clock_key(a, d)].append(d)
    for s in range(1, a-1):
        d = 1 << s
        while d < a:
            d += 2 << s
        groups[clock_key(a, d)].append(d)
    return list(groups.values())


def route(f, x):
    steps = 0
    while f[x] != x:
        x = f[x]
        steps += 1
        assert steps <= len(f).bit_length()
    return x, steps


def partition(f):
    """Canonical block numbers, independent of the labels of the images."""
    seen = {}
    return tuple(seen.setdefault(y, len(seen)) for y in f)


def blocks_refine(fine, coarse):
    owner = {}
    return all(owner.setdefault(x, y) == y for x, y in zip(fine, coarse, strict=True))


def audit_maps():
    examined = 0
    first = None
    for a in range(3, 15):
        n = 1 << a
        seen, jumps = {}, {}
        extra = [a+i for i in range(12) if (a+i) % 2 == 0]
        for ds in classes(a):
            previous = None
            h, s = clock_key(a, ds[0])
            for d in sorted(set(ds + [x for x in extra if clock_key(a, x) == (h, s)])):
                f = [pow(x, d, n) for x in range(n)]
                assert (f.count(0), f.count(1)) == (1 << (a-h), 2 << s)
                if a == 11 and d in (6, 10):
                    assert len(set(f)) == (261 if d == 6 else 258)
                    assert f[f[2]] == f[f[6]] == 0
                clocks = tuple(route(f, x) for x in range(n))
                assert seen.setdefault((h, s), clocks) == clocks
                # Rename odds by an odd power on each height layer. Compare
                # complete two-step maps in these common coordinates.
                c = d >> twos(d)  # Do not truncate before taking the odd part.
                move = [pow(x, c**clocks[x][1], n) if x % 2 else x for x in range(n)]
                assert len(set(move)) == n
                jump = [None]*n
                for x in range(n):
                    if x % 2:
                        assert move[f[x]] == pow(move[x], 1 << s, n)
                    elif h == 1:
                        assert f[x] == 0
                    jump[move[x]] = move[f[f[x]]]
                assert jumps.setdefault((h, s), jump) == jump
                blocks = partition(f)
                if previous is not None:
                    assert blocks_refine(previous, blocks)
                    assert (previous == blocks) == (h == 1)
                    if previous != blocks and first is None:
                        first = a, tuple(ds)
                previous = blocks
                examined += n
        assert len(set(seen.values())) == len(seen)
    assert first == (11, (6, 10))
    print("Start checks, first ambiguous clock:", examined, first)


def boundary(a, d):
    """b for the split just below d, the first exponent in the right half."""
    return max(2, a-d-twos(d))


def merged(a, d, b):
    return a <= d+twos(d)+b


def audit_cuts():
    cuts = tests = 0
    for a in range(3, 97):
        n = 1 << a
        for ds in classes(a):
            for i, d in enumerate(ds[1:], 1):
                b = boundary(a, d)
                assert 2 <= b < a-1
                cuts += 1
                for j, e in enumerate(ds):
                    direct = pow(2, e, n) == pow(2*((1 << b)-1), e, n)
                    assert direct == merged(a, e, b) == (j >= i)
                    tests += 1
    print("Adjacent boundaries, direct meeting tests:", cuts, tests)


# For 2u with u odd, d even and 2 <= d < a. Keep the odd factor small.
s = app(ORDER, TWO, "d")
m = app(SUB, "a", "d")
odd = app(LE, m, app(PLUS, s, TWO), I, app(REM, ("d", "u"), (m, TWO)))
LAND = abstract("adu", app(B, odd, ("d", TWO)))

# Compare the images of 2 and 2(2^b - 1) for b >= 2.
MEET = abstract("adb", app(LE, "a", app(PLUS, "d", app(PLUS, s, "b"))))


def decision(a, ds):
    """Compile a tree using only the clock class. Return the path and 1-based rank."""
    def branch(lo, hi):
        if hi-lo == 1:
            return encode([hi])
        mid = (lo+hi)//2
        b = numeral(boundary(a, ds[mid]))
        tail = app("q", b, branch(mid, hi), branch(lo, mid))
        return app(CONS, b, tail)

    return abstract("q", branch(0, len(ds)))


def landing(d, u):
    out, steps = reduce_both(app(LAND, numeral(11), numeral(d), numeral(u), "f", "x"))
    y = number(out)
    assert y == pow(2*u, d, 2048)
    return y, steps


def replay(a, ds):
    choose = decision(a, ds)
    paths = []
    for i, d in enumerate(ds, 1):
        q = app(MEET, numeral(a), numeral(d))
        path, _ = convert((choose, q))
        assert path[-1] == i
        viable = list(ds)
        for b in path[:-1]:
            n = 1 << a
            hit = pow(2, d, n) == pow(2*((1 << b)-1), d, n)
            viable = [e for e in viable if merged(a, e, b) == hit]
        assert viable == [d]
        paths.append(path)
    assert max(map(len, paths))-1 == (len(ds)-1).bit_length()
    return paths


def build():
    a = 59
    ds = max(classes(a), key=len)
    return dict(a=a, exponents=ds, terms={name: fmt(t).upper() for name, t in
                dict(land=LAND, meet=MEET, decide=decision(a, ds)).items()})


if __name__ == "__main__":
    audit_maps()
    audit_cuts()
    for d in (6, 10):
        print("Power, images of 2 and 6 with SK steps:", d, landing(d, 1), landing(d, 3))
    for a in (11, 19, 27, 35, 59):
        ds = max(classes(a), key=len)
        print("Width, representatives, SK paths ending in rank:", a, ds, replay(a, ds))
