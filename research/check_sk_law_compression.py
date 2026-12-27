"""Verify axiom compression and the certified cost of two evaluation orders."""
import argparse
from collections import Counter
from itertools import product

from book_replay import BOOK, I, K, app, parse
from check_sk_consequence import ASSOC, COMMUTE, ERASE, LATE
from natural_numbers import NEXT
from number_contexts import natural
from parametric_steps import Repeat, Unresolved, certify as meter
from sk_consequence import ADD, SOLVE, observe, premises
from sk_engine import _deep_reference, reduce_both, try_reduce
from sk_equations import endpoints, run
from sk_law_compression import OPTIMAL, SHRINK, certify, compile_laws, display
from sk_lemma_library import length
from waiting_identities import H, ID, leaves, x, z
from waiting_theories import Boundary, cheapest, classify, shortest

L0 = (ASSOC, LATE)
EXTRA = app(ADD, *endpoints(*H))
RULES = tuple(Boundary(n, flag).law() for n in range(4) for flag in (False, True))+(H,)


def tree(t):
    label, b = t
    if label == "var":
        return (x, z)[natural(b)]
    head, a = label
    assert head == "node"
    return tree(a), tree(b)


def unpack(t):
    while t != "end":
        ((head, a), b), t = t
        assert head == "row"
        yield tree(a), tree(b)


def cost(laws):
    return sum(sum(1 for _ in leaves(t))-1 for pair in laws for t in pair)


def exercise(rows):
    goal = classify(rows)
    law = goal.law()
    compiled = compile_laws(rows)
    observed, _ = reduce_both(display(compiled), 500000)
    actual = tuple(unpack(observed))
    assert actual == (() if law is None else (law,))
    assert classify(actual) == goal and cost(actual) == cheapest(goal)
    # Feed a normalized list into the independent checker without
    # recovering a Python law, even when the list is empty.
    mid, _ = reduce_both(compiled, 500000)
    assert run(app(OPTIMAL, premises(rows), mid), 1500000).value == "valid"
    return cost(rows), cost(actual)


def grids(full):
    laws = RULES if full else (ASSOC, LATE, COMMUTE)
    cases, old, new = 0, 0, 0
    for count in range(4 if full else 3):
        for rs in product(laws, repeat=count):
            a, b = exercise(rs)
            cases, old, new = cases+1, old+a, new+b
    assert (cases, old, new) == ((820, 7860, 935) if full else (13, 63, 22))
    print("lists and old/new costs", cases, old, new, flush=True)
    # Independent candidate sets, including wrong theories, nonminimal
    # laws of the right theory and deliberately redundant presentations.
    candidates = [(), (ID,), (H,), (ASSOC,), L0, (ERASE, ERASE)]
    for n in range(4 if full else 2):
        for keep in (False, True):
            b = Boundary(n, keep)
            candidates.extend((law,) for law in shortest(b))
    answers = Counter()
    for law in laws:
        b = classify((law,))
        for given in candidates:
            correct = (classify(given) == b and cost(given) == cheapest(b)
                       and len(given) == int(b.law() is not None))
            trial = run(app(OPTIMAL, premises([law]), premises(given)), 1000000)
            assert trial.status == "ok" and (trial.value == "valid") == correct
            answers[trial.value] += 1
    assert answers == ({"valid": 24, "invalid": 237} if full else {"valid": 2, "invalid": 28})
    print("candidate lists", answers, flush=True)


def textbook():
    for lang in ("en", "zh"):
        text = (BOOK / lang / "which-laws.md").read_text(encoding="utf-8")
        lesson = text.split('<a id="write-a-new-law"></a>')[1]
        block = lesson.split("```text\n")[1].split("\n```")[0]
        lines = [list(map(parse, row.split("≈"))) for row in block.splitlines()]
        assert [line[0] for line in lines] == [*ASSOC, LATE[0]]
        for line in lines:
            for before, after in zip(line, line[1:]):
                assert before[1] == after
            assert line[-1] == z
    assert cost(L0) == 7 and cost((ERASE,)) == 1
    assert exercise(L0) == (7, 1)


