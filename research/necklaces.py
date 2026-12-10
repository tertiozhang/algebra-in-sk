"""Count rotation orbits from two Church numerals. Only the independent audit lists words."""
from itertools import product

from analyze import fmt
from clock_bit import abstract, leaves
from euclid import EUCLID
from natural_numbers import K, NEXT, PLUS, app, numeral
from number_division import DIV, RIGHT
from number_steps import P, ZERO
from partitions import convert, reduce_both
from permutation_sign import MOVE, ROW, read

# Iteration of the previous argument router rotates any row of n > 0 arguments.
TURN = abstract("nj", ("j", (MOVE, (P, "n"))))
# Keep the gcd, discarding both Bézout coefficients in either sign branch.
FIRST = abstract("duv", "d")
FIX = abstract("qnj", app(EUCLID, "n", "j", FIRST, FIRST, "q"))
ADD_SHIFT = abstract("fgj", app(PLUS, ("f", "j"), ("g", (NEXT, "j"))))
SUM = abstract("nf", app("n", (ADD_SHIFT, "f"), (K, ZERO), ZERO))
NECK = abstract("qn", app(DIV, app(SUM, "n", app(FIX, "q", "n")), "n"))


def build():
    return {key: fmt(t).upper() for key, t in
            dict(turn=TURN, fix=FIX, neck=NECK).items()}


def audit():
    assert tuple(map(leaves, (TURN, FIX, NECK))) == (79, 904, 1127)
    cases = shifts = words = 0
    for n in range(1, 7):
        b = numeral(n)
        for j in range(n+1):
            labels = tuple(range(1, n+1))
            turn = app(TURN, b, numeral(j))
            assert convert(app(ROW, b, turn))[0] == labels[j:] + labels[:j]
        for q in range(1, 4 if n <= 4 else 3):
            # Independent oracle: group all color strings by their least rotation.
            reps, fixed = {}, [0]*n
            for w in product(range(q), repeat=n):
                rotations = [w[j:] + w[:j] for j in range(n)]
                rep = min(rotations)
                reps[rep] = reps.get(rep, 0)+1
                for j, v in enumerate(rotations):
                    fixed[j] += int(v == w)
                words += 1
            for w, size in reps.items():
                assert size * sum(w[j:] + w[:j] == w for j in range(n)) == n
            a = numeral(q)
            counts = [read(app(FIX, a, b, numeral(j))) for j in range(n)]
            assert counts == fixed
            answer = app(NECK, a, b)
            assert (read((answer, K)), read((answer, RIGHT))) == (len(reps), 0)
            if q >= 2 and n >= 2:
                prime = all(n % d for d in range(2, n))
                assert (n*len(reps) == q**n + (n-1)*q) == prime
                if prime:
                    assert (q**n - q) % n == 0
            cases += 1
            shifts += n
    for w in ("AAAA", "ABAB", "AAAB"):
        # A rotation acts on the actual repeated arguments, not just their labels.
        for j in range(4):
            t = app(TURN, numeral(4), numeral(j), "h", *w)
            assert reduce_both(t)[0] == app("h", *(w[j:] + w[:j]))
    print(cases, "palettes and lengths,", shifts, "fixed counts,", words, "words")


if __name__ == "__main__":
    audit()
