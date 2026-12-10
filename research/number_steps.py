"""Church numerals as tests. Synthesize two-input tests and step back once."""
from itertools import product

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import I, K, S, LIMIT, NEXT, PLUS, TIMES, app, check, layers, numeral

ZERO = numeral(0)
Z = app(S, I, (K, ZERO))                       # Z n = n 0
T = app(S, (K, (S, I)), K)                     # T a g = g a
D = K, ZERO                                   # D g = 0
H = app(S, (K, T), (T, NEXT))                 # H p g = g (p N)
P = app(S, app(S, app(S, I, (K, H)), (K, D)), (K, I))
assert P == abstract("n", app("n", H, D, I))

# The class 2 stands for every integer >= 2. Application u v means v^u.
POINTS = tuple(product(range(3), repeat=2))
SEEDS = {"m": tuple(m for m, n in POINTS), "n": tuple(n for m, n in POINTS),
         "0": (0,) * len(POINTS)}


def apply(u, v):
    return tuple(min(2, b ** a) for a, b in zip(u, v))


def close():
    """Relax all productions until no signature can be added or improved."""
    best = {sig: (1, name, name) for name, sig in SEEDS.items()}
    while True:
        before = best.copy()
        for u, (i, a, left) in before.items():
            for v, (j, b, right) in before.items():
                sig = apply(u, v)
                term = (i + j, f"({a} {b})", (left, right))
                if sig not in best or term[:2] < best[sig][:2]:
                    best[sig] = term
        if before == best:
            return best


def audit(best):
    # Independent small check on every syntax tree up to four leaves.
    levels = [[], list(SEEDS.values())]
    found = {}
    for size in range(1, 5):
        if size > 1:
            levels.append([apply(a, b) for i in range(1, size)
                           for a, b in product(levels[i], levels[size - i])])
        for sig in levels[size]:
            found.setdefault(sig, size)
    assert found == {k: v[0] for k, v in best.items() if v[0] <= 4}
    assert all(best[apply(a, b)][0] <= best[a][0] + best[b][0]
               for a, b in product(best, repeat=2))
    return sum(map(len, levels))


def fill(tree, m, n):
    if isinstance(tree, str):
        return {"m": m, "n": n, "0": ZERO}[tree]
    return fill(tree[0], m, n), fill(tree[1], m, n)


def tests():
    best = close()
    assert len(best) == 40
    assert audit(best) == 3 + 9 + 54 + 405
    rows = {}
    for bits in product("01", repeat=4):
        goal = tuple(int(bits[2 * (a > 0) + (b > 0)]) for a, b in POINTS)
        cost, _, tree = best[goal]
        steps = []
        for a, b in product(range(LIMIT + 1), repeat=2):
            term = fill(tree, numeral(a), numeral(b))
            expected = int(bits[2 * (a > 0) + (b > 0)])
            steps.append(check(app(term, "f", "x"), layers(expected)))
        rows["".join(bits)] = dict(tree=tree, cost=cost, steps=steps)
    assert rows["1110"]["cost"] == 3 and rows["1001"]["cost"] == 6
    return rows


def extend(data):
    assert data["limit"] == LIMIT
    data["terms"].update({k: fmt(t).upper() for k, t in
                          (("Z", Z), ("T", T), ("D", D), ("H", H), ("P", P))})
    for i in range(LIMIT + 1):
        for mode, op, value in (("zero", Z, int(i == 0)), ("pred", P, max(0, i - 1))):
            steps = check(app(op, numeral(i), "f", "x"), layers(value))
            data["cases"][f"{mode}-{i}"] = [value, steps]
    data["tests"] = tests()
    return data


def verify():
    # Check the open state equations at arbitrary continuations.
    for term, target in (
        (app(T, "a", "g"), ("g", "a")),
        ((D, "g"), ZERO),
        (app(H, D, "g"), ("g", ZERO)),
        (app(H, (T, "a"), "g"), ("g", (NEXT, "a"))),
    ):
        check(term, target)
    # Read the resulting numerals with two fresh variables.
    counts = []
    for i in range(17):
        n = numeral(i)
        counts.append([check(app(op, n, "f", "x"), layers(result))
                       for op, result in ((Z, int(not i)), (P, max(0, i - 1)))])
    for a, b in product(range(4), repeat=2):
        m, n = numeral(a), numeral(b)
        check(app(m, n, "f", "x"), layers(b ** a))
        for term, value in [((m, n), b ** a), (app(PLUS, m, n), a + b),
                            (app(TIMES, m, n), a * b)]:
            check(app(Z, term, "f", "x"), layers(int(not value)))
            if value <= 5:
                check(app(P, term, "f", "x"), layers(max(0, value - 1)))
    return counts


if __name__ == "__main__":
    print("Z, P leaves", leaves(Z), leaves(P))
    print("Read Z, P on 0..16", verify())
    print("Signatures", len(close()), "raw trees through four leaves", audit(close()))
    for key, row in tests().items():
        print(key, row["cost"], fmt(row["tree"]), "max steps", max(row["steps"]))
