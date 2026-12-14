"""Recover a coprimality pattern with bounded prime supports."""
from itertools import combinations
from math import comb, gcd, prod

from natural_numbers import I, app, numeral
from partitions import reduce_both
from strong_divisibility import EQUAL, GCD


def capacity(k, d):
    # For two or more pairs. A lone pair has no cross requirements.
    h = min(k, 2*d)
    if h < 2:
        return 0
    return comb(h-1, h//2-1)


def construction(primes, d):
    h = min(len(primes), 2*d)
    used = primes[:h]
    whole = prod(used)
    pairs = []
    for row in combinations(used[1:], h//2-1):
        first = used[0]*prod(row)
        pairs.append((first, whole//first))
    return pairs


def search(k, d):
    # Independently retain all unordered pairs of disjoint nonempty subsets.
    # A pair with spare space on a card and an unused prime is dominated.
    full = (1 << k)-1
    pool = [x for x in range(1, full+1) if x.bit_count() <= d]
    pairs = [(a, b) for a, b in combinations(pool, 2) if not a & b
             and (a | b).bit_count() == min(k, 2*d)]
    adj = [0]*len(pairs)
    for i, (a, b) in enumerate(pairs):
        for j, (x, y) in enumerate(pairs[:i]):
            if a & x and a & y and b & x and b & y:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    best = 0

    def grow(todo, size):
        nonlocal best
        best = max(best, size)
        # Greedy independent color classes bound any clique in each prefix.
        prefix = todo
        order = []
        color = 0
        while todo:
            color += 1
            available = todo
            while available:
                bit = available & -available
                i = bit.bit_length()-1
                order.append((i, color))
                todo ^= bit
                available &= ~(bit | adj[i])
        for i, bound in reversed(order):
            if size + bound <= best:
                break
            prefix ^= 1 << i
            grow(prefix & adj[i], size+1)

    grow((1 << len(pairs))-1, 0)
    return best


def audit():
    primes = (2, 3, 5, 7, 11, 13)
    for k in range(2, 7):
        counts = []
        for d in range(1, k+1):
            pairs = construction(primes[:k], d)
            expected = capacity(k, d)
            assert len(pairs) == search(k, d) == expected
            hands = [x for pair in pairs for x in pair]
            assert all(sum(x % p == 0 for p in primes) <= d for x in hands)
            for i, j in combinations(range(len(hands)), 2):
                assert (gcd(hands[i], hands[j]) == 1) == (i//2 == j//2)
            counts.append(expected)
        print("Primes", k, "capacities", counts)


def replay():
    calls = peak = 0
    for k in (4, 5):
        primes = (2, 3, 5, 7, 11)[:k]
        pairs = construction(primes, k)
        labels = [x for pair in pairs for x in pair]
        # Delete one vertex from the next larger pattern. Its surviving
        # partner meets every support. No local support cap in this test.
        labels.append(prod(primes))
        print(k, pairs, "unpaired", labels[-1])
        for i, j in combinations(range(len(labels)), 2):
            a, b = labels[i], labels[j]
            body = app(GCD, numeral(a), numeral(b))
            obs, steps = reduce_both(app(EQUAL, body, I, "y", "n"), 500000)
            assert obs == ("y" if i//2 == j//2 else "n")
            assert (obs == "y") == (gcd(a, b) == 1)
            peak = max(peak, steps)
            calls += 1
    print("SK checks", calls, "peak", peak)


if __name__ == "__main__":
    audit()
    replay()
