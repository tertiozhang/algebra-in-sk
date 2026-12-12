"""Lift a cyclic word of gaps between reduced residues through one new prime."""
from collections import Counter
from math import gcd, isqrt

from analyze import fmt
from circle_order import LE
from clock_bit import abstract
from factorial_marks import vector
from forward_steps import RIGHT
from natural_numbers import I, K, NEXT, PLUS, TWO, app, numeral
from number_divisibility import MORE, TEST, repeat
from number_steps import P, ZERO
from partitions import CONS, FOLD, NIL, convert, encode, number, reduce_both
from rational_paths import PAIR
from strong_divisibility import EQUAL
from visible_patches import VISIBLE

# x starts at 2, d is its distance from the last retained integer.
SCAN = abstract("mfxd", app(VISIBLE, "m", "x",
                app(CONS, "d", app("f", (NEXT, "x"), I)),
                app("f", (NEXT, "x"), (NEXT, "d"))))
WHEEL = abstract("m", app("m", (SCAN, "m"), (K, (K, NIL)), TWO, I))

# A right fold sums through the first gap not divisible by q (inclusive).
STOP_SUM = abstract("qdu", app(TEST, "d", "q", app(PLUS, "d", "u"), "d"))
RUN = abstract("qw", app(FOLD, (STOP_SUM, "q"), ZERO, "w"))
span = app(PLUS, "d", "u")
intact = app("h", "d", (P, "q"), "a")
closed = app("j", "x", "d", span, app("h", "d", (P, (P, "q")), "a"))
update = abstract("ua", app(TEST, "d", "q", app(PAIR, span, intact), app(PAIR, "d", closed)))
STEP = abstract("qhjdfx", app("f", app(PLUS, "x", "d"), update))
EVENTS = abstract("qwhjz", app(FOLD, app(STEP, "q", "h", "j"),
                  (K, app(PAIR, app(RUN, "q", "w"), "z")), "w", I, RIGHT))

TRIPLE = abstract("abch", app("h", "a", "b", "c"))
IGNORE = abstract("dca", "a")
BEST = abstract("xdvt", ("t", abstract("bua", app(LE, "b", "v",
                app(TRIPLE, "v", "x", app(PLUS, "x", "d")), app(TRIPLE, "b", "u", "a")))))
CERT = abstract("qw", app(EVENTS, "q", "w", IGNORE, BEST, app(TRIPLE, ZERO, ZERO, ZERO)))
REPORT = abstract("qw", (app(CERT, "q", "w"), abstract("bua", vector(("b", "u", "a")))))
# Walk through at most q translations of the base certificate.
TRY = abstract("mqbfxu", app(TEST, "u", "q", vector(("x", app(PLUS, "x", "b"))),
               app("f", app(PLUS, "x", "m"), app(PLUS, "u", "m"))))
PLACE = abstract("mqbxu", app("q", app(TRY, "m", "q", "b"), (K, (K, NIL)), "x", "u"))
LOCATE = abstract("mqw", (app(CERT, "q", "w"), app(PLACE, "m", "q")))
count_intact = abstract("dca", app(EQUAL, "d", "n", app(PLUS, "c", "a"), "a"))
count_merged = abstract("xdva", app(EQUAL, "v", "n", (NEXT, "a"), "a"))
FREQUENCY = abstract("qwn", app(EVENTS, "q", "w", count_intact, count_merged, ZERO))


def word(m):
    units = [x for x in range(1, m + 1) if gcd(x, m) == 1]
    return tuple(b - a for a, b in zip(units, units[1:] + [m + 1]))


def prime(q):
    return q >= 2 and all(q % d for d in range(2, isqrt(q) + 1))


def lift(gaps, q):
    """One old period; retain base coordinates for the earliest longest gap."""
    m = sum(gaps)
    if not gaps or min(gaps) < 1 or not prime(q) or m % q == 0:
        raise ValueError("positive distances and a fresh prime required")
    histogram = Counter()
    best = (0, 0, 0)
    x = 1
    for i, d in enumerate(gaps):
        cut = d % q != 0
        copies = q - 1 - int(cut)
        if copies:
            histogram[d] += copies
        if cut:
            width = d
            j = (i + 1) % len(gaps)
            while gaps[j] % q == 0:
                width += gaps[j]
                j = (j + 1) % len(gaps)
            width += gaps[j]
            histogram[width] += 1
            if width > best[0]:
                best = (width, x, x + d)
        x += d
    return histogram, best


