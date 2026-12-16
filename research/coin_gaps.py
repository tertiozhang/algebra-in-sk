"""Walk through distinct factorization lengths for coins 2p, 3p, q."""
from collections import defaultdict
from math import gcd

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import K, app
from partitions import number, reduce_both


def moves(p, q):
    """Priority order. Each constant displacement acts wherever counts stay nonnegative."""
    assert p >= 2 and q > 3*p and gcd(p, q) == 1
    yield 3, -2, 0
    for gap in range(1, (q+2)//3 - p + 1):
        yield 3*(p+gap)-q, q-2*(p+gap), -p


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def advance(x, rules):
    for v in rules:
        y = add(x, v)
        if min(y) >= 0:
            return y
    return None


def census(p, q, limit):
    """Independent enumeration. Group triples by amount and then by length."""
    bags = defaultdict(lambda: defaultdict(list))
    for c in range(limit//q+1):
        for b in range((limit-c*q)//(3*p)+1):
            for a in range((limit-c*q-3*p*b)//(2*p)+1):
                bags[2*p*a+3*p*b+q*c][a+b+c].append((a, b, c))
    return bags


def audit(p, q, limit):
    rules = list(moves(p, q))
    forced = set()
    seen = 0
    for groups in census(p, q, limit).values():
        following = []
        for length in sorted(groups, reverse=True):
            for x in groups[length]:
                y = advance(x, rules)
                assert y in following if following else y is None, (p, q, x, y)
                if len(following) == 1:
                    forced.add(tuple(b-a for a, b in zip(x, following[0])))
                seen += 1
            following = groups[length]
    assert set(rules) <= forced
    return seen

# Scott counters: zero selects the first branch. A successor passes its tail.
INC = abstract("nzf", ("f", "n"))
BASE = abstract("nyz", ("y", "n"))
MORE = abstract("gnyz", app("n", "z", abstract("u", app("g", "u", "y", "z"))))
READ_STEP = abstract("gn", app("n", "x", abstract("u", ("f", app("g", "g", "u")))))
READ = READ_STEP, READ_STEP
SHOW = abstract("hfx", abstract("abc", app("h", (READ, "a"), (READ, "b"), (READ, "c"))))


def repeat(op, n, t):
    assert n >= 0
    for _ in range(n):
        t = op, t
    return t


def take(n):
    return repeat(MORE, n, BASE)


def compile_next(p, q):
    # Try the smallest positive gain first. Failure keeps all three inputs.
    local, *cross = moves(p, q)
    last = "z"
    for da, db, dc in reversed(cross):
        assert dc == -p and db >= 0
        done = abstract("u", app("f", repeat(INC, max(0, da), "u"),
                                 repeat(INC, db, "b"), "w"))
        last = app(take(max(0, -da)), "a", done, last)
    change = app(take(p), "c", abstract("w", last), "z")
    same = abstract("v", app("f", repeat(INC, local[0], "a"), "v", "c"))
    return abstract("abcfz", app(take(-local[1]), "b", same, change))


STEP = compile_next(3, 20)


def read(step, x, hops=1):
    # Pass the next operator straight to its predecessor, without decoding.
    term = app(step, *(repeat(INC, n, K) for n in x))
    for _ in range(hops-1):
        term = app(term, step, "stop")
    out, cost = reduce_both(app(term, app(SHOW, "bag", "f", "x"), "stop"))
    if out == "stop":
        return None, cost
    ((tag, a), b), c = out
    assert tag == "bag"
    return (number(a), number(b), number(c)), cost


def build():
    return dict(step=fmt(STEP).upper(), inc=fmt(INC).upper(), show=fmt(SHOW).upper())

if __name__ == "__main__":
    family = [(p, q) for p in range(2, 9) for q in range(3*p+1, 3*p+25)
              if gcd(p, q) == 1]
    print(len(family), "systems,", sum(audit(p, q, 3*p*q) for p, q in family), "bags")
    print(audit(3, 20, 600), "bags up to 600 for 6, 9, 20")
    assert set("".join(build().values())) <= set("SK ()")
    print(leaves(STEP), "leaves,", list(moves(3, 20)))
    costs = []
    for p, q in [(3, 20), (2, 7), (4, 21), (5, 23)]:
        step = compile_next(p, q)
        rules = list(moves(p, q))
        for a in range(q-3*p+2):
            for b in (0, 1, 2, 3):
                for c in (p-1, p, p+1, 2*p):
                    x = a, b, c
                    actual, cost = read(step, x)
                    assert actual == advance(x, rules), (x, actual)
                    costs.append(cost)
    for h, want in enumerate([(1, 6, 0), (4, 4, 0), (7, 2, 0), (10, 0, 0), None], 1):
        actual, cost = read(STEP, (0, 0, 3), h)
        assert actual == want
        costs.append(cost)
    print(len(costs), "SK reads, max", max(costs), "steps")
