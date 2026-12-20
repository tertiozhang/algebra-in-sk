"""Measure one-sided changes along repeated sums, without rounding logarithms."""
from itertools import product
from math import log, prod

from circle_order import LE
from clock_bit import abstract
from forced_sums import swap
from natural_numbers import B, I, app, numeral
from partitions import number
from sk_engine import reduce_both

# Feed successive labels to a continuation holding previous, numerator, denominator.
DROP = abstract("ab", app("u", "x", app(B, "p", "a"), app(B, "x", "b")))
STEP = abstract("xup", app(LE, "p", "x", ("u", "x"), DROP))
END = abstract("pabz", app("z", "a", "b"))
SHOW = abstract("ab", app("pair", app("a", "f", "x"), app("b", "f", "x")))


def measure(row):
    k = END
    for x in reversed(row):
        k = app(STEP, numeral(x), k)
    out, steps = reduce_both(app(k, I, I, I, SHOW), 100_000)
    assert out[0][0] == "pair"
    return number(out[0][1]), number(out[1]), steps


def direct(row):
    pairs = [(x, y) for x, y in zip(row, row[1:]) if x > y]
    return prod(x for x, _ in pairs), prod(y for _, y in pairs)


def build():
    from analyze import fmt
    return {key: fmt(value).upper() for key, value in dict(step=STEP, end=END).items()}


def check():
    costs = []
    for row in product(range(1, 5), repeat=4):
        a, b, steps = measure(row)
        assert (a, b) == direct(row)
        costs.append(steps)
    sample = [swap(i) for i in range(1, 9)]
    assert sample == [1, 2, 3, 4, 7, 6, 5, 8]
    assert measure(sample)[:2] == (42, 30)
    print("SK rows, max steps, example", len(costs), max(costs), measure(sample))

    # Check the exact block-product inequality before taking any logarithms.
    for model in (lambda n: n, swap, lambda n: n*n):
        for b in range(2, 10):
            for n in range(1, 21):
                row = [model(i) for i in range(1, b*n+1)]
                assert row[b-1::b] == [model(b)*x for x in row[:n]]
                left = prod(row)
                right = prod(row[b-1::b])**b
                numerator, denominator = direct(row)
                # The rising product is row[-1] times the falling product.
                assert left*denominator**(b-1) <= right*numerator**(b-1)
                assert right*denominator**(b-1) <= left*(row[-1]*numerator)**(b-1)
    floor = log(7/5)/(4+log(5, 2))
    print("lower bound for the limsup under the swap", floor)
    row = [swap(i) for i in range(1, 4097)]
    print("finite average", sum(log(x/y) for x,y in zip(row,row[1:]) if x>y)/len(row))


if __name__ == "__main__":
    check()
