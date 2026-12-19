"""Which changes of the full-LCM coefficient identify a set of rules?"""
from itertools import combinations
from math import lcm, prod

from analyze import fmt
from branch_ring import DIAL, SUB
from clock_bit import I, abstract
from edge_bound import SLOTS, ZERO, ONE
from natural_numbers import app
from overlap_weight import YES, NO, merged
from sk_engine import reduce_both

# A table takes one selector per prime. YES chooses the absent branch first.
PAIR = abstract("uvb", app("b", "u", "v"))
LIFT = abstract("dfgb", app("d", ("f", "b"), ("g", "b")))
AXIS = abstract("drhb", app("b", ("r", ("h", YES)),
                            app("d", ("r", ("h", YES)), ("r", ("h", NO)))))


def transform(n):
    d, r = SUB, I
    for _ in range(n):
        d, r = (LIFT, d), app(AXIS, d, r)
    return r


def packed(values):
    if len(values) == 1:
        return ONE if values[0] else ZERO
    return app(PAIR, packed(values[::2]), packed(values[1::2]))


def read(table, n, mask):
    choices = [NO if mask >> i & 1 else YES for i in range(n)]
    marks = ["out"+c for c in SLOTS]
    out, steps = reduce_both(app(DIAL, app(table, *choices), *marks), 100000)
    pos = marks.index(out)
    return (pos if pos < 5 else pos-9), steps


def minimal(sets):
    return tuple(sorted(a for a in set(sets) if not any(a != b and a & b == b for b in sets)))


def signature(rows, n):
    return tuple(int(all(a & r for r in rows)) for a in range(1 << n))


def signed(values, n):
    data = list(values)
    for i in range(n):
        for j in range(1 << n):
            if j >> i & 1:
                data[j] = data[j ^ (1 << i)] - data[j]
    return tuple(data)


def recover(f):
    full = len(f)-1
    return minimal([full ^ a for a, value in enumerate(f) if not value])


def families(powers):
    """Irredundant lists with the specified LCM. Enumerate by divisibility."""
    ceiling = prod(powers)
    divisors = [a for a in range(2, ceiling+1) if ceiling % a == 0]

    def visit(xs, rest, top):
        if top == ceiling:
            yield xs
        for j, x in enumerate(rest):
            yield from visit(xs+(x,), [d for d in rest[j+1:] if d % x], lcm(top, x))
    yield from visit((), divisors, 1)


def audit(powers, primes):
    n, top = len(powers), prod(powers)
    ds = [top // prod(p for i, p in enumerate(primes) if a >> i & 1)
          for a in range(1 << n)]
    cases, classes = [], {}
    for xs in families(powers):
        rows = minimal([sum(1 << i for i, q in enumerate(powers) if x % q == 0)
                        for x in xs])
        f = signature(rows, n)
        assert f == tuple(int(all(d % x for x in xs)) for d in ds)
        base = merged(xs).get(top, 0)
        delta = tuple(merged(xs+(d,)).get(top, 0)-base for d in ds)
        assert delta == signed(f, n) and delta[-1] == -base
        assert signed(delta, n) == f and recover(f) == rows
        if rows in classes:
            assert classes[rows] == delta
        classes[rows] = delta
        cases.append(dict(xs=xs, rows=rows, base=base, f=f, delta=delta))
    return cases, classes


def designs(classes, n, repeated):
    # Baseline is known. Only nonempty proper sets are probes.
    full = (1 << n)-1
    bad = bytearray(1 << (full-1))
    for a, b in combinations(classes.values(), 2):
        if a[full] == b[full]:
            diff = sum(1 << (i-1) for i in range(1, full) if a[i] != b[i])
            bad[diff] = 1
    # A collision persists when more observations are hidden.
    for i in range(full-1):
        for mask in range(len(bad)):
            if mask >> i & 1:
                bad[mask] |= bad[mask ^ (1 << i)]
    for mask, collision in enumerate(bad):
        hidden = [a for a in range(1, full) if mask >> (a-1) & 1]
        if repeated.bit_count() <= 1:
            predicted = any(a & b for a, b in combinations(hidden, 2))
        elif repeated.bit_count() == 2:
            predicted = any(a.bit_count() != 1 or not a & repeated for a in hidden)
        else:
            predicted = bool(hidden)
        assert bool(collision) == predicted, (n, repeated, hidden)
    print("probe choices", len(bad), "sufficient", bad.count(0))


def terms():
    catalog = {}
    for powers in ((2, 3, 5), (4, 3, 5), (4, 9, 5), (4, 9, 25)):
        representatives = {}
        for case in audit(powers, (2, 3, 5))[0]:
            representatives.setdefault(case["rows"], case)
        catalog[prod(powers)] = list(representatives.values())
    return dict(pair=fmt(PAIR).upper(), zero=fmt(ZERO).upper(), one=fmt(ONE).upper(),
                turn=fmt(transform(3)).upper(), catalog=catalog)


def verify():
    calls = peak = 0
    for powers, primes in [((2, 3), (2, 3)), ((2, 3, 5), (2, 3, 5)),
                           ((2, 3, 5, 7), (2, 3, 5, 7)), ((4, 3, 5), (2, 3, 5)),
                           ((4, 9), (2, 3)), ((4, 9, 5), (2, 3, 5)),
                           ((4, 9, 25), (2, 3, 5)), ((4, 3, 5, 7), (2, 3, 5, 7)),
                           ((4, 9, 5, 7), (2, 3, 5, 7))]:
        n = len(primes)
        cases, classes = audit(powers, primes)
        print("M", prod(powers), "families", len(cases), "classes", len(classes))
        if powers == primes:
            assert len(classes) == len(cases)
        repeated = sum(1 << i for i, (q, p) in enumerate(zip(powers, primes)) if q > p)
        designs(classes, n, repeated)
        turn = transform(n)
        for rows, delta in classes.items():
            f = signature(rows, n)
            forward = (turn, packed(f))
            for term, expected in [(forward, delta), ((turn, forward), f)]:
                for a, want in enumerate(expected):
                    assert abs(want) <= 4
                    got, steps = read(term, n, a)
                    assert got == want, (rows, a, got, want)
                    calls += 1
                    peak = max(peak, steps)
    print("SK table entries", calls, "peak steps", peak)


if __name__ == "__main__":
    verify()
