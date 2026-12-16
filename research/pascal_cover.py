"""Shortest interior GCD witnesses in Pascal rows, without fixing column 1."""
import argparse
from functools import cache
from itertools import combinations, product
from math import comb, gcd, isqrt

from analyze import fmt
from clock_bit import abstract
from natural_numbers import K, I, app, numeral
from number_choice import V6, choose
from partitions import number, reduce_both
from pascal_gcd import shortest


YES, NO = K, (K, I)
DIGIT = abstract("ab", choose(V6, "a", "b", YES, YES, NO))
BOTH = abstract("ab", app("a", "b", NO))
EITHER = abstract("ab", app("a", YES, "b"))
KEEP = abstract("bjt", app("b", ("j", "t"), "t"))


def fold(op, items, end):
    for t in reversed(list(items)):
        end = app(op, t, end)
    return end


def clear(n, i, p):
    """Select the first branch if p does not divide the coefficient."""
    assert 0 <= i <= n and p >= 2
    digits = []
    while n:
        digits.append(app(DIGIT, numeral(i % p), numeral(n % p)))
        n, i = n//p, i//p
    return fold(BOTH, digits, YES)


def certified(n, cols, tests):
    return fold(BOTH, (fold(EITHER, (clear(n, i, p) for i in cols), NO)
                       for p in tests), YES)


def search_term(rows):
    # Three disjoint supports in row 66 force a small product of choices.
    rest = "z"
    for i, j in product(sorted(rows[3]), sorted(rows[11])):
        test = certified(66, (2, i, j), rows)
        rest = app(KEEP, test, app("h", numeral(i), numeral(j)), rest)
    return abstract("hz", rest)


def build():
    return {name: fmt(t).upper() for name, t in
            [("digit", DIGIT), ("both", BOTH), ("either", EITHER), ("keep", KEEP)]}


def primes(n):
    return [p for p in range(2, n+1) if all(p % d for d in range(2, isqrt(p)+1))]


