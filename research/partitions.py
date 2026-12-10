"""Integer partitions. Count with a stream, merge equal parts and split even parts."""
from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import abstract, leaves
from forward_steps import ALLOW, AT, UNIT
from natural_numbers import I, B, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_division import DIV
from transfer.terms import step

# n determines both the observation index and a sufficient number of factors.
MORE = abstract("gd", app(ALLOW, "d", ("g", (NEXT, "d"))))
PART = abstract("n", app(AT, "n", app("n", MORE, (K, UNIT), I)))

# Scott lists of positive Church numerals. The empty list is the partition of 0.
NIL = abstract("ch", "h")
CONS = abstract("xtch", app("c", "x", "t"))
ACT = abstract("gflxt", app("f", "x", app("g", "g", "f", "l", "t")))
FOLD_STEP = abstract("gflt", app("t", app(ACT, "g", "f", "l"), "l"))
FOLD = FOLD_STEP, FOLD_STEP

# Insert into an increasing distinct list. A collision carries a doubled part.
PLACE = abstract("gxyu", choose(V6, "x", "y",
                 app(CONS, "x", app(CONS, "y", "u")),
                 app("g", "g", app(PLUS, "x", "x"), "u"),
                 app(CONS, "y", app("g", "g", "x", "u"))))
INSERT = abstract("gxt", app("t", app(PLACE, "g", "x"), app(CONS, "x", NIL)))
PACK = app(FOLD, (INSERT, INSERT), NIL)

# One part is a function on a tail. Duplicate the function for an even part.
HALVE = abstract("gxqr", app("r", (K, (CONS, "x")),
                            app(B, app("g", "g", "q"), app("g", "g", "q"))))
SPLIT = abstract("gx", app(DIV, "x", numeral(2), app(HALVE, "g", "x")))
ODD = app(FOLD, (SPLIT, SPLIT), NIL)
READ = abstract("hfxut", app("h", app("u", "f", "x"), "t"))


def encode(parts):
    out = NIL
    for p in reversed(parts):
        assert p > 0
        out = app(CONS, numeral(p), out)
    return out


def reduce_both(t, budget=500000):
    other = upper(t)
    for i in range(budget+1):
        u, v = next(next_sk(t), None), step(other)
        if u is None:
            assert v is None and upper(t) == other
            return t, i
        assert v is not None
        t, other = u, v
    raise RuntimeError("Unknown: partition budget exhausted")


def number(t):
    n = 0
    while isinstance(t, tuple) and t[0] == "f":
        n += 1
        t = t[1]
    assert t == "x"
    return n


def convert(term):
    t, steps = reduce_both(app(FOLD, app(READ, "pair", "f", "x"), "end", term))
    parts = []
    while t != "end":
        (tag, p), t = t
        assert tag == "pair"
        parts.append(number(p))
    return tuple(parts), steps


def partitions(n, least=1):
    if not n:
        yield ()
    for i in range(least, n+1):
        for tail in partitions(n-i, i):
            yield (i,) + tail


def profile(parts):
    # The sum of parts in each odd family is independent of their order.
    sums = {}
    for p in parts:
        core = p
        while core % 2 == 0:
            core //= 2
        sums[core] = sums.get(core, 0) + p
    return tuple(sorted(sums.items()))


def build():
    terms = dict(nil=NIL, cons=CONS, pack=PACK, odd=ODD, part=PART, fold=FOLD, read=READ)
    return {name: fmt(t).upper() for name, t in terms.items()}


def audit():
    assert [leaves(t) for t in (PACK, ODD, PART)] == [814, 626, 623]
    total = classes = 0
    for n in range(11):
        rows = list(partitions(n))
        count, _ = reduce_both(app(PART, numeral(n), "f", "x"))
        assert number(count) == len(rows)
        odds = {p for p in rows if all(d % 2 for d in p)}
        distinct = {p for p in rows if len(set(p)) == len(p)}
        families = {profile(p) for p in rows}
        assert len(odds) == len(distinct) == len(families)
        classes += len(families)
        total += len(rows)
        for p in rows:
            # Compose the SK terms before observing. No sorting between calls.
            t = encode(p)
            for f, targets in ((PACK, distinct), (ODD, odds)):
                out, _ = convert((f, t))
                key = tuple(sorted(out))
                assert key in targets and profile(key) == profile(p)
                if f == PACK:
                    assert out == key
                if p in targets:
                    assert p == key
                for g in (PACK, ODD):
                    other, _ = convert((f, (g, t)))
                    assert tuple(sorted(other)) == key
        print(n, "partitions", len(rows), "classes", len(families))
    print(total, "partitions,", classes, "classes,", 4*total, "compositions")
    # Two encodings of the same partition can read out in different orders.
    for p in ((3, 3, 2, 1), (2, 3, 1, 3)):
        assert convert((PACK, encode(p)))[0] == (1, 2, 6)
        assert sorted(convert((ODD, encode(p)))[0]) == [1, 1, 1, 3, 3]


if __name__ == "__main__":
    audit()
