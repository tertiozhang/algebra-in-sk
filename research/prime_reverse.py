"""Search by the multiplier shared with a neighbor, and test the one-prime case."""
import argparse
from functools import cache
from itertools import product
from pathlib import Path
import subprocess

from prime_crosscheck import factors
from prime_questions import prime


@cache
def names(x):
    assert x > 0
    return frozenset(factors(x))


def matches(x, k, sign):
    return names(x) | names(x+1) == names(k*x) | names(k*x+sign)


def single(k, sign):
    """All bases x>=2 when k-sign is a prime power. Classify before testing x."""
    if k < 2 or sign not in (-1, 1) or len(names(k-sign)) != 1:
        raise ValueError("expected k >= 2, sign ±1 and one prime in k-sign")
    if sign == -1:
        return {2: (2, 5), 3: (3, 11)}.get(k, ())
    if k == 3:
        return (5,)
    if k & (k-1) == 0:
        return (k-2,)
    return ()


def verify_single():
    count = hits = 0
    for k, s in product(range(2, 501), (-1, 1)):
        if len(names(k-s)) != 1:
            continue
        expected = single(k, s)
        for x in expected:
            assert matches(x, k, s)
        # Direct comparison over integer x, including composite bases.
        actual = [x for x in range(2, 501) if matches(x, k, s)]
        assert actual == [x for x in expected if x<=500]
        count += 499
        hits += len(actual)
    print("One-prime condition, integer tests", count, "matches", hits)
    names.cache_clear()


def smooth_values(primes, cap):
    if not primes:
        yield 1
        return
    q, *rest = primes
    power = 1
    while power <= cap:
        for cofactor in smooth_values(rest, cap//power):
            yield power*cofactor
        power *= q


def rows(lo, hi, cap):
    """Small independent comparison for the optimized C search."""
    for k, s in product(range(lo, hi+1), (-1, 1)):
        for m in smooth_values(names(k-s), cap):
            if (m-s) % k:
                continue
            p = (m-s)//k
            if p > k and names(p+1) == names(k) | names(m):
                yield k, s, p, m


def direct(lo, hi, cap):
    for k, s in product(range(lo, hi+1), (-1, 1)):
        for p in range(k+1, (cap-s)//k+1):
            m = k*p+s
            if names(p+1) == names(k) | names(m):
                yield k, s, p, m


def check_c(lo, hi, cap):
    exe = Path(__file__).resolve().parents[1]/"build"/"prime_reverse"
    output = subprocess.check_output([str(exe), str(lo), str(hi), str(cap)], text=True)
    return [tuple(map(int, line.split())) for line in output.splitlines()]


def family(j, s):
    k = 2**j-s
    p = k*(k-s)-1
    return k, s, p, k*p+s


def reference():
    regular = [family(j, s) for j in range(21) for s in (-1, 1)
               if 2**j-s >= 2]
    # j=0, s=-1 gives k=2 and p=5.
    return sorted(regular + [
        (9, -1, 14, 125), (16, 1, 39, 625), (56, 1, 279, 15625),
        (125, -1, 4409, 551124), (441, -1, 713, 314432),
        (1291, 1, 116189, 150000000)
    ])


def audit(use_c):
    verify_single()
    for limit in (1, 5, 500, 10000, 12345):
        a = sorted(direct(2, 120, limit))
        assert a == sorted(rows(2, 120, limit))
        if use_c:
            assert a == sorted(check_c(2, 120, limit))
    if use_c:
        assert sorted(rows(2, 300, 2**28)) == sorted(check_c(2, 300, 2**28))
    dataset = reference()
    for k, s, p, m in dataset:
        assert p>k>=2 and m == k*p+s and m <= 2**62
        assert names(p+1) == names(k) | names(m)
        assert matches(p, k, s)
    accepted = [p for k, s, p, m in dataset if prime(p)]
    assert len(dataset) == 46 and len(accepted) == 18 and len(set(accepted)) == 17
    print("Saved candidates", len(dataset), "prime rows", len(accepted))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-c", action="store_true")
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    audit(args.check_c or args.full)
    if args.full:
        assert sorted(check_c(2, 50_000_000, 2**62)) == reference()
        print("Full multiplier census agrees")
