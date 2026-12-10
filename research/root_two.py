"""Synthesize the first nonempty path returning sqrt(2), then run it in SK."""
from itertools import product

from analyze import fmt
from clock_bit import abstract, leaves
from clock_meet import READ
from natural_numbers import B, app, numeral
from partitions import number, reduce_both
from rational_paths import LEFT, ONE, PAIR, RIGHT, RUN, fraction, pair


def positive(r, s):
    """Exact sign test for r + s sqrt(2), assuming it is nonzero."""
    if s < 0:
        return not positive(-r, -s)
    return r > 0 if s == 0 else r >= 0 or 2*s*s > r*r


def first_return(limit):
    # Carry numerator and denominator separately as integer coefficient pairs.
    a, b = (0, 1), (1, 0)
    last = []
    for _ in range(limit):
        delta = (a[0]-b[0], a[1]-b[1])
        assert delta != (0, 0)
        if positive(*delta):
            a = delta
            last.append("R")
        else:
            b = (-delta[0], -delta[1])
            last.append("L")
        assert positive(*a) and positive(*b)
        if a == (2*b[1], b[0]):
            return "".join(reversed(last))
    raise RuntimeError("Unknown: no return within the path budget")


def compile_moves(word):
    moves = {"L": LEFT, "R": RIGHT}
    term = moves[word[0]]
    for letter in word[1:]:
        term = app(B, moves[letter], term)
    return term


WORD = first_return(16)
JUMP = compile_moves(WORD)
HIGH = (RIGHT, (LEFT, ONE))
ROOT = abstract("n", app(PAIR, app("n", JUMP, ONE), app("n", JUMP, HIGH)))
reader = app(READ, "t", "f", "x")
BOTH = abstract("htfxyz", app("h", ("y", reader), ("z", reader)))


def build():
    return {k: fmt(t).upper() for k, t in
            dict(jump=JUMP, root=ROOT, both=BOTH).items()}


def bounds(n):
    handler = app(BOTH, "bounds", "pair", "f", "x")
    ((tag, lo), hi), _ = reduce_both(app(ROOT, numeral(n), handler))
    assert tag == "bounds"

    def unpack(t):
        ((kind, a), b) = t
        assert kind == "pair"
        return number(a), number(b)

    return unpack(lo), unpack(hi)


def matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for letter in word:
        if letter == "L":
            c, d = a+c, b+d
        else:
            a, b = a+c, b+d
    return a, b, c, d


def audit():
    assert WORD == "RLLR" and matrix(WORD) == (3, 4, 2, 3)
    assert tuple(map(leaves, (JUMP, ROOT, BOTH))) == (198, 575, 305)
    for term in build().values():
        assert set(term) <= set("SK ()")
    # Independent forward check, including the empty word.
    fixed = []
    for length in range(13):
        for letters in product("LR", repeat=length):
            a, b, c, d = matrix(letters)
            if a == d and b == 2*c:
                fixed.append("".join(letters))
    assert fixed == [WORD*i for i in range(4)]

    # The previous fraction interpreter takes the place of the compiled jump.
    for p, q in product(range(1, 5), repeat=2):
        x = pair(p, q)
        assert fraction((JUMP, x)) == fraction(app(RUN, pair(7, 5), x)) == (3*p+4*q, 2*p+3*q)

    # Independent recurrence for consecutive convergents, one step at a time.
    a = b = 1
    for n in range(64):
        c, d = a+2*b, a+b
        assert a*a-2*b*b == -1 and c*c-2*d*d == 1 and b*c-a*d == 1
        assert b*d >= 2*25**n
        if n < 4:
            assert bounds(n) == ((a, b), (c, d))
            # First numerator above the lower endpoint at each denominator.
            hits = []
            for q in range(1, b+d+1):
                p = a*q//b + 1
                if p*d < c*q:
                    hits.append((p, q))
            assert hits == [(a+c, b+d)]
            print(n, (a, b), (c, d), "width 1 /", b*d, "first inside", hits[0])
        a, b = c+2*d, c+d
    print("8191 words,", fixed, "16 SK action checks, 4 SK intervals, 64 integer checks")


if __name__ == "__main__":
    audit()
