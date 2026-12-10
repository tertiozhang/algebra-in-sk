"""Recover prime multiplicities from the sizes of the divisor levels."""
from collections import Counter
from itertools import accumulate
from math import prod

from analyze import fmt
from clock_bit import abstract, leaves
from forward_steps import ALLOW, AT, PAD, RIGHT, UNIT
from natural_numbers import B, I, K, NEXT, TWO, app, numeral
from number_steps import P
from partitions import CONS, FOLD, NIL, convert, number, partitions, reduce_both
from prime_readings import factors

# Unrestricted factors 1/(1-X). Cut j multiplies by 1-X^j.
FORE = abstract("r", app("r", (ALLOW, I), UNIT))
SUB = abstract("ab", app("b", P, "a"))
DIFF = abstract("gabh", app("h", app(SUB, ("a", K), ("b", K)),
                             app("g", "g", ("a", RIGHT), ("b", RIGHT))))
CUT = abstract("jt", app(DIFF, DIFF, "t", app("j", PAD, "t")))
GAP = abstract("jtw", app(SUB, app(AT, "j", "t"), "w"))
FIX = abstract("jtc", app("c", (CUT, "j"), "t"))

# The input folds w2,w3,... from the right. e=j-1. Emit c copies of e.
EMIT = abstract("heutc", app("c", (CONS, "e"), app("h", "u", app(FIX, "u", "t", "c"))))
STEP = abstract("whet", app(EMIT, "h", "e", (NEXT, "e"), "t",
                             app(GAP, (NEXT, "e"), "t", "w")))
STOP = abstract("et", NIL)
RECOVER = abstract("rw", app("w", STEP, STOP, I, (FORE, "r")))


def word(widths):
    out = "z"
    for w in reversed(widths):
        out = app("h", numeral(w), out)
    return abstract("hz", out)


def read(t):
    result, _ = reduce_both(app(t, "f", "x"))
    return number(result)


def levels(exps):
    row = [1]
    for e in exps:
        new = [0]*(len(row)+e)
        for i, x in enumerate(row):
            for j in range(e+1):
                new[i+j] += x
        row = new
    return tuple(row)


def infer(prefix, degree):
    """Trusted prefix through j>=1 for D>0. Return known exponents, free count, slack."""
    if not degree:
        return (), 0, 0
    r = prefix[1]
    row = [1]+[0]*(len(prefix)-1)
    for _ in range(r):
        row = list(accumulate(row))
    known = []
    for j, w in enumerate(prefix[2:], 2):
        c = row[j]-w
        assert 0 <= c <= r-len(known)
        known.extend([j-1]*c)
        for _ in range(c):
            row = [v if i < j else v-row[i-j] for i, v in enumerate(row)]
    k = r-len(known)
    return tuple(known), k, degree-sum(known)-k*(len(prefix)-1)


def unique(prefix, degree):
    if len(prefix) == 1:
        return (1,)*degree if degree <= 1 else None
    known, k, slack = infer(prefix, degree)
    if k > 1 and slack > 1:
        return None
    j = len(prefix)-1
    return known+((j,)*(k-1)+(j+slack,) if k else ())


# Right fold constructor for incoming widths. Power h counts divisors of n^h.
PUSH = abstract("uwhz", app("h", "u", app("w", "h", "z")))
FACTOR = abstract("het", app(B, (NEXT, app(B, "e", "h")), "t"))
POWER = abstract("ht", app(FOLD, (FACTOR, "h"), I, "t"))
SAMPLES = (12, 18, 24, 36, 72, 144, 216, 360)


def graph(n):
    # Traverse cover edges without factoring. Each step adds one prime.
    ranks = {}
    for d in range(1, n+1):
        if n % d:
            continue
        lower = [v for v in ranks if d % v == 0]
        covers = [v for v in lower if not any(u != v and u % v == 0 for u in lower)]
        ranks[d] = 1+max((ranks[v] for v in covers), default=-1)
        assert all(ranks[v] == ranks[d]-1 for v in covers)
    return [[v for v in ranks if ranks[v] == j] for j in range(ranks[n]+1)]


def build():
    terms = {name: fmt(t).upper() for name,t in
             (("fore",FORE), ("gap",GAP), ("fix",FIX), ("recover",RECOVER),
              ("power",POWER), ("push",PUSH))}
    return dict(terms=terms, examples={str(n):graph(n) for n in SAMPLES})


def audit():
    for n in range(1, 1001):
        row = tuple(map(len, graph(n)))
        assert row == levels(e for p,e in factors(n))
    print("1,000 divisor graphs from cover edges")

    total = groups = 0
    for d in range(21):
        rows = {p:levels(p) for p in partitions(d)}
        total += len(rows)
        summaries = {(len(p),sum(row)) for p,row in rows.items()}
        if d <= 11:
            assert (len(rows) == len(summaries)) == (d < 11)
        for row in rows.values():
            # Sort the unlabeled sizes and place them outside in.
            ordered = sorted(row)
            assert tuple(ordered[::2] + ordered[1::2][::-1]) == row
        for j in range(d+1):
            classes = Counter(row[:j+1] for row in rows.values())
            groups += len(classes)
            assert (max(classes.values()) == 1) == (j >= d//2)
            for p, row in rows.items():
                prefix = row[:j+1]
                assert unique(prefix,d) == (p if classes[prefix] == 1 else None)
                if j:
                    known, k, slack = infer(prefix,d)
                    assert known == tuple(e for e in p if e < j)
                    assert classes[prefix] == sum(len(q) <= k for q in partitions(slack))
    a, b = levels((1,5,5)), levels((2,2,7))
    assert a[2] == 5 and b[2] == 6 and sum(a) == sum(b) == 72
    print(total, "partitions through degree 20,", groups, "prefix classes")

    full = short = powers = 0
    for d in range(7):
        for p in partitions(d):
            row = levels(p)
            if d <= 3 or p in ((2,2), (1,3), (2,3)):
                raw = app(RECOVER, numeral(len(p)), word(row[2:]+(0,) if d else ()))
                assert convert(raw)[0] == p
                full += 1
                if d <= 2 or p == (1,2):
                    assert read(app(POWER, TWO, raw)) == prod(2*e+1 for e in p)
                    powers += 1
            if d >= 2 and len(p) <= 3:
                tail = NIL
                for w in reversed(row[2:d//2+1]):
                    tail = app(PUSH, numeral(w), tail)
                raw = app(RECOVER, numeral(len(p)), tail)
                assert convert(raw)[0] == tuple(e for e in p if e < d//2)
                short += 1
    print(full, "full SK inversions,", short, "prefixes,", powers, "direct compositions")
    for n in SAMPLES:
        row = tuple(map(len, graph(n)))
        t = app(FORE, numeral(row[1]))
        for j in range(2, (len(row)-1)//2+1):
            pos = numeral(j)
            predicted = read(app(AT, pos, t))
            c = read(app(GAP, pos, t, numeral(row[j])))
            assert predicted-row[j] == c == sum(e == j-1 for _,e in factors(n))
            t = app(FIX, pos, t, numeral(c))
            assert read(app(AT, pos, t)) == row[j]
    print("S/K leaves:", [leaves(t) for t in (FORE,CUT,GAP,FIX,RECOVER,POWER)])


if __name__ == "__main__":
    audit()
