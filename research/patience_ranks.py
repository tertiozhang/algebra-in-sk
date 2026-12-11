"""Deal a word into patience piles, certify its length, and realize extreme witness sets."""
from itertools import combinations, permutations, product

from analyze import fmt
from circle_order import LE
from clock_bit import abstract
from consecutive_runs import PAIR
from factorial_marks import vector
from natural_numbers import I, K, NEXT, PLUS, app, numeral
from number_division import RIGHT
from number_steps import P, ZERO
from parking_flow import MAP
from partitions import CONS, FOLD, NIL, convert, number, reduce_both
from prufer_trees import COUNT, LENGTH
from strong_divisibility import EQUAL


# The continuation receives the one-based pile number and updated top cards.
LIFT = abstract("ycrv", app("c", (NEXT, "r"), app(CONS, "y", "v")))
land = app("c", I, app(CONS, "x", "t"))
pass_on = app("g", "g", "x", "t", app(LIFT, "y", "c"))
inspect = abstract("yt", app(LE, "x", "y", land, pass_on))
PLACE_STEP = abstract("gxlc", app("l", inspect, app("c", I, app(CONS, "x", NIL))))
PLACE = PLACE_STEP, PLACE_STEP
DEAL = abstract("xfl", app(PLACE, "x", "l", abstract("ru", app(CONS, "r", ("f", "u")))))
TRACE = abstract("w", app(FOLD, DEAL, (K, NIL), "w", NIL))

PEAK = app(FOLD, abstract("rt", app(LE, "r", "t", "t", "r")), ZERO)
TURN = abstract("xft", ("f", app(CONS, "x", "t")))
REVERSE = abstract("w", app(FOLD, TURN, I, "w", NIL))
SELECT = abstract("rfjqt", app(EQUAL, "r", "q",
                   app("f", (P, "j"), (P, "q"), app(CONS, "j", "t")),
                   app("f", (P, "j"), "q", "t")))
WITNESS = abstract("w", app(FOLD, SELECT, abstract("jqt", "t"), (REVERSE, "w"),
                            (LENGTH, "w"), (PEAK, "w"), NIL))

# With no cards the single longest subsequence is the empty one.
FEWEST = abstract("w", app("w", (K, (K, app(COUNT, (PEAK, "w"), "w"))), I))
WAYS = abstract("hfr", app(EQUAL, "h", "r", app(PLUS, ("f", "r"), ("f", (NEXT, "r"))), ("f", "r")))
DONE = abstract("mr", app(EQUAL, "r", (NEXT, "m"), I, ZERO))
MOST = abstract("w", app(FOLD, WAYS, (DONE, (PEAK, "w")), "w", I))

# Store (pile, arrival index) pairs in ascending order of constructed card value.
# The lowest-valued entry in the preceding pile is its most recent card.
after = abstract("at", app(CONS, "a", app(EQUAL, (NEXT, ("a", K)), ("e", K),
                 app(CONS, "e", "t"), app("g", "g", "t", "e"))))
AFTER_STEP = abstract("gle", app("l", after, NIL))
AFTER = AFTER_STEP, AFTER_STEP
SLOT = abstract("el", app(LE, ("e", K), I, app(CONS, "e", "l"), app(AFTER, "l", "e")))
GROW = abstract("rfjl", app("f", (NEXT, "j"), app(SLOT, app(PAIR, "r", "j"), "l")))
ORDER = abstract("w", app(FOLD, GROW, abstract("jl", app(MAP, abstract("e", ("e", RIGHT)), "l")), "w", I, NIL))


def ranks(word):
    tops = []
    trace = []
    for value in word:
        pile = next((i for i, top in enumerate(tops) if top >= value), len(tops))
        if pile == len(tops):
            tops.append(value)
        else:
            tops[pile] = value
        trace.append(pile + 1)
    return tuple(trace)


def longest(word):
    """All index sets of greatest length, by independent exhaustive search."""
    for length in range(len(word), -1, -1):
        result = {ix for ix in combinations(range(len(word)), length)
                  if all(word[i] < word[j] for i, j in zip(ix, ix[1:]))}
        if result:
            return result