def support(n, p):
    """Lucas digit boxes, restricted by reflection to the left half."""
    positions = [0]
    place = 1
    while place <= n//2:
        top = (n//place) % p
        positions = [j+d*place for j in positions
                     for d in range(min(top, (n//2-j)//place)+1)]
        place *= p
    return frozenset(positions) - {0}


def core(n):
    """Target GCD 1 only. A smaller support implies every test containing it."""
    rows = {}
    for p in primes(n):
        s = support(n, p)
        if not s:
            raise ValueError("Prime power row")
        if any(t <= s for t in rows.values()):
            continue
        rows = {r: t for r, t in rows.items() if not s < t}
        rows[p] = s
    return rows


def witness(rows, fixed=()):
    """One best completion. Merge columns covering the same remaining tests."""
    @cache
    def visit(todo):
        if not todo:
            return ()
        p = min(todo, key=lambda r: (len(rows[r]), r))
        options = {}
        for i in sorted(rows[p]):
            rest = frozenset(r for r in todo if i not in rows[r])
            options.setdefault(rest, i)
        return min(((i,)+visit(rest) for rest, i in options.items()),
                   key=lambda v: (len(v), v))
    need = frozenset(p for p, s in rows.items() if s.isdisjoint(fixed))
    return tuple(sorted(fixed+visit(need)))


def survey(limit):
    losses = []
    for n in range(2, limit+1):
        if sum(n % p == 0 for p in primes(n)) < 2:
            continue
        rows = core(n)
        x = witness(rows)
        y = witness(rows, (1,))
        assert len(y) == len(shortest(n))
        masks = [digit_mask(n, p) for p in rows]
        assert minimum(masks, len(x)-1) is None
        assert len(minimum(masks, len(x))) == len(x)
        for cols in (x, y):
            assert gcd(*(comb(n, i) for i in cols)) == 1
        assert len(x) <= len(y) <= len(x)+1
        if len(y) > len(x):
            losses.append(n)
    return losses

def digit_mask(n, p):
    """Pack all allowed exponents of each digit in one geometric sum."""
    mask, place = 1, 1
    while place <= n//2:
        d = (n//place) % p
        mask *= ((1 << ((d+1)*place))-1) // ((1 << place)-1)
        place *= p
    return mask & ((1 << (n//2+1))-2)


def minimum(tests, budget=None):
    """Split allowed positions by their remaining tests. Zero is impossible."""
    @cache
    def solve(todo, left):
        if not todo:
            return ()
        if left == 0:
            return None
        if left == 1:
            common = -1
            for t in todo:
                common &= t
                if not common:
                    return None
            return ((common & -common).bit_length()-1,)
        choices = {frozenset(): min(todo, key=int.bit_count)}
        for t in todo:
            split = {}
            for rest, m in choices.items():
                if m & t:
                    split[rest] = m & t
                if m & ~t:
                    split[rest | {t}] = m & ~t
            choices = split
        best = None
        for rest, m in sorted(choices.items(), key=lambda kv: len(kv[0])):
            tail = solve(rest, left-1)
            if tail is not None:
                best = ((m & -m).bit_length()-1,)+tail
                left = len(best)-1
                if not left:
                    break
        return best
    if 0 in tests:
        return None
    answer = solve(frozenset(tests), len(tests) if budget is None else budget)
    solve.cache_clear()
    return answer


def scan(limit):
    factors = [set() for _ in range(limit+1)]
    for p in primes(limit):
        for t in range(p, limit+1, p):
            factors[t].add(p)
    last = 2
    for n in range(3, limit+1):
        if factors[n] == {n}:
            last = n
            continue
        if len(factors[n]) < 3 or min(factors[n]) > n-last:
            continue
        basic = [digit_mask(n, p) for p in sorted(factors[n])]
        slots = len(minimum(basic))
        if slots < 3:
            continue
        useful = 0
        for m in basic:
            useful |= m
        # The last prime forces an early column. Every chosen column must
        # help with a prime of n. The early entry bounds all extra tests.
        early = useful & ((1 << (n-last+1))-1)
        while early:
            i = (early & -early).bit_length()-1
            early ^= 1 << i
            tests = [m for m in basic if not m & (1 << i)]
            entry = comb(n, i)
            for p in sorted(set.union(*factors[n-i+1:n+1])-factors[n]):
                if entry % p == 0:
                    tests.append(useful & digit_mask(n, p))
            rest = minimum(tests, slots-1)
            if rest is not None and len(rest) == slots-1:
                answer = tuple(sorted((i,)+rest))
                assert gcd(*(comb(n, j) for j in answer)) == 1
                yield n, answer
                break


def check_sk():
    rows = core(66)
    assert set(rows) == {2, 3, 5, 11, 13} and rows[2] == {2}
    assert all(rows[p].isdisjoint(rows[q]) for p, q in combinations((2, 3, 11), 2))
    costs = []
    for i in range(1, 34):
        for p in rows:
            out, cost = reduce_both(app(clear(66, i, p), "hit", "miss"))
            assert out == ("hit" if comb(66, i) % p else "miss")
            costs.append(cost)
    tag = abstract("ij", app("pair", app("i", "f", "x"), app("j", "f", "x")))
    result, steps = reduce_both(app(search_term(rows), tag, "end"))
    (((label, a), b), tail) = result
    assert label == "pair" and (number(a), number(b)) == (27, 11) and tail == "end"
    print(len(costs), "digit tests up to", max(costs), "steps, SK filter", steps)


def later_witness():
    """Neither 1 nor 2 can appear, by two short disjointness certificates."""
    n = 35238
    for i, tests in [(1, (2, 3, 7, 839)), (2, (3, 7, 167, 839))]:
        assert all(comb(n, i) % p == 0 and p in primes(839) for p in tests)
        sets = [support(n, p) for p in tests]
        assert all(a.isdisjoint(b) for a, b in combinations(sets, 2))
    assert gcd(*(comb(n, i) for i in (3, 1477, 2338, 17619))) == 1


def small_check():
    # Plain binomial coefficients, without any digit or support pruning.
    triples = []
    for n in range(2, 67):
        row = [comb(n, i) for i in range(1, n//2+1)]
        for p in primes(n):
            good = {i for i, v in enumerate(row, 1) if v % p}
            assert support(n, p) == good
            assert digit_mask(n, p) == sum(1 << i for i in good)
        if gcd(*row) != 1:
            continue
        best = witness(core(n))
        for k in range(1, len(best)):
            assert all(gcd(*t) != 1 for t in combinations(row, k))
        if n == 66:
            triples = [t for t in combinations(range(1, 66), 3)
                       if gcd(*(comb(n, i) for i in t)) == 1]
    assert len(triples) == 8
    assert {tuple(sorted(min(i, 66-i) for i in t)) for t in triples} == {(2, 11, 27)}
    print("Eight triples under reflection:", triples)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=12000)
    args = parser.parse_args()
    small_check()
    later_witness()
    assert survey(512) == [66]
    check_sk()
    results = list(scan(args.limit))
    sample = [66, 6666, 6786, 8322, 10746]
    assert [n for n, _ in results if n <= 12000] == [n for n in sample if n <= args.limit]
    for row, columns in results:
        print(row, columns)
    print(len(results), "losses through", args.limit)
