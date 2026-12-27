"""Compare the open-action calculus with ordinary SK and bounded synthesis."""
import argparse
from collections import Counter
from itertools import product
from pathlib import Path
import subprocess
import sys

from action_laws import Action, classify, demand, kernel, waiting
from book_replay import app, bind
from clock_bit import leaves
from equation_terms import Combinator, Free, Unknown, atoms
from number_contexts import first_depth, trees
from sk_engine import reduce_both, try_reduce
from synthesize import candidates, solve

RULES = ["F(x,y,z)=x(y,z)", "G(x,y,z)=x(y,z)", "H(x,y,z)=x(y,z)",
         "F(x,G(y))=x(y)", "F(K,z,H(w))=z"]


def plain(a, d):
    """Independent construction using the longer rule from the depth proof."""
    names = tuple(kernel(x, {}) for x in a.arguments[:d])
    return bind(names, kernel(a.body(d), {}))


def actual(equations, env, budget=10000):
    costs = []
    for term, target in equations:
        value, steps = reduce_both(kernel(term, env), budget)
        if value != kernel(target, {}):
            return None
        costs.append(steps)
    return tuple(costs)


def joint():
    c = classify("FGH", RULES)
    assert (c.status, c.total, c.count) == ("proved", 27, 6)
    assert c.caps == dict(F=2, G=1, H=3)
    assert c.outcomes[4].caps == {"F": 3}
    assert sum(o.steps for o in c.outcomes) == 7
    assert c.replay() == (4, 2, 6, 6, 5)
    assert c.replay(4) == (4, 2, None, None, None)
    for build in (plain, Action.witness):
        for profile in product(range(1, 4), repeat=3):
            depths = dict(zip("FGH", profile, strict=True))
            env = {k: build(a, depths[k]) for k, a in c.actions.items()}
            passed = actual(c.equations, env) is not None
            assert passed == all(depths[k] <= cap for k, cap in c.caps.items())
            if passed:
                assert all(n is not None for n in c.replay(depths=depths))
        latest = {k: build(a, c.caps[k]) for k, a in c.actions.items()}
        size = sum(map(leaves, latest.values()))
        costs = actual(c.equations, latest)
        assert (size, sum(costs)) == ((50, 71) if build is plain else (15, 23))
        print(build.__name__, "leaves", size, "ordinary costs", costs)

    # Derive the concrete answer set from individual actions, independently
    # of how the bounded solver prunes combinations.
    alphabet = candidates(3, 3, 0)
    pool = {}
    for t in alphabet:
        if reduce_both(app(t, *"xyz"), 128)[0] == app(*"xyz"):
            pool[t] = first_depth(t, "xyz", 128)
    assert len(alphabet) == 430 and Counter(pool.values()) == {1: 5, 2: 1}
    expected = {terms for terms in product(pool, repeat=3)
                if all(pool[t] <= cap for t, cap in zip(terms, c.caps.values(), strict=True))}
    assert len(expected) == 180
    assert len({tuple(pool[t] for t in terms) for terms in expected}) == 4
    for terms in expected:
        assert actual(c.equations, dict(zip("FGH", terms, strict=True))) is not None
    for strategy in ("enumerate", "holes", "adaptive"):
        sols, stats, _ = solve("FGH", RULES, bound=3, extra=0, fuel=128,
                               limit=None, strategy=strategy)
        assert stats["product"] == len(alphabet) ** 3
        assert stats["unresolved"] == stats["unvisited"] == 0
        assert {tuple(s[k] for k in "FGH") for s in sols} == expected
        print(strategy, stats["product"], "assignments,", stats["tested"],
              "law checks,", len(sols), "solutions")
    # Chained calls, a reversed law and changing the order cannot change the box.
    again = classify("HGF", RULES[:2] + ["x(y,z)=H(x)(y,z)"] + RULES[4:2:-1])
    assert (again.count, again.caps) == (c.count, c.caps)
    assert all(n is not None for n in again.replay())


