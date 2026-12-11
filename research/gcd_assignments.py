"""Count perfect assignments by differences and specialize their parity to gcd rules."""
from itertools import permutations, product
from math import gcd, isqrt, prod

from analyze import fmt
from balance_weights import HEAD, TAIL
from clock_bit import abstract
from divisor_lamps import ENDLESS, RECOVER, encode
from divisor_levels import SUB
from factorial_marks import vector
from natural_numbers import B, I, K, NEXT, app, numeral
from number_steps import ZERO
from parking_flow import MAP
from partitions import CONS, FOLD, NIL, number, reduce_both
from root_lifts import XOR
from strong_divisibility import GCD

# Zip a Boolean column into the current list of per-person option counts.
bump_cell = abstract("xt", app(CONS, app("b", (NEXT, "x"), "x"), ("f", "t")))
bump_row = abstract("bfv", app("v", bump_cell, NIL))
BUMP = abstract("c", app(FOLD, bump_row, (K, NIL), "c"))
PRODUCT = app(FOLD, B, I)
DELTA = abstract("cfv", app(SUB, ("f", app(BUMP, "c", "v")), ("f", "v")))
COVER = abstract("c", app(FOLD, DELTA, PRODUCT, "c"))
WAYS = abstract("c", app(COVER, "c", app(MAP, (K, ZERO), "c")))

# Use the same finite rule as input to the exact counter. A dummy entry
# at index zero lets a positive gcd walk directly to its permission.
index_step = abstract("btfi", app(CONS, ("f", "i"), app("t", "f", (NEXT, "i"))))
INDEXED = abstract("lf", app(FOLD, index_step, (K, (K, NIL)), "l", "f", I))
CELL = abstract("lji", (HEAD, app(GCD, "i", "j", TAIL, app(CONS, ZERO, "l"))))
TABLE = abstract("l", app(INDEXED, "l", abstract("j", app(INDEXED, "l", app(CELL, "l", "j")))))
RULE_COUNT = abstract("l", (WAYS, (TABLE, "l")))

# Recover the parity of each divisor contribution from the gcd permission list.
ALL = app(FOLD, abstract("bt", app("b", "t", ZERO)), K)
GCD_ODD = abstract("l", (ALL, (RECOVER, "l")))


# Between adjacent squares the counts of intervening nonsquares grow by two.
marks = abstract("gu", app(CONS, K, app("u", (CONS, ZERO), app("g", "g", (NEXT, (NEXT, "u"))))))
SQUARES = app(marks, marks, numeral(2))
compare = abstract("btvi", app("v", abstract("au", app(XOR, "b", "a", "i", app("t", "u", (NEXT, "i")))), "i"))
FAULT = abstract("l", app(FOLD, compare, (K, (K, ZERO)), "l", SQUARES, I))


def read_number(term):
    value, steps = reduce_both(app(term, "f", "x"))
    return number(value), steps


def count_sk(cols):
    return read_number((WAYS, vector([encode(col) for col in cols])))


def odd_sk(rule):
    value, steps = reduce_both(app(GCD_ODD, encode(rule), "odd", "even"))
    assert value in ("odd", "even")
    return value == "odd", steps


def board(rule):
    return tuple(tuple(rule[gcd(i, j) - 1] for i in range(1, len(rule) + 1))
                 for j in range(1, len(rule) + 1))


def build():
    return {name: fmt(term).upper() for name, term in
            (("countRule", RULE_COUNT), ("odd", GCD_ODD), ("fault", FAULT))}


def subset_count(rows):
    """Natural-number DP. Store the total for each set of occupied slots."""
    totals = [0] * (1 << len(rows))
    totals[0] = 1
    for used in range(len(totals) - 1):
        available = rows[used.bit_count()] & ~used
        while available:
            slot = available & -available
            totals[used | slot] += totals[used]
            available ^= slot
    return totals[-1]


def inclusion_exclusion(rows):
    n = len(rows)
    return sum((-1) ** (n - subset.bit_count()) *
               prod((row & subset).bit_count() for row in rows)
               for subset in range(1 << n))


def rank_mod_two(rows):
    basis = {}
    for row in rows:
        while row:
            column = row.bit_length() - 1
            if column not in basis:
                basis[column] = row
                break
            row ^= basis[column]
    return len(basis)


def row_masks(cols):
    return tuple(sum(int(value) << j for j, value in enumerate(row)) for row in zip(*cols))


