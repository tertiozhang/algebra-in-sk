"""Look for a pair invisible to all seven frozen parity questions."""
from argparse import ArgumentParser
from math import gcd, prod
from subprocess import run

from prime_crosscheck import sieve
from prime_partners import WATCH, prime

LIMIT = 55000


def candidate(j, s):
    if j < 2 or s not in (1, -1):
        raise ValueError("need j >= 2, s = ±1")
    k = 1 << j
    return k * (k + 3*s) + 1


def changes(j, s):
    """t²-1 = 2^(j+1) (2^(j-1)+s), t = 2^j+s."""
    out = []
    for q in WATCH:
        if q == 2:
            v = j + 1
        else:
            v, modulus = 0, q
            while (pow(2, j-1, modulus)+s) % modulus == 0:
                v += 1
                modulus *= q
        if v % 2:
            out.append(q)
    return tuple(out)


def criterion(j, s):
    p = candidate(j, s)
    return pow(3, (p-1)//2, p) == p-1


def batch(pairs, engine):
    if not engine:
        return [criterion(*pair) for pair in pairs]
    data = "".join(f"{j} {s}\n" for j, s in pairs)
    result = run([engine], input=data, text=True, capture_output=True, check=True)
    lines = result.stdout.splitlines()
    if len(lines) != len(pairs):
        raise ValueError("incomplete result")
    bits = []
    for pair, row in zip(pairs, lines):
        j, s, bit = map(int, row.split())
        if pair != (j, s) or bit not in (0, 1):
            raise ValueError("unexpected output")
        bits.append(bool(bit))
    return bits


def direct(j, s):
    n = ((1 << j)+s)**2-1
    result = []
    for q in WATCH:
        v = 0
        while n % q == 0:
            n //= q
            v += 1
        if v % 2:
            result.append(q)
    return tuple(result)


def check(engine):
    small = [(j, s) for j in range(2, 22) for s in (1, -1)]
    expected = [prime(candidate(j, s)) for j, s in small]
    assert batch(small, None) == expected
    assert batch(small, engine) == expected
    for j in range(2, 600):
        for s in (1, -1):
            assert direct(j, s) == changes(j, s)
    assert changes(11, 1) == () and not criterion(11, 1)
    assert changes(11, -1) == (3,) and criterion(11, -1)


def scan(top, engine):
    small = prod(sieve(LIMIT))
    remaining = []
    counts = {1: 0, -1: 0}
    for j in range(2, top+1):
        for s in (1, -1):
            if changes(j, s):
                continue
            counts[s] += 1
            p = candidate(j, s)
            if p <= LIMIT or gcd(p, small) == 1:
                remaining.append((j, s))
    print("through", top, "invisible by sign", counts,
          "remaining", len(remaining), flush=True)
    bits = batch(remaining, engine)
    hits = [pair for pair, bit in zip(remaining, bits) if bit]
    print("prime hits", hits, flush=True)
    return hits


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=600)
    parser.add_argument("--engine", help="optional compiled prime_blind.c")
    args = parser.parse_args()
    if args.through < 2:
        parser.error("need --through >= 2")
    check(args.engine)
    found = scan(args.through, args.engine)
    if args.through <= 600:
        assert not found
