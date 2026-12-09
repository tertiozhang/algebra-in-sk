"""Retain the carrier and identity, replace the inverse requirement by idempotence."""
from collections import Counter
from itertools import permutations, product

from joint_groups import examples, forms, identities, reduce_sk, show, size


def constraints(order):
    """Derive cells from the laws. This shortcut covers exactly two elements."""
    e, a = order
    assert e != a
    rules = {}
    for x in order:
        for inputs in ((e, x), (x, e), (x, x)):
            previous = rules.setdefault(inputs, x)
            assert previous == x
    return [(x, y, rules[x, y]) for x, y in product(order, repeat=2)]


def replay(order, f):
    rows = [reduce_sk(((f, x), y), True) for x, y in product(order, repeat=2)]
    table = dict(zip(product(order, repeat=2), (r[0] for r in rows)))
    assert set(table.values()) == set(order)
    assert order[0] in identities(order, lambda x, y: table[x, y])
    assert all(table[x, x] == x for x in order)
    assert all(table[x, y] == table[y, x] for x, y in table)
    assert all(table[order[1], x] != order[0] for x in order)
    return dict(action=[order.index(r[0]) for r in rows],
                steps=[r[1] for r in rows], peak=max(r[2] for r in rows))


def demand(t, target, fuel, pending):
    """Return True, False, a demanded hole, or None if symbolic fuel runs out."""
    def spine(u):
        args = []
        while isinstance(u, tuple):
            u, arg = u
            args.append(arg)
        return u, args

    head, args = spine(t)
    while True:
        if head.startswith("?"):
            key = head, tuple(args)
            if pending.setdefault(key, target) != target:
                return False  # Identical residual applications cannot have distinct normal forms.
            return head
        if head not in ("S", "K"):
            break  # Free variables are inert, even with three or more arguments.
        arity = 2 if head == "K" else 3
        if len(args) < arity:
            break
        if not fuel[0]:
            return None
        fuel[0] -= 1
        x, y = args.pop(), args.pop()
        if head == "S":
            z = args.pop()
            args.extend([(y, z), z])
        head, more = spine(x)
        args.extend(more)
    # An underapplied S or K cannot change its head or arity by reducing its arguments.
    goal, subgoals = spine(target)
    if head != goal or len(args) != len(subgoals):
        return False
    for child, expected in zip(reversed(args), reversed(subgoals)):
        result = demand(child, expected, fuel, pending)
        if result is not True:
            return result
    return True


def narrow(tests, bound=8):
    def complete(t):
        return all(reduce_sk(((t, x), y))[0] == z for x, y, z in tests)
    return refine([((x, y), z) for x, y, z in tests], bound, complete)


def refine(tests, bound, complete, fuel=32, *, normal=True, arguments_to=None):
    """Refine normal forms or all syntax trees. Copies share a hole name."""
    stats = Counter()
    answers = []

    def fill(t, hole, value):
        if isinstance(t, str):
            return value if t == hole else t
        return tuple(fill(x, hole, value) for x in t)

    def visit(t, holes, minimum):
        if not holes:
            stats["complete"] += 1
            if complete(t):
                answers.append(t)
            return
        stats["partial"] += 1
        needed = None
        pending = {}
        for args, goal in tests:
            call = t
            for arg in args:
                call = call, arg
            r = demand(call, goal, [fuel], pending)
            if r is False:
                stats["cut"] += 1
                return
            if isinstance(r, str) and needed is None:
                needed = r
        # Even if all holes were erased, replay every survivor with the exact
        # tree-size limit. Running out of symbolic fuel never proves failure.
        h = needed or min(holes)
        a, b = h + "0", h + "1"
        branches = [("S", ()), ("K", ())]
        if normal:
            branches.extend([(("S", a), (a,)), (("K", a), (a,)), ((("S", a), b), (a, b))])
        else:
            branches.append(((a, b), (a, b)))
        for value, children in branches:
            # A raw application replaces one hole by two, with no new S/K head.
            cost = minimum + (len(children) if normal else int(bool(children)))
            if cost <= bound:
                visit(fill(t, h, value), (holes - {h}).union(children), cost)

    if arguments_to is None:
        visit("?", {"?"}, 1)
    else:
        # Synthesize a nonempty argument list. Only its leaves count toward bound.
        term, holes = arguments_to, set()
        for count in range(1, bound + 1):
            hole = f"?{count}:"
            term = term, hole
            holes.add(hole)
            visit(term, holes, count)
    return sorted(answers, key=size), stats


def search(order, audit=False):
    tests = constraints(order)
    terms = forms(8)
    cache = {}

    def passes(f, i):
        if (f, i) not in cache:
            x, y, expected = tests[i]
            end = reduce_sk(((f, x), y))[0]
            cache[f, i] = None if end is None else end == expected
        return cache[f, i]

    def run(candidates, sequence):
        survivors = [len(candidates)]
        for i in sequence:
            candidates = [f for f in candidates if passes(f, i)]
            survivors.append(len(candidates))
        return sum(survivors[:-1]), sequence, survivors, candidates

    # Fully test the first 64 terms. Charge the pilot to the chosen strategy.
    orders = list(permutations(range(4)))
    pilot = terms[:64]
    _, sequence, _, _ = min(run(pilot, seq) for seq in orders)
    _, _, counts, answers = run(terms, sequence)
    stats = dict(order=sequence, survivors=counts, calls=len(cache),
                 unknown=sum(v is None for v in cache.values()))
    if audit:
        # Counterfactual costs of all static orders, outside the pilot budget.
        results = [run(terms, seq) for seq in orders]
        assert all(r[3] == answers for r in results)
        stats.update(row_major=results[0][0], best=min(results)[:2],
                     exhaustive=4*len(terms))
        for f in answers:
            replay(order, f)
    return answers, stats


if __name__ == "__main__":
    for (order, old, _), count in zip(examples(), (36, 282, 37), strict=True):
        found, cuts = narrow(constraints(order))
        answers, stats = search(order, audit=True)
        assert len(found) == len(answers) and set(found) == set(answers)
        print("symbolic", cuts)
        assert len(answers) == count and old not in answers
        assert stats["calls"] < stats["row_major"]
        f = answers[0]
        print(list(map(show, order)), stats, "first", show(f), size(f), replay(order, f))
