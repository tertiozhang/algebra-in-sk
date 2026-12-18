"""A checked SK proof that prime divisibility descends through every positive power."""
from analyze import fmt
from clock_bit import leaves
from natural_numbers import I, K, app
from sk_engine import reduce_both
from sk_evidence import Invalid, all_of, apply, arr, check, compose, identity, infer, specialize


def mul(x, y):
    return ("*", x, y)


def D(t):
    return ("D", t)


def P(t):
    return ("P", t)


STEP = all_of("v", arr(P("v"), P(mul("a", "v"))))


def power(b):
    return all_of("P", arr(P("a"), STEP, P(b)))


# For fixed p, D(x) means p divides x. The product law is a hypothesis.
PRIME = all_of("x", all_of("y", all_of("Z",
    arr(arr(D("x"), "Z"), arr(D("y"), "Z"), D(mul("x", "y")), "Z"))))
A = D("a")
V = arr(D("b"), A)
J = all_of("v", arr(arr(D("v"), A), D(mul("a", "v")), A))
N = power("b")
CLAIM = all_of("a", all_of("b", arr(PRIME, N, V)))


def feed_identity(result):
    # S I (K I) sends f to f I. I here proves A -> A.
    t = arr(A, A)
    g = arr(t, result)
    return apply(("S", g, t, result), identity(g), apply(("K", t, g), identity(A)))


def theorem(*, fixed_left=False):
    # The step only uses the product law at x = a.
    premise = specialize(PRIME, ("a",)) if fixed_left else PRIME
    inputs = ("v", A) if fixed_left else ("a", "v", A)
    to_step = ("range", "v",
               ("domain", feed_identity(J[2]), premise, inputs))
    # n I uses the predicate P(u) = D(u) -> D(a).
    to_fold = ("domain", feed_identity(arr(J, V)), N, (("u", arr(D("u"), A)),))
    # At q, supply the same step to the fold for any n.
    constant_step = compose(("K", J, N), to_step)
    use_step = apply(("S", N, J, V), to_fold)
    proof = compose(use_step, constant_step)
    return ("generalize", "a", ("generalize", "b", proof))


def power_evidence(n):
    if n < 1:
        raise ValueError("positive powers only")
    x = "a"
    proof = ("K", P(x), STEP)
    for _ in range(n-1):
        nxt = mul("a", x)
        use = ("domain", identity(arr(P(x), P(nxt))), STEP, (x,))
        proof = compose(apply(("S", STEP, P(x), P(nxt)), use), proof)
        x = nxt
    return x, ("generalize", "P", proof)

def instance(n):
    b, proof = power_evidence(n)
    supplied = ("use", theorem(), ("a", b))
    result = arr(D(b), A)
    certificate = apply(("S", PRIME, power(b), result), supplied,
                        apply(("K", power(b), PRIME), proof))
    return b, certificate


# With the base a fixed, closure under multiplication by a suffices.
UP = all_of("v", arr(D("v"), D(mul("a", "v"))))
FORWARD = all_of("a", all_of("b", arr(N, A, UP, D("b"))))


def forward():
    # P(u) = D(u). The power proof itself propagates divisibility.
    use = ("domain", identity(arr(A, UP, D("b"))), N, (("u", D("u")),))
    return ("generalize", "a", ("generalize", "b", use))


def must_reject(proof, claim):
    try:
        check(proof, claim)
    except Invalid:
        return
    raise AssertionError("accepted invalid evidence")


def audit():
    t = check(theorem(), CLAIM)
    f = check(forward(), FORWARD)
    assert f == I and reduce_both(app(f, "n", "d", "up")) == (app("n", "d", "up"), 2)
    assert leaves(t) == 22
    assert reduce_both(app(t, "q", "n")) == (app("n", I, ("q", I)), 14)
    for n in range(1, 13):
        b, h = power_evidence(n)
        power_term = check(h, power(b))
        u, cert = instance(n)
        assert u == b
        term = check(cert, arr(PRIME, D(b), A))
        loop, rule, upward = "z", I, "d"
        for _ in range(n-1):
            loop, rule = ("f", loop), (("q", I), rule)
            upward = ("up", upward)
        assert reduce_both(app(f, power_term, "d", "up"))[0] == upward
        assert reduce_both(app(power_term, "z", "f"))[0] == loop
        target = (rule, "d") if n > 1 else "d"
        assert reduce_both(app(term, "q", "d"))[0] == target
        assert reduce_both(app(t, "q", power_term, "d"))[0] == target

    # Challenge the checker, not just the displayed examples.
    must_reject(theorem(), all_of("a", all_of("b", arr(N, V))))
    must_reject(theorem(), all_of("a", all_of("b", arr(PRIME, N, D("b")))))
    must_reject(power_evidence(2)[1], power(mul("a", mul("a", "a"))))
    must_reject(apply(identity(A), identity(A)), A)
    must_reject(("range", "a", identity(A)), arr(A, all_of("a", A)))
    # Would be captured by the inner binder without a freshness test.
    risky = ("generalize", "a", ("generalize", "b", identity(A)))
    must_reject(("use", risky, ("b",)), all_of("b", arr(D("b"), D("b"))))
    must_reject(("domain", identity(A), D("b"), ()), arr(D("b"), A))
    must_reject(("axiom", CLAIM), CLAIM)
    print("Prime-power descent:", leaves(t), "leaves", fmt(t).upper())
    print("12 typed instances and open replays, 8 negative checks")


if __name__ == "__main__":
    audit()
