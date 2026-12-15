"""Interpolate ordinary SK normalizing paths. Positions are strings of 0/1."""
from itertools import product

from analyze import fmt, next_sk
from clock_bit import leaves, reduce_one
from natural_numbers import I, K, NEXT, S, app, layers, numeral
from sk_engine import BudgetExhausted, reduce_both

# A closed continuation numeral. J is syntax, not a new rewrite rule.
FLIP = app(S, (K, (S, I)), K)
ONE = app(S, (K, FLIP), NEXT)
D = app(S, S, K)


def join(u, v):
    return app(S, u, (K, v))


def encode(n):
    assert n >= 1
    t = ONE
    for bit in bin(n)[3:]:
        t = D, t
        if bit == "1":
            t = join(t, ONE)
    return t


def at(t, path):
    for side in path:
        t = t[int(side)]
    return t


def rule(t):
    if not isinstance(t, tuple) or not isinstance(t[0], tuple):
        return None
    h = t[0][0]
    if h == K:
        return K
    if isinstance(h, tuple) and h[0] == S:
        return S
    return None


def fire(t, path):
    a, z = t
    if path:
        if path[0] == "0":
            return fire(a, path[1:]), z
        return a, fire(z, path[1:])
    op = rule(t)
    assert op
    if op == K:
        return a[1]
    return (a[0][1], z), (a[1], z)


def positions(t, path=""):
    if isinstance(t, tuple):
        if rule(t):
            yield path
        yield from positions(t[0], path+"0")
        yield from positions(t[1], path+"1")


def walk(t, path):
    yield t
    for p in path:
        t = fire(t, p)
        yield t


def strategy(t, inside, budget=500000):
    path = []
    while True:
        p = next(reversed(list(positions(t))), None) if inside else next(positions(t), None)
        if p is None:
            return tuple(path), t
        if len(path) == budget:
            raise BudgetExhausted(budget)
        after = fire(t, p)
        if inside:
            assert after == reduce_one(t)
        path.append(p)
        t = after


# Locations of the arguments in the left and right sides of each rule.
ROUTES = {K: {"01": ("",), "1": ()},
          S: {"001": ("00",), "01": ("10",), "1": ("01", "11")}}


def residual(t, p, q):
    """Where does the redex at q go when we fire p?"""
    if p == q:
        return ()
    if not q.startswith(p):
        return (q,)
    tail = q[len(p):]
    for arg, images in ROUTES[rule(at(t, p))].items():
        if tail.startswith(arg):
            return tuple(p + loc + tail[len(arg):] for loc in images)
    raise AssertionError("overlapping left sides")


def promote(t, path, q):
    """Move q to the front. Each yield is a full alternative for path."""
    terms = list(walk(t, path))
    marks = [(q,)]
    for u, p in zip(terms, path):
        marks.append(tuple(s for r in marks[-1] for s in residual(u, p, r)))
    assert not marks[-1]  # the endpoint is normal
    tail = ()
    for i in reversed(range(len(path))):
        u, p, row = terms[i], path[i], marks[i]
        if p in row:
            # The original step already fires this mark. Reorder disjoint steps.
            tail = row + tail[len(marks[i+1]):]
            continue
        # If a mark contains p, move it last. All earlier moves leave p in place.
        order = sorted(row, key=p.startswith)
        groups = [residual(u, p, r) for r in order]
        suffix = tail[len(marks[i+1]):]
        pending = tuple(s for group in groups for s in group)
        rest = (p,)
        for j, r in enumerate(order):
            pending = pending[len(groups[j]):]
            rest = residual(u, r, p)
            yield path[:i] + tuple(order[:j+1]) + rest + pending + suffix
        tail = row + rest + suffix
    assert tail[0] == q
    yield tail


def bridge(t, a, b):
    """Connect two supplied normalizing paths, changing length by at most one."""
    yield a
    for i, q in enumerate(b):
        if a[0] != q:
            for step in promote(t, a, q):
                yield b[:i] + step
            a = step
        assert a[0] == q
        a = a[1:]
        t = fire(t, q)
    assert not a
    yield b