def square_rule(n):
    return tuple(isqrt(d) ** 2 == d for d in range(1, n + 1))


def audit():
    matrices = 0
    exact_samples = []
    for n in range(5):
        orders = tuple(permutations(range(n)))
        for rows in product(range(1 << n), repeat=n):
            expected = sum(all(row >> j & 1 for row, j in zip(rows, order)) for order in orders)
            assert inclusion_exclusion(rows) == subset_count(rows) == expected
            assert (rank_mod_two(rows) == n) == bool(expected % 2)
            matrices += 1
            if n <= 2:
                cols = tuple(tuple(bool(row >> j & 1) for row in rows) for j in range(n))
                exact_samples.append((cols, expected))

    rules = 0
    parity_samples = []
    for n in range(11):
        squares = square_rule(n)
        odd_rules = []
        for rule in product((False, True), repeat=n):
            rows = row_masks(board(rule))
            expected = subset_count(rows)
            # Recover the diagonal weights by summing proper-divisor weights mod 2.
            weights = []
            for d, allowed in enumerate(rule, 1):
                proper = sum(weights[k-1] for k in range(1, d) if d % k == 0)
                weights.append((allowed + proper) % 2)
            fault = next((i for i, (a, b) in enumerate(zip(rule, squares), 1) if a != b), 0)
            assert sum(weights) == rank_mod_two(rows)
            assert bool(expected % 2) == (fault == 0) == all(weights)
            if expected % 2:
                odd_rules.append(rule)
            if n <= 5 or rule in (squares, (True,) + (False,) * (n-1)):
                parity_samples.append((rule, fault))
            rules += 1
        assert odd_rules == [squares]

    for cols in (board((1, 0, 0)), board((1, 0, 0, 0)), board((1, 0, 0, 1)),
                 ((1, 0, 1), (0, 1, 1), (1, 1, 0)), ((1, 1, 1),) * 3):
        exact_samples.append((cols, subset_count(row_masks(cols))))
    costs = []
    for cols, expected in exact_samples:
        value, steps = count_sk(cols)
        assert value == expected
        costs.append(steps)
    # Private choices may coexist with required columns. Repeated choices of
    # the shared slot are allowed here until all n slots have been required.
    for private, cols, expected in (
            ((2, 1), (), 2),
            ((2, 1), ((1, 1),), 4),
            ((2, 1), ((1, 1), (1, 1)), 2),
            ((2, 1), ((1, 1), (1, 1), (1, 1)), 0)):
        term = app(COVER, vector([encode(c) for c in cols]), vector(list(map(numeral, private))))
        assert read_number(term)[0] == expected
    # Generate both the permission matrix and its exact count inside SK for
    # every rule through size three, using the same input as the parity terms.
    rule_costs = []
    for n in range(4):
        for rule in product((False, True), repeat=n):
            value, steps = read_number((RULE_COUNT, encode(rule)))
            assert value == subset_count(row_masks(board(rule)))
            rule_costs.append(steps)
    parity_costs = []
    for rule, fault in parity_samples:
        odd, first_steps = odd_sk(rule)
        index, second_steps = read_number((FAULT, encode(rule)))
        assert odd == (fault == 0) and index == fault
        parity_costs.extend((first_steps, second_steps))
    # Both readings terminate on the infinite coprimality stream. A fresh
    # variable in place of everything after position four is also sufficient.
    for tail in (ENDLESS, "unread"):
        prefixed = tail
        for bit in (ZERO, ZERO, ZERO, K):
            prefixed = app(CONS, bit, prefixed)
        assert read_number((FAULT, prefixed))[0] == 4
    index, cut_steps = read_number((FAULT, ENDLESS))
    result, parity_steps = reduce_both(app(GCD_ODD, ENDLESS, "odd", "even"))
    assert (index, result) == (4, "even")
    print("Infinite coprimality rule: cutoff and parity observation steps:", cut_steps, parity_steps)
    print("Square Boolean matrices and gcd rule prefixes:", matrices, rules)
    print("Exact SK counts and maximum steps:", len(costs), max(costs))
    print("SK rule-to-matrix-to-count observations and maximum steps:", len(rule_costs), max(rule_costs))
    print("Pairs of SK parity and cutoff observations, maximum steps:", len(parity_samples), max(parity_costs))


if __name__ == "__main__":
    audit()
