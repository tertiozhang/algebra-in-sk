"""Cross-check symbolic waiting profiles by ordinary, expanded SK reductions."""
import argparse
from collections import Counter
from itertools import product

from book_replay import B, BOOK, I, K, S, app, bind, check
from clock_bit import leaves
from natural_numbers import NEXT, PLUS, numeral
from number_contexts import DELTA, J, exposed, trees
from sk_engine import BudgetExhausted, reduce_both, try_reduce
from waiting_numbers import Profile, analyze, classify, guard, inputs, waiting


def alternate(n):
    """Different syntax even at zero. Its unused child has no normal form."""
    if n == 0:
        return app(S, K, (DELTA, DELTA))
    v = J
    for _ in range(n - 1):
        v = S, (K, v)
    return v


def literal(n):
    letters = tuple(f"arg{i}" for i in range(n + 1))
    return bind(letters, app(*letters))


def substitute(t, env):
    if isinstance(t, tuple):
        return substitute(t[0], env), substitute(t[1], env)
    return env.get(t, t)


def check_raw(t, expected, cutoff=8, budget=2048):
    """A match, a finite exclusion through cutoff or an inconclusive budget.

    A concrete positive reading must also fail to expose a free head one
    argument earlier. A negative test only rules out the tested depths.
    """
    count = (expected if expected is not None else cutoff) + 1
    probes = tuple(f"p{i}" for i in range(count))
    raw = try_reduce(app(t, *probes), budget)
    if raw.status == "unknown":
        return "unknown"
    correct = raw.value == app(*probes)
    assert correct == (expected is not None), (t, expected, raw)
    if expected is None:
        return "excluded through cutoff"
    try:
        assert not exposed(app(t, *probes[:-1]), budget)
    except BudgetExhausted:
        return "unknown"
    return "read"


def textbook():
    from waiting_infinity import M, P, reaches

    def blocks(lang):
        text = (BOOK / lang / "waiting.md").read_text(encoding="utf-8")
        return [b.split("\n```", 1)[0] for b in text.split("```text\n")[1:]]
    examples = blocks("zh")
    assert examples == blocks("en") and len(examples) == 3
    assert check(examples[0]) == [2, 2, 1, 1, 2, 2, 4]
    body = examples[1].replace("W₂", "(S (K (S (K I))))").replace("W₁", "(S (K I))")
    assert len(check(body)) == 5
    assert examples[2] == "P x = M (K M) x →* K M x (K M) → M (K M) = P"
    via = app(K, M, "x", (K, M))
    assert reaches((P, "x"), via, 3) == 3 and reaches(via, P, 1) == 1


def examples():
    assert analyze(I, (), 1).status == "unknown"
    assert analyze(I, (), 2).profile == Profile(0, (), ())
    assert analyze((DELTA, DELTA), (), 64).status == "unknown"
    assert classify(B, 1).profile == Profile(1, (1,), (None,))
    assert classify(B, 2).profile == Profile(0, (0, 0), (None, None))
    assert classify(I, 2).profile == Profile(0, (-1, 0), (None, None))
    assert classify(DELTA, 1).profile == Profile(0, (0,), (None,))
    assert analyze(("m", I), "m").profile == Profile(0, (-1,), (None,))
    assert classify(NEXT, 1).status == "empty"
    assert classify(PLUS, 2).status == "empty"
    assert analyze(app(K, I, (DELTA, DELTA))).profile == Profile(0, (), ())
    for call in (lambda: Profile(0, (0,), (2,)), lambda: Profile(2, (3,), (None,)),
                 lambda: Profile(1, (0,), ()), lambda: analyze("m", "n"),
                 lambda: analyze("n", ["n", "n"]), lambda: analyze(I, "s"),
                 lambda: classify("free", 1), lambda: classify(I, -1),
                 lambda: analyze(I, (), -1)):
        try:
            call()
        except ValueError:
            continue
        raise AssertionError("invalid profile or input was accepted")

    for n in range(17):
        w = waiting(n)
        assert reduce_both(app(numeral(n), B, I))[0] == w
        assert leaves(w) == 2*n + 3
        assert analyze(w).profile == Profile(n, (), ())
        variants = [w, alternate(n)] + ([literal(n)] if n <= 5 else [])
        for t in variants:
            for body, y in [(t, n), ((B, t), n+1), ((t, I), max(0, n-1)),
                            ((DELTA, t), n)]:
                assert check_raw(body, y) == "read"
            for m in range(17):
                u = waiting(m)
                assert check_raw((u, t), max(m-1, n)) == "read"
                assert check_raw(app(B, u, t), max(m, n)) == "read"
    # A seven-leaf open expression which is defined just at zero.
    first = NEXT, (K, "n")
    assert analyze(first, "n").profile == Profile(1, (None,), (0,))
    assert reduce_both(app(first, "x", "y"))[0] == ("x", ("n", "y"))
    # Only the second free probe is guarded. Extra arguments won't reach it.
    partial = bind("ab", ("a", guard("n", 2, "b")))
    a = analyze(partial, "n", trace=True)
    assert a.profile == Profile(1, (None,), (2,))
    assert a.visits[0].child == 1 and a.visits[0].available == 3
    for n in range(6):
        t = substitute(partial, {"n": waiting(n)})
        assert check_raw(t, 1 if n <= 2 else None, 16) != "unknown"
    print("readings through 16, partial", a)


