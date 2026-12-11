"""Josephus step two as an odd-part bijection and a stream of inverse sizes."""
from collections import deque
from itertools import islice

from analyze import fmt
from clock_bit import abstract
from divisor_levels import SUB
from natural_numbers import B, I, K, NEXT, PLUS, TWO, app, numeral
from number_order import match
from number_division import DIV
from number_steps import ZERO
from partitions import CONS, NIL, convert, number, reduce_both

DOUBLE = B, TWO
ODD = abstract("a", (NEXT, (DOUBLE, "a")))
MIRROR = abstract("na", app(SUB, (ODD, "n"), "a"))
LE = abstract("ab", app(match("a", "b"), (K, K), ZERO))

# Stop at the first value strictly greater than the bound, including equality in the loop.
GROW = abstract("gnd", app(LE, "d", "n", app("g", "g", "n", (DOUBLE, "d")), "d"))
RISE = GROW, GROW
PICK = abstract("nj", app(MIRROR, "n", app(RISE, "n", (ODD, app(SUB, "n", "j")))))
# For y positive, return (odd_part(y)-1)/2 directly on the final odd division.
branch = abstract("qr", app("r", (K, "q"), app("g", "g", "q")))
STRIP = abstract("gy", app(DIV, "y", TWO, branch))
BACK = STRIP, STRIP
WHEN = abstract("nx", app(SUB, "n", (BACK, app(MIRROR, "n", "x"))))

MORE = abstract("gbd", app(CONS, app(PLUS, "b", "d"), app("g", "g", "b", (DOUBLE, "d"))))
STREAM = MORE, MORE
one = app(CONS, app(PLUS, "r", "b"), NIL)
odd_sizes = app(STREAM, "b", app(RISE, "b", (ODD, "r")))
family = abstract("bt", app("t", (K, odd_sizes), app(LE, "b", "r", one, NIL)))
SIZES = abstract("rx", app(DIV, "x", TWO, family))
COPY = abstract("fl", app("l", abstract("yt", app(CONS, "y", ("f", "t"))), NIL))
CLIP = abstract("n", app("n", COPY, (K, NIL)))


def queue_order(n):
    live = deque(range(1, n + 1))
    order = []
    while live:
        live.rotate(-1)
        order.append(live.popleft())
    return order


def rise(bound, d):
    while d <= bound:
        d *= 2
    return d


def from_end(n, x):
    y = 2*n + 1 - x
    while y % 2 == 0:
        y //= 2
    return y // 2


def inverse_sizes(r, x):
    b, odd = divmod(x, 2)
    if odd:
        d = rise(b, 2*r + 1)
        while True:
            yield b + d
            d *= 2
    elif r >= b:
        yield r + b


def read(term):
    out, steps = reduce_both(app(term, "f", "x"))
    return number(out), steps


def audit():
    # A physical queue supplies both the permutation and an independent preimage table.
    limit = 256
    inverse = {}
    visits = 0
    for n in range(1, limit+1):
        order = queue_order(n)
        for j, x in enumerate(order, 1):
            r = n-j
            assert 2*n+1-rise(n, 2*r+1) == x
            assert from_end(n, x) == r
            inverse.setdefault((r,x), []).append(n)
            visits += 1
        top = 1 << (n.bit_length()-1)
        assert order[-1] == 2*(n-top)+1
    for r in range(limit):
        for x in range(1,limit+1):
            sizes = []
            for n in inverse_sizes(r,x):
                if n > limit:
                    break
                sizes.append(n)
            assert sizes == inverse.get((r,x), [])
    print("queue positions / bounded inverse queries:", visits, limit**2)

    costs = []
    for n in range(1, 9):
        term_n = numeral(n)
        for j,x in enumerate(queue_order(n), 1):
            for term,expected in ((app(PICK,term_n,numeral(j)), x),
                                  (app(WHEN,term_n,numeral(x)), j)):
                value,steps = read(term)
                assert value == expected
                costs.append(steps)
    for r,x in ((0,1),(0,2),(0,7),(2,4),(2,5),(1,6),(2,11)):
        for depth in (0,1,4):
            result,steps = convert(app(CLIP,numeral(depth),app(SIZES,numeral(r),numeral(x))))
            assert result == tuple(islice(inverse_sizes(r,x),depth))
            costs.append(steps)
    for n,j in ((1,1),(5,3),(7,4)):
        value,steps = read(app(WHEN,numeral(n),app(PICK,numeral(n),numeral(j))))
        assert value == j
        costs.append(steps)
    print("dual-reducer observations / peak steps:", len(costs), max(costs))


def build():
    return {name:fmt(term).upper() for name,term in
            (("pick",PICK), ("when",WHEN), ("sizes",SIZES), ("clip",CLIP))}


if __name__ == "__main__":
    audit()