def edge_cases():
    assert classify("F", ["F(x,y)=y", "F(x)=x"]).status == "refuted"
    assert classify("F", ["F(x)=x", "F(x)=y"]).count == 0
    assert classify("F", ["F(x)=x", "F(x,y)=x"]).count == 0
    assert classify("F", ["F(x)=x", "x(x)=x"]).count == 0
    assert classify("F", ["F(x)=x", "K(x)=x"]).count == 0
    assert classify("F", ["F(x)=x", "K(x,F)=x"]).count == 1
    assert classify("F", ["F(x,y)=x(y)", "F(F(x))=x"]).caps == {"F": 1}
    # Repeated input in a body cannot be lost while stripping a suffix.
    assert classify("F", ["F(x,y)=y(y)"]).actions["F"].minimum == 2
    assert classify("F", ["F(x,y)=y(x)"]).actions["F"].minimum == 2
    assert classify("F", ["F(x,y,z)=x(z)"]).actions["F"].minimum == 2
    assert classify("F", ["F(x,y,z)=x(y,z)", "F(a)=a"]).caps == {"F": 1}
    # An additional contradiction decides a joint system despite a timeout.
    loop = ["F(x)=x(x)", "F(F)=x"]
    assert classify("F", loop, 1).count == 0
    growing = ["F(a,b,c)=b(a,a,c)", "F(S(F),F,x,y)=x(y)"]
    assert "3 required arguments after 2 steps" in classify("F", growing, 4).outcomes[-1].reason
    c = classify("F", growing, 2)
    assert (c.status, c.count, c.caps) == ("unknown", None, {})
    assert classify("F", growing + ["x=y"], 2).count == 0
    assert classify("F", ["x=y"] + growing, 2).count == 0
    # Seeing the same head again while consuming the stack proves no loop.
    assert classify("F", ["F(x)=x", "F(F,F,x)=x"]).count == 1
    # These G arguments are literally the same Python object after F copies.
    finite = ["F(a,b,c)=b(a,a,c)", "G(a,b,c)=a(b,c)", "F(G,F,x,y)=x(y)"]
    assert classify("FG", finite).count == 4
    assert classify("F", ["F(x)=x"], 0).status == "unknown"
    assert classify("F", ["F(x)=x"], 1).status == "proved"
    # A distinct Kelvin sign, the primitive K, an unknown k and an input s.
    c = classify(("k", "K"), ["k(s,𝑘)=s(𝑘)", "K(a,b)=b", "k(K(K,s))=s"])
    assert c.caps == {"k": 1, "K": 2} and None not in c.replay()
    for names, laws in [("F", ["F(x,x)=x"]), ("F", ["F(x)=K"]), ("F", ["F(x)=y"]),
                        ("FG", ["F(G(x))=x"]), ("FF", ["F(x)=x"]), ("K", ["K(x)=x"])]:
        try:
            classify(names, laws)
        except ValueError:
            continue
        raise AssertionError("accepted an unsupported problem")
    for call in (lambda: classify("F", growing, 2).witness(),
                 lambda: c.witness({"k": 2, "K": 2}), lambda: c.witness({}),
                 lambda: waiting(-1), lambda: classify("F", loop, -1)):
        try:
            call()
        except ValueError:
            continue
        raise AssertionError("invalid request")
    names = [f"U{i}" for i in range(48)]
    laws = [f"{n}(x,y,z)=x(y,z)" for n in names]
    laws += [f"{n}(a,b)=a(b)" for n in names]
    wide = classify(names, laws)
    assert (wide.total, wide.count) == (3 ** 48, 2 ** 48)
    assert sum(o.steps for o in wide.outcomes) == 96
    assert None not in wide.replay()
    print("wide", wide.count, "of", wide.total, "profiles")

def constructions(limit):
    names = tuple(map(Free, ("first", "second", "third")))
    raw_names = tuple(kernel(n, {}) for n in names)
    actions = Counter()
    for target in trees(names, limit):
        a = Action.read(app(Unknown("F"), *names), target)
        assert a is not None
        for d in range(a.minimum, 4):
            for build in (plain, Action.witness):
                t = build(a, d)
                assert first_depth(t, raw_names, 10000) == d
                assert reduce_both(app(t, *raw_names), 10000)[0] == kernel(target, {})
            actions[a.minimum, d] += 1
    print("constructed profiles", sum(actions.values()), actions)


