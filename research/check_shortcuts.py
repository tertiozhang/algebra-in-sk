"""Check optimized SK observations against raw reduction. --bench times both."""
import argparse
from collections import Counter
from itertools import product
from math import comb, gcd, lcm
from statistics import median
from time import perf_counter_ns

from alternating_zeros import RUN as ALTERNATING
from lyndon import ACT, NIL, PUSH, READ, encoded, expected, push, split, word, words
from natural_numbers import B, I, K, NEXT, S, app, layers, numeral
from shortcut_rules import DOWN, optimize
from shuffle_probe import ODD, PROBE, RECOVER
from sk_engine import BudgetExhausted, native, reduce_both, try_reduce

LIMIT = 1_500_000


def parity(l, w, r):
    return app(ODD, app(PROBE, word(l), word(w)), numeral(r), "yes", "no")


def recover(m):
    q = app(PROBE, word("KS"), word("S" + "KS"*m + "K"))
    return app(RECOVER, numeral(3), (ODD, q), "f", "x")


def read(t):
    return app(READ, "c", "z", "p", "q", t)


def insert(u, v, parts):
    return read(app(PUSH, word(u), app(PUSH, word(v), encoded(parts))))


def rounds(a, b, h, x):
    op = app(B, (DOWN, numeral(a)), (DOWN, numeral(b)))
    return app(numeral(h), op, numeral(x), "f", "x")


def cases():
    yield "parity m=5", recover(5)
    yield "parity m=8", recover(8)
    yield "whole word", read(app(ACT, word("KKSKS"), app(ACT, word("KSKS"), NIL)))
    yield "two pushes", insert("K", "KK", ("K",)*3)
    yield "round 3,4", rounds(3, 4, 3, 12)
    for n in (8, 128, 512):
        yield f"cycles {n}", app(ALTERNATING, numeral(n), "f", "x")
    yield "count 512", app(ALTERNATING, numeral(512), NEXT, numeral(0), "f", "x")
    yield "miss r=3", parity("K", "K", 3)


