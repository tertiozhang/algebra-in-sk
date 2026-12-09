"""Generate small carriers by closure, then solve the group laws in pure SK."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product

from analyze import next_sk, parse
from check_synthesis import upper
from transfer.terms import forms, show, size, step


@lru_cache(maxsize=32768)
def leaves(t):
    return 1 if isinstance(t, str) else leaves(t[0]) + leaves(t[1])


def reduce_sk(t, replay=False):
    """A failed budget is unknown. Peak counts leaves in the whole unshared tree."""
    peak = 0
    for n in range(33):
        peak = max(peak, leaves(t))
        if peak > 128:
            break
        v = step(t)
        if replay:
            assert next(next_sk(lower(t)), None) == lower(v)
        if v is None:
            return t, n, peak
        t = v
    return None, None, None


def lower(t):
    if t is None:
        return None
    return t.lower() if isinstance(t, str) else tuple(map(lower, t))


def closure(seed, mul, domain):
    points = [seed]
    # At stage i, add the new row and column, including the diagonal.
    for i, x in enumerate(points):
        for y in points[:i+1]:
            for a, b in ([(x, y)] if x == y else [(x, y), (y, x)]):
                z = mul(a, b)
                if z not in domain:
                    return ()
                if z not in points:
                    if len(points) == 3:
                        return ()
                    points.append(z)
    return tuple(sorted(points, key=show))


def identities(points, mul):
    for e in points:
        if all(mul(e, x) == mul(x, e) == x for x in points):
            if all(mul(mul(x, y), z) == mul(x, mul(y, z))
                   for x, y, z in product(points, repeat=3)):
                yield e


def signature(points, e, mul, inv):
    """Canonical table and inverse under all renamings fixing the identity first."""
    def code(order):
        return (tuple(order.index(mul(x, y)) for x, y in product(order, repeat=2)),
                tuple(order.index(inv[x]) for x in order))
    return min(code((e,) + tail) for tail in permutations(x for x in points if x != e))


def search():
    elements, binary, unary = forms(4), forms(8), forms(3)
    domain = set(elements)
    stats = Counter(seeds=len(elements)*len(binary))
    answers = []
    for f in binary:
        table = {}

        def mul(x, y):
            if (x, y) not in table:
                end, _, _ = reduce_sk(((f, x), y))
                table[x, y] = end
                stats["products"] += 1
                stats["unknown"] += end is None
            return table[x, y]

        # Every nonidentity element generates a group of order two or three.
        seen = set()
        for seed in elements:
            points = closure(seed, mul, domain)
            if len(points) < 2 or points in seen:
                continue
            seen.add(points)
            stats["closed"] += 1
            for e in identities(points, mul):
                stats["monoids"] += 1
                for g in unary:
                    inv = {x: reduce_sk((g, x))[0] for x in points}
                    if all(inv[x] in points and mul(inv[x], x) == mul(x, inv[x]) == e
                           for x in points):
                        order = (e,) + tuple(x for x in points if x != e)
                        answers.append((order, f, g, signature(points, e, mul, inv)))
    return answers, stats


def measure(order, f, g):
    """Independently replay every selected cell, including the unary operation."""
    runs = [reduce_sk(((f, x), y), True) for x, y in product(order, repeat=2)]
    inverses = [reduce_sk((g, x), True) for x in order]
    table = dict(zip(product(order, repeat=2), (r[0] for r in runs)))
    inv = dict(zip(order, (r[0] for r in inverses)))
    assert set(table.values()) <= set(order) and set(inv.values()) <= set(order)
    assert order[0] in identities(order, lambda x, y: table[x, y])
    assert all(table[inv[x], x] == table[x, inv[x]] == order[0] for x in order)
    return (tuple(size(x) for x in (*order, f, g)), tuple(r[1] for r in runs),
            tuple(r[1] for r in inverses), max(r[2] for r in runs + inverses))


def examples():
    """Three saved search results for fast atlas replay. Never used by search()."""
    for row in (
        ("((SK)K)", "(K((SK)K))", "((S((S(KS))S))(KK))"),
        ("(K((SK)K))", "((SK)K)", "((S((SK)K))((SS)(KK)))"),
        ("((SK)(SK))", "(SK)", "((S((S(S(KS)))(KK)))K)"),
    ):
        e, a, f, g = (upper(parse(s.lower())) for s in (*row, "((SK)K)"))
        yield (e, a), f, g


def partitions(n):
    """Restricted growth strings give one labeling per equivalence relation."""
    if not n:
        yield ()
        return
    for part in partitions(n - 1):
        for label in range(max(part, default=-1) + 2):
            yield part + (label,)


def group_quotients(points, f, g):
    def cell(t):
        return points.index(reduce_sk(t, True)[0])

    ids = range(len(points))
    mul = {(x, y): cell(((f, points[x]), points[y])) for x, y in product(ids, repeat=2)}
    inv = {x: cell((g, points[x])) for x in ids}
    for p in partitions(len(points)):
        q = set(p)
        if len(q) == 1:
            continue
        table = {(p[x], p[y]): p[z] for (x, y), z in mul.items()}
        inverse = {p[x]: p[z] for x, z in inv.items()}
        if any(table[p[x], p[y]] != p[z] for (x, y), z in mul.items()):
            continue
        if any(inverse[p[x]] != p[z] for x, z in inv.items()):
            continue
        for e in identities(q, lambda x, y: table[x, y]):
            if all(table[inverse[x], x] == table[x, inverse[x]] == e for x in q):
                yield p


if __name__ == "__main__":
    answers, stats = search()
    print(stats)
    carriers = {frozenset(a[0]) for a in answers}
    classes = Counter(a[3] for a in answers)
    assert (len(answers), len(carriers), len({a[1] for a in answers})) == (62, 3, 14)
    assert classes == {((0, 1, 1, 0), (0, 1)): 62}
    print("solutions", len(answers), "carriers", len(carriers), "classes", classes)
    costs = {a[:3]: measure(*a[:3]) for a in answers}
    for order, f, g in examples():
        print(*(show(x) for x in (*order, f, g)), costs[order, f, g])
    # Pool all carriers for the first binary and inverse terms, retaining syntax.
    _, f, g = next(examples())
    pool = sorted({x for order, op, inv, _ in answers if (op, inv) == (f, g)
                   for x in order}, key=show)
    quotients = list(group_quotients(pool, f, g))
    print("pool", list(map(show, pool)), "group quotients", quotients)
    assert len(list(partitions(4))) == 15 and quotients == [(0, 0, 1, 1)]