def parent_paths(trace):
    latest = {}
    paths = []
    for i, r in enumerate(trace):
        prev = latest[r - 1] if r > 1 else ()
        latest[r] = prev + (i,)
        paths.append(latest[r])
    return {path for path in paths if len(path) == max(trace)} if paths else {()}


def sparse_order(trace):
    order = []
    latest = {}
    for i, r in enumerate(trace):
        place = order.index(latest[r - 1]) + 1 if r > 1 else 0
        order.insert(place, i)
        latest[r] = i
    return tuple(order)


def deck_from(order):
    deck = [0] * len(order)
    for value, i in enumerate(order, 1):
        deck[i] = value
    return tuple(deck)


def audit():
    checked = families = 0
    short_spectrum = set()
    for n in range(8):
        bounds = {}
        for word in permutations(range(n)):
            trace = ranks(word)
            actual = longest(word)
            if trace not in bounds:
                sparse = deck_from(sparse_order(trace))
                dense = deck_from(sorted(range(n), key=lambda i: (trace[i], -i)))
                assert ranks(sparse) == ranks(dense) == ranks(trace) == trace
                low, high = parent_paths(trace), longest(trace)
                assert longest(sparse) == low and longest(dense) == high
                bounds[trace] = (low, high)
            if trace == (1, 1, 2, 3, 3):
                short_spectrum.add(len(actual))
            low, high = bounds[trace]
            assert low <= actual <= high
            assert len(next(iter(actual))) == max(trace, default=0)
            checked += 1
        families += len(bounds)
    assert short_spectrum == {2, 4}
    bottlenecks = 0
    for a, b in product(range(1, 7), repeat=2):
        for eligible in range(1, a + 1):
            first = tuple(range(2 * a, 0, -2))
            last = tuple(range(2 * a + b + 1, 2 * a + 1, -1))
            deck = first + (2 * eligible + 1,) + last
            assert ranks(deck) == (1,) * a + (2,) + (3,) * b
            assert len(longest(deck)) == eligible * b
            bottlenecks += 1
    repeated = 0
    for n in range(8):
        for word in product(range(3), repeat=n):
            trace = ranks(word)
            assert parent_paths(trace) <= longest(word) <= longest(trace)
            repeated += 1
    print("Permutations, distinct rank words across lengths, ternary words:", checked, families, repeated)
    print("Bottleneck decks and five-card spectrum:", bottlenecks, sorted(short_spectrum))


def sk_list(xs):
    return vector([numeral(x) for x in xs])


def audit_sk():
    costs = []

    def seq(term, expected):
        actual, cost = convert(term)
        assert actual == tuple(expected), (actual, expected)
        costs.append(cost)

    def num(term, expected):
        value, cost = reduce_both(app(term, "f", "x"))
        assert number(value) == expected
        costs.append(cost)

    traces = set()
    for word in [p for n in range(5) for p in product(range(3), repeat=n)] + [(5, 1, 4, 2, 3)]:
        trace = ranks(word)
        seq((TRACE, sk_list(word)), trace)
        traces.add(trace)
    for trace in sorted(traces):
        packed = sk_list(trace)
        low = parent_paths(trace)
        chosen = max(low, key=lambda path: path[-1]) if trace else ()
        seq((WITNESS, packed), [i + 1 for i in chosen])
        seq((ORDER, packed), [i + 1 for i in sparse_order(trace)])
        num((FEWEST, packed), len(low))
        num((MOST, packed), len(longest(trace)))
    term = TRACE, sk_list((2, 2, 3))
    seq((WITNESS, term), (2, 3))
    print("Two-reducer readings and peak steps:", len(costs), max(costs))


def build():
    terms = dict(trace=TRACE, witness=WITNESS, order=ORDER, fewest=FEWEST, most=MOST)
    return {key: fmt(term).upper() for key, term in terms.items()}


if __name__ == "__main__":
    audit()
    audit_sk()