def exclusion(term, target, c):
    """Check an SK rewrite-closed language for the earliest representatives."""
    from check_synthesis import upper
    from cube_certificate import grammar, verify

    depths = {name: a.minimum for name, a in c.actions.items()}
    source = upper(kernel(term, c.witness(depths)))
    goal = upper(kernel(target, {}))
    certificate = grammar(source)
    verify(source, goal, certificate)
    rules = certificate[1]
    return len(rules), sum(map(len, rules))


def contexts(limit):
    # An action with a repeated input on the right, and
    # a second action which can be delayed in three ways.
    c = classify("FG", ["F(a,b,c)=b(a,a,c)", "G(a,b,c)=a(b,c)"])
    assert c.total == 6
    envs = []
    for i, j in product(range(2, 4), range(1, 4)):
        d = {"F": i, "G": j}
        envs.append((d, {name: plain(a, d[name]) for name, a in c.actions.items()}))
    x, y = Free("x"), Free("y")
    f, g = Unknown("F"), Unknown("G")
    counts = Counter()
    certificates = []
    for term in trees((Combinator.S, Combinator.K, f, g, x), limit):
        if not atoms(term) & {f, g}:
            continue
        lhs, rhs = app(term, x, y), (x, y)
        result = demand(lhs, rhs, c.actions, 128)
        counts[result.status] += 1
        if result.status == "unknown":
            certificates.append(exclusion(lhs, rhs, c))
        if result.reason.startswith("head repeats"):
            old = demand(lhs, rhs, c.actions, 128, detect_loops=False)
            assert old.status == "unknown"
            counts["prefix proofs"] += 1
        for depths, env in envs:
            passes = result.status == "proved" and all(depths[k] <= upper
                                                       for k, upper in result.caps.items())
            raw = try_reduce(kernel(lhs, env), 2048)
            if raw.status == "unknown" or result.status == "unknown":
                assert not passes
                assert raw.status == "unknown" or raw.value != kernel(rhs, {})
                counts["unresolved comparisons"] += 1
                continue
            assert passes == (raw.value == kernel(rhs, {})), (lhs, depths, result)
            counts["agreement"] += 1
            counts["match"] += int(passes)
    assert counts["agreement"] + counts["unresolved comparisons"] == 6 * sum(
        counts[k] for k in ("proved", "refuted", "unknown"))
    print("context comparison", counts)
    if limit == 5:
        assert len(certificates) == 19
        assert sum(n for n, _ in certificates) == 1971
        assert sum(m for _, m in certificates) == 4434
        print("grammar exclusions", len(certificates),
              "state counts", sum(n for n, _ in certificates),
              "production counts", sum(m for _, m in certificates))
        assert counts == {"agreement": 256402, "unresolved comparisons": 3290,
                          "match": 11316, "proved": 2355, "refuted": 40908,
                          "unknown": 19, "prefix proofs": 451}


def cli():
    command = [sys.executable, "-B", str(Path(__file__).with_name("synthesize.py")), "--actions"]
    def run(*args):
        return subprocess.run([*command, *args], capture_output=True, text=True, timeout=30)
    good = run("F,G,H", *RULES, "--trace")
    assert good.returncode == 0 and "proved depth profiles 6 of 27" in good.stdout
    assert "ordinary SK steps [4, 2, 6, 6, 5]" in good.stdout
    assert "refuted depth profiles 0" in run("F", "F(x)=x", "F(x)=z").stdout
    stopped = run("F", "F(x)=x", "--steps", "0")
    assert stopped.returncode == 0 and "unknown" in stopped.stdout
    assert run("F", "F(x)=y").returncode == 2
    assert run("F", "F(x)=x", "--body", "2").returncode == 2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    joint()
    edge_cases()
    cli()
    constructions(5 if args.all else 3)
    contexts(5 if args.all else 3)