def routes(t, a, b):
    goal = list(walk(t, a))[-1]
    assert next(positions(goal), None) is None
    out, prev = {}, len(a)
    for path in bridge(t, a, b):
        assert abs(len(path)-prev) <= 1
        replay = list(walk(t, path))
        assert replay[-1] == goal
        assert all(v in next_sk(u) for u, v in zip(replay, replay[1:]))
        prev = len(path)
        out.setdefault(prev, path)
    assert set(range(min(len(a), len(b)), max(len(a), len(b))+1)) <= out.keys()
    return out

def build():
    examples = {}
    for n in (4, 8, 15, 16, 31, 32):
        source = encode(n)
        outside, goal = strategy(source, False)
        inside, other = strategy(source, True)
        assert goal == other and reduce_both(source) == (goal, len(outside))
        assert reduce_both(app(goal, numeral(0), I, "f", "x"))[0] == layers(n)
        choices = routes(source, outside, inside)
        assert set(choices) == set(range(n.bit_length()-1, 1 << (n.bit_length()-1)))
        examples[n] = dict(term=fmt(source).upper(), paths=choices)
    return dict(one=fmt(ONE).upper(), double=fmt(D).upper(), examples=examples)


def small_paths():
    def trees(n):
        if n == 1:
            yield from (K, S)
        for i in range(1, n):
            yield from product(trees(i), trees(n-i))

    checked = different = unknown = 0
    for size in range(1, 8):
        for t in trees(size):
            assert list(next_sk(t)) == [fire(t, p) for p in positions(t)]
            try:
                a, g = strategy(t, False, 128)
                b, h = strategy(t, True, 128)
            except BudgetExhausted:
                unknown += 1
                continue
            assert g == h
            checked += 1
            if a != b:
                routes(t, a, b)
                routes(t, b, a)
                different += 1
    print("through seven leaves", checked, "different paths", different, "unknown", unknown)


def blocks():
    # Independent size optimization. Budget b permits at most b written doubles.
    rows = []
    assert leaves(ONE) == 14 and next(positions(ONE), None) is None
    for n in range(1, 129):
        row = []
        for b in range(8):
            options = [14] if n == 1 else []
            if b and n % 2 == 0:
                options.append(3+rows[n//2-1][b-1])
            for i in range(1, n//2+1):
                options.extend(2+rows[i-1][j]+rows[n-i-1][b-j] for j in range(b+1))
            r = min(b, n.bit_length()-1)
            copies = (n >> r) + (n % (1 << r)).bit_count()
            assert min(options) == 16*copies+3*r-2
            row.append(min(options))
        rows.append(row)
        t = encode(n)
        assert leaves(t) == row[-1]
        a, goal = strategy(t, False)
        b, other = strategy(t, True)
        assert goal == other and leaves(goal) == 16*n-2
        assert reduce_both(t) == (goal, len(a))
        assert len(b) == r and len(a) == 2**r - 1
        for u in (t, goal):
            assert reduce_both(app(u, numeral(0), I, "f", "x"))[0] == layers(n)
    print("size and execution through 128, budgets 0..7")


def audit():
    small_paths()
    blocks()
    w = app(S, I, I)
    omega = w, w
    cycle = ("", "0", "0", "1", "1")
    assert list(walk(omega, cycle))[-1] == omega
    erase = app(K, ONE, omega)
    long = tuple("1"+p for p in cycle*5) + ("",)
    assert set(routes(erase, long, ("",))) == set(range(1, 27))
    assert set(routes(erase, ("",), long)) == set(range(1, 27))
    # A long branch that duplicates an erasing step and its discarded loop.
    t = D, erase
    a = ("", "01", "11")
    b = tuple("1"+p for p in long) + ("",)
    routes(t, a, b)
    routes(t, b, a)
    data = build()
    print("atlas paths", sum(len(row["paths"]) for row in data["examples"].values()))


if __name__ == "__main__":
    audit()
