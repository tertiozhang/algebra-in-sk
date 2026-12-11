"""Measure a finite impartial game by the single heap that cancels it."""
from functools import lru_cache
from itertools import product

from analyze import fmt
from clock_bit import abstract
from natural_numbers import K, NEXT, app, numeral
from number_steps import ZERO
from partitions import number, reduce_both

# A game is a Church list of its moves. Its tail receives the same two readers.
PRE = abstract("xtcz", app("c", "x", app("t", "c", "z")))
GROW = abstract("g", app(PRE, "g", "g"))
HEAP = abstract("n", app("n", GROW, ZERO))

# To list the moves of g+h, change just one of the components.
left_move = abstract("ut", app("c", app("r", "r", "u", "h"), "t"))
right_move = abstract("vt", app("c", app("r", "r", "g", "v"), "t"))
joint = abstract("rghcz", app("g", left_move, app("h", right_move, "z")))
JOIN = joint, joint

# A losing child makes this position winning. Stop at the first such child.
child = abstract("ut", app("r", "r", "u", ZERO, "t"))
outcome = abstract("rg", app("g", child, K))
LOSE = outcome, outcome
PROBE = abstract("gn", (LOSE, app(JOIN, "g", (HEAP, "n"))))
seek = abstract("rgn", app(PROBE, "g", "n", "n", app("r", "r", "g", (NEXT, "n"))))
RANK = abstract("g", app(seek, seek, "g", ZERO))
MOVES = abstract("g", app("g", (K, NEXT), ZERO))


# A fresh first move selects a heap to add. Winning that choice tests membership.
option = abstract("nt", app("c", app(JOIN, "g", (HEAP, "n")), "t"))
MENU = abstract("lgcz", app("l", option, "z"))
HIT = abstract("lg", app(LOSE, app(MENU, "l", "g"), ZERO, K))


def build():
    return {name: fmt(t).upper() for name, t in
            dict(pre=PRE, heap=HEAP, join=JOIN, lose=LOSE, probe=PROBE, rank=RANK, hit=HIT).items()}


def options(*items):
    tail = ZERO
    for item in reversed(items):
        tail = app(PRE, item, tail)
    return tail


def examples():
    forced_two = options(options(ZERO))
    return [forced_two, heap(1), heap(2), app(JOIN, heap(1), heap(2))]


def heap(n):
    return HEAP, numeral(n)


def observe(term):
    out, steps = reduce_both(app(term, "yes", "no"))
    assert out in ("yes", "no")
    return out == "yes", steps


def rank_of(term):
    out, steps = reduce_both(app(RANK, term, "f", "x"))
    return number(out), steps


@lru_cache(None)
def losing(heaps):
    """Direct normal play on a sorted tuple of positive heap sizes."""
    for i, size in enumerate(heaps):
        for smaller in range(size):
            child = heaps[:i] + heaps[i+1:] + ((smaller,) if smaller else ())
            if losing(tuple(sorted(child))):
                return False
    return True


def mex(values):
    values = set(values)
    n = 0
    while n in values:
        n += 1
    return n


def audit():
    # Infer each two-heap entry from smaller games, without assuming the result.
    size = 32
    table = [[0]*size for _ in range(size)]
    for a, b in product(range(size), repeat=2):
        options = table[a][:b] + [table[i][b] for i in range(a)]
        table[a][b] = mex(options)
        assert table[a][b] == (a ^ b)

    # Distinguish a+b from every other heap by actually playing against a third heap.
    probes = 0
    for a, b, c in product(range(16), repeat=3):
        heaps = tuple(sorted(x for x in (a, b, c) if x))
        assert losing(heaps) == (table[a][b] == c)
        probes += 1

    # Each of six ordered vertices may move to any subset of earlier vertices.
    # This covers every six-vertex acyclic game in a topological numbering.
    graphs = tests = 0
    for masks in product(*(range(1 << i) for i in range(6))):
        labels, losses = [], []
        for i, mask in enumerate(masks):
            children = [j for j in range(i) if mask >> j & 1]
            labels.append(mex(labels[j] for j in children))
            row = []
            for n in range(6):
                row.append(not any(losses[j][n] for j in children) and not any(row))
            assert [j for j, loses in enumerate(row) if loses] == [labels[-1]]
            losses.append(row)
            tests += len(row)
        graphs += 1
    print("mex cells:", size*size, "direct three-heap outcomes:", probes,
          "ordered game graphs:", graphs, "node/heap outcomes:", tests)


def audit_question_bounds():
    # Independent minimax over every informative offer on up to eight labels.
    for limit in range(1, 9):
        @lru_cache(None)
        def questions(candidates):
            # Search actual subsets. Candidate count alone suffices for the closed form.
            if len(candidates) < 2:
                return 0
            best = len(candidates) - 1
            for pattern in range(1, (1 << len(candidates)) - 1):
                offered = tuple(x for j, x in enumerate(candidates) if pattern >> j & 1)
                if len(offered) <= limit:
                    rest = tuple(x for x in candidates if x not in offered)
                    best = min(best, 1 + max(questions(offered), questions(rest)))
            return best

        def capacity(q):
            levels = min(q, (limit-1).bit_length())
            return (1 << levels) + (q-levels)*limit

        for size in range(1, 9):
            rounds = questions(tuple(range(size)))
            assert size <= capacity(rounds)
            assert rounds == 0 or capacity(rounds-1) < size
    print("64 bounded-menu query optima checked against exact decision trees")


def audit_sk():
    costs = []
    for label, game in enumerate(examples()):
        rank, steps = rank_of(game)
        assert rank == label
        costs.append(steps)
        for n in range(4):
            hit, steps = observe(app(PROBE, game, numeral(n)))
            assert hit == (n == label)
            costs.append(steps)
        for mask in range(16):
            offered = [n for n in range(4) if mask >> n & 1]
            hit, steps = observe(app(HIT, options(*map(numeral, offered)), game))
            assert hit == (label in offered)
            costs.append(steps)
    # Rank forgets the move list, which another SK observer can still inspect.
    for game, degree in ((heap(0), 0), (examples()[0], 1)):
        rank, steps = rank_of(game)
        assert rank == 0
        costs.append(steps)
        out, steps = reduce_both(app(MOVES, game, "f", "x"))
        assert number(out) == degree
        costs.append(steps)
    print("two-reducer observations:", len(costs), "maximum steps:", max(costs))


if __name__ == "__main__":
    audit()
    audit_question_bounds()
    audit_sk()
