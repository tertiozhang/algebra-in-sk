"""Iterative roots of truncated subtraction on a closed initial interval."""
from itertools import product

from analyze import fmt
from clock_bit import abstract
from natural_numbers import I, K, PLUS, TIMES, app, numeral
from number_division import DIV
from number_steps import P
from partitions import number, reduce_both
from permutation_roots import observe, router


def sub(x, y):
    return app(y, P, x)


def zero(x):
    return app(x, (K, (K, I)), K)


def le(x, y):
    return zero(sub(x, y))


# Divide d by m once in the notation. The resulting SK tree need not share work.
TEST = abstract("dmn", app(DIV, "d", "m", abstract("qr",
    app(zero("r"), K, le(sub("n", "d"), app(TIMES, "m", "q"))))))
PACK = abstract("adx", app(le("x", "a"), "x", app(PLUS, "a", sub("x", "d"))))
LIFT = abstract("ary", app(le("y", "a"), "y", app(PLUS, "y", "r")))
STEP = abstract("adqrx", app(LIFT, "a", "r", sub(app(PACK, "a", "d", "x"), "q")))
ROOT = abstract("dm", app(DIV, "d", "m", abstract("qr",
    app(STEP, app(TIMES, "m", "q"), "d", "q", "r"))))


# The table (0,0,1,1) has no root among pure slot selections.
# Mix the values at the selected slots instead, on Boolean inputs.
F = K, I
XOR = abstract("xy", app("x", app("y", F, K), "y"))
MIX = abstract("xyz", app(XOR, "x", app(XOR, "y", "z")))
WIRE = abstract("habcd", app("h", "a", "a", app(MIX, "a", "c", "d"),
                            app(MIX, "b", "c", "d")))


def audit_mix():
    def solves(t):
        def u(a, c, d):
            return t[4*a+2*c+d]
        return all(u(a, u(a,c,d), u(b,c,d)) == b
                   for a,b,c,d in product(range(2), repeat=4))

    # For fixed c,d, merging a and b would force a=b. On two values each
    # slice is either the identity or a flip. Cross-check with all 256 tables.
    candidates = [p+tuple(1-x for x in p) for p in product(range(2), repeat=4)]
    found = [t for t in candidates if solves(t)]
    assert found == [t for t in product(range(2), repeat=8) if solves(t)]
    assert found == [(0,1,1,0,1,0,0,1)]
    for a,b,c,d in product(range(2), repeat=4):
        flags = (F,K)
        args = [flags[i] for i in (a,b,c,d)]
        u, v = found[0][4*a+2*c+d], found[0][4*b+2*c+d]
        for term, want in [(WIRE, (a,a,u,v)), ((numeral(2), WIRE), (a,a,b,b))]:
            out = reduce_both(app(term, "h", *args))[0]
            assert out == app("h", *(flags[i] for i in want))
    print("16 slice combinations vs 256 tables, one mixer, 16 SK rows twice")


def build():
    return {name: fmt(t).upper() for name, t in (("test", TEST), ("root", ROOT), ("wire", WIRE))}


def losses(t):
    current = set(range(len(t)))
    out = []
    while True:
        nxt = {t[x] for x in current}
        if nxt == current:
            return tuple(out)
        out.append(len(current)-len(nxt))
        current = nxt


def compatible(profile, m):
    return all(y <= (x//m)*m for x, y in zip(profile, profile[1:]))


def chains(t):
    # Identify targets with one fixed sink and no merging before the sink.
    if t[0] != 0:
        return None
    pred = {}
    for i, j in enumerate(t):
        if j:
            if j in pred:
                return None
            pred[j] = i
    rows = []
    for x in range(1, len(t)):
        if t[x] == 0:
            row = [x]
            while row[-1] in pred:
                row.append(pred[row[-1]])
            rows.append(row)
    if sum(map(len, rows)) != len(t)-1:
        return None
    return sorted(rows, key=len, reverse=True)


def weave(t, m):
    rows = chains(t)
    if rows is None:
        raise ValueError("Expected disjoint chains into 0")
    if not compatible(losses(t), m):
        return None
    r = [0]*len(t)
    for i in range(0, len(rows), m):
        bunch = rows[i:i+m]
        previous = 0
        for j in range(len(bunch[0])):
            for row in bunch:
                if j < len(row):
                    r[row[j]] = previous
                    previous = row[j]
    return tuple(r)


def power(t, m):
    out = tuple(range(len(t)))
    for _ in range(m):
        out = tuple(t[x] for x in out)
    return out


def dec(d, n):
    return tuple(max(x-d, 0) for x in range(n+1))


def plan(d, m, n):
    q, r = divmod(d, m)
    a = d-r
    if r and n > d+a:
        return None
    def step(x):
        y = max(0, min(x, a)+max(0, x-d)-q)
        return y if y <= a else y+r
    return tuple(map(step, range(n+1)))


def exhaustive():
    # Identical losses need not decide a target with a positive branch point.
    good, bad = (0, 0, 0, 1), (0, 0, 1, 1)
    assert losses(good) == losses(bad) == (2, 1)
    assert power(weave(good, 2), 2) == good
    assert all(power(p, 2) != bad for p in product(range(4), repeat=4))
    targets = found = tries = 0
    for size in range(1, 8):
        def maps():
            for p in product(range(size), repeat=size-1):
                yield (0,)+p
        # Every root must fix the unique fixed point. No other constraints
        # on the functions in this independent oracle, including branching.
        tests = [t for t in maps() if chains(t) is not None]
        possible = [set() for _ in range(7)]
        for r in maps():
            tries += 1
            t = r
            for m in range(2, 7):
                t = tuple(r[x] for x in t)
                possible[m].add(t)
                if size <= 5:
                    assert compatible(losses(t), m)
        for m in range(2, 7):
            for t in tests:
                targets += 1
                r = weave(t, m)
                assert (r is not None) == (t in possible[m])
                if r is not None:
                    found += 1
                    assert power(r, m) == t
    print(tries, "maps fixing 0,", targets, "chain targets with orders,", found, "solvable")


def audit():
    audit_mix()
    exhaustive()
    formulas = 0
    for d in range(1, 19):
        for m in range(1, 12):
            for n in range(3*d+2):
                t = dec(d, n)
                r = plan(d, m, n)
                assert (r is not None) == compatible(losses(t), m)
                if r is not None:
                    assert sorted(r) == list(r) and power(r, m) == t
                formulas += 1
    print(formulas, "prefix decisions and all positive witnesses checked")

    tests = steps = iterations = 0
    for d, m, hi in [(3, 2, 6), (4, 3, 8), (4, 2, 9), (2, 3, 3), (1, 1, 2)]:
        args = numeral(d), numeral(m)
        root = app(ROOT, *args)
        table = []
        for n in range(hi+1):
            t = dec(d, n)
            r = plan(d, m, n)
            flag = app(TEST, *args, numeral(n), "yes", "no")
            assert reduce_both(flag)[0] == ("yes" if r is not None else "no")
            tests += 1
            if r is None:
                continue
            v = app(root, numeral(n), "f", "x")
            table.append(number(reduce_both(v)[0]))
            assert tuple(table) == r
            assert observe((numeral(m), router(r)), n+1) == t
            steps += 1
            if (d, m) == (3, 2) or n == hi or plan(d, m, n+1) is None:
                y = app(numeral(m), root, numeral(n), "f", "x")
                assert number(reduce_both(y)[0]) == t[n]
                iterations += 1
    print(tests, "SK decisions,", steps, "step values and powered tables,",
          iterations, "direct Church iterations")


if __name__ == "__main__":
    audit()
