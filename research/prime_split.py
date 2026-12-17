"""Budgeted divisor queries for all seven squarefree prime groups."""
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement, product

from analyze import fmt
from clock_bit import abstract, leaves
from common_primes import ORDER, oracle, profile
from divisor_levels import SUB
from natural_numbers import PLUS, app, numeral
from partitions import number, reduce_both
from prime_readings import factors
from prime_scan import EXAMPLES, SHOW, WEIGHTS, answer, tags


@cache
def equations(w):
    """One exact linear measurement for each prime appearing in a marker."""
    rows = [dict(factors(x)) for x in tags(w)]
    return {p: tuple(row.get(p, 0) for row in rows) for p in sorted(set().union(*rows))}


def inverse(plan):
    """Row reduction with exact fractions, keeping a decoding recipe."""
    rows = [row for w in plan for row in equations(w).values()]
    if len(rows) < 7:
        return None
    matrix = [list(map(Fraction, row)) + [int(i == j) for j in range(len(rows))]
              for i, row in enumerate(rows)]
    for i in range(7):
        k = next((j for j in range(i, len(rows)) if matrix[j][i]), None)
        if k is None:
            return None
        matrix[i], matrix[k] = matrix[k], matrix[i]
        pivot = matrix[i][i]
        matrix[i] = [x/pivot for x in matrix[i]]
        for j, row in enumerate(matrix):
            if j != i and row[i]:
                matrix[j] = [a-row[i]*b for a, b in zip(row, matrix[i])]
    return tuple(tuple(row[7:]) for row in matrix[:7])


def questions(total):
    return ((a, b, total-a-b) for a in range(total+1) for b in range(total-a+1))


def search(sizes):
    """The proof gives a sharp lower bound on each budget. Find witnesses."""
    for plan in product(*(questions(s) for s in sizes)):
        if tuple(sorted(plan[0])) != plan[0]:
            continue
        if any(a >= b for a, b in zip(plan, plan[1:]) if sum(a) == sum(b)):
            continue
        if sum(len(equations(w)) for w in plan) < 7:
            continue
        recipe = inverse(plan)
        if recipe and all(x.denominator == 1 for row in recipe for x in row):
            yield sum(abs(x) for row in recipe for x in row), plan


SIZES = ((5, 6), (2, 2, 4), (1, 2, 2, 3))


@cache
def plans():
    return ((WEIGHTS,),) + tuple(min(search(sizes))[1] for sizes in SIZES)


def add_terms(terms):
    if not terms:
        return numeral(0)
    result = terms[-1]
    for t in reversed(terms[:-1]):
        result = app(PLUS, t, result)
    return result


@cache
def compile_plan(plan):
    """Emit closed questions and an SK function of their answers, then a reader."""
    asks = tuple(abstract("d", app("d", *map(numeral, w))) for w in plan)
    names = "nabc"[:len(plan)]
    orders = [app(ORDER, numeral(p), name)
              for name, w in zip(names, plan, strict=True) for p in equations(w)]
    outputs = []
    for row in inverse(plan):
        assert all(c.denominator == 1 for c in row)
        pos = add_terms([t for t, c in zip(orders, row) for _ in range(int(c))])
        neg = [t for t, c in zip(orders, row) for _ in range(-int(c))]
        outputs.append(app(SUB, pos, add_terms(neg)) if neg else pos)
    return asks, abstract(names+"h", app("h", *outputs))


def program(plan, d):
    asks, decoder = compile_plan(plan)
    return app(decoder, *((q, d) for q in asks), app(SHOW, "emit", "f", "x"))


def replay(term):
    out, steps = reduce_both(term, 2_500_000)
    counts = []
    for _ in range(7):
        out, arg = out
        counts.append(number(arg))
    assert out == "emit"
    return tuple(reversed(counts)), steps


def peak_leaves(term, expected_steps):
    """Expanded tree, including readout symbols. Replay leftmost outermost."""
    def sized(t):
        if isinstance(t, str):
            return t, 1
        a, b = map(sized, t)
        return (a, b), a[1]+b[1]

    work = [sized(term)]
    peak = size = work[0][1]
    steps = 0
    while work:
        head, _ = work.pop()
        args = []
        while True:
            while isinstance(head, tuple):
                (head, _), arg = head
                args.append(arg)
            if head == "k" and len(args) >= 2:
                head, _ = args.pop()
                size -= 1 + args.pop()[1]
            elif head == "s" and len(args) >= 3:
                (head, _), y, z = args.pop(), args.pop(), args.pop()
                args.extend((((y, z), y[1]+z[1]), z))
                size += z[1]-1
                peak = max(peak, size)
            else:
                # The head is now inert. Its arguments still need normalizing.
                work.extend(args)
                break
            steps += 1
            assert steps <= expected_steps
    assert steps == expected_steps
    return peak, size


