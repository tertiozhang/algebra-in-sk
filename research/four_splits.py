"""Exact feasibility of four labeled splits from the total, singles and pairs."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, product

from analyze import fmt
from clock_bit import abstract, app, leaves
from lamp_matching import CONS, NO, YES, row
from split_overlaps import COUNT, deck, menus, query, read

V = tuple(range(16))
QUESTIONS = [()] + menus(4, 2)
H = (4,) + (2,)*4 + (1,)*6
FIVE = (1, 2, 4, 8, 15)
SEVEN = tuple(i for i in V if i and i.bit_count() % 2 == 0)
FLIP = abstract("vxi", app(("v", "i"), app(("x", "i"), NO, YES), ("x", "i")))
CHANGE = abstract("vl", app("l", abstract("xt", app(CONS, app(FLIP, "v", "x"), "t")), NO))


def word(v):
    return format(v, "04b")[::-1]


def point(v):
    return (1,) + tuple(v >> i & 1 for i in range(4))


def column(v):
    return tuple(int(all(v >> i & 1 for i in q)) for q in QUESTIONS)


COL = tuple(map(column, V))


def profile(weights):
    return tuple(sum(w*c for w, c in zip(weights, col, strict=True)) for col in zip(*COL))


def bag(items):
    counts = Counter(items)
    return tuple(counts[v] for v in V)


def affine(v, a):
    return (-1)**v.bit_count() * sum(x*y for x, y in zip(point(v), a, strict=True))


def minor(m, i, j):
    return tuple(r[:j]+r[j+1:] for k, r in enumerate(m) if i != k)


@cache
def det(m):
    if not m:
        return 1
    return sum((-1)**j * x * det(minor(m, 0, j)) for j, x in enumerate(m[0]) if x)


@cache
def charts():
    out = []
    for zeros in combinations(V, 5):
        m = tuple(point(v) for v in zeros)
        d = det(m)
        if d:
            adj = tuple(tuple((-1)**(i+j)*det(minor(m, j, i)) for j in range(5))
                        for i in range(5))
            out.append((zeros, d, adj))
    return out


def baseline(data):
    if len(data) != 11 or any(type(n) is not int or n < 0 for n in data):
        raise ValueError("expected eleven nonnegative integer counts")
    b = [0]*16
    for q, n in reversed(list(zip(QUESTIONS, data))):
        v = sum(1 << i for i in q)
        b[v] = n - sum(b[u] for u in V if u & v == v)
    return b


def vertex(data):
    b = baseline(data)
    for zeros, d, adj in charts():
        rhs = [(-1)**(v.bit_count()+1)*b[v] for v in zeros]
        a = [sum(x*y for x, y in zip(r, rhs)) for r in adj]
        nums = []
        for v in V:
            w = (b[v]*d + affine(v, a)) * (1 if d > 0 else -1)
            if w < 0:
                break
            nums.append(w)
        else:
            return nums, abs(d)
    return None


def repair(nums, d):
    whole = [w//d for w in nums]
    rem = profile([w % d for w in nums])
    if not any(rem):
        return tuple(whole)
    if rem == tuple(d*x for x in H):
        if not any(whole):
            return None
        v = next(i for i, n in enumerate(whole) if n)
        whole[v] -= 1
        patch = FIVE
    else:
        v = next(i for i in V if rem == tuple(d*(2*x-y) for x, y in zip(H, COL[i])))
        patch = SEVEN
    for x in patch:
        whole[x ^ v] += 1
    return tuple(whole)


def solve(data):
    result = vertex(data)
    if result is None:
        return "infeasible", None
    weights = repair(*result)
    if weights is None:
        assert tuple(data) == H
        return "fractional only", None
    assert min(weights) >= 0 and profile(weights) == tuple(data)
    return "whole", weights


def terms():
    def sk(t):
        return fmt(t).upper()
    return dict(change=sk(CHANGE), reader=sk(COUNT), seeds=[sk(row(point(i)[1:])) for i in V],
                templates=[sk(deck(map(word, patch))) for patch in (FIVE, SEVEN)],
                questions=[sk(query(4, q)) for q in QUESTIONS])


def verify():
    census = Counter(abs(d) for _, d, _ in charts())
    assert census == {1:2672, 2:320, 3:16}
    checked = 0
    for zeros, D, _ in charts():
        d = abs(D)
        if d == 1:
            continue
        for a in product(range(d), repeat=5):
            if not any(a) or any(affine(v, a) % d for v in zeros):
                continue
            nums = [affine(v, a) % d for v in V]
            rem = profile(nums)
            assert not any(x % d for x in rem)
            v = repair(nums, d)
            if v is None:
                assert rem == tuple(d*x for x in H)
            else:
                assert tuple(x*d for x in profile(v)) == rem
            checked += 1
    assert checked == 352
    print("independent zero sets", census, "nonzero residues", checked)
    assert solve(H)[0] == "fractional only"
    assert solve((3,)+(1,)*4+(0,)*6)[0] == "infeasible"
    assert all(profile(bag(xs)) != H for xs in combinations_with_replacement(V, 4))
    peak = 0
    # Complement each split to include block zero. Anchor the first two
    # distinct partners as 1 and 2 by renaming blocks. Nine cases remain.
    for c, d in product((1, 2, 3), repeat=2):
        partners = (1, 2, c, d)
        words = tuple("".join("1" if block in (0, t) else "0" for t in partners)
                      for block in range(4))
        observed = []
        for q in combinations(range(4), 2):
            n, cost = read(deck(words), 4, q)
            observed.append(n)
            peak = max(peak, cost)
        assert 2 in observed
    for v in V:
        for patch in (FIVE, SEVEN):
            target = tuple(x+y if patch == FIVE else 2*x-y for x,y in zip(H, COL[v]))
            assert solve(target)[0] == "whole"
            assert profile(bag(i ^ v for i in patch)) == target
            cards = app(CHANGE, row(point(v)[1:]), deck(map(word, patch)))
            for q, expected in zip(QUESTIONS, target):
                n, cost = read(cards, 4, q)
                assert n == expected
                peak = max(peak, cost)
    print("SK leaves", leaves(CHANGE), "templates", 32, "readings", 352+54, "peak", peak)


if __name__ == "__main__":
    verify()
