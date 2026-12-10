"""Shortest flips of zero and one. Compare two orders on the same raw SK tree."""
from itertools import product

from analyze import fmt, next_sk
from check_synthesis import upper
from cube_certificate import raw_count
from joint_groups import lower
from natural_numbers import B, I, S, K, app, check, layers, numeral
from number_choice import R, V7
from require_idempotence import demand, refine
from transfer.terms import size, step


H = app(S, I, K)
E = S, R
J = app(B, (B, E), H)
BOUND = 5
FUEL = 80


def search(exact):
    tests = []
    for i in (0, 1):
        a, b = upper(numeral(i)), upper(numeral(1-i))
        tests.append(((a,), b) if exact else ((a, "f", "x"), layers(1-i)))

    def complete(t):
        for args, target in tests:
            answer = demand(app(t, *args), target, [FUEL], {})
            if answer is None:
                raise RuntimeError("Incomplete search at 80 steps")
            if not answer:
                return False
        return True

    found, stats = refine(tests, BOUND, complete, fuel=FUEL, normal=False)
    print("exact" if exact else "read", stats)
    return {lower(v) for v in found}


def audit():
    levels = [[], [S, K]]
    for n in range(2, BOUND+1):
        levels.append([p for i in range(1, n) for p in product(levels[i], levels[n-i])])
    assert sum(map(len, levels)) == raw_count(BOUND) == 550
    answers = set()
    for level in levels:
        for v in level:
            for i in (0, 1):
                t = app(v, numeral(i), "f", "x")
                for _ in range(FUEL+1):
                    after = next(next_sk(t), None)
                    if after is None:
                        break
                    t = after
                else:
                    raise RuntimeError("Incomplete independent replay")
                if t != layers(1-i):
                    break
            else:
                answers.add(v)
    return answers


def innermost(t):
    if isinstance(t, str):
        return None
    a, b = t
    left = innermost(a)
    if left is not None:
        return left, b
    right = innermost(b)
    if right is not None:
        return a, right
    if isinstance(a, tuple):
        g, y = a
        if g == K:
            return y
        if isinstance(g, tuple) and g[0] == S:
            return (g[1], b), (y, b)
    return None


def replay(t, goal, inside):
    peak = size(t)
    for count in range(2001):
        if inside:
            u = innermost(t)
            if u is not None:
                assert u in next_sk(t)
        else:
            u = next(next_sk(t), None)
            assert step(upper(t)) == (None if u is None else upper(u))
        if u is None:
            assert next(next_sk(t), None) is None and t == goal
            return dict(steps=count, peak=peak)
        t = u
        peak = max(peak, size(t))
    raise RuntimeError("Unknown after 2000 steps")


def costs(n, seed):
    # Before the final f and x, a flip of 1 reuses the entire previous computation.
    outer = inner = 3 if n == 0 else 0
    value = seed
    for j in range(1, n+1):
        d = (2 if j == 1 else 5) + 3
        outer = d + (2*outer + 2 if value else outer + 1)
        inner += d + 1 + value
        value = 1 - value
    return outer + 3 - value, inner + 3 - value


def build(limit):
    data = dict(term=fmt(H).upper(), odd=[], even=[])
    for seed, mode in enumerate(("odd", "even")):
        for n in range(limit+1):
            goal = layers((n+seed) % 2)
            t = app(numeral(n), H, numeral(seed), "f", "x")
            row = {name: replay(t, goal, inside)
                   for name, inside in (("outer", False), ("inner", True))}
            assert (row["outer"]["steps"], row["inner"]["steps"]) == costs(n, seed)
            assert check(app(numeral(n), V7, numeral(seed), "f", "x"), goal) == row["inner"]["steps"]
            data[mode].append(row)
    return data


if __name__ == "__main__":
    answers = search(False)
    assert answers == search(True) == audit()
    assert answers == {app(S, (S, R), K), app(S, (R, S), K), H}
    for v in answers:
        h = check((v, "r"), ("r", (K, "r")))
        assert h == (4 if v == app(S, (S, R), K) else 3)
        assert [check((v, numeral(i)), numeral(1-i)) for i in (0, 1)] == [h+1, h+2]
        print(fmt(v).upper(), "steps to r (K r)", h)
    # A readable answer can have the wrong shape for the next flip.
    for i in (0, 1):
        check(app(J, numeral(i), "f", "x"), layers(1-i))
    check(app(J, (J, numeral(0)), "f", "x"), (E, "x"))
    check(app(H, (J, numeral(0)), "f", "x"), (E, "x"))
    check(app(H, numeral(2), "f", "x"), app(S, (K, "x"), "x"))
    data = build(12)
    for n in (0, 2, 5, 8, 12):
        print("odd", n, data["odd"][n])
