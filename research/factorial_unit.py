"""Base-five digits as reversible SK operations on factorial residues."""
from collections import deque
from itertools import product
from math import factorial, lcm

from analyze import fmt
from clock_bit import abstract
from natural_numbers import B, I, app, numeral
from rational_paths import PAIR
from sk_engine import reduce_both


# A unit i selects slot i. Scaling permutes arguments, never the stored labels.
LABELS = "abcd"
UNITS = {i: abstract(LABELS, c) for i, c in enumerate(LABELS, 1)}


def scale(a):
    if a == 1:
        return I
    order = [LABELS[(a*i) % 5 - 1] for i in UNITS]
    return abstract("u" + LABELS, app("u", *order))


def digit(r):
    # Fixed constants for 0!, ..., 4! and their signed versions modulo five.
    a = factorial(r) % 5
    b = (-1)**r * a % 5
    send = abstract("uv", app(PAIR, (scale(a), "v"), (scale(b), "u")))
    return abstract("t", ("t", send))


DIGITS = tuple(map(digit, range(5)))
DISPLAY = abstract("habcduv", app("h", app("u", *LABELS), app("v", *LABELS)))
READ = app(DISPLAY, "pair", *LABELS)


def state(u, v):
    return app(PAIR, UNITS[u], UNITS[v])


def block(word):
    op = I
    for r in word:
        op = app(B, DIGITS[r], op)
    return op


def observe(op, start):
    out, steps = reduce_both(app(op, start, READ))
    (key, a), b = out
    assert key == "pair"
    return (LABELS.index(a)+1, LABELS.index(b)+1), steps


def signature(op):
    # Keep both selectors free. Distinct heads record whether a swap occurred.
    return reduce_both(app(op, app(PAIR, "x", "y"), READ))[0]


def shortest():
    seen, queue, edges = {signature(I): ()}, deque([()]), {}
    while queue:
        w = queue.popleft()
        for r in range(5):
            v = w + (r,)
            key = signature(block(v))
            if key not in seen:
                seen[key] = v
                queue.append(v)
            edges[w, r] = seen[key]
    return seen, edges


def advance(p, pair, r):
    u, v = pair
    a = factorial(r)
    return a*v % p, (-1)**r*a*u % p


def run(p, word, pair=(1, 1)):
    for r in word:
        pair = advance(p, pair, r)
    return pair


def base(n, p):
    digits = []
    while n:
        n, r = divmod(n, p)
        digits.append(r)
    return tuple(reversed(digits))


def audit():
    checks = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        # Multiply the stripped factors individually, without using digit updates.
        residue, reachable = 1, set()
        for n in range(4097):
            m = n
            if m:
                while m % p == 0:
                    m //= p
                residue = residue * m % p
            pair = run(p, base(n, p))
            assert pair == (residue, (-1)**n*residue % p)
            reachable.add(pair)
            checks += 1
        assert len(reachable) == 2*(p-1)
        # Generate the group as permutations of the reachable states.
        initial = tuple(sorted(reachable))
        perms = {initial}
        queue = deque([initial])
        while queue:
            t = queue.popleft()
            for r in range(p):
                v = tuple(advance(p, pair, r) for pair in t)
                assert set(v) == reachable
                if v not in perms:
                    perms.add(v)
                    queue.append(v)
        assert len(perms) == 4*(p-1)
        order = 1
        for t in perms:
            action = dict(zip(initial, t))
            v = initial
            for j in range(1, len(perms)+1):
                v = tuple(action[x] for x in v)
                if v == initial:
                    order = lcm(order, j)
                    break
            else:
                raise AssertionError("permutation did not return")
        assert order == lcm(4, p-1)
    print("stripped products", checks, "odd primes through 19")


def replay():
    seen, edges = shortest()
    words = tuple(seen.values())
    assert len(words) == 16 and max(map(len, words)) == 3
    # A shortest representative is valid at every starting state.
    states = sorted({run(5, w) for w in words})
    assert len(states) == 8
    checks, peak = 0, 0

    def check(op, start, target):
        nonlocal checks, peak
        value, steps = observe(op, state(*start))
        assert value == target
        checks += 1
        peak = max(steps, peak)

    for w in words:
        op = block(w)
        assert signature((numeral(4), op)) == signature(I)
        for start in states:
            check(op, start, run(5, w, start))
            check((numeral(4), op), start, start)
            for r in range(5):
                assert run(5, edges[w, r], start) == run(5, w+(r,), start)
    assert len({tuple(run(5, w, s) for s in states) for w in words}) == 16
    for n in range(625):
        w = base(n, 5)
        check(block(w), (1, 1), run(5, w))
    # All adjacent digit swaps, including the sign change across parities.
    for a, b in product(range(5), repeat=2):
        x, y = run(5, (a, b))
        sign = (-1)**(a+b)
        check(block((b, a)), (1, 1), (sign*x % 5, sign*y % 5))
    print("shortest words", ["".join(map(str, w)) for w in words])
    print("SK reads, peak steps, symbolic edges", checks, peak, len(edges))


def build():
    terms = dict(pair=PAIR, one=UNITS[1], display=DISPLAY)
    terms.update({f"d{i}": t for i, t in enumerate(DIGITS)})
    assert all(set(fmt(t)) <= set("sk() ") for t in terms.values())
    return dict(terms={k: fmt(t).upper() for k, t in terms.items()},
                words=["".join(map(str, w)) for w in shortest()[0].values()])


if __name__ == "__main__":
    audit()
    replay()
