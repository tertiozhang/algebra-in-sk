"""Two-pan weights: interval certificates under loss and constructive SK placements."""
from itertools import combinations, combinations_with_replacement, product

from analyze import fmt
from circle_order import DOUBLE, LE
from clock_bit import abstract
from consecutive_runs import PAIR
from divisor_levels import SUB
from natural_numbers import K, NEXT, PLUS, app, numeral
from number_steps import ZERO
from partitions import CONS, FOLD, NIL, encode, number, reduce_both

# Process ascending prefixes with a right fold on a descending list.
HEAD = abstract("l", app("l", K, ZERO))
TAIL = abstract("l", app("l", ZERO, NIL))
PAST = abstract("rh", (HEAD, app("r", TAIL, "h")))
allow = app(LE, "w", (NEXT, (DOUBLE, app(PAST, "r", "h"))))
history = app(CONS, app(PLUS, "w", (HEAD, "h")), "h")
update = abstract("vh", app(PAIR, app("v", allow, ZERO), history))
CHECK_STEP = abstract("rwp", ("p", update))
FULL = abstract("rl", app(FOLD, (CHECK_STEP, "r"), app(PAIR, K, NIL), "l", K))

# A placement runs one of three handlers for every weight, starting with the largest.
LEFT, OFF, RIGHT = (abstract("abc", name) for name in "abc")
EMPTY = abstract("abcz", "z")
PUT = abstract("dwtabcz", app("d", "a", "b", "c", "w", app("t", "a", "b", "c", "z")))
keep = abstract("p", ("y", app(PUT, "d", "w", "p")))
TRY = abstract("idwfqyn", app(LE, "i", "q", app("f", app(SUB, "q", "i"), keep, "n"), "n"))
left_case = app("f", "q", abstract("p", ("y", app(PUT, LEFT, "w", "p"))), "n")
off_case = app(TRY, "w", OFF, "w", "f", "q", "y", left_case)
right_case = app(TRY, (DOUBLE, "w"), RIGHT, "w", "f", "q", "y", off_case)
solve = abstract("qyn", app(LE, "q", (DOUBLE, "a"), right_case, "n"))
layer = abstract("awf", app(PAIR, "a", solve))
BUILD_STEP = abstract("wu", ("u", abstract("bf", app(layer, app(PLUS, "b", "w"), "w", "f"))))
base = abstract("qyn", app("q", (K, "n"), ("y", EMPTY)))
BUILD = app(FOLD, BUILD_STEP, app(PAIR, ZERO, base))
ASK = abstract("lx", ((BUILD, "l"), abstract("af", ("f", app(PLUS, "a", "x")))))
VIEW = abstract("abczp", app("p", "a", "b", "c", "z"))
MARK = abstract("mabwt", app("m", app("w", "a", "b"), "t"))


def read_plan(weights, target):
    handlers = [app(MARK, sign, "f", "x") for sign in ("left", "off", "right")]
    reader = app(VIEW, *handlers, "end")
    out, steps = reduce_both(app(ASK, encode(weights[::-1]), numeral(target), reader, "none"))
    if out == "none":
        return None, steps
    items = []
    while out != "end":
        (sign, weight), out = out
        items.append((sign, number(weight)))
    return items, steps


def complete(weights, losses):
    prefix_sums = [0]
    for index, weight in enumerate(weights):
        retained_sum = prefix_sums[max(0, index - losses)]
        if weight > 2 * retained_sum + 1:
            return False
        prefix_sums.append(prefix_sums[-1] + weight)
    return True


def placements(weights):
    counts = {0: 1}
    for weight in weights:
        after = {}
        for value, ways in counts.items():
            for extra in (-weight, 0, weight):
                total = value + extra
                after[total] = after.get(total, 0) + ways
        counts = after
    return counts


def remaining(weights, removed):
    return tuple(w for i, w in enumerate(weights) if i not in removed)


def audit_coverage():
    checked = 0
    for n in range(6):
        for weights in combinations_with_replacement(range(1, 7), n):
            counts = placements(weights)
            full_and_unique = len(counts) == 2 * sum(weights) + 1 and max(counts.values()) == 1
            assert full_and_unique == (weights == tuple(3**i for i in range(n)))
            all_complete = True
            for loss in range(n + 1):
                for indices in combinations(range(n), loss):
                    row = remaining(weights, indices)
                    if len(placements(row)) != 2 * sum(row) + 1:
                        all_complete = False
                assert all_complete == complete(weights, loss)
                checked += 1
    print("Full-range loss certificates checked against signed placements:", checked)

    winners = []
    for row in combinations_with_replacement(range(1, 9), 3):
        pairs = (set(placements(remaining(row, [i]))) for i in range(3))
        if set(range(4)) <= set.intersection(*pairs):
            winners.append(row)
    assert winners == [(1, 2, 3)]
    assert 4 not in placements((2, 3))


def audit_reductions():
    steps = []
    samples = ((), (1,), (1, 1, 3), (1, 2, 3), (2, 3), (1, 3, 9), (1, 1, 3, 5), (1, 4))
    sign_names = {-1: "left", 0: "off", 1: "right"}
    for weights in samples:
        heavy_first = weights[::-1]
        packed = encode(heavy_first)
        for loss in range(3):
            out, cost = reduce_both(app(FULL, numeral(loss), packed, "yes", "no"))
            expected = "yes" if complete(weights, loss) else "no"
            assert out == expected
            steps.append(cost)

        # Enumerate in the solver's priority order, independently of its interval pruning.
        by_target = {}
        for signs in product((1, 0, -1), repeat=len(weights)):
            target = sum(w * sign for w, sign in zip(heavy_first, signs))
            by_target.setdefault(target, signs)
        for target in range(sum(weights) + 2):
            plan, cost = read_plan(weights, target)
            signs = by_target.get(target)
            expected = None if signs is None else [
                (sign_names[sign], w) for sign, w in zip(signs, heavy_first)
            ]
            assert plan == expected
            steps.append(cost)

    # Zero keeps the tail, so two choices can be ignored when summing a single pan.
    for handlers, expected in (((PLUS, ZERO, ZERO), 4), ((ZERO, ZERO, PLUS), 9)):
        reader = app(VIEW, *handlers, ZERO)
        term = app(ASK, encode((9, 3, 1)), numeral(5), reader, ZERO, "f", "x")
        answer, cost = reduce_both(term)
        assert number(answer) == expected
        steps.append(cost)
    print("Dual-reducer observations / peak steps:", len(steps), max(steps))


def build():
    terms = {"full": FULL, "ask": ASK, "mark": MARK, "view": VIEW}
    return {name: fmt(term).upper() for name, term in terms.items()}


if __name__ == "__main__":
    audit_coverage()
    audit_reductions()
