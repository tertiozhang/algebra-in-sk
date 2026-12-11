"""Reverse a divisibility switchboard and read its period from its first lit lamp."""
from collections import Counter
from itertools import product

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, I, K, NEXT, app, numeral
from number_steps import ZERO
from partitions import CONS, FOLD, NIL, reduce_both


# A board is a Scott list of selectors, one for each positive integer up to N.
NOT = abstract("b", app("b", ZERO, K))
CELL = abstract("fvu", app("u", abstract("bt", app(CONS, ("f", "b"), ("v", "t"))), NIL))
COPY = CELL, I
FLIP = CELL, NOT
# w = button number minus one. Copy w sites, flip one, repeat until the list ends.
PERIOD = abstract("gw", app("w", COPY, (FLIP, app("g", "g", "w"))))
PULSE = PERIOD, PERIOD
OUTWARD = abstract("fp", app(B, "p", "f"))
INWARD = B
act = app("o", app("g", "g", "o", (NEXT, "w")), app("b", (PULSE, "w"), I), "t")
SWEEP = abstract("gowu", app("u", abstract("bt", app(CONS, "b", act)), NIL))
BOARD = abstract("o", app(SWEEP, SWEEP, "o", ZERO))
LIGHT = BOARD, OUTWARD
RECOVER = BOARD, INWARD
READ_CELL = abstract("bt", app("b", "l", "d", "t"))
READ_BOARD = abstract("lde", app(FOLD, READ_CELL, "e"))
CLIP = abstract("n", app("n", COPY, (K, NIL)))
dark_tail = abstract("g", app(CONS, ZERO, ("g", "g")))
ENDLESS = app(CONS, K, (dark_tail, dark_tail))


def encode(row):
    u = NIL
    for value in reversed(row):
        u = app(CONS, K if value else ZERO, u)
    return u


def observe(t):
    out, cost = reduce_both(app(READ_BOARD, "lit", "dark", "end", t))
    row = []
    while out != "end":
        state, out = out
        assert state in ("lit", "dark")
        row.append(state == "lit")
    return tuple(row), cost


def light(row):
    return tuple(sum(row[d-1] for d in range(1, n+1) if n % d == 0) % 2
                 for n in range(1, len(row)+1))


def inverse(row):
    """Toggle once for each squarefree quotient; independent of the SK sweep."""
    n = len(row)
    free = [True]*(n+1)
    for p in range(2, n+1):
        for j in range(p*p, n+1, p*p):
            free[j] = False
    return tuple(sum(row[m//d-1] for d in range(1, m+1) if free[d] and m%d == 0) % 2
                 for m in range(1, n+1))


def jump(row, q):
    """Direct power-quotient formula, for q a power of two."""
    assert q > 0 and q & (q-1) == 0
    out = list(row)
    for base in range(2, len(row)+1):
        factor = base**q
        if factor > len(row):
            break
        for m in range(factor, len(row)+1, factor):
            out[m-1] ^= row[m//factor-1]
    return tuple(out)


def period(row):
    first = next((i for i,lit in enumerate(row, 1) if lit), None)
    q = 1
    while first is not None and first * 2**q <= len(row):
        q *= 2
    return q


def audit():
    boards = 0
    for n in range(11):
        counts = Counter()
        for row in product(range(2), repeat=n):
            image = light(row)
            assert inverse(image) == row and light(inverse(row)) == row
            cursor, length = image, 1
            while cursor != row:
                cursor = light(cursor)
                length += 1
                assert length <= 8
            assert length == period(row)
            counts[length] += 1
            cursor = row
            for i in range(1, 9):
                cursor = light(cursor)
                if i in (1, 2, 4, 8):
                    assert cursor == jump(row, i)
            boards += 1
        for q in (1, 2, 4, 8):
            assert sum(v for k,v in counts.items() if q % k == 0) == 2**(n-n//2**q)

    # Check the jump at 16 and 256, including a board whose first lit site is 3.
    for first in (1, 3):
        for threshold in (16, 256):
            for n in (first*threshold-1, first*threshold):
                row = tuple(i in (first, first+1) for i in range(1, n+1))
                cursor = light(row)
                length = 1
                while cursor != row:
                    cursor = light(cursor)
                    length += 1
                    assert length <= 16
                assert length == period(row)
    steps = []
    for n in range(5):
        for row in product(range(2), repeat=n):
            encoded = encode(row)
            for term, goal in ((LIGHT, light(row)), (RECOVER, inverse(row))):
                out, cost = observe((term, encoded))
                assert out == goal
                steps.append(cost)
    for n, pressed in ((6,(2,3)), (8,(1,4)), (12,(2,3,4)), (16,(1,))):
        row = tuple(i in pressed for i in range(1,n+1))
        encoded = encode(row)
        for term, goal in (((LIGHT,encoded),light(row)), ((RECOVER,encoded),inverse(row)),
                           ((RECOVER,(LIGHT,encoded)),row), ((LIGHT,(LIGHT,encoded)),jump(row,2))):
            out, cost = observe(term)
            assert out == goal
            steps.append(cost)
    for q, n in ((0,4), (1,5), (2,9), (4,16), (8,8)):
        # Reduce only a finite window of the same closed infinite input.
        window = app(CLIP, numeral(n), app(numeral(q), LIGHT, ENDLESS))
        out, cost = observe(window)
        start = (True,) + (False,)*(n-1)
        assert out == (jump(start,q) if q else start)
        steps.append(cost)
    print("exhaustive boards, two-reducer observations, peak steps:", boards,len(steps),max(steps))


def build():
    return {name: fmt(term).upper() for name,term in
            dict(light=LIGHT, recover=RECOVER, read=READ_BOARD).items()}


if __name__ == "__main__":
    audit()
