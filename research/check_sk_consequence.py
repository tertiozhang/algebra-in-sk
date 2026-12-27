"""Cross-check the pure SK universal-law solver and replay its countermodels."""
import argparse
from collections import Counter
from itertools import product
from math import inf

from action_laws import waiting
from book_replay import BOOK, K, app
from check_waiting_numbers import check_raw
from check_waiting_theories import ASSOC, COMMUTE, ERASE
from natural_numbers import numeral
from number_contexts import natural, trees
from sk_consequence import (FOREVER, LIMIT, LT, MISSING, READ, REACH,
                            SOLVE, SUCC, WAIT, ZERO, call, evaluate, observe)
from sk_engine import reduce_both, try_reduce
from sk_equations import encode, endpoints
from sk_lemma_library import length
from waiting_basis import counterexample, evaluate as tabulate
from waiting_identities import H, ID, depths, leaves, power, value, x, y, z
from waiting_infinity import STILL
from waiting_theories import Boundary, classify, refute

STOP = Boundary(2, True).law()     # q2 = q3
LATE = Boundary(3, False).law()    # q3 = z
EARLY = Boundary(2, False).law()   # q2 = z
BASES = ((), (ASSOC,), (COMMUTE,), (ERASE,), (COMMUTE, ERASE), (STOP,), (STOP, LATE))
BUDGET = 3000000


def path(n):
    term = ZERO
    for _ in range(n):
        term = SUCC, term
    return term


def result(term):
    out = try_reduce(term, BUDGET)
    if out.status != "ok":
        raise RuntimeError(out)
    return out.value, out.steps


def unpack(t, labels):
    """Decode only the final observation. No data are sent back into the solver."""
    if t == "follows":
        return None
    (tag, index), w = t
    assert tag == "counter"
    i = natural(index)
    assert i is not None and i < len(labels)
    # The scanner may visit a different minimizing occurrence from the
    # Python solver. Check optimality and the witness, not a tie breaker.
    return labels[i], w


def assignment(eq, label, n):
    return {a: n if a == label else 0 for a in set(leaves(eq[0])) | set(leaves(eq[1]))}


def exercise(axioms, goal, replay=True, boundary=False):
    """Compare mathematical prediction, raw solver, table and unmediated use."""
    request = observe(call(axioms, goal))
    actual, steps = result(request)
    if boundary:
        assert try_reduce(request, steps-1).status == "unknown"
        assert reduce_both(request, steps) == (actual, steps)
    expected = refute(axioms, goal)
    a, b = goal
    labels = sorted(set(leaves(a)) | set(leaves(b)))
    decoded = unpack(actual, labels)
    if expected is None:
        assert decoded is None
        if replay:
            assert result(evaluate(axioms, goal))[0] == "follows"
        return "follows", steps
    assert decoded is not None
    label, w = decoded
    n = expected.model.elements()[-1]
    assert w == (STILL if n == inf else waiting(n))
    env = assignment(goal, label, n)
    left, right = value(a, env), value(b, env)
    assert {left, right} == {0, inf if n == inf else 1}
    if replay:
        table = expected.model.table()
        assert all(counterexample(eq, table) is None for eq in axioms)
        index = {s: len(table)-1 if s == label else 0 for s in labels}
        assert tabulate(a, table, index) != tabulate(b, table, index)
        # This second expression computes the answer again, piping its two
        # fields straight into READ. No extracted label or wait is supplied.
        ((tag, u), v), _ = result(evaluate(axioms, goal))
        assert tag == "values"
        for term, want in ((u, left), (v, right)):
            if want == inf:
                assert term == STILL
            else:
                assert check_raw(term, want) == "read"
    return ("join" if n == inf else "chain"), steps


