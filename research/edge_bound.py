"""Edge budget for the coefficient of the full LCM of prime pairs."""
from functools import lru_cache
from itertools import combinations
from math import prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import app
from overlap_weight import merged
from sk_engine import reduce_both
from stream_integers import ADD, MUL, NEG, encode

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23)
SLOTS = "abcdefghi"
HOME = abstract(SLOTS, "a")
UP = abstract("u"+SLOTS, app("u", *(SLOTS[1:]+SLOTS[:1])))
DOWN = abstract("u"+SLOTS, app("u", *(SLOTS[-1:]+SLOTS[:-1])))
READ = abstract("w", app("w", UP, DOWN, HOME, *SLOTS))  # open output names
ZERO, ONE = encode(""), encode("P")


def graph(n, edges):
    rows = [0]*n
    for i, j in edges:
        assert i != j and not rows[i] >> j & 1
        rows[i] |= 1 << j
        rows[j] |= 1 << i
    return tuple(rows)


def components(rows, mask):
    while mask:
        part = mask & -mask
        todo = part
        while todo:
            x = todo & -todo
            todo ^= x
            new = rows[x.bit_length()-1] & mask & ~part
            part |= new
            todo |= new
        yield part
        mask ^= part


def evaluate(rows, zero, one, neg, sub, mul):
    """One structural recurrence interpreted either in integers or in SK."""
    @lru_cache(None)
    def visit(mask):
        if not mask:
            return one
        active = [(r & mask, i) for i, r in enumerate(rows) if mask >> i & 1]
        if any(not neighbours for neighbours, _ in active):
            return zero
        part = next(components(rows, mask))
        if part != mask:
            return mul(visit(part), visit(mask ^ part))
        for neighbours, _ in active:
            if neighbours.bit_count() == 1:
                w = neighbours.bit_length()-1
                return neg(visit(mask & ~(neighbours | rows[w])))
        neighbours, i = max(active, key=lambda it: it[0].bit_count())
        rest = mask ^ (1 << i)
        return sub(visit(rest), visit(rest & ~neighbours))

    value = visit((1 << len(rows))-1)
    return neg(value) if len(rows) % 2 == 0 else value


def coefficient(rows):
    return evaluate(rows, 0, 1, lambda a: -a, lambda a, b: a-b, lambda a, b: a*b)


def compile_sk(rows):
    return evaluate(rows, ZERO, ONE, lambda a: (NEG, a),
                    lambda a, b: app(ADD, a, (NEG, b)), lambda a, b: app(MUL, a, b))


def extremal(rows):
    kinds = []
    for mask in components(rows, (1 << len(rows))-1):
        v = mask.bit_count()
        e = sum(r.bit_count() for i, r in enumerate(rows) if mask >> i & 1)//2
        if (v, e) != (3, 3):
            kinds.append((v, e))
    return sorted(kinds) in ([], [(2, 1)], [(2, 1), (2, 1)], [(3, 2)], [(4, 5)])


def independent(rows):
    counts = [0]*(len(rows)+1)
    for mask in range(1 << len(rows)):
        if all(not (mask >> i & 1 and r & mask) for i, r in enumerate(rows)):
            counts[mask.bit_count()] += 1
    return counts


def clique(start, size):
    return list(combinations(range(start, start+size), 2))


def path(n):
    return [(i, i+1) for i in range(n-1)]


TRIANGLES = clique(0, 3) + clique(3, 3)
CASES = [
    ("Two triangles", 6, TRIANGLES),
    ("Complete graph on four primes", 4, clique(0, 4)),
    ("Six-cycle", 6, path(6)+[(5, 0)]),
    ("Six-edge star", 7, [(0, i) for i in range(1, 7)]),
    ("Six-edge path", 7, path(7)),
    ("Two triangles with a bridge", 6, TRIANGLES+[(2, 3)]),
    ("Diamond", 4, clique(0, 4)[:-1]),
]


def terms():
    cases = [dict(name=name, primes=PRIMES[:n], edges=edges,
                  program=fmt(compile_sk(graph(n, edges))).upper())
             for name, n, edges in CASES]
    return dict(cases=cases, up=fmt(UP).upper(), down=fmt(DOWN).upper(),
                home=fmt(HOME).upper())


def verify():
    count = hits = 0
    for n in range(1, 7):
        pairs = clique(0, n)
        for mask in range(1 << len(pairs)):
            rows = graph(n, [e for j, e in enumerate(pairs) if mask >> j & 1])
            c = coefficient(rows)
            poly = independent(rows)
            assert c == sum((-1)**(n+1+i)*a for i, a in enumerate(poly))
            bound = 2**(mask.bit_count()//3)
            assert (abs(c) == bound) == extremal(rows)
            assert abs(c) == bound or 4*abs(c) <= 3*bound
            count += 1
            hits += abs(c) == bound
    print("labelled graphs", count, "extremizers", hits)
    for k in range(2, 10):
        for r in range(3):
            for initial in (TRIANGLES, clique(0, 4)):
                n = 6 if initial == TRIANGLES else 4
                edges = initial.copy()
                for _ in range(k-2):
                    edges.extend(clique(n, 3))
                    n += 3
                for _ in range(r):
                    edges.append((n, n+1))
                    n += 2
                assert len(edges) == 3*k+r
                assert abs(coefficient(graph(n, edges))) == (4 if initial == TRIANGLES else 3)*2**(k-2)
    for name, n, edges in CASES:
        rows = graph(n, edges)
        c = coefficient(rows)
        rules = [PRIMES[i]*PRIMES[j] for i, j in edges]
        assert merged(rules).get(prod(PRIMES[:n]), 0) == c
        assert 2**(len(edges)//3) <= 4
        program = compile_sk(rows)
        out, steps = reduce_both((READ, program), 50000)
        assert out == SLOTS[c % 9]
        print(name, c, steps, independent(rows))


if __name__ == "__main__":
    verify()