def controls():
    assert length(SHRINK) == 2751 and length(OPTIMAL) == 3622
    assert run(certify(L0)).steps == 253083
    for rows, want in ((L0, (ERASE,)), ((H, ID), ()), ((ASSOC,), (RULES[3],))):
        program = compile_laws(rows)
        assert run(certify(rows)).value == "valid"
        # Actual bidirectional implication queries and a second compression.
        for source, targets in ((program, rows), (premises(rows), want)):
            for pair in targets:
                call = observe(app(SOLVE, source, *endpoints(*pair)))
                assert reduce_both(call, 1500000)[0] == "follows"
        assert reduce_both(display((SHRINK, program)), 1500000)[0] == reduce_both(
            display(program), 1500000)[0]
    # A short budget only gives unknown, even for a valid presentation.
    assert run(certify(L0), 253082).status == "unknown"


def failed(kind, *attempts):
    for attempt in attempts:
        try:
            attempt()
        except kind:
            continue
        raise AssertionError("an invalid or uncertified case was accepted")


def meter_controls():
    m = Repeat("n", I, "x")
    assert meter((m, "n")).normal == ("x", "n")
    assert meter((m, "n")).steps(n=123) == 246
    assert meter(app(K, "a", m)).steps(n=123) == 1
    assert meter(m, 2).steps(n=10**6) == 2*10**6
    failed(ValueError, lambda: m.at(-1), lambda: Repeat("", I, I),
           lambda: Repeat("v", I, m), lambda: meter(("x",)), lambda: meter(m, -1),
           lambda: meter(m).steps(n=True))
    failed(Unresolved, lambda: meter(m, 1), lambda: meter(m, layers=0),
           lambda: meter(Repeat("u", K, I)),
           # One iteration consumes an argument. Returning the tail is
           # insufficient if the stack changes.
           lambda: meter((Repeat("n", K, I), "y")))
    # Repeated Church iteration makes the same parameter nest again.
    p = Repeat("n", NEXT, (K, I))
    d = I
    for k in range(1, 10):
        d = p, d
        c = meter((d, "x"))
        expected = {("n",)*i: 8 for i in range(1, k)}
        expected.update({(): 3, ("n",)*k: 7})
        assert c.normal == "x" and c.coefficients == expected
        for n in (0, 1, 2):
            u = I
            for _ in range(k):
                u = p.at(n), u
            assert reduce_both((u, "x")) == (c.normal, c.steps(n=n))


def query(a, b):
    return app(OPTIMAL, a, b, "yes", "no")


def certificates():
    r = Repeat("r", EXTRA, premises(L0))
    s = Repeat("s", EXTRA, premises(L0))
    d = meter(query(r, (SHRINK, s)))
    assert d.normal == "yes" and d.coefficients == {
        (): 253083, ("r",): 280044, ("s",): 335764, ("r", "s"): 320502}
    assert d.traces == {
        ((), 253083): 1, (("s",), 7631): 44, (("r", "s"), 7631): 42,
        (("r",), 22859): 1, (("r",), 127984): 1, (("r",), 129201): 1}
    a = meter((SHRINK, s))
    assert a.coefficients == {(): 10746, ("s",): 15262} and length(a.normal) == 60
    b = meter(query(r, a.normal))
    assert b.normal == "yes" and b.coefficients == {(): 37841, ("r",): 75672}
    print("direct", d.coefficients, "stages", a.coefficients, b.coefficients, flush=True)
    return r, s, d, a, b


def costs(full):
    r, s, d, a, b = certificates()
    for i, j in product(range(3 if full else 2), repeat=2):
        source, program = r.at(i), (SHRINK, s.at(j))
        desired = d.steps(r=i, s=j)
        assert reduce_both(query(source, program), desired) == ("yes", desired)
        normal, prep = reduce_both(program)
        assert normal == a.normal and prep == a.steps(s=j)
        assert reduce_both(query(source, normal)) == ("yes", b.steps(r=i))
    if full:
        for n in (3, 4):
            # No need to enlarge the native pool. The two iterative Python
            # traversals check these longer literal runs independently.
            call = query(r.at(n), (SHRINK, s.at(n)))
            goal = d.steps(r=n, s=n)
            assert _deep_reference(call, goal) == ("yes", goal)
            first, prep = reduce_both((SHRINK, s.at(n)))
            label, later = reduce_both(query(r.at(n), first))
            assert label == "yes" and prep+later == a.steps(s=n)+b.steps(r=n)
            print("extra H rows", n, goal, prep+later, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    textbook()
    controls()
    meter_controls()
    grids(args.all)
    costs(args.all)
