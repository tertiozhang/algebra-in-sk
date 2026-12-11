"""Cyclic universal words as walks that consume one exit at each step."""
from itertools import permutations, product
from math import factorial

from analyze import fmt
from clock_bit import abstract
from factorial_marks import vector
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from number_division import DIV, RIGHT
from number_steps import P, ZERO
from parking_flow import MAP
from partitions import CONS, FOLD, NIL, convert
from rational_paths import PAIR

# A row contains (letter, destination) cards. On success pass the letter,
# destination and updated bank to c. z is the result for an empty drawer.
deliver = abstract("aj", app("c", "a", "j", app(CONS, "t", "h")))
draw = abstract("et", ("e", deliver))
first = abstract("rh", app("r", draw, "z"))
HERE = abstract("bcz", app("b", first, "z"))
restore = abstract("ajt", app("c", "a", "j", app(CONS, "r", "t")))
skip = abstract("rh", app("f", "h", restore, "z"))
THERE = abstract("fbcz", app("b", skip, "z"))
emit = abstract("ajt", app(CONS, "a", app("g", "g", "t", "j")))
WALK_STEP = abstract("gbv", app("v", THERE, HERE, "b", emit, NIL))
WALK = WALK_STEP, WALK_STEP

# For modulus m=q^(k-1), Shift drops the oldest symbol and appends a.
SHIFT = abstract("qmva", app(DIV, app(PLUS, app(B, "q", "v"), "a"), "m", RIGHT))
card = abstract("a", app(PAIR, "a", app(SHIFT, "q", "m", "v", "a")))
row = abstract("rhv", app(CONS, app(MAP, card, "r"), ("h", (NEXT, "v"))))
BANK = abstract("qml", app(FOLD, row, (K, NIL), "l", ZERO))
RUN = abstract("qml", app(WALK, app(BANK, "q", "m", "l"), ZERO))
count_down = abstract("fd", app(CONS, (P, "d"), ("f", (P, "d"))))
DOWN = abstract("n", app("n", count_down, (K, NIL), "n"))
UNIFORM = abstract("qm", app(RUN, "q", "m", app("m", (CONS, (DOWN, "q")), NIL)))
RING = abstract("qn", app(UNIFORM, "q", app((P, "n"), (B, "q"), I)))



def orders(q, k, descending=True):
    symbols = tuple(reversed(range(q))) if descending else tuple(range(q))
    return (symbols,) * (q**(k-1))


def ordered_term(q, order):
    rows = vector([vector(list(map(numeral, row))) for row in order])
    return app(RUN, numeral(q), numeral(len(order)), rows)


def traversal(q, order):
    """Independent host walk. Each pointer advances through one local permutation."""
    size = len(order)
    used = [0] * size
    at = 0
    word = []
    while used[at] < q:
        letter = order[at][used[at]]
        used[at] += 1
        word.append(letter)
        at = (q*at + letter) % size
    assert at == 0
    return tuple(word)


def last_exits_reach_root(q, order):
    size = len(order)
    rooted = {0}
    for start in range(1, size):
        vertex = start
        path = set()
        while vertex not in rooted:
            if vertex in path:
                return False
            path.add(vertex)
            vertex = (q*vertex + order[vertex][-1]) % size
        rooted.update(path)
    return True


def windows(word, k):
    return tuple(tuple(word[(i+j) % len(word)] for j in range(k)) for i in range(len(word)))


def canonical(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def ring_count(q, k):
    return factorial(q)**(q**(k-1)) // q**k


def audit():
    examined = chosen = 0
    for q, k in ((1,4), (2,1), (2,2), (2,3), (2,4), (2,5), (3,1), (3,2), (4,1)):
        size = q**(k-1)
        rings = set()
        successful = 0
        for order in product(permutations(range(q)), repeat=size):
            word = traversal(q, order)
            complete = len(word) == q*size
            assert last_exits_reach_root(q, order) == complete
            if complete:
                assert len(set(windows(word,k))) == len(word)
                rings.add(canonical(word))
                successful += 1
            examined += 1
        # q choices for where to start a complete tour at the zero context.
        assert successful == q*len(rings) and len(rings) == ring_count(q,k)
        chosen += len(rings)
        print("Alphabet, width, local order tables, complete tours, rotation classes:",
              q, k, factorial(q)**size, successful, len(rings))
    direct = {canonical(word) for word in product(range(2),repeat=8)
              if len(set(windows(word,3))) == 8}
    assert direct == {tuple(map(int,s)) for s in ("00010111","00011101")}
    descending = orders(2,3)
    assert traversal(2,descending) == (1,1,1,0,1,0,0,0)
    assert traversal(2,orders(2,3,False)) == (0,1,0,0)
    print("Local order tables checked and rotation classes across the nine cases:", examined, chosen)
    costs = []
    for order in product(permutations(range(2)), repeat=4):
        word, steps = convert(ordered_term(2,order))
        assert word == traversal(2,order)
        costs.append(steps)
    for q,k in ((1,4),(2,1),(2,2),(2,3),(2,4),(3,2),(4,1)):
        word, steps = convert(app(RING,numeral(q),numeral(k)))
        assert word == traversal(q,orders(q,k))
        assert set(windows(word,k)) == set(product(range(q), repeat=k))
        costs.append(steps)
    print("Two-reducer observations and peak steps:",len(costs),max(costs))


def build():
    return dict(run=fmt(RUN).upper(), ring=fmt(RING).upper())


if __name__ == "__main__":
    audit()
