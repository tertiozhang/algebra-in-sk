"""Power sums at unequal precision and a partially evaluated SK reader."""
from itertools import product

from analyze import fmt
from clock_bit import abstract
from natural_numbers import app, numeral
from sk_engine import reduce_both


def sparse(p):
    h = p - 1
    return h, h * (1 + p**h)


def score(p, x):
    j, k = sparse(p)
    m = p**p
    w = m // p
    return (w - (1+w)*pow(x, j, m) + pow(x, k, m)) % m


def digits(x):
    return x % 3, x // 3 % 3, x // 9 % 3


def states():
    # Both sums have the same low two digits. All such states occur.
    for n, r, jump in product(range(3), range(27), range(3)):
        t = (r + 9*jump) % 27
        # r = t + 9*threes. Ones give t, n is adjusted with nines.
        threes = (-jump) % 3
        nines = (n-t-threes) % 3
        assert (t + 9*threes) % 27 == r
        assert (t + pow(3, 20)*threes) % 27 == t
        yield (n, *digits(r), *digits(t)), nines


def solve():
    # Use forced coefficients first. Branch only on unforced weights.
    rows = list(states())

    def fill(c):
        while True:
            forced = {}
            for xs, goal in rows:
                rhs = goal
                holes = []
                for i, x in enumerate(xs):
                    if x == 0:
                        continue
                    if i in c:
                        rhs -= x*c[i]
                    else:
                        holes.append(i)
                if not holes and rhs % 3:
                    return
                if len(holes) == 1:
                    i = holes[0]
                    value = rhs*xs[i] % 3  # 1 and 2 are self-inverse.
                    if forced.setdefault(i, value) != value:
                        return
            if not forced:
                break
            c.update(forced)
        if len(c) == 7:
            yield tuple(c[i] for i in range(7))
            return
        i = next(i for i in range(7) if i not in c)
        for w in range(3):
            yield from fill({**c, i: w})

    return sorted(fill({}), key=lambda v: (sum(map(bool, v)), tuple(-w for w in v)))


START = abstract("xyz", "x")
UP = abstract("uxyz", app("u", "y", "z", "x"))
DOWN = abstract("uxyz", app("u", "z", "x", "y"))
SLOTS = "nabcdef"
MARKS = ("zero", "one", "two")


def compile_reader(weights):
    term = START
    for x, w in reversed(list(zip(SLOTS, weights))):
        if w:
            term = app(x, UP if w == 1 else DOWN, term)
    return abstract(SLOTS, term)


BEST = solve()[0]
READER = compile_reader(BEST)


def terms():
    return dict(reader=fmt(READER).upper())


def verify():
    for p in (2, 3, 5, 7, 11):
        for x in range(p**3):
            assert score(p, x) == p**(p-1)*(x % (p*p) == 0)
        print("prime, powers", p, sparse(p))
    for x in range(27):
        assert (9-7*x**2-3*x**4+x**8) % 27 == 9*(x % 9 == 0)

    # Under cost eight, the proof leaves two full terms and at most
    # one mod-3 term. On units the latter depends only on parity of its order.
    feasible = []
    for j in range(1, 3):
        for k in range(j+1, 21):
            for a, e, c in product(range(27), (1, 2), range(3)):
                b = (-9-a-9*c) % 27  # input 1
                if a % 3 and b % 3 and all(
                    (9+a*x**j+b*x**k+9*c*x**e) % 27 == 9*(x % 9 == 0)
                    for x in range(27)
                ):
                    feasible.append((j, k))
    assert set(feasible) == {(2, 20)}
    table = list(states())
    assert len(dict(table)) == 243
    brute = {v for v in product(range(3), repeat=7)
             if all(sum(a*b for a, b in zip(v, xs)) % 3 == goal for xs, goal in table)}
    assert set(solve()) == brute and len(brute) == 9
    assert BEST == (1, 2, 0, 2, 0, 0, 1)
    seen = set()
    for xs, goal in table:
        inputs = [numeral(x) if w else name for name, x, w in zip(SLOTS, xs, BEST)]
        seen.add(tuple(x for x, w in zip(xs, BEST) if w))
        for args in (list(map(numeral, xs)), inputs):
            assert reduce_both(app(READER, *args, *MARKS), 20000)[0] == MARKS[goal]
    assert len(seen) == 81
    print("readers", len(brute), BEST, "valid states", len(table), "distinct reads", len(seen))


if __name__ == "__main__":
    verify()
