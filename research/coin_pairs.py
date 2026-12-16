"""Consecutive bounded coin counts as raw pairs, including a first-occurrence search."""
from functools import lru_cache
from math import gcd

from analyze import fmt
from clock_bit import abstract
from clock_meet import READ
from natural_numbers import B, I, NEXT, TIMES, app, numeral
from number_steps import P, ZERO
from partitions import number, reduce_both
from sk_engine import try_reduce
from rational_paths import LEFT, RIGHT, PAIR, PATH, pair
from strong_divisibility import GCD

START = app(PAIR, ZERO, I)
COPY = abstract("x", ("x", abstract("ab", app(PAIR, "b", "b"))))
COUNTS = abstract("w", app("w", LEFT, RIGHT, COPY, START))
# A word folds digits from left to right. It also acts on other triples of maps.
EMPTY = abstract("lrc", I)
APPEND = tuple(abstract("wlrcz", (d, app("w", "l", "r", "c", "z"))) for d in "lrc")
mul = (TIMES, "b")
INDEX = abstract("bw", app("w", mul, app(B, NEXT, mul),
                           app(B, NEXT, app(B, NEXT, mul)), ZERO))
EXTEND = abstract("pwlrcz", app(PATH, "p", "l", "r", app("w", "l", "r", "c", "z")))
# 1, then d-1 zeros, then 2 maps (0,1) to (d,d). This need not be minimal.
SEED = abstract("dlrcz", ("c", app((P, "d"), "l", ("r", "z"))))
SOLVE = abstract("p", app(EXTEND, "p", (SEED, ("p", GCD))))


def encode(word):
    t = EMPTY
    for d in word:
        t = APPEND[int(d)], t
    return t


def read_word(t):
    out, steps = reduce_both(app(t, "0", "1", "2", "end"))
    digits = []
    while out != "end":
        d, out = out
        assert d in "012" and len(d) == 1
        digits.append(d)
    return "".join(reversed(digits)), steps


def read_counts(t):
    out, steps = reduce_both(app(COUNTS, t, app(READ, "pair", "f", "x")))
    (tag, a), b = out
    assert tag == "pair"
    return (number(a), number(b)), steps


def index(t, b):
    r = try_reduce(app(INDEX, numeral(b), t, "f", "x"), max_budget=2_000_000)
    assert r.status == "ok", "unknown after retry"
    return number(r.value), r.steps


def suffix(a, b):
    """Forced final digits from the last equal pair, in reading order."""
    assert a > 0 and b > 0
    reverse = []
    while a != b:
        if a < b:
            b -= a
            reverse.append("0")
        else:
            a -= b
            reverse.append("1")
    return "".join(reversed(reverse))


@lru_cache(None)
def first_second(d):
    """Least word ending with second coordinate d. Empty denotes index zero."""
    assert d >= 1
    if d == 1:
        return ""
    return min((first(a, d) for a in range(1, d)), key=lambda w: (len(w), w))


def root(d):
    return "1" if d == 1 else first_second(d)+"2"


def first(a, b):
    return root(gcd(a, b))+suffix(a, b)


def action_digits(n, radix):
    """All digits above 1 act alike on pairs, but not on the index."""
    out = []
    while n:
        n, r = divmod(n, radix)
        out.append(str(min(2, r)))
    return "".join(reversed(out))


def direct(radix, limit):
    """Independent product of finite series, without the digit recurrence."""
    ways = [1]+[0]*limit
    coin = 1
    while coin <= limit:
        for n in range(limit, coin-1, -1):
            ways[n] += sum(ways[n-i*coin] for i in range(1, min(radix, n//coin)+1))
        coin *= radix
    return ways


def follow(word):
    a, b = 0, 1
    for d in word:
        if d == "0":
            b += a
        elif d == "1":
            a += b
        else:
            a = b
    return a, b


def audit():
    bound, checked = 10000, 0
    for radix in (2, 3, 4, 5, 7):
        ways = direct(radix, bound)
        found, single = {}, {1: 0}
        for t in range(1, bound+1):
            a, b = ways[t-1], ways[t]
            assert follow(action_digits(t, radix)) == (a, b)
            found.setdefault((a, b), t)
            single.setdefault(b, t)
            if radix == 2:
                assert gcd(a, b) == 1 and int("1"+suffix(a, b), 2) == t
            else:
                assert int(first(a, b), radix) == found[a, b]
                assert int(first_second(b) or "0", radix) == single[b]
            checked += 1
        print("radix, unique pairs", radix, len(found))
    for d in range(2, 129):
        assert follow(first_second(d))[1] == d
    assert first_second(6) == "10020"
    binary_only = min(("1"+suffix(a, 6) for a in range(1, 6) if gcd(a, 6)==1),
                      key=lambda w: (len(w), w))
    assert binary_only == "100000"
    assert first(6, 6) == "100202" and first(4, 6) == "10210"
    print("adjacent counts", checked, "first six with and without copy", first_second(6), binary_only)


def build():
    terms = dict(empty=EMPTY, counts=COUNTS, index=INDEX, solve=SOLVE,
                 extend=EXTEND, read=READ, copy=COPY)
    terms.update({f"d{i}": op for i, op in enumerate(APPEND)})
    assert all(set(fmt(t)) <= set("sk() ") for t in terms.values())
    return dict(terms={k: fmt(t).upper() for k, t in terms.items()},
                roots=[root(d) for d in range(1, 9)])


def replay():
    costs = []

    def check(result, target):
        value, steps = result
        assert value == target, (value, target)
        costs.append(steps)

    for radix in (2, 3, 4, 5):
        ways = direct(radix, 100)
        for t in range(1, 101):
            w = encode(action_digits(t, radix))
            check(read_counts(w), (ways[t-1], ways[t]))
    for a in range(1, 9):
        for b in range(1, 9):
            p = pair(a, b)
            raw = SOLVE, p
            minimal = app(EXTEND, p, encode(root(gcd(a, b))))
            check(read_counts(raw), (a, b))
            check(read_counts(minimal), (a, b))
            check(read_word(raw), "1"+"0"*(gcd(a,b)-1)+"2"+suffix(a, b))
            check(read_word(minimal), first(a, b))
            if gcd(a,b) == 1:
                check(index(minimal, 2), int(first(a,b), 2))
    for w in ("1", "110", "10210", "10020", "100202"):
        check(index(encode(w), 3), int(w, 3))
    print("SK observations, peak contractions", len(costs), max(costs))


if __name__ == "__main__":
    audit()
    replay()
