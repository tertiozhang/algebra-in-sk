"""Replay every shortest basis, sample SK instances and check universal proofs."""
import argparse
from collections import Counter
from itertools import combinations, product
from math import inf

from book_replay import BOOK, app, check as check_block
from check_waiting_numbers import check_raw
from number_contexts import trees
from sk_engine import reduce_both
from waiting_basis import (DEPTH, FIFTH, FILTERS, ORDER, PARITY, counterexample,
                           coverage, finalists)
from waiting_extensions import describe
from waiting_identities import (CONTRACTION, DISTRIBUTION, EXCHANGE, H, ID,
                                depths, normal, rename, render, separate,
                                stack, value, x, y, z)
from waiting_infinity import P, STILL
from waiting_numbers import Profile, waiting
from waiting_proofs import (Move, Proof, certify, check, derivations, expand, meet,
                            normalization, prove, rewrite)


def textbook():
    def blocks(lang):
        text = (BOOK / lang / "two-laws.md").read_text(encoding="utf-8")
        return [part.split("\n```", 1)[0] for part in text.split("```text\n")[1:]]
    first, laws, proof, quotation = blocks("zh")
    assert [first, laws, proof, quotation] == blocks("en")
    assert check_block(first) == [4, 4]
    one = waiting(1)
    assert reduce_both((one, one), 0)[0] != reduce_both(one, 0)[0]
    assert check_raw((one, one), 1) == "read"
    assert laws.splitlines() == ["x x              ≈ x", "(x y) (z t)      ≈ z ((x z) (y t))"]
    assert proof.split() == "x y ≈ (x y) (x y) ≈ x ((x x) (y y)) ≈ x (x (y y)) ≈ x (x y)".split()
    current = (x, y)
    for move, expected in [(Move("I", reverse=True), ((x, y), (x, y))),
                           (Move("H"), (x, ((x, x), (y, y)))),
                           (Move("I", "RL"), (x, (x, (y, y)))),
                           (Move("I", "RR"), (x, (x, y)))]:
        current = rewrite(current, move, certify([]))
        assert current == expected


def expanded(proof, library):
    return Proof(proof.start, proof.goal, tuple(expand(proof.steps, library)))


def bases():
    assert counterexample(CONTRACTION, PARITY)
    assert counterexample(EXCHANGE, ORDER)
    assert counterexample(DISTRIBUTION, DEPTH)
    assert coverage((ID,), FILTERS+(FIFTH,)) == 0
    assert coverage((EXCHANGE, CONTRACTION, DISTRIBUTION), FILTERS+(FIFTH,)) == 31
    best = finalists()
    assert H in best and len(set(best)) == len(best) == 4
    for axiom in sorted(best, key=render):
        lib = derivations(axiom)
        checked = certify(lib, axiom)
        counts = []
        for key, eq in (("C", CONTRACTION), ("E", EXCHANGE), ("D", DISTRIBUTION)):
            assert checked[key] == eq
            raw = expanded(dict(lib)[key], dict(lib))
            check(raw, certify([], axiom))
            counts.append(len(raw.steps))
        print("direct I and H steps for C, E and D", render(axiom), counts)
        for term in trees("xyz", 4):
            check(expanded(normalization(term), dict(lib)), certify([], axiom))


def controls():
    for bad in (Proof((x, y), x, (Move("I"),)),
                Proof(x, y, ()), Proof(x, y, (Move("false"),)),
                Proof(H[0], H[1], (Move("H", "L"),)),
                Proof((x, x), x, (Move("I", "Q"),)),
                Proof(EXCHANGE[0], EXCHANGE[1], (Move("E"),))):
        try:
            check(bad, certify([]))
        except ValueError:
            continue
        raise AssertionError("invalid proof accepted")
    assert meet(EXCHANGE, certify([]), 0) is None
    assert prove(((x, y), z), (x, (y, z))) == {x: 2, y: 0, z: 0}
    for eq in (H, ID, EXCHANGE, CONTRACTION, DISTRIBUTION):
        p = prove(*eq)
        check(p, certify(derivations()))
        check(expanded(p, dict(derivations())), certify([]))
    # An absorption step with a gap of more than one, in both directions.
    u = "left"
    for _ in range(8):
        u = u, "end"
    eq = stack("left", u, "end"), ("left", "end")
    for pair in eq, eq[::-1]:
        check(expanded(prove(*pair), dict(derivations())), certify([]))


def ordinary(t, env):
    expected = value(t, env)
    u = rename(t, {a: P if n == inf else waiting(n) for a, n in env.items()})
    if expected == inf:
        assert reduce_both(app(u, *"abcdefgh"), 2048)[0] == STILL
    else:
        assert check_raw(u, expected) == "read"
    return expected


def sweep(limit, inline=False):
    rules = certify(derivations())
    lib = dict(derivations())
    costs = {key: len(expanded(p, lib).steps) for key, p in lib.items()}
    costs["I"] = costs["H"] = 1
    stats, groups, used = Counter(), Counter(), Counter()
    names = "xyz"
    probes = [(0, 0, 0)]
    for i in range(3):
        for n in (limit, inf):
            probes.append(tuple(n if i == j else 0 for j in range(3)))
    envs = [dict(zip(names, v, strict=True)) for v in probes]
    vectors = {}
    for t in trees(names, limit):
        p = normalization(t)
        assert p.goal == normal(t) and depths(p.goal) == depths(t)
        check(p, rules)
        if inline:
            check(expanded(p, lib), certify([]))
        stats["terms"] += 1
        groups[p.goal] += 1
        used.update(move.law for move in p.steps)
        # Independently classify all inputs by the existing symbolic reducer.
        d = depths(t)
        info = describe(t, names)
        assert info.finite == Profile(0, tuple(-d[v] if v in d else None for v in names),
                                      (None,)*3)
        assert info.root == {i for i, v in enumerate(names) if v in d}
        v = tuple(ordinary(t, env) for env in envs)
        assert vectors.setdefault(v, p.goal) == p.goal
        stats["SK probes"] += len(v)

    assert len(vectors) == len(groups)
    stats["classes"] = len(groups)
    stats["equal pairs"] = sum(c*(c-1)//2 for c in groups.values())
    stats["lemma moves"] = sum(used.values())
    stats["inlined moves"] = sum(n * costs[name] for name, n in used.items())
    for a, b in combinations(groups, 2):
        env = separate(a, b)
        assert env is not None and {ordinary(a, env), ordinary(b, env)} == {0, 1}
        stats["unequal class pairs"] += 1
        # Both readings must agree everywhere below the separating height.
        for small in product(range(max(env.values())), repeat=len(env)):
            e = dict(zip(env, small, strict=True))
            assert value(a, e) == value(b, e)
    print("normalizations", stats, "primitive replay" if inline else "using checked lemmas")
    print("moves by lemma", used)
    if limit == 6:
        assert len(groups) == 105 and stats["terms"] == 34491
        assert stats["equal pairs"] == 25674774 and stats["unequal class pairs"] == 5460
        assert stats["SK probes"] == 241437
        assert stats["lemma moves"] == 820272


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--inline", action="store_true",
                        help="expand every move into the two original laws")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    textbook()
    controls()
    bases()
    sweep(6 if args.all else 4, args.inline)
