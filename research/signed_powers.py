"""All minimum signed power sums from a three-way comparison of neighbours."""
from itertools import product

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, I, K, NEXT, PLUS, app, layers, numeral
from sk_engine import reduce_both


L, TIE, R = (abstract("xyz", v) for v in "xyz")
TURN = abstract("xy", ("y", "x"))
SEED = abstract("eph", app("h", L, "e", ("p", "e")))
PICK = abstract("cxyj", app("c", "x", app("j", "x", "y"), "y"))
middle = app(PICK, "c", ("p", "a"), ("m", "b"), "j")
EVEN = abstract("dpmjcabh", app("h", app("c", L, L, TIE), ("d", "a"), middle))
ODD = abstract("dpmjcabh", app("h", app("c", TIE, R, R), middle, ("d", "b")))
READ = abstract("wedpmj", app("w", app(SEED, "e", "p"),
                              (TURN, app(EVEN, *"dpmj")),
                              (TURN, app(ODD, *"dpmj")), TIE))
DOUBLE = abstract("n", app(PLUS, "n", "n"))


EMPTY = abstract("zuv", "z")
APPEND = tuple(abstract("wzuv", (f, app("w", "z", "u", "v"))) for f in "uv")


def word(n):
    """An action on a seed z with two instructions u and v."""
    t = EMPTY
    for bit in bin(n)[2:] if n else ():
        t = APPEND[int(bit)], t
    return t


def build():
    terms = dict(read=READ, empty=EMPTY, even=APPEND[0], odd=APPEND[1], plus=PLUS)
    return {k: fmt(v).upper() for k, v in terms.items()}


# Only a join at the root permits both signs of 1.
NO = K, I
SKIP = K, NO
BOTH = abstract("w", app(READ, "w", NO, SKIP, SKIP, SKIP, (K, (K, K))))


def tie_by_halving(n):
    if n % 2 == 0:
        return False
    value = 3*n + (1 if n % 4 == 1 else -1)
    odd = False
    while value % 2 == 0:
        value //= 2
        odd = not odd
    return odd


def expand(tree):
    """Read the free constructors as lists of signed summands, low first."""
    if tree == "e":
        return [()]
    head, rest = tree
    if isinstance(head, tuple):
        join, left = head
        assert join == "j"
        return expand(left)+expand(rest)
    prefix = {"d": (), "p": (1,), "m": (-1,)}[head]
    return [prefix+tuple(2*x for x in row) for row in expand(rest)]


def oracle(width):
    """All digits at positions 0 through width, independent of the SK choices."""
    best = {}
    for digits in product((-1, 0, 1), repeat=width+1):
        row = tuple(d << i for i, d in enumerate(digits) if d)
        n = sum(row)
        if n not in best or len(row) < len(best[n][0]):
            best[n] = [row]
        elif len(row) == len(best[n][0]):
            best[n].append(row)
    return best


def audit():
    costs = []

    def read(t):
        out, steps = reduce_both(t, 500000)
        costs.append(steps)
        return out

    # Free branches test the three possible comparisons, even when one
    # expression contains symbols that never occur in the final answer.
    for c, low, high, odd in (
        (L, "left", "tie", ("p", "a")),
        (TIE, "left", "right", app("j", ("p", "a"), ("m", "b"))),
        (R, "tie", "right", ("m", "b")),
    ):
        for step, label, x, y in ((EVEN, low, ("d", "a"), odd),
                                  (ODD, high, odd, ("d", "b"))):
            t = app(step, *"dpmj", c, "a", "b")
            assert read(app(t, L, "left", "tie", "right")) == label
            assert read((t, TIE)) == x and read((t, R)) == y

    best = oracle(8)
    for n in range(256):
        w = word(n)
        if n <= 31:
            assert read(app(w, numeral(0), DOUBLE, app(B, NEXT, DOUBLE), "f", "x")) == layers(n)
        machine = (READ, w)
        rows = expand(read(app(machine, *"edpmj")))
        assert sorted(rows) == sorted(best[n])
        both = {row[0] for row in rows if row} == {-1, 1}
        assert both == tie_by_halving(n)
        assert read(app(BOTH, w, "yes", "no")) == ("yes" if both else "no")
        assert read(app(machine, I, I, I, I, PLUS, "f", "x")) == layers(len(rows))
        assert read(app(machine, numeral(0), I, NEXT, NEXT, K, "f", "x")) == layers(len(rows[0]))
        if n in (3, 11, 15, 27, 45):
            print(n, rows)

    # Alternate 01 and 10 after the initial 1 to reach consecutive
    # Fibonacci counts. Pick the more numerous neighbour at each tie.
    n, a, b = 1, 1, 1
    for weight in range(1, 8):
        winner = n if a >= b else n+1
        if weight > 1:
            assert winner % 2 == 0
            winner //= 2  # Doubling preserves both cost and multiplicity.
        rows = expand(read(app(READ, word(winner), *"edpmj")))
        assert len(set(rows)) == len(rows) == max(a, b)
        assert all(sum(row) == winner and len(row) == weight for row in rows)
        print("weight", weight, "witness", winner, "ways", len(rows))
        if a >= b:
            n, b = 4*n+1, a+b
        else:
            n, a = 4*n+2, a+b
    print("SK observations", len(costs), "max steps", max(costs))


if __name__ == "__main__":
    audit()
