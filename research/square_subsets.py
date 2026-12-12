"""Square subproducts via coprime blocks and exact continuation states."""
from functools import cache
from itertools import combinations_with_replacement, permutations, product
from math import gcd, isqrt, prod

from analyze import fmt
from clock_bit import abstract
from gcd_assignments import rank_mod_two
from consecutive_runs import PAIR
from natural_numbers import B, I, K, NEXT, app, numeral
from number_steps import ZERO
from partitions import reduce_both
from root_lifts import XOR
from sum_boxes import run_number


def positions(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def split(values):
    """Return square roots of absorbed parts and active (base, positions)."""
    roots = [1]*len(values)
    active = []

    def absorb(d, mask):
        for i in positions(mask):
            roots[i] *= d

    def put(d, mask):
        if not mask or d == 1:
            return
        s = isqrt(d)
        if s*s == d:
            absorb(s, mask)
        else:
            active.append((d, mask))

    for i, n in enumerate(values):
        if type(n) is not int or n < 1:
            raise ValueError("Use positive integers")
        put(n, 1 << i)
    while True:
        # A split can leave further overlaps, even among its own children.
        clash = next(((i, j) for i, (a, _) in enumerate(active)
                      for j in range(i) if gcd(a, active[j][0]) > 1), None)
        if clash is None:
            return roots, sorted(active)
        i, j = clash
        a, x = active.pop(i)
        b, y = active.pop(j)
        g = gcd(a, b)
        absorb(g, x & y)
        put(a//g, x)
        put(b//g, y)
        put(g, x ^ y)


def columns(values):
    roots, blocks = split(values)
    cols = [0]*len(values)
    for j, (_, mask) in enumerate(blocks):
        for i in positions(mask):
            cols[i] |= 1 << j
    return roots, blocks, tuple(cols)


def witness(roots, blocks, mask):
    root = prod(roots[i] for i in positions(mask))
    for d, row in blocks:
        q, odd = divmod((row & mask).bit_count(), 2)
        if odd:
            return None
        root *= d**q
    return root


def eliminate(cols):
    # The chosen column indices travel with their parity sums.
    pivots, moves = {}, []
    for i, v in enumerate(cols):
        history = 1 << i
        while v and (j := v.bit_length()-1) in pivots:
            other, which = pivots[j]
            v ^= other
            history ^= which
        if v:
            pivots[v.bit_length()-1] = v, history
        else:
            moves.append(history)
    return moves


def cuts(cols, nonempty):
    """Number of distinct nonempty completion sets after positions in mask."""
    full = (1 << len(cols))-1

    @cache
    def rank(mask):
        return rank_mod_two(cols[i] for i in positions(mask))

    def width(mask):
        a, b = rank(mask), rank(full ^ mask)
        total = 1 << (a+b-rank(full))
        if nonempty:
            total += (a < mask.bit_count()) + (b < (full ^ mask).bit_count()) - 1
        return total
    return width


def profile(cols, nonempty):
    width = cuts(cols, nonempty)
    return [width((1 << k)-1) for k in range(len(cols)+1)]


def order(cols, nonempty):
    # Exact minimax by subsets, breaking ties lexicographically.
    full = (1 << len(cols))-1
    width = cuts(cols, nonempty)

    @cache
    def best(mask):
        if mask == full:
            return width(mask)
        return max(width(mask), min(best(mask | (1 << i)) for i in positions(full ^ mask)))

    peak, mask, steps = best(0), 0, []
    while mask != full:
        i = next(i for i in positions(full ^ mask) if best(mask | (1 << i)) <= peak)
        mask |= 1 << i
        steps.append(i)
    return peak, tuple(steps)


# Boolean true is K, false is the Church numeral zero. Fork skip take flag.
FORK = abstract("uvx", app("x", "v", "u"))


# Process selected occurrences of a block. The action runs on every second hit.
STEP = abstract("fp", ("p", abstract("bx", app(PAIR, app("b", ZERO, K),
                                               app("b", ("f", "x"), "x")))))
PUSH = abstract("fb", app("b", (STEP, "f"), I))


def scan(action, initial, row, choices):
    t = app(PAIR, ZERO, initial)
    for i in positions(row):
        t = app(PUSH, action, choices[i], t)
    return t


def generator(n, moves):
    # The bracket abstraction helper binds one character at a time.
    names = [chr(0x3b1+i) for i in range(len(moves))]
    terms = []
    for i in range(n):
        selected = [x for x, m in zip(names, moves) if m & (1 << i)]
        t = selected[0] if selected else ZERO
        for x in selected[1:]:
            t = app(XOR, t, x)
        terms.append(t)
    return abstract(names+["h"], app("h", *terms))


def diagram(cols, nonempty):
    """Each layer holds the skip/take pointers of exactly the live states."""
    ranks = [rank_mod_two(cols[i:]) for i in range(len(cols)+1)]

    def viable(i, v, used):
        if not used and nonempty and ranks[i] == len(cols)-i:
            return False
        return not v or rank_mod_two((*cols[i:], v)) == ranks[i]

    layer = {(0, False): 0} if viable(0, 0, False) else {}
    graph = []
    for i, col in enumerate(cols):
        edges, following = [], {}
        for v, used in layer:
            links = []
            for take in (False, True):
                w = v ^ (col if take else 0)
                flag = nonempty and (used or take)
                if viable(i+1, w, flag):
                    links.append(following.setdefault((w, flag), len(following)))
                else:
                    links.append(-1)
            edges.append(links)
        graph.append(edges)
        layer = following
    graph.append([[] for _ in layer])
    assert list(map(len, graph)) == profile(cols, nonempty)
    return graph


def recognize(graph):
    # Preserve arity on a dead branch. A bare false would consume later flags.
    dead = ZERO
    layer = [K for _ in graph[-1]]
    for edges in reversed(graph[:-1]):
        terms = []
        for lo, hi in edges:
            u, v = (layer[i] if i >= 0 else dead for i in (lo, hi))
            terms.append((K, u) if lo == hi else app(FORK, u, v))
        layer = terms
        dead = K, dead
    return layer[0] if layer else dead


EXAMPLES = (
    ((6, 10, 14, 15, 21, 35), (0, 3, 5, 1, 2, 4)),
    ((6, 10, 15, 77, 91, 143), (0, 3, 1, 4, 2, 5)),
    ((210, 858, 5005), (0, 1, 2)),
    ((12, 18, 6), (0, 1, 2)),
)


def case(values, other):
    roots, blocks, cols = columns(values)
    moves = eliminate(cols)
    ways = []
    for nonempty in (True, False):
        peak, first = order(cols, nonempty)
        options = []
        for seq in dict.fromkeys((first, other)):
            graph = diagram(tuple(cols[i] for i in seq), nonempty)
            options.append(dict(seq=seq, graph=graph, term=fmt(recognize(graph)).upper()))
        ways.append(dict(nonempty=nonempty, peak=peak, options=options))
    make = generator(len(values), moves)
    return dict(values=values, roots=roots, blocks=blocks, moves=moves, make=fmt(make).upper(), ways=ways)


def build():
    return [case(*example) for example in EXAMPLES]


def exact(values):
    answers = {}
    for mask in range(1 << len(values)):
        value = prod(values[i] for i in positions(mask))
        t = isqrt(value)
        if t*t == value:
            answers[mask] = t
    return answers


def by_suffixes(answers, n, nonempty):
    # Independent definition: group prefixes by sets of accepted continuations.
    counts = []
    for i in range(n+1):
        groups = {}
        for m in answers:
            if m or not nonempty:
                groups.setdefault(m % (1 << i), set()).add(m >> i)
        counts.append(len({frozenset(s) for s in groups.values()}))
    return counts


def audit_root_states(values, answers, nonempty):
    # Change the observable from acceptance to the exact root at the end.
    counts = []
    for i in range(len(values)+1):
        rows = {}
        for mask, root in answers.items():
            if mask or not nonempty:
                prefix = mask % (1 << i)
                rows.setdefault(prefix, set()).add((mask >> i, root))
        reports = {frozenset(row) for row in rows.values()}
        products = {(prod(values[j] for j in positions(m)), nonempty and not m)
                    for m in rows}
        assert len(reports) == len(products)
        counts.append(len(reports))
    return counts


def audit():
    lists = checks = 0
    for n in range(5):
        for values in combinations_with_replacement(range(1, 19), n):
            lists += 1
            roots, blocks, cols = columns(values)
            for j, (d, _) in enumerate(blocks):
                assert isqrt(d)**2 < d and all(gcd(d, e) == 1 for e, _ in blocks[:j])
            for i, value in enumerate(values):
                assert value == roots[i]**2 * prod(blocks[j][0] for j in positions(cols[i]))
            answers = exact(values)
            for m in range(1 << n):
                assert witness(roots, blocks, m) == answers.get(m)
                checks += 1
            generated = {0}
            for move in eliminate(cols):
                generated |= {v ^ move for v in generated}
            assert generated == answers.keys()
            assert len(generated) == 1 << (n-rank_mod_two(cols))
            for ne in (False, True):
                assert profile(cols, ne) == by_suffixes(answers, n, ne)
                audit_root_states(values, answers, ne)
    print("integer lists and subset products", lists, checks)
    for invalid in [(0,), (1, -1), (2.5,)]:
        try:
            columns(invalid)
        except ValueError:
            continue
        raise AssertionError(invalid)


def audit_orders():
    total = 0
    for values, _ in EXAMPLES:
        n = len(values)
        cols = columns(values)[2]
        best = {}
        for seq in permutations(range(n)):
            answers = exact(tuple(values[i] for i in seq))
            for ne in (False, True):
                direct = by_suffixes(answers, n, ne)
                assert direct == profile(tuple(cols[i] for i in seq), ne)
                trial = (max(direct), seq)
                best[ne] = min(best.get(ne, trial), trial)
                total += 1
        for ne, result in best.items():
            assert order(cols, ne) == result
        print(values, "moves", eliminate(cols), "optimal orders", best)
    print("order and empty-set conventions", total)


def audit_large():
    # Primes for constructing a known test family only. The solver gets products.
    labels = [p for p in range(2, 282) if all(p % d for d in range(2, isqrt(p)+1))]
    assert len(labels) == 60
    values = []
    for j in range(0, 60, 3):
        a, b, c = labels[j:j+3]
        values.extend((a*b, a*c, b*c))
    cols = columns(values)[2]
    mixed = cols[::3] + cols[1::3] + cols[2::3]
    assert len(eliminate(cols)) == 20
    small = values[:9]
    numeric = audit_root_states(small, exact(small), True)
    boolean = profile(cols[:9], True)
    assert (numeric[6], boolean[6]) == (4, 2)
    print("three triples, exact roots vs acceptance", numeric, boolean)
    for ne in (False, True):
        grouped = max(map(len, diagram(cols, ne)))
        interleaved = max(profile(mixed, ne))
        assert (grouped, interleaved) == (2+ne, 2**20-ne)
        print("nonempty", ne, "grouped and interleaved live widths", grouped, interleaved)


def flags(mask, n):
    return [K if mask >> i & 1 else ZERO for i in range(n)]


def audit_pairs():
    costs = []

    def number(term):
        value, steps = run_number(term)
        costs.append(steps)
        return value

    for values in ((6, 10, 15), (12, 18, 6), (2, 2, 2, 2), (210, 858, 5005)):
        roots, blocks, _ = columns(values)
        answers = exact(values)
        for m in range(1 << len(values)):
            choices = flags(m, len(values))
            result = I
            ok = True
            for choice, r in zip(choices, roots):
                if r > 1:
                    result = app(B, app(choice, numeral(r), I), result)
            for d, row in blocks:
                counter = scan(NEXT, ZERO, row, choices)
                odd, steps = reduce_both(app(counter, K, "yes", "no"))
                costs.append(steps)
                q, remainder = divmod((m & row).bit_count(), 2)
                assert odd == ("yes" if remainder else "no")
                assert number((counter, ZERO)) == q
                ok &= odd == "no"
                power = (scan((B, numeral(d)), I, row, choices), ZERO)
                assert number(power) == d**q
                result = app(B, power, result)
            assert ok == (m in answers)
            # Small roots only. Leave 30030 in factored form.
            if ok and answers[m] < 100:
                assert number(result) == answers[m]
    print("paired action observations and peak contractions", len(costs), max(costs))


def audit_sk():
    costs = []

    def read(t):
        value, steps = reduce_both(app(t, "yes", "no"))
        costs.append(steps)
        assert value in ("yes", "no")
        return value == "yes"

    for values, other in EXAMPLES + (((), ()), ((2, 3), (0, 1)), ((1, 1, 2, 2), (2, 0, 1, 3))):
        n = len(values)
        cols = columns(values)[2]
        answers = exact(values)
        moves = eliminate(cols)
        make = generator(n, moves)
        assert set(fmt(make)) <= set("sk ()")
        selectors = [abstract("abcdef"[:n], x) for x in "abcdef"[:n]]
        found = set()
        for mask in range(1 << len(moves)):
            generated = app(make, *flags(mask, len(moves)))
            selection = sum(read((generated, t)) << i for i, t in enumerate(selectors))
            assert selection not in found
            found.add(selection)
        assert found == answers.keys()

        for ne in (True, False):
            for seq in dict.fromkeys((order(cols, ne)[1], other)):
                graph = diagram(tuple(cols[i] for i in seq), ne)
                term = recognize(graph)
                assert set(fmt(term)) <= set("sk ()")
                for mask in range(1 << n):
                    choices = flags(mask, n)
                    assert read(app(term, *(choices[i] for i in seq))) == (
                        mask in answers and (bool(mask) or not ne))
    print("dual SK observations and peak contractions", len(costs), max(costs))


if __name__ == "__main__":
    audit()
    audit_orders()
    audit_large()
    audit_sk()
    audit_pairs()
