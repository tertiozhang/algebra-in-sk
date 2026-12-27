"""Check extensions, ordinary SK instances and negative certificate controls."""
import argparse
from collections import Counter
from dataclasses import replace
from itertools import product
from math import inf

from book_replay import B, BOOK, I, K, S, app, check as check_block
from check_waiting_numbers import check_raw, substitute
from head_cover import Cover, check, find, verify
from head_prefix import check_loop, erased, search
from natural_numbers import NEXT
from number_contexts import DELTA, exposed
from sk_engine import reduce_both, try_reduce
from waiting_extensions import (EmptyExtension, Extension, describe, empty_extensions,
                                extensions, from_analysis, optional)
from waiting_infinity import P, Q, STILL, reaches
from waiting_numbers import Profile, analyze, classify, inputs, waiting


def invalid(*calls):
    for call in calls:
        try:
            call()
        except ValueError:
            continue
        raise AssertionError("invalid data accepted")


def controls():
    proof = find(Q)
    assert proof.supplied == 1 and isinstance(proof.body, Cover)
    check(Q, proof)
    g = proof.body
    original = Q, "probe0"
    s = next(q for q in g.states if q != (g.root, ()))
    rules = list(g.rules)
    rules[g.root] = frozenset()
    invalid(lambda: verify(original, replace(g, states=g.states - {s})),
            lambda: verify(original, replace(g, rules=tuple(rules))),
            lambda: check(I, proof), lambda: check(K, find(P)),
            lambda: find("x"))
    check(P, find(P))
    # K x with an unknown tail is safe only if we can certify x itself.
    a = S, (K, K)
    growing = DELTA, app(S, I, a)
    assert erased(growing) == 14
    check(growing, find(growing))
    assert find((K, I)) is None
    loop = search((DELTA, DELTA))
    assert loop and check_loop((DELTA, DELTA), loop)
    invalid(lambda: check_loop(I, loop),
            lambda: check_loop((DELTA, DELTA), replace(loop, period=0)),
            lambda: check_loop((DELTA, DELTA), replace(loop, width=1)))
    assert find(I) is None and search(I) is None and not erased(I)
    assert erased((K, I)) == 1

    # A real 324-step success missed by the first pass in the eight-leaf search.
    slow = app(S, S, S, (S, (S, S)), S, K)
    assert analyze(slow, "m", 323).status == "unknown"
    assert analyze(slow, "m", 324).profile == Profile(0, (None,), (None,))
    assert reduce_both((slow, "x"), 324) == ("x", 324)
    assert try_reduce((slow, "x"), 323).status == "unknown"
    assert not find(slow)


def textbook():
    def blocks(lang):
        doc = (BOOK / lang / "extending-waits.md").read_text(encoding="utf-8")
        return [chunk.split("\n```", 1)[0] for chunk in doc.split("```text\n")[1:]]
    first, second, last = blocks("zh")
    assert [first, second, last] == blocks("en")
    assert check_block(first) == [1, 4, 1]
    assert check_block(second) == [6, 2, 2, 8]
    assert last.splitlines() == ["S B (K P) x y →* x (P y) →* x P", "P (S B (K P)) →* P"]
    assert check_block(last.split(" →* x P")[0].replace("P", "m")) == [6]
    assert reaches(("x", (P, "y")), ("x", P), 4) == 4
    assert reaches((P, (NEXT, (K, P))), P, 4) == 4


def examples():
    u = NEXT, (K, "m")
    v = "m", u
    assert NEXT == (S, B)
    assert reduce_both(app(u, "x", "y"))[0] == ("x", ("m", "y"))
    first, second = describe(u, "m"), describe(v, "m")
    assert first.finite == second.finite == Profile(1, (None,), (0,))
    assert first(inf) is None and second(inf) == inf
    assert second.wrap(u, "m") == v and second.wrap(v, "m") == v
    assert list(extensions(first.finite)) == [first, second]
    for term, out in ((u, ("x", STILL)), (v, STILL)):
        assert reduce_both(app(substitute(term, {"m": P}), "x", "y"))[0] == out
    assert exposed(app(substitute(u, {"m": Q}), "x", "y"), 512)
    assert not exposed(app(substitute(v, {"m": P}), "x", "y"), 512)

    p = Profile(2, (None, None, None, 1), (0, 4, 6, None))
    assert len(list(extensions(p))) == 8
    for e in extensions(p):
        h = e.program()
        assert from_analysis(classify(h, 4, trace=True)) == e
        for xs in product((0, 6, inf), repeat=4):
            expected = e(*xs)
            assert (expected == inf) == any(xs[i] == inf for i in e.root)
            raw(h, xs, expected)
    invalid(lambda: from_analysis(analyze(v, "m")),
            lambda: describe(K, "m"), lambda: describe(v, "m", 1),
            lambda: first.wrap(v, "m"), lambda: first.wrap("m", "m"),
            lambda: first(-1), lambda: first(0, inf), lambda: first(1.5),
            lambda: Extension(p, set()), lambda: Extension(p, {3, 4}),
            lambda: Extension(p, {3.0}), lambda: EmptyExtension(0, {0}),
            lambda: EmptyExtension(1, None)(-2), lambda: EmptyExtension(1, None)())


def profiles(full):
    for c in range(3 if full else 2):
        choices = (None, *range(-2, c+1))
        limits = (None, 0, 1, 2, 3) if c else (None,)
        for shifts in product(choices, repeat=2):
            for bounds in product(limits, repeat=2):
                yield Profile(c, shifts, bounds)


def raw(h, xs, expected):
    """Finite cross-check with the actual P spelling. All budgets must settle."""
    t = app(h, *(P if x == inf else waiting(x) for x in xs))
    if expected is not None and expected != inf:
        assert check_raw(t, expected) == "read"
        return "finite"
    probes = tuple(f"p{j}" for j in range(10))
    value, _ = reduce_both(app(t, *probes), 2048)
    if expected is None:
        assert exposed(app(t, *probes), 2048)
        assert value != app(*probes)
        return "undefined"
    assert value == STILL
    return "infinite"


def grid(full):
    tests = Counter()
    cases = list(product((*range(6), inf) if full else (0, 2, inf), repeat=2))
    vectors = set()
    for p in dict.fromkeys(profiles(full)):
        tests["finite profiles"] += 1
        assert len(list(extensions(p))) == 2**len(optional(p))
        for e in extensions(p):
            tests["nonempty extensions"] += 1
            h = e.program()
            assert describe(e.expression(), inputs(2)) == e
            assert from_analysis(classify(h, 2, trace=True)) == e
            vector = tuple(e(*xs) for xs in cases)
            if full:
                assert vector not in vectors
                vectors.add(vector)
            for xs, y in zip(cases, vector, strict=True):
                tests[raw(h, xs, y)] += 1
    for k in range(5):
        domain = list(product((0, inf), repeat=k))
        seen = set()
        for e in empty_extensions(k):
            tests["empty extensions"] += 1
            h = e.program()
            vector = tuple(e(*xs) for xs in domain)
            assert vector not in seen
            seen.add(vector)
            for xs, y in zip(domain, vector, strict=True):
                tests[raw(h, xs, y)] += 1
        assert len(seen) == 2**k + 1
    print("compiled programs and ordinary SK cross-checks", tests)
    if full:
        assert tests == {"finite profiles": 497, "nonempty extensions": 777,
                         "empty extensions": 36, "finite": 11595,
                         "infinite": 7913, "undefined": 18937}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    textbook()
    controls()
    examples()
    grid(args.all)
