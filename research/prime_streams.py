"""SK reading of three-state prime records by aligning two infinite streams."""
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_flip import H
from number_steps import P, ZERO
from prime_colors import prime
from prime_decode import color, packet, value
from sk_engine import reduce_both


# H = S I K exchanges I and K I. The canonical codes act on the primes.
TWO = numeral(2)
TICK = abstract("n", app("n", H, I, ZERO, TWO))
COLOR = abstract("n", app("n", TICK, ZERO))
MERGE = abstract("ab", app("b", TICK, "a"))


# Each side advances by one cell. The left cell dispatches on the right.
BLANK = abstract("tr", app("r", "t", "t"))
MARK = abstract("ntr", app("r", "t", (K, "n")))
MISS = abstract("tuv", ("u", "t"))
HIT = abstract("tuv", ("v", "t"))


def blanks(a):
    # j begins at zero. Before each marker put (j+1)*a - 1 blanks.
    return app(PLUS, app(B, "j", a), (P, a))


new = app(PLUS, "a", "n")
WALK = abstract("rabjn", app(blanks("a"), BLANK,
                app(MARK, new, app("r", "r", "b", "a", (NEXT, "j"), new))))
SQUARES = abstract("rcj", app(blanks("c"), MISS,
                   (HIT, app("r", "r", "c", (NEXT, (NEXT, "j"))))))
RIGHT = abstract("c", app(SQUARES, SQUARES, "c", ZERO))
MEET = abstract("abc", app(WALK, WALK, "a", "b", ZERO, ZERO, (RIGHT, "c")))
RESTORE = abstract("pc", app(MEET, (P, "p"), I, "c"))

# Test positions p+1 and (only when p=3) 2 on the right, without a left stream.
DROP = abstract("x", app("x", I, I))
AT = abstract("jx", app("j", DROP, "x", (K, ZERO), (K, K)))
TEST = abstract("px", app(AT, "p", "x", K,
                choose(V6, "p", numeral(3), ZERO, app(AT, I, "x"), ZERO)))
PRIME = abstract("pc", app(TEST, "p", (RIGHT, "c")))


def inputs(record):
    """Take out one copy of the largest prime, using the reported states only."""
    p, e = record[-1]
    rest = I
    for a, b in record[:-1]:
        rest = app(B, (numeral(b), numeral(a)), rest)
    return numeral(p), app(B, app(P, numeral(e), numeral(p)), rest)


def check(n, recover=False):
    p, r = inputs(packet(n, 1))
    answer, steps = reduce_both(app(PRIME, p, r), 5000000)
    assert answer == (K if prime(n) else ZERO), n
    if recover:
        t, cost = reduce_both(app(RESTORE, p, r, "f", "x"), 7000000)
        for _ in range(n):
            assert t[0] == "f"
            t = t[1]
        assert t == "x"
        print(n, steps, cost)
    return steps

def scan(lo, hi):
    """Optional larger native replay. Each printed block is independently resumable."""
    from math import isqrt
    if not 1 <= lo <= hi:
        raise ValueError("require 1 <= start <= through")
    sieve = bytearray([1]) * (hi + 1)
    sieve[0] = sieve[1] = 0
    for d in range(2, isqrt(hi) + 1):
        if sieve[d]:
            for m in range(d*d, hi + 1, d):
                sieve[m] = 0
    for a in range(lo, hi + 1, 1024):
        b = min(a + 1023, hi)
        total = peak = primes = 0
        for n in range(a, b + 1):
            rec = packet(n, 1)
            p = rec[-1][0]
            c = value(rec) // p
            hit = (p+1) % c == 0 and isqrt((p+1)//c)**2 * c == p+1
            assert (hit or (p == 3 and c == 2)) == bool(sieve[n])
            out, cost = reduce_both(app(PRIME, *inputs(rec)), 5000000)
            assert out == (K if sieve[n] else ZERO), n
            total += cost
            peak = max(peak, cost)
            primes += sieve[n]
        print(a, b, primes, total, peak, flush=True)

EXAMPLES = (1, 2, 3, 5, 7, 8, 9, 11, 15, 24, 32, 63, 109, 703, 1089)


def build():
    from analyze import fmt
    terms = dict(color=COLOR, merge=MERGE, tick=TICK, prime=PRIME, recover=RESTORE)
    return dict(examples=EXAMPLES, terms={k: fmt(t).upper() for k, t in terms.items()})


def audit():
    for i in range(16):
        assert reduce_both((COLOR, numeral(i)))[0] == numeral(color(i))
    for a in range(3):
        for b in range(3):
            joined = app(MERGE, numeral(a), numeral(b))
            assert reduce_both(joined)[0] == numeral(color(a+b))
        for p in (2, 3, 5):
            out, _ = reduce_both(app(numeral(a), numeral(p), "f", "z"))
            for _ in range(p**a):
                assert out[0] == "f"
                out = out[1]
            assert out == "z"
    for left in ((BLANK, "l"), app(MARK, "n", "l")):
        for right in (MISS, HIT):
            expected = "n" if left[0] != BLANK and right == HIT else ("l", "r")
            assert reduce_both((left, (right, "r")))[0] == expected
    print("SK sizes (tick, color, merge, prime, restore):",
          *(leaves(t) for t in (TICK, COLOR, MERGE, PRIME, RESTORE)))
    for n in EXAMPLES:
        check(n, n < 200)
    print("Blocks: first, last, primes, total contractions, peak contractions")
    scan(1, 128)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--through", type=int)
    parser.add_argument("--recover", type=int, nargs="+")
    args = parser.parse_args()
    if args.through is not None:
        scan(args.start, args.through)
    elif args.recover:
        for n in args.recover:
            check(n, True)
    else:
        audit()
