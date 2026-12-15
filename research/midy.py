"""Recover the prime-power split of a denominator from two decimal blocks."""
from math import gcd, lcm, prod

from natural_numbers import app, numeral
from partitions import FOLD, READ, number
from prime_readings import factors
from repetends import CYCLE, expansion
from sk_engine import reduce_both


def split(m):
    # Local periods predict the two factors without reading the full decimal.
    periods = [(p**e, len(expansion(p**e)[1])) for p, e in factors(m)]
    length = lcm(*(d for _, d in periods))
    if length % 2:
        return length, None
    same = prod(q for q, d in periods if (length // d) % 2 == 0)
    return length, (same, m // same)


def recover(digits):
    assert digits and len(digits) % 2 == 0
    h = len(digits) // 2
    scale = 10**h
    a, b = divmod(int("".join(map(str, digits))), scale)
    same = (scale - 1) // gcd(a + b, scale - 1)
    opposite = (scale + 1) // gcd(b - a, scale + 1)
    assert (same == 1) == (a + b == scale - 1)
    return same, opposite


def replay(m):
    term = app(FOLD, app(READ, "pair", "f", "x"), "end", (CYCLE, numeral(m)))
    t, steps = reduce_both(term, 500000, max_budget=1000000)
    digits = []
    while t != "end":
        (tag, digit), t = t
        assert tag == "pair"
        digits.append(number(digit))
    assert tuple(digits) == expansion(m)[1]
    assert recover(digits) == split(m)[1]
    print(m, "".join(map(str, digits)), recover(digits), steps)


def main():
    tested = even = complementary = 0
    for m in range(2, 301):
        if gcd(m, 10) != 1:
            continue
        length, predicted = split(m)
        assert length == len(expansion(m)[1])
        if predicted is None:
            continue
        even += 1
        complementary += predicted[0] == 1
        for a in range(1, m):
            if gcd(a, m) != 1:
                continue
            r, digits = a, []
            while True:
                digit, r = divmod(10*r, m)
                digits.append(digit)
                if r == a:
                    break
            assert len(digits) == length and recover(digits) == predicted
            tested += 1
    print("denominators with even period, complementary, fractions:", even, complementary, tested)
    for m in (7, 21, 33, 77, 91, 99, 119, 143, 231):
        replay(m)


if __name__ == "__main__":
    main()
