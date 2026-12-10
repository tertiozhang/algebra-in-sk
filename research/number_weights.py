"""Compare equal-valued SK numerals in complete positive arithmetic readouts."""
from functools import lru_cache
from itertools import product
from analyze import fmt
from natural_numbers import I, NEXT, PLUS, app, numeral
from number_profiles import combine, shortest, splits, stream, weighted
from transfer.terms import size


@lru_cache(maxsize=4096)
def probes(g):
    return sum(g), weighted(g, 2), weighted(g, 3)


def covers(g, h):
    """Sufficient for all complete arithmetic contexts, including nested powers."""
    assert len(g) == len(h)
    if not all(a <= b for a, b in zip(probes(g), probes(h))):
        return False
    suffix = 0
    for a, b in zip(reversed(g), reversed(h)):
        suffix = 4*suffix + b-a
        if suffix < 0:
            return False
    return True


def keep(rows):
    return {g for g in rows if not any(h != g and covers(h, g) for h in rows)}


def incremental(limit):
    # Combine only surviving children. Zero is an absent argument.
    table = {0: (0, {()}), 1: (size(I), {(2,)})}
    for n in range(2, limit+1):
        choices = [(table[i][0]+table[j][0]+(size(op) if op else 0), op, i, j)
                   for op, i, j in splits(n)]
        length = min(c[0] for c in choices)
        rows = {combine(op, a, b) for cost, op, i, j in choices if cost == length
                for a, b in product(table[i][1], table[j][1])}
        table[n] = length, keep(rows)
    del table[0]
    return table


def examples(m, bases):
    x = numeral(m)
    terms = [(NEXT, app(PLUS, x, I)), app(PLUS, x, (NEXT, I))]
    rows = []
    for term in terms:
        g = tuple(stream(term))
        assert len(g) == m+2 and size(term) == 5*m+19
        costs = [sum(g)]
        for b in bases:
            gaps = tuple(stream((term, numeral(b))))
            assert len(gaps) == b**len(g)
            assert sum(gaps) == weighted(g, b) + (5*b-3)*sum(b**i for i in range(len(g)))
            costs.append(sum(gaps))
        rows.append(dict(term=fmt(term).upper(), costs=costs, gaps=g))
    for i, b in enumerate([1, *bases]):
        assert rows[0]["costs"][i] - rows[1]["costs"][i] == (b-1)*(13-3*b**(m-1))
    return rows


def build():
    return examples(3, [2, 3])


def check_power_weights():
    # Compare the index formula with the recursive cost-vector implementation.
    for m, n in product(range(1, 5), repeat=2):
        for rate in (1, 2, 3, 4):
            w = [rate**j for j in range(n**m)]
            left = [0]*m
            right = [0]*n
            for i in range(m):
                stride = n**(m-i-1)
                for k in range(n**i):
                    left[i] += w[k*n*stride]
                    for j in range(n):
                        right[j] += w[(k*n+j)*stride]
            for pos, expected in enumerate(left+right):
                mask = tuple(int(i == pos) for i in range(m+n))
                actual = combine(None, mask[:m], mask[m:])
                assert weighted(actual, rate) == expected


def audit():
    check_power_weights()
    data = shortest(266)
    slim = incremental(266)
    pairs = positives = 0
    missed = []
    for n, (length, rows) in data.items():
        gaps = {g for _, g in rows}
        assert len(gaps) == len(rows)
        assert slim[n] == (length, keep(gaps))
        if n > 256:
            for t, g in rows:
                assert tuple(stream(t)) == g and size(t) == length
        for g, h in product(gaps, repeat=2):
            if g == h:
                continue
            pairs += 1
            a, b, c = probes(g)
            x, y, z = probes(h)
            proof = covers(g, h)
            assert proof == (a <= x and b <= y and c <= z)
            positives += proof
            if a <= x and c <= z and not proof:
                missed.append(n)
        if n in (256, 265, 266):
            retained = sum(len(slim[i][1]) for i in range(1, n+1))
            print(n, "ordered pairs", pairs, "certificates", positives, "kept", retained)
    assert missed == [266, 266]
    assert (pairs, positives) == (5436, 2407)

    # The 266 counterexample compares real winners, even among all shortest terms.
    big = app(numeral(3), numeral(2), numeral(2))
    nine = app(numeral(2), numeral(3))
    p, q = app(PLUS, (NEXT, big), nine), app(PLUS, big, (NEXT, nine))
    length, rows = data[266]
    assert length == 68 and len(rows) == 14
    for b, winner in [(2, q), (3, p)]:
        low = min(weighted(g, b) for _, g in rows)
        assert [t for t, g in rows if weighted(g, b) == low] == [winner]
    assert sum(stream(p)) == sum(stream(q)) == 3145

    # Three probes alone do not suffice outside the shortest-term experiment.
    u, v = examples(2, [2, 3, 4, 5])
    assert all(x <= y for x, y in zip(probes(v["gaps"]), probes(u["gaps"])))
    assert not covers(v["gaps"], u["gaps"])
    assert v["costs"][-1] > u["costs"][-1]


if __name__ == "__main__":
    print("two fives", [row["costs"] for row in build()])
    audit()
