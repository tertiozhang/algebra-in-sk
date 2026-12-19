"""Recover a moving full-LCM coefficient from one-bit fresh-start probes."""
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm, prod

from analyze import fmt
from clock_bit import I, abstract
from natural_numbers import app
from overlap_weight import merged
from sk_engine import reduce_both
from peak_probe import (AXIS, LIFT, NO, ONE, PAIR, YES, ZERO, families, read,
                        transform)

XOR = abstract("ab", app("a", app("b", NO, YES), "b"))
AS_INT = abstract("b", app("b", ONE, ZERO))
MAP = abstract("rhb", ("r", ("h", "b")))
BOUND, SCALE = 120, 127
CASES = ((6, 10, 15), (4, 6, 15), (4, 6, 9), (8, 10, 12, 15),
         (8, 20, 12, 15), (10, 12, 15), (20, 12, 15))


def at_top(xs):
    return merged(xs).get(lcm(*xs), 0)


def distinct(n):
    ps = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        ps.append(n)
    return ps


def decode_limit(bits):
    # Remove contributions along each prime in decreasing order.
    b = [0, *bits]
    for p in range(2, len(b)):
        if distinct(p) == [p]:
            for i in range((len(b)-1)//p, 0, -1):
                b[p*i] ^= b[i]
    return max(i for i, v in enumerate(b) if i == 0 or v)


def decode_sk(bits):
    # One closed XOR expression per output coordinate. The host supplies indices.
    marked = []
    peak = 0
    for i in range(1, len(bits)+1):
        v = NO
        ps = distinct(i)
        for size in range(len(ps)+1):
            for subset in combinations(ps, size):
                v = app(XOR, YES if bits[i//prod(subset)-1] else NO, v)
        out, steps = reduce_both(app(v, "odd", "even"), 50000)
        assert out in ("odd", "even")
        if out == "odd":
            marked.append(i)
        peak = max(peak, steps)
    return marked, peak


@lru_cache(None)
def exact(n):
    # Over parity, subtraction becomes exclusive-or. Restore integers only
    # after recovering the Boolean table, then use signed subtraction.
    diff, inverse, lift = XOR, I, AS_INT
    for _ in range(n):
        inverse = app(AXIS, diff, inverse)
        diff, lift = (LIFT, diff), (MAP, lift)
    return abstract("h", (transform(n), (lift, (inverse, "h"))))


def table(bits):
    if len(bits) == 1:
        return YES if bits[0] else NO
    return app(PAIR, table(bits[::2]), table(bits[1::2]))


def samples(xs, bound, scale):
    return [at_top(xs+(i*scale,)) % 2 for i in range(1, bound+1)]


def terms():
    return dict(xor=fmt(XOR).upper(), pair=fmt(PAIR).upper(),
                exact={n: fmt(exact(n)).upper() for n in (2, 3)},
                cases=[dict(xs=xs, bits=samples(xs, BOUND, SCALE), base=at_top(xs),
                            top=lcm(*xs)) for xs in CASES],
                bound=BOUND, scale=SCALE)


def tail(xs, d):
    # Signed sum over old selections. No assumption that d divides the old LCM.
    m = lcm(*xs)
    return int(d % m == 0) - sum(c for u, c in merged(xs).items()
                                 if lcm(u, d) % m == 0)


def verify():
    assert all(gcd(SCALE, i) == 1 for i in range(1, BOUND+1))
    for xs in CASES:
        bits = samples(xs, BOUND, SCALE)
        marked, peak = decode_sk(bits)
        assert decode_limit(bits) == max(marked, default=0)
        assert not marked or marked[-1] == lcm(*xs)
        print(xs, "coefficient", at_top(xs), "odd divisor terms", marked, "peak", peak)

    # Include redundant inputs, which still contribute to the stated LCM.
    lists = {xs for m in range(2, BOUND+1) for xs in families((m,))}
    lists.update(combinations(range(2, 11), 2))
    live = dead = calls = peak = parity_peak = 0
    for xs in sorted(lists):
        m = lcm(*xs)
        ps = distinct(m)
        ds = [m//prod(p for i, p in enumerate(ps) if a >> i & 1)
              for a in range(1 << len(ps))]
        bits = samples(xs, BOUND, SCALE)
        found = decode_limit(bits)
        marked, cost = decode_sk(bits)
        parity_peak = max(parity_peak, cost)
        assert found == max(marked, default=0)
        assert all(m % d == 0 for d in marked)
        assert all(bits[d-1] == sum(d % v == 0 for v in marked) % 2
                   for d in range(1, BOUND+1))
        silent = any(all((m//x) % p == 0 for p in ps) for x in xs)
        assert found == (0 if silent else m)
        if silent:
            dead += 1
            assert not any(bits)
        else:
            live += 1
            assert all(any(bits[j] != bits[(j+m//p) % m] for j in range(m)) for p in ps)
            program = (exact(len(ps)), table([bits[d-1] for d in ds]))
            for mask, d in enumerate(ds):
                out, steps = read(program, len(ps), mask)
                expected = at_top(xs+(SCALE*d,))
                assert abs(expected) <= 4 and out == expected
                peak = max(peak, steps)
                calls += 1
        for y in (2, 3, 4, 6, 25, 127):
            new = lcm(m, y)
            assert at_top(xs+(y,)) == tail(xs, y) + (at_top(xs) if new == m else 0)
            for d in (1, m, 15, y, 35):
                first = tail(xs, d) if lcm(m, d) % new == 0 else 0
                assert tail(xs+(y,), d) == first-tail(xs, lcm(d, y))
    print("parity SK entries", BOUND*len(lists), "peak", parity_peak)
    print("live", live, "silent", dead, "exact SK entries", calls, "peak", peak)
    left, right = CASES[3:5]
    assert all(tail(left, d) == tail(right, d) for d in range(1, 121))
    assert [at_top(xs[1:]) for xs in (left, right)] == [-1, -2]


if __name__ == "__main__":
    verify()