def textbook():
    from sk_equations import kernel, run
    from waiting_proofs import Move, Proof, check, rewrite
    from waiting_identities import show

    def blocks(lang):
        s = (BOOK / lang / "which-laws.md").read_text(encoding="utf-8")
        return [t.split("\n```", 1)[0] for t in s.split("```text\n")[1:]]

    data = blocks("zh")
    assert data == blocks("en") and len(data) == 4
    question, derivation = data[-2:]
    assert question == "A    (x y) z ≈ x (y z)\nB  ((x z) z) z ≈ z\nG        x z ≈ z"
    assert derivation == "((x z) z) z  ≈  (x z) (z z)\n             ≈  (x z) z\n             ≈  x (z z)\n             ≈  x z"

    def compact(s):
        return s.strip().replace(" ", "")

    def printed(t):
        return show(t)[1:-1] if isinstance(t, tuple) else t

    for row, law in zip(question.splitlines(), (ASSOC, LATE, ERASE), strict=True):
        assert compact(row[1:]) == "≈".join(map(printed, law))
    moves = (Move("A"), Move("I", "R"))*2
    rules = {"I": ID, "A": ASSOC}
    p = Proof(LATE[0], ERASE[0], moves)
    check(p, rules)
    terms = [p.start]
    for m in moves:
        terms.append(rewrite(terms[-1], m, rules))
    assert list(map(printed, terms)) == list(map(compact, derivation.split("≈")))
    assert run(kernel(H, (("A", ASSOC),)).call(p)).value == "valid"
    for assumptions, decision, count, again in [
        ([ASSOC], "join", 4474, 4790), ([LATE], "chain", 4564, 5003),
        ([ASSOC, LATE], "follows", 12260, 12260),
        ([LATE, ASSOC], "follows", 8427, 8427)]:
        assert exercise(assumptions, ERASE) == (decision, count)
        assert result(evaluate(assumptions, ERASE))[1] == again


def controls(full):
    assert (length(SOLVE), length(READ)) == (2700, 372)
    for i in range(12 if full else 5):
        assert result((WAIT, path(i)))[0] == waiting(i)
        for j in range(12 if full else 5):
            assert result(app(LT, path(i), path(j), "yes", "no"))[0] == (
                "yes" if i < j else "no")
    for tests, goal, decision, count in [
        ([], ID, "follows", 1720), ([], H, "follows", 15188),
        ([], ASSOC, "chain", 7744), ([ASSOC], ERASE, "join", 4474),
        ([ASSOC], COMMUTE, "chain", 7506), ([ERASE], ASSOC, "follows", 8832),
        ([COMMUTE], ASSOC, "follows", 9450),
        ([COMMUTE, ERASE], (x, z), "follows", 6345)]:
        assert exercise(tests, goal, boundary=True) == (decision, count)
    for label in ("s", "k", "S", "K", "g", "resume", "x10", "counter", "follows"):
        assert exercise([], ((label, label), label))[0] == "follows"
        assert exercise([], (label, ("_", label)))[0] == "join"
    for premises in ((STOP,), (LATE,), (STOP, LATE), (LATE, STOP)):
        print("joint", len(premises), exercise(premises, EARLY, boundary=True))
    for k in (1, 2, 4, 8, 16, 32) if full else (1, 4):
        bound = Boundary(k, True)
        assert exercise([], bound.law())[0] == "chain"
        assert exercise([bound.law()], (power(x, z, k+2), power(x, z, k)))[0] == "follows"


def probes(full):
    labels = {"x": 0, "y": 1, "z": 2, "absent": 3}
    count = 0
    for t in trees("xyz", 3 if full else 2):
        p = depths(t)
        for name, i in labels.items():
            for bound in (0, 1, 2, inf):
                fuel = FOREVER if bound == inf else path(bound)
                actual, _ = result(app(REACH, numeral(i), fuel, encode(t, labels),
                                       "yes", "no"))
                assert (actual == "yes") == (name in p and p[name] <= bound)
                assert actual in ("yes", "no")
                count += 1
    # The two modes really do see a difference between an extra delay
    # and an extra letter. Read just the existence of a discrepancy.
    for law, want in ((H, ("no", "no")), (ASSOC, ("yes", "no")),
                      (ERASE, ("yes", "yes"))):
        a, b = endpoints(*law)
        assert tuple(result(app(f, a, b, "no", (K, (K, "yes"))))[0]
                     for f in (LIMIT, MISSING)) == want
    print("reachability", count, flush=True)


def sweep(full):
    # All ordered pairs including identical syntax. Check decision and
    # independently execute the witness on both sides for every rejection.
    ts = list(trees("xyz", 3 if full else 2))
    total, contractions = Counter(), 0
    for i, axioms in enumerate(BASES):
        counts = Counter()
        for a, b in product(ts, repeat=2):
            outcome, steps = exercise(axioms, (a, b))
            counts[outcome] += 1
            contractions += steps
        print(i, classify(axioms), counts, flush=True)
        assert sum(counts.values()) == len(ts)**2
        total.update(counts)
    if full:
        assert total == Counter(join=14304, chain=8220, follows=7968)
        assert contractions == 222282531
    else:
        assert total == Counter(join=480, chain=240, follows=288)
        assert contractions == 5212581
    print("decisions", total, "decision contractions", contractions, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    textbook()
    controls(args.all)
    probes(args.all)
    sweep(args.all)
