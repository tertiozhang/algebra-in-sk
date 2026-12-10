"""Reorder arguments in SK. Read inversions and parity without inspecting a swap history."""
from itertools import permutations, product

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import Z, ZERO
from partitions import CONS, FOLD, NIL, convert, number, reduce_both

SWAP = abstract("hxy", app("h", "y", "x"))
# In B p h x = p (h x), x stays in front. B alone shifts the whole action.
PUSH = abstract("p", app(B, SWAP, (B, "p")))
MOVE = abstract("n", app("n", PUSH, I))
ACROSS = abstract("np", app(B, (B, "p"), (MOVE, "n")))
BLOCK = abstract("mn", app("m", (ACROSS, "n"), I))

# Apply a router to an n-argument collector and the labels 1 through n.
END = abstract("h", ("h", NIL))
TAKE = abstract("ghx", ("g", app(B, "h", (CONS, "x"))))
FEED = abstract("ghx", app("g", ("h", "x"), (NEXT, "x")))
ROW = abstract("np", app("n", FEED, K, ("p", app("n", TAKE, END, I)), I))

# For each label count the smaller labels on its right.
TICK = abstract("xyu", choose(V6, "x", "y", "u", "u", (NEXT, "u")))
HEAD = abstract("gxt", app(PLUS, app(FOLD, (TICK, "x"), ZERO, "t"),
                           app("g", "g", "t")))
SCAN = abstract("gt", app("t", (HEAD, "g"), ZERO))
INV = abstract("np", app(SCAN, SCAN, app(ROW, "n", "p")))
PARITY = abstract("np", app(INV, "n", "p", Z, ZERO))


def read(term):
    return number(reduce_both(app(term, "f", "x"))[0])


def inspect(n, router):
    args = numeral(n), router
    return (convert(app(ROW, *args))[0], read(app(INV, *args)), read(app(PARITY, *args)))


def build():
    terms = dict(swap=SWAP, block=BLOCK, row=ROW, inv=INV, parity=PARITY)
    return {name: fmt(t).upper() for name, t in terms.items()}


def direct(p):
    # Positions are zero-based in the test harness. SK labels start at 1.
    names = "abcd"[:len(p)]
    return abstract("h"+names, app("h", *(names[i] for i in p)))


def cycles(p):
    remaining = set(range(len(p)))
    count = 0
    while remaining:
        i = min(remaining)
        while i in remaining:
            remaining.remove(i)
            i = p[i]
        count += 1
    return count


def audit():
    assert tuple(map(leaves, (SWAP, BLOCK, ROW, INV, PARITY))) == (10, 61, 124, 722, 747)
    assert reduce_both(app(B, "p", "h", "x"))[0] == ("p", ("h", "x"))
    group = {p: direct(p) for p in permutations(range(4))}
    for p, f in group.items():
        inv = sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        assert inspect(4, f) == (tuple(i+1 for i in p), inv, (4-cycles(p)) % 2)
        for q, g in group.items():
            fg = app(B, f, g)
            expected = tuple(p[i] for i in q)
            assert reduce_both(app(fg, "h", *"abcd"))[0] == app("h", *("abcd"[i] for i in expected))
            assert read(app(PARITY, numeral(4), fg)) == (cycles(p)+cycles(q)) % 2
    for m, n in product(range(5), repeat=2):
        a, b = numeral(m), numeral(n)
        out = tuple(range(m+1, m+n+1)) + tuple(range(1, m+1))
        row, inv, odd = inspect(m+n, app(BLOCK, a, b))
        assert row == out and inv == read(app(B, a, b)) == m*n and odd == m*n % 2
    # Swapping equal entries is indistinguishable from leaving them in place.
    assert reduce_both(app(SWAP, "h", "x", "x"))[0] == reduce_both(app(I, "h", "x", "x"))[0]
    assert read(app(PARITY, numeral(2), SWAP)) == 1
    assert read(app(PARITY, numeral(2), I)) == 0
    first, second = SWAP, (B, SWAP)
    word = app(B, app(B, first, second), first)
    assert inspect(3, word) == inspect(3, direct((2, 1, 0))) == ((3, 2, 1), 3, 1)
    print("24 permutations, 576 compositions, 25 block interchanges, repeated-label counterexample")


if __name__ == "__main__":
    audit()
