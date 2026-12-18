"""When can a finite multiplication table act faithfully on a free SK input?"""
from collections import Counter
from functools import cache
from itertools import product

from clock_bit import abstract, leaves
from missing_step import points
from natural_numbers import I, K, app
from partitions import reduce_both


@cache
def tuple_term(n):
    names = tuple("a"+str(i) for i in range(n))
    return abstract(names+("out",),app("out",*names))


@cache
def route(indices):
    """Pull a tuple of observations back along a finite map."""
    n = len(indices)
    cells = points(n)
    fields = [("p",cells[i]) for i in indices]
    return abstract("p",app(tuple_term(n),*fields))


def unit(n):
    return tuple(range(n))


def adjoin(table):
    n = len(table)
    return (unit(n+1),)+tuple((i+1,)+tuple(1+x for x in row)
                              for i,row in enumerate(table))


def associate(table):
    n = len(table)
    return all(table[z][c]==table[a][table[b][c]]
               for a,row in enumerate(table) for b,z in enumerate(row)
               for c in range(n))


def has_units(table):
    """A nonidentity product returning the global identity, for a finite monoid."""
    return any(0 in row[1:] for row in table[1:])


def compile_table(table, *, global_identity=False):
    """Use coordinates indexed by the monoid or by a semigroup with fresh 1."""
    table = tuple(map(tuple,table))
    n = len(table)
    if (not n or any(len(row)!=n or any(x not in range(n) for x in row)
                     for row in table) or not associate(table)):
        raise ValueError("expected a nonempty associative table on 0,...,n-1")
    monoid = table[0] == unit(n) and all(row[0]==i for i,row in enumerate(table))
    if global_identity and not monoid:
        raise ValueError("place the designated identity at 0")
    if global_identity and has_units(table):
        raise ValueError("nontrivial unit cannot act faithfully with global identity")
    rows = table if monoid else adjoin(table)
    ops = tuple(route(col) for col in zip(*rows))
    if global_identity:
        return (I,)+ops[1:]
    return ops if monoid else ops[1:]


def nf(t):
    return reduce_both(t,100_000)[0]


@cache
def behavior(f):
    return nf((f,"p"))


@cache
def compose(f,g):
    return nf((f,(g,"p")))


def verify(table, ops):
    normal = tuple(map(behavior,ops))
    assert len(set(normal))==len(ops)
    for i,row in enumerate(table):
        for j,k in enumerate(row):
            assert compose(ops[i],ops[j])==normal[k]
    return len(ops)**2

def monoids(n):
    for cells in product(range(n),repeat=(n-1)**2):
        row = iter(cells)
        table = (unit(n),)+tuple((i,)+tuple(next(row) for _ in range(n-1))
                                for i in range(1,n))
        if associate(table):
            yield table


def semigroups(n):
    for cells in product(range(n),repeat=n*n):
        table = tuple(cells[i:i+n] for i in range(0,n*n,n))
        if associate(table):
            yield table


def audit():
    checks = 0
    for n in range(1,5):
        classes = Counter()
        for t in monoids(n):
            bad = has_units(t)
            classes[bad] += 1
            assert bad == any(t[i][j]==t[j][i]==0 for i in range(1,n) for j in range(1,n))
            ops = compile_table(t)
            assert behavior(ops[0]) != "p"
            checks += verify(t,ops)
            if bad:
                try:
                    compile_table(t,global_identity=True)
                except ValueError as e:
                    assert "nontrivial unit" in str(e)
                else:
                    raise AssertionError("accepted a nontrivial unit")
            else:
                ops = compile_table(t,global_identity=True)
                assert behavior(ops[0])=="p"
                checks += verify(t,ops)
        print("Monoids, identity labeled 0:",n, sum(classes.values()),
              "global possible:",classes[False])
    for n in range(1,4):
        total = 0
        for t in semigroups(n):
            total += 1
            checks += verify(t,compile_table(t))
        print("Semigroups:",n,total)
    print("Products verified:",checks,"distinct evaluations:",compose.cache_info().misses)

    # The previously hand-built mirror is the two-element cyclic table.
    from eraser_slots import SWAP
    e,s = compile_table(((0,1),(1,0)))
    assert s == SWAP
    assert compose(s,s) == behavior(e) != "p"
    assert nf((s,(s,(s,"p")))) == behavior(s)
    print("Two-element cyclic table:",leaves(e),leaves(s))

    # A one-sided inverse is possible outside a finite multiplication table.
    projector = abstract("p",("p",K))
    duplicate = abstract("x",app(tuple_term(2),"x","x"))
    assert compose(projector,duplicate) == "p"
    assert compose(duplicate,projector) != "p"


if __name__ == "__main__":
    audit()