def endpoints(m, q, certificate):
    width, x, erased = certificate
    left = x + m * ((-erased * pow(m, -1, q)) % q)
    return left, left + width


def build():
    return {name: fmt(term).upper() for name, term in
            (("wheel", WHEEL), ("report", REPORT), ("locate", LOCATE), ("frequency", FREQUENCY))}


def audit():
    lifts = 0
    for m in range(1, 181):
        base = word(m)
        baseline = max(a + b for a, b in zip(base, base[1:] + base[:1]))
        for q in (2, 3, 5, 7, 11, 13, 17, 19):
            if m % q == 0:
                continue
            hist, cert = lift(base, q)
            assert hist == Counter(word(m * q)) and cert[0] == max(hist)
            l, r = endpoints(m, q, cert)
            assert gcd(l, m*q) == gcd(r, m*q) == 1
            assert all(gcd(i, m*q) > 1 for i in range(l + 1, r))
            if all(d % q for d in base):
                assert cert[0] == baseline
            lifts += 1
    assert lift(word(70), 3)[1] == (10, 1, 3)
    assert endpoints(70, 3, (10, 1, 3)) == (1, 11)
    assert {d for d in word(70)} == {2, 4, 6}
    hist, cert = lift(word(70), 1_000_000_007)
    assert max(hist) == cert[0] == 8
    print(lifts, "direct histogram and witness comparisons; large prime gives 8")
    for m in range(1, 7):
        assert convert((WHEEL, numeral(m)))[0] == word(m)
    for m, q in ((1, 2), (2, 3), (3, 2), (6, 5), (10, 3)):
        gaps = word(m)
        hist, cert = lift(gaps, q)
        report, steps = convert(app(REPORT, numeral(q), encode(gaps)))
        assert report == cert
        assert convert(app(LOCATE, numeral(m), numeral(q), encode(gaps)))[0] == endpoints(m, q, cert)
        for n in sorted({1, *hist}):
            out, _ = reduce_both(app(FREQUENCY, numeral(q), encode(gaps), numeral(n), "f", "x"))
            assert number(out) == hist[n]
        print(m, q, report, steps)
    small = WHEEL, numeral(6)
    assert convert(app(REPORT, numeral(5), small))[0] == (6, 1, 5)
    assert convert(app(LOCATE, numeral(6), numeral(5), small))[0] == (1, 7)
    result, _ = reduce_both(app(FREQUENCY, numeral(5), small, numeral(6), "f", "x"))
    assert number(result) == 2
    assert convert(app(REPORT, MORE, encode(word(6))))[0] == (6, 1, 5)
    for q in (3, 11):
        gaps = encode(word(70))
        hist, cert = lift(word(70), q)
        report, steps = convert(app(REPORT, numeral(q), gaps))
        frequency, count_steps = reduce_both(app(FREQUENCY, numeral(q), gaps, numeral(cert[0]), "f", "x"))
        assert report == cert and number(frequency) == hist[cert[0]]
        located, locate_steps = convert(app(LOCATE, numeral(70), numeral(q), gaps))
        assert located == endpoints(70, q, cert)
        print("located", located, "steps", locate_steps)
        print("70 ×", q, "certificate", report, "frequency", hist[cert[0]], "steps", steps, count_steps)
    # With seven successor layers the entire tail is invisible to this report.
    for large in (repeat(NEXT, 7, "u"), MORE):
        report, steps = convert(app(REPORT, large, encode(word(70))))
        assert report == (8, 1, 3)
        print("generic 70-wheel certificate", report, "steps", steps)
    # Extract a cluster and rotate the boundary; also try just one cut.
    for gaps in ((2, 6, 2, 4), (6, 2, 4, 2), (3, 3, 2), (3, 2, 3)):
        assert convert(app(REPORT, numeral(3), encode(gaps)))[0] == lift(gaps, 3)[1]


if __name__ == "__main__":
    audit()
