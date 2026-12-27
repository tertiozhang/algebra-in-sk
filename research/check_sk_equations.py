"""Cross-check the closed SK equational proof checker on valid and damaged proofs."""
import argparse
from collections import Counter
from dataclasses import replace
from itertools import product

from book_replay import BOOK, app
from clock_bit import leaves
from equation_terms import atoms
from number_contexts import trees
from natural_numbers import numeral
from sk_equations import LEAF, NODE, SAME, compile_rule, endpoints, kernel, run
from sk_engine import reduce_both
from waiting_basis import finalists
from waiting_identities import H, ID, render, x, y
from waiting_proofs import Move, Proof, certify, check, derivations, expand


def cost(term, answer="valid", budget=2000000):
    result = run(term, budget)
    assert result.status == "ok" and result.value == answer, result
    return result.steps


def controls(full):
    k = kernel()
    assert leaves(k.program) == 2239 and atoms(k.program) == {"s", "k"}
    assert cost(k.batch([])) == 2
    assert cost(k.call(Proof(x, x, ())))
    assert cost(k.call(Proof((x, x), x, ())), "invalid")
    # Matching H backwards must reject a mismatch between the two copies of z.
    assert cost(k.call(Proof(*H, (Move("H"),))))
    wrong = ("other", H[1][1])
    assert cost(k.call(Proof(wrong, H[0], (Move("H", reverse=True),))), "invalid")
    assert cost(k.call(Proof(x, x, (Move("I", "L", True),))), "invalid")
    assert cost(k.call(Proof((x, y), x, (Move("I"),))), "invalid")
    assert cost(k.call(Proof(ID[1], ID[0], (Move("I", reverse=True),))))
    assert cost(k.call(Proof((("s", "s"), "K"), ("s", "K"), (Move("I", "L"),))))
    assert cost(k.call(Proof(("s", "S"), "s", (Move("I"),))), "invalid")
    p = Proof(*ID, (Move("I"),))
    wrong = Proof(*ID, ())
    for i in range(3):
        batch = [p]*3
        batch[i] = wrong
        assert cost(k.batch(batch), "invalid")
    for attempt in (lambda: k.instruction(Move("C")), lambda: k.instruction(Move("I", "X")),
                    lambda: k.instruction(Move("I", reverse=1)), lambda: endpoints((x,), y),
                    lambda: kernel(H, (("I", H),)), lambda: compile_rule((x, y), y)):
        try:
            attempt()
        except ValueError:
            continue
        raise AssertionError("malformed encoding accepted")
    for end in ("valid", "invalid"):
        program = k.call(p if end == "valid" else wrong)
        n = cost(program, end)
        assert run(program, n-1).status == "unknown"
        assert cost(program, end, n) == n
    # Different syntactic trees can have the same numerical reading.
    vs = list(trees(("s", "k", "long-name"), 3 if full else 2))
    for u, v in product(vs, repeat=2):
        expected = "valid" if u == v else "invalid"
        cost(app(SAME, *endpoints(u, v)), expected)
    print("tree comparisons", len(vs)**2)


def textbook():
    bodies = []
    for lang in ("zh", "en"):
        text = (BOOK / lang / "two-laws.md").read_text(encoding="utf-8")
        bodies.append(text.split('id="proof-as-input"')[1].split("```text\n")[1].split("\n```")[0])
        assert all(f"{n:,}" in text for n in (2239, 1715, 1301))
    assert bodies[0] == bodies[1] == (
        "V i   = [a b] a i\nN u v = [a b] b u v\nx     ↦ V 0\ny     ↦ V 1\n"
        "x y   ↦ N (V 0) (V 1)")
    assert reduce_both(app(LEAF, "i", "a", "b"))[0] == ("a", "i")
    assert reduce_both(app(NODE, "u", "v", "a", "b"))[0] == app("b", "u", "v")
    forward = Proof((x, y), (x, (x, y)), (Move("I", reverse=True), Move("H"),
                                          Move("I", "RL"), Move("I", "RR")))
    a, b = endpoints(forward.start, forward.goal)
    assert a == app(NODE, (LEAF, numeral(0)), (LEAF, numeral(1)))
    assert b == app(NODE, (LEAF, numeral(0)), a)
    assert cost(kernel().call(forward)) == 1715
    assert cost(kernel().call(replace(forward, steps=forward.steps[:-1])), "invalid") == 1301


def mutate(p, i):
    m = p.steps[i]
    for label, change in [
        ("reverse", replace(m, reverse=not m.reverse)),
        ("rename", replace(m, law="I" if m.law == "H" else "H")),
        ("deeper", replace(m, path=m.path+"L")),
        ("remove", None)
    ]:
        updates = () if change is None else (change,)
        yield label, replace(p, steps=p.steps[:i] + updates + p.steps[i+1:])


def exercise(axiom, full):
    k = kernel(axiom)
    lib = dict(derivations(axiom))
    assert atoms(k.program) == {"s", "k"}
    rules = certify((), axiom)
    proofs, counts, changes = [], [], Counter()
    for name in ("C", "E", "D"):
        p = lib[name]
        q = replace(p, steps=tuple(expand(p.steps, lib)))
        check(q, rules)
        single = k.call(q)
        assert atoms(single) == {"s", "k"}
        counts.append((len(q.steps), cost(single)))
        proofs.append(q)
        indices = range(len(q.steps)) if full else (0, len(q.steps)//2, len(q.steps)-1)
        for i in indices:
            for label, altered in mutate(q, i):
                try:
                    check(altered, rules)
                    expected = "valid"
                except ValueError:
                    expected = "invalid"
                cost(k.call(altered), expected)
                changes[label, expected] += 1
    assert cost(k.batch(proofs)) == 2 + sum(steps+72 for _, steps in counts)
    print(render(axiom), "kernel", leaves(k.program), "moves and contractions", counts,
          "mutations", sum(changes.values()), flush=True)
    if axiom == H:
        assert counts == [(4, 1753), (24, 10320), (30, 15387)]
    return changes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    textbook()
    controls(args.all)
    results = Counter()
    for ax in sorted(finalists(), key=render) if args.all else (H,):
        results.update(exercise(ax, args.all))
    assert results == {(kind, "invalid"): 1018 if args.all else 9
                       for kind in ("reverse", "rename", "deeper", "remove")}
    print("mutations", results)
