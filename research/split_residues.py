"""Recover exponent multisets from residues of coprime split counts."""
from collections import Counter

from analyze import fmt
from clock_bit import abstract
from forward_steps import UNIT, ZIP, PAD, AT
from natural_numbers import app, numeral
from partitions import number
from sk_engine import reduce_both

BLOCK = abstract("dt", app(ZIP, ZIP, "t", app("d", PAD, "t")))


def read(shape, j):
    stream = UNIT
    for d in shape:
        stream = app(BLOCK, numeral(d), stream)
    out, cost = reduce_both(app(AT, numeral(j), stream, "f", "x"), 500_000)
    return number(out), cost


def row(shape):
    counts = [1]
    for e in shape:
        counts = [x+y for x, y in zip(counts+[0]*e, [0]*e+counts)]
    return tuple(counts)


def witness(m, same=False):
    # Each new prime acts on the signed difference by p minus index dilation.
    diff = Counter({1: m})
    p = 2
    while p <= m:
        if m%p == 0:
            for n, v in list(diff.items()):
                diff[n*p] -= v//p
            while m%p == 0:
                m //= p
        p += 1
    if same:
        for n, v in list(diff.items()):
            diff[2*n] -= v
    return tuple(sorted(diff.elements())), tuple(sorted((-diff).elements()))

def shapes(n, lo=1):
    if not n:
        yield ()
    for x in range(lo, n+1):
        for rest in shapes(n-x, x):
            yield (x,)+rest


def build():
    terms = dict(block=BLOCK, at=AT, unit=UNIT)
    return dict(terms={k: fmt(t).upper() for k,t in terms.items()},
                cases=[dict(m=m, same=s, pair=witness(m, s))
                       for m,s in [(2,False),(3,False),(4,False),(6,False),(2,True)]])


def check():
    # Independent enumeration. For each modulus stop at the first collision.
    todo = {(m,s) for m in range(2, 13) for s in (False,True)}
    seen_count = 0
    for n in range(1,37):
        rows = [(len(a), row(a)) for a in shapes(n)]
        seen_count += len(rows)
        for m, s in sorted(todo):
            keys = {(r if s else 0, tuple(x%m for x in h)) for r,h in rows}
            a,b = witness(m,s)
            assert sum(a) == sum(b) and a != b
            assert not s or len(a) == len(b)
            assert (len(keys) < len(rows)) == (n == sum(a))
            if len(keys) < len(rows):
                assert all((x-y)%m == 0 for x,y in zip(row(a), row(b)))
                print("first", m, s, n)
                todo.remove((m,s))
    assert all(sum(witness(m,s)[0]) > 36 for m,s in todo)
    print("shapes", seen_count)
    costs = []
    for case in build()["cases"]:
        for shape in case["pair"]:
            for j, value in enumerate(row(shape)):
                got, cost = read(shape,j)
                assert got == value
                costs.append(cost)
    print("SK entries, peak steps", len(costs), max(costs))


if __name__ == "__main__":
    check()