def targets(rows):
    ids = [sum(v << j for j, v in enumerate(row)) for row in rows]
    return tuple(ids.count(i) for i in range(1, 8))


def example(p, xs):
    rows = profile(xs)
    term = program(p, oracle(rows))
    counts, steps = replay(term)
    assert counts == targets(rows)
    peak, final = peak_leaves(term, steps)
    assert final == 1+7+sum(counts)
    return dict(answers=[answer(rows, w) for w in p], steps=steps, peak=peak)


def build():
    # Exact textual abbreviations only. Expand to S and K before parsing.
    macros = {name: fmt(t).upper() for name, t in (("O", ORDER), ("D", SUB), ("A", PLUS))}
    data = []
    for p in plans():
        asks, decoder = compile_plan(p)
        text = fmt(decoder).upper()
        for name, body in macros.items():
            text = text.replace(body, name)
        data.append(dict(weights=p, asks=[fmt(q).upper() for q in asks], decoder=text,
                         costs=[example(p, xs) for xs in EXAMPLES]))
    return dict(macros=macros, plans=data)


def audit():
    from prime_scan import ASK, SCAN, shortest

    assert shortest(3) == (22, [WEIGHTS])
    assert compile_plan(plans()[0]) == ((ASK,), SCAN)
    # Test every ordered 4+6 pair without symmetry pruning or integral filters.
    for u, v in product(questions(4), questions(6)):
        assert inverse((u, v)) is None
    assert [tuple(map(sum, p)) for p in plans()] == [(22,), *SIZES]
    for p in plans():
        rows = [v for w in p for v in equations(w).values()]
        for i, recipe in enumerate(inverse(p)):
            assert all(x.denominator == 1 for x in recipe)
            for j in range(7):
                assert sum(a*r[j] for a, r in zip(recipe, rows, strict=True)) == int(i == j)
    # Small direct size checks, one S duplication and one K erasure.
    assert peak_leaves(app("s", "f", "g", ("x", "y")), 1) == (6, 6)
    assert peak_leaves(app("k", "x", ("y", "z")), 1) == (4, 1)
    for p, data in zip(plans(), build()["plans"], strict=True):
        print(p, "decoder leaves:", leaves(compile_plan(p)[1]))
        for xs, result in zip(EXAMPLES, data["costs"], strict=True):
            print(xs, result["answers"], result["steps"], result["peak"])


def survey():
    """Optional larger replay. Do not rank an unresolved case as a loss."""
    from sk_engine import BudgetExhausted

    wins = [0]*4
    totals = [0]*4
    maxima = [0]*4
    ties = unknown = completed = 0
    peak_wins = [0]*4
    faster = larger = 0
    for size in range(4):
        for ids in combinations_with_replacement(range(1, 8), size):
            rows = sorted(tuple(i >> j & 1 for j in range(3)) for i in ids)
            d = oracle(rows)
            costs, peaks = [], []
            for p in plans():
                try:
                    term = program(p, d)
                    counts, steps = replay(term)
                except BudgetExhausted:
                    unknown += 1
                    break
                assert counts == targets(rows)
                costs.append(steps)
                peaks.append(peak_leaves(term, steps)[0])
            else:
                completed += 1
                if peaks.count(min(peaks)) == 1:
                    peak_wins[peaks.index(min(peaks))] += 1
                if costs[2] < costs[0]:
                    faster += 1
                    larger += int(peaks[2] > peaks[0])
                if costs.count(min(costs)) > 1:
                    ties += 1
                else:
                    wins[costs.index(min(costs))] += 1
                for i, cost in enumerate(costs):
                    totals[i] += cost
                    maxima[i] = max(maxima[i], cost)
    print("Complete, tied, unknown profiles:", completed, ties, unknown)
    print("Wins, total steps, worst steps:", wins, totals, maxima)
    print("Unique smallest peak, three faster than one, of these larger peak:",
          peak_wins, faster, larger)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--survey", action="store_true", help="also compare 120 prime profiles")
    args = parser.parse_args()
    audit()
    if args.survey:
        survey()