def audit():
    hits = Counter()

    def compare(t, goal, *ids):
        plain = try_reduce(t, LIMIT)
        auto = try_reduce(t, LIMIT, shortcuts=True)
        assert plain.status == auto.status == "ok"
        assert plain.value == auto.value == goal
        assert not plain.rules and auto.rules == ids, (auto.rules, ids)
        if not ids:
            assert auto == plain and optimize(t)[0] is t
        hits[ids or ("miss",)] += 1

    for n in (*range(12), 32, 128):
        compare(app(ALTERNATING, numeral(n), "f", "x"), layers(n), "A30")
        compare(app(ALTERNATING, numeral(n), NEXT, numeral(0), "f", "x"), layers(n), "A30")
    for n in (K, S, "unknown", (NEXT, K)):
        t = app(ALTERNATING, n, "f", "x")
        assert optimize(t)[0] is t
    for args in ((I,), (I, "f"), (I, K, "x"), (I, "f", S)):
        t = app(ALTERNATING, *args)
        assert optimize(t)[0] is t
    stop = try_reduce(app(ALTERNATING, numeral(8), "f", "x"), 1, shortcuts=True)
    assert stop.status == "unknown" and stop.rules == ("A30",)

    for l, w, r in product(("K", "S", "KS"), words(3), (1, 2, 3, 4)):
        n = comb(split(w).count(l) + r, r)
        compare(parity(l, w, r), "yes" if n % 2 else "no",
                *(("A01",) if r != 3 else ()))
    for m in (0, 2, 5, 8):
        compare(recover(m), layers(m % 8), "A01")

    for u in words(4):
        suffix = "KSKS"
        term = read(app(ACT, word(u), app(ACT, word(suffix), NIL)))
        fuse = len(u) > 1 and split(u) == (u,)
        compare(term, expected(split(u + suffix)), *(("A03",) if fuse else ()))

    for u, v in product(list(words(2))[1:], repeat=2):
        for tail in ((), ("K", "KS"), ("SK",), (u+v,), split(u+v)):
            goal = expected(push(u, push(v, tail)))
            canonical = split("".join(tail)) == tail
            merge = u < v if canonical else u+v < v
            compare(insert(u, v, tail), goal, *(("A04",) if merge else ()))

    for a, b in ((2, 3), (3, 2), (2, 4), (4, 2), (3, 4), (4, 3)):
        bound = min(a, b)//gcd(a, b)
        for h, x in product((bound-1, bound), (0, lcm(a, b)-1, lcm(a, b))):
            y = x
            for _ in range(h):
                y = y//b*b//a*a
            compare(rounds(a, b, h, x), layers(y), *(("A05",) if h == bound else ()))

    # The order of application and the output structure are part of the test.
    p = parity("K", "K", 1)
    s = insert("K", "KK", ("K",)*3)
    goal = expected(("KKK", "K", "K", "K"))
    compare(app("pair", p, s), app("pair", "no", goal), "A01", "A04")
    compare(app(K, p, "ignored"), "no", "A01")
    compare(app("pair", p, p), app("pair", "no", "no"), "A01")

    # A structurally copied term must match too. The recognition does not
    # require callers to reuse the exact Python constants from the registry.
    def copy(t):
        return (copy(t[0]), copy(t[1])) if isinstance(t, tuple) else t

    compare(copy(p), "no", "A01")
    compare(app("pair", s, parity("K", "K", 3)), app("pair", goal, "no"), "A04")

    # Incomplete observations, out-of-domain data and free variables.
    for t in (p[0], p[0][0], (p[0], K), parity("KK", "K", 2),
              parity("K", "K", 0), app(ACT, word("KS"), NIL),
              read(app(ACT, word("KS"), "r")), rounds(0, 4, 3, 11),
              rounds(3, 3, 3, 11), app(ODD, app(PROBE, word("K"), "w"),
                                         numeral(2), "yes", "no")):
        plan, rules = optimize(t)
        assert plan is t and not rules
    # Exact counts must stay exact and a free numeral must remain free.
    for t in (app(PROBE, word("KS"), word("KS"), numeral(2), "f", "x"),
              app(ODD, app(PROBE, word("K"), word("K")), "r", "a", "b")):
        assert optimize(t)[1] == ()
    deep = app(K, K, numeral(3000))
    assert reduce_both(deep, 1, shortcuts=True) == (K, 1)
    omega = app(S, I, I)
    assert try_reduce((omega, omega), 32, shortcuts=True).status == "unknown"

    t = recover(8)
    raw = try_reduce(t)
    assert raw.status == "unknown" and raw.value is None
    stop = try_reduce(t, 1, shortcuts=True)
    assert stop.status == "unknown" and stop.value is None and stop.rules == ("A01",)
    resumed = try_reduce(t, 1, max_budget=500000, shortcuts=True)
    assert resumed.value == "x" and resumed.total_steps == 1 + resumed.steps
    assert reduce_both(t, shortcuts=True) == ("x", resumed.steps)
    try:
        reduce_both(t, 1, shortcuts=True)
    except BudgetExhausted:
        pass
    else:
        raise AssertionError("unknown must not pass as a value")
    print("matched observations and unchanged controls", sum(hits.values()), dict(hits))


def bench():
    print("backend", "C" if native else "Python", "median of 21 warm runs")
    print("case          rule  raw steps  auto steps    raw ms   auto ms   ratio")
    for label, t in cases():
        ms = {False: [], True: []}
        for i in range(22):
            results = {}
            for use in ((False, True) if i % 2 == 0 else (True, False)):
                start = perf_counter_ns()
                out = try_reduce(t, LIMIT, shortcuts=use)
                elapsed = (perf_counter_ns() - start) / 1_000_000
                assert out.status == "ok"
                results[use] = out
                if i:
                    ms[use].append(elapsed)
            raw, auto = results[False], results[True]
            assert raw.value == auto.value
        a, b = median(ms[False]), median(ms[True])
        rule = ",".join(auto.rules) or "-"
        print(f"{label:13} {rule:4} {raw.steps:10} {auto.steps:11}"
              f" {a:9.4f} {b:9.4f} {a/b:6.2f}x")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bench", action="store_true", help="time the complete decision and reduction")
    if parser.parse_args().bench:
        bench()
    else:
        audit()
