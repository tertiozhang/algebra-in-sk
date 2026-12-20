"""Reversible edits on streams of exact coprime split counts."""
from analyze import fmt
from number_steps import P
from clock_bit import abstract, NOT
from divisor_levels import DIFF
from forward_steps import AT, UNIT, PAD
from natural_numbers import NEXT, I, app, numeral, K
from partitions import number
from prufer_trees import QUOT
from sk_engine import reduce_both
from split_residues import BLOCK, row

# u = t - shift(d,u). The shift guards every recursive demand.
LOOP = abstract("gdt", app(DIFF, DIFF, "t", app("d", PAD, app("g", "g", "d", "t"))))
UNDO = LOOP, LOOP
READ = abstract("dt", app(AT, "d", "t"))
PEEL = abstract("dt", app(READ, "d", "t", (UNDO, "d"), "t"))
ADVANCE = abstract("hdt", app("h", (NEXT, "d"), app(PEEL, "d", "t")))
COUNT = abstract("dt", app(P, "d", ADVANCE, READ, I, "t"))
bit = app(QUOT, "v", "c")
choice = app(bit, NOT, K, (BLOCK, "d"), (UNDO, "d"))
EDIT = abstract("dcvt", app("c", choice, "t"))
FLIP = abstract("dct", app(EDIT, "d", "c", app(COUNT, "d", "t"), "t"))
LOCAL = abstract("dct", app(EDIT, "d", "c", app(READ, "d", "t"), "t"))


def stream(shape):
    t = UNIT
    for d in shape:
        t = app(BLOCK, numeral(d), t)
    return t


def read(t, n, limit=500000):
    result, cost = reduce_both(app(AT, numeral(n), t, "f", "x"), limit)
    return number(result), cost


def flip(n, c):
    return n+c if (n//c)%2 == 0 else n-c


def build():
    terms = dict(flip=FLIP, block=BLOCK, at=AT, unit=UNIT)
    return {name: fmt(t).upper() for name, t in terms.items()}


def check():
    from math import lcm
    for a in range(1, 17):
        for b in range(a+1, 33):
            commutes = all(flip(flip(n, a), b) == flip(flip(n, b), a)
                           for n in range(2*lcm(a,b)))
            assert commutes == (b%(2*a) == 0)
    assert [flip(flip(0,a),b) for a,b in [(1,3),(3,1)]] == [4,2]

    # A tempting local rule reads a coefficient as if it were a multiplicity.
    t = stream((1,1))
    wrong = app(LOCAL, numeral(2), I, t)
    assert read(wrong,2)[0] == 0
    assert read(app(FLIP, numeral(2), I, t),2)[0] == 2

    costs = []
    for shape, d, c in [
        ((),1,1), ((1,),1,1), ((1,1),2,1), ((1,1,2),2,1),
        ((1,2),3,1), ((2,3),2,1), ((),1,2), ((1,1,1),1,2),
        ((1,1,1),3,1), ((),1,3)]:
        term = stream(shape)
        edit = app(FLIP, numeral(d), numeral(c))
        once = edit, term
        twice = edit, once
        changed = tuple(x for x in shape if x != d)+(d,)*flip(shape.count(d), c)
        for program, expected in [(once, row(changed)), (twice, row(shape))]:
            for j, want in enumerate(expected+(0,0)):
                got, steps = read(program,j,3_000_000)
                assert got == want
                costs.append(steps)
    for a,b in [(1,2), (2,1), (1,3), (3,1)]:
        t = app(FLIP, I, numeral(b), app(FLIP, I, numeral(a), UNIT))
        for j,want in enumerate(row((1,)*flip(a,b))+(0,)):
            got, steps = read(t,j)
            assert got == want
            costs.append(steps)
    print("entries and peak contractions", len(costs), max(costs))


if __name__ == "__main__":
    check()
