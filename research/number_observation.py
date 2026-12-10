"""Compare two zero tests in marked SK contexts under full normal order."""
from dataclasses import dataclass
from itertools import product

from natural_numbers import I, K, S, app, check, layers, numeral
from number_choice import PROBES, R, V6, V7
from transfer.terms import size


@dataclass
class Counts:
    bare: int = 0
    unary: int = 0
    saturated: int = 0
    common: int = 0


def predict(term):
    """Normalize the shared skeleton. A literal 'v' marks a replaceable test."""
    c = Counts()

    def go(t):
        while True:
            if c.common + 6 * c.saturated > 500:
                raise RuntimeError("Unknown beyond the replay budget")
            args = []
            while isinstance(t, tuple):
                t, a = t
                args.append(a)
            args.reverse()
            if t == "v":
                if not args:
                    c.bare += 1
                    return V6, V7
                r = args[0]
                t = app(r, app(K, R, r), *args[1:])
                if len(args) == 1:
                    c.unary += 1
                    c.common += 3
                    left, right = go(t)
                    return app(S, R, left), right
                c.saturated += 1
            elif t == K and len(args) >= 2:
                c.common += 1
                t = app(args[0], *args[2:])
            elif t == S and len(args) >= 3:
                c.common += 1
                a, b, x = args[:3]
                t = app(a, x, (b, x), *args[3:])
            else:
                # A frozen head cannot use its children. Normalize them in order.
                left = right = t
                for a in args:
                    a6, a7 = go(a)
                    left, right = (left, a6), (right, a7)
                return left, right

    left, right = go(term)
    return left, right, c


def fill(t, v):
    if isinstance(t, str):
        return v if t == "v" else t
    return fill(t[0], v), fill(t[1], v)


def audit(t):
    a, b, c = predict(t)
    steps = [check(fill(t, v), goal) for v, goal in ((V6, a), (V7, b))]
    assert steps == [c.common + k * c.saturated for k in (6, 3)]
    assert size(a) - size(b) == 3 * c.unary - c.bare
    return a, b, c, steps


def small_contexts():
    levels = [[], [S, K, "v", "x"]]
    for n in range(2, 5):
        levels.append([t for i in range(1, n) for t in product(levels[i], levels[n-i])])
    total = unknown = 0
    for level in levels:
        for t in level:
            if fill(t, V6) == t:
                continue
            total += 1
            try:
                audit(t)
            except RuntimeError:
                unknown += 1
    assert total == 957
    print("marked trees through four leaves", total, "unknown", unknown)
    assert unknown == 0, "Incomplete audit"


def build():
    data = {"limit": 12, "odd": [], "even": []}
    for seed, mode in enumerate(("odd", "even")):
        for n in range(data["limit"] + 1):
            t = app(numeral(n), "v", numeral(seed), "f", "x")
            a, b, c, steps = audit(t)
            assert a == b == layers((n + seed) % 2)
            assert (c.saturated, c.unary, c.bare) == (n, 0, 0)
            data[mode].append(dict(zip(PROBES, steps)))
    return data


if __name__ == "__main__":
    small_contexts()
    assert audit(("v", numeral(0)))[:2] == (app(S, R, I), I)
    context = K, app(S, (K, "v"), K)
    assert audit(app(context, "f", "x"))[:2] == (app(S, R, "x"), "x")
    # One marked occurrence, dynamically visited sixteen times.
    power = app(numeral(4), numeral(2), "v", numeral(0), "f", "x")
    a, b, c, steps = audit(power)
    assert a == b == "x" and c.saturated == 16
    print("4 2 iterations", c, steps)
    data = build()
    for mode in ("odd", "even"):
        print(mode, data[mode])
