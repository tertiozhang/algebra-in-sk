"""Augment a matching or return the least deficient group in its first failed prefix."""
from itertools import combinations, permutations, product

from analyze import fmt
from clock_bit import abstract
from degree_lists import SOME
from factorial_marks import vector
from natural_numbers import I, K, NEXT, app, numeral
from number_steps import ZERO
from parking_flow import MAP
from partitions import CONS, FOLD, NIL, convert
from rational_paths import PAIR
from strong_divisibility import EQUAL

# An owner map takes a slot to Some (person, row) or None (= Church zero).
PUT = abstract("jcmv", app(EQUAL, "v", "j", (SOME, "c"), ("m", "v")))
member_step = abstract("at", app(EQUAL, "a", "i", K, "t"))
MEMBER = abstract("il", app(FOLD, member_step, ZERO, "l"))

# At a free slot, install the new owner. At an occupied slot first move its
# owner elsewhere. Only a successful continuation installs a replacement.
install = abstract("u", ("y", app(PUT, "j", "c", "u")))
displace = abstract("b", app("h", "h", "m", "b", "v", "w", "t"))
try_option = abstract("w", app("m", "j", displace, ("w", "m")))
TRY = abstract("hmcyjtv", (try_option, install))
person = "c", K
row = "c", ZERO
scan = app(FOLD, app(TRY, "h", "m", "c", "y"), "n", row, app(CONS, person, "v"))
SEEK = abstract("hmcvyn", app(MEMBER, person, "v", ("n", "v"), scan))

# Fold the rows into a function of the next person's label and current map.
arrival = abstract("rtim", app(SEEK, SEEK, "m", app(PAIR, "i", "r"), NIL, ("t", (NEXT, "i")), "n"))
done = abstract("im", ("y", "m"))
MATCH = abstract("lyn", app(FOLD, arrival, done, "l", I, (K, ZERO)))
owner = abstract("j", app("m", "j", abstract("c", ("c", K)), ZERO))
success = abstract("m", app(CONS, I, app(MAP, owner, "a")))
REPORT = abstract("la", app(MATCH, "l", success, (CONS, ZERO)))


def display(rows, slots):
    def labels(items):
        return vector([numeral(item) for item in items])
    term = app(REPORT, vector([labels(row) for row in rows]), labels(slots))
    return convert(term)


def extend(rows):
    """Mutable host reference. Only commit assignments on a path to a free slot."""
    owners = {}
    for root in range(1, len(rows) + 1):
        visited = set()

        def find(person):
            if person in visited:
                return False
            visited.add(person)
            for slot in rows[person-1]:
                if slot not in owners or find(owners[slot]):
                    owners[slot] = person
                    return True
            return False

        if not find(root):
            return root, visited
    return None, owners


def shortages(rows):
    for size in range(1, len(rows) + 1):
        for group in combinations(range(1, len(rows) + 1), size):
            neighbors = {j for person in group for j in rows[person-1]}
            if len(neighbors) < size:
                yield frozenset(group)


def has_assignment(rows, orders):
    return any(all(slot in row for slot, row in zip(order, rows)) for order in orders)


def audit():
    graphs = failed = deletions = 0
    samples = []
    for people, slots in ((0, 0), (1, 0), (1, 3), (2, 2), (3, 3), (4, 3), (4, 4)):
        options = [tuple(j for j in range(slots) if mask >> j & 1) for mask in range(1 << slots)]
        # Independent exhaustive injections: each order assigns one slot per person.
        orders = [tuple(permutations(range(slots), size)) for size in range(people + 1)]
        for rows in product(options, repeat=people):
            root, result = extend(rows)
            exists = has_assignment(rows, orders[people])
            assert exists == (root is None)
            if exists:
                assert set(result.values()) == set(range(1, people + 1))
                assert all(slot in rows[owner-1] for slot, owner in result.items())
            else:
                groups = tuple(shortages(rows[:root]))
                assert result in groups and all(result <= group for group in groups)
                neighbors = {j for i in result for j in rows[i-1]}
                assert len(neighbors) == len(result) - 1
                for i in range(root):
                    remaining = rows[:i] + rows[i+1:root]
                    repaired = has_assignment(remaining, orders[root - 1])
                    assert repaired == (i + 1 in result)
                    deletions += 1
                failed += 1
            graphs += 1
            if people <= 2:
                samples.append((rows, tuple(range(slots))))
    samples.extend([
        (((0, 1), (1, 2), (0,)), (0, 1, 2)),
        (((0, 1), (1,), (0,)), (0, 1, 2)),
        (((0,), (1, 2), (1,), (1, 2)), (0, 1, 2, 3)),
        (((2, 2), (1, 1, 0)), (0, 1, 2, 3)),
        (((2, 0), (0, 2), (2,)), (2, 0)),
        (((5,), ()), (5,)),
    ])
    costs = []
    for rows, slots in samples:
        root, result = extend(rows)
        out, steps = display(rows, slots)
        if root is None:
            assert out == (1, *(result.get(j, 0) for j in slots))
        else:
            assert out[0] == 0 and len(out) - 1 == len(result) and set(out[1:]) == result
        costs.append(steps)
    print("Labelled input graphs and infeasible graphs:", graphs, failed)
    print("Single deletions checked in first failing prefixes:", deletions)
    print("Two-reducer reports and maximum steps:", len(costs), max(costs))


def build():
    return dict(report=fmt(REPORT).upper())


if __name__ == "__main__":
    audit()