def profiles(full):
    checked, vectors = Counter(), {}
    for c in range(3 if full else 2):
        choices = (None, *range(-2, c+1))
        limits = (None, 0, 1, 2, 3) if c else (None,)
        for offsets in product(choices, repeat=2):
            for bounds in product(limits, repeat=2):
                p = Profile(c, offsets, bounds)
                checked["specified"] += 1
                key = tuple(p(*xs) for xs in product(range(7), repeat=2))
                if key in vectors:
                    assert vectors[key] == p
                    continue
                vectors[key] = p
                checked["canonical"] += 1
                h = p.program()
                assert analyze(p.expression(), inputs(2)).profile == p
                assert classify(h, 2).profile == p
                probes = {(0, 0), (2, 1), (3, 4), (5, 0), (0, 5)}
                if full:
                    probes = set(product(range(6), repeat=2))
                for xs in sorted(probes):
                    t = app(h, *(waiting(x) for x in xs))
                    result = check_raw(t, p(*xs))
                    assert result != "unknown"
                    checked[result] += 1
    print("profile round trips", checked)
    if full:
        assert checked == {"specified": 1541, "canonical": 497, "read": 8532,
                           "excluded through cutoff": 9360}


def census(limit, grid):
    from waiting_infinity import entry
    totals, probes = Counter(), Counter()
    reps, pending = {}, Counter()
    cases = [(xs, {"m": waiting(xs[0]), "n": alternate(xs[1]) if xs[1] else I})
             for xs in product(range(grid+1), repeat=2)]
    for h in trees((S, K, "m", "n"), limit):
        r = analyze(h, "mn", 128)
        if r.status == "unknown":
            totals["unknown"] += 1
            pending[substitute(h, {"m": I, "n": I})] += 1
            continue
        p = r.profile
        if p is None:
            assert r.status == "empty"
            totals["empty"] += 1
        else:
            totals["total" if p.total else "partial"] += 1
            reps.setdefault(p, h)
        for xs, env in cases:
            expected = None if p is None else p(*xs)
            result = check_raw(substitute(h, env), expected, cutoff=6, budget=256)
            probes[result] += 1
            if result == "unknown" and expected is not None:
                probes["positive unknown"] += 1
    print("through", limit, "leaves", totals, "distinct", len(reps), "finite raw probes", probes)
    if (limit, grid) == (6, 3):
        assert totals == {"empty": 146979, "total": 40771, "unknown": 46}
        assert probes == {"excluded through cutoff": 2351664, "read": 652336}
        assert len(reps) == 95 and len(pending) == 8
        excluded = Counter()
        for t, count in pending.items():
            family, _, _ = entry(t)
            excluded[family] += count
        assert excluded == {"DD": 36, "CC": 4, "P": 4, "Q": 2}
        print("excluded at the all-zero input", excluded)
    return totals, probes, reps


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    textbook()
    examples()
    profiles(args.all)
    census(6 if args.all else 4, 3 if args.all else 2)
