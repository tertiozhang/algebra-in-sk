"""Derive the prime product law and supply it to the positive-power proof."""
from clock_bit import leaves
from natural_numbers import I, app
from prime_proof import D, P, PRIME, N, V, mul, power_evidence, theorem, must_reject
from proof_builder import close, quantify, use, var
from sk_engine import reduce_both
from sk_evidence import all_of, apply, arr, check, subst


def diff(u, v):
    return ("-", u, v)


def closed(R):
    return all_of("i", all_of("j",
        arr(R("i"), R("j"), R(diff("i", "j")))))


def divides(u, v):
    # v belongs to every subtraction-closed predicate containing u.
    return all_of("P", arr(P(u), closed(P), P(v)))


def scaled(t):
    return D(mul(t, "y"))


# Generic gcd principle. Compute a common divisor in any invariant containing
# p and x. No claim that either p or x is prime is needed for this premise.
CALL = all_of("g", arr(divides("g", "p"), divides("g", "x"), P("g"), "Z"))
GCD = all_of("x", all_of("P", all_of("Z",
    arr(P("p"), P("x"), closed(P), CALL, "Z"))))
# Every divisor of p is a multiple of p or divides 1. Signed divisors allowed.
FACTOR = all_of("g", all_of("Z", arr(divides("g", "p"),
    arr(divides("p", "g"), "Z"), arr(divides("g", "one"), "Z"), "Z")))
MULTIPLE = all_of("y", scaled("p"))
SUB = all_of("y", closed(scaled))
UNIT = all_of("y", arr(scaled("one"), D("y")))
ENV = GCD, FACTOR, D("p"), closed(D), MULTIPLE, SUB, UNIT


def product_proof():
    gcd, prime, base, sub, initial, step, unit = params = tuple(
        var(name, t) for name, t in zip("gfbcmsu", ENV))
    left = var("left", arr(D("x"), "Z"))
    right = var("right", arr(D("y"), "Z"))
    evidence = var("input", scaled("x"))
    gp = var("gp", divides("g", "p"))
    gx = var("gx", divides("g", "x"))
    gy = var("gy", scaled("g"))
    pg = var("pg", divides("p", "g"))
    go = var("go", divides("g", "one"))

    # Common divisor g is a multiple of p. Move D from p to g to x.
    plain = ("t", D("t"))
    dg = apply(use(pg, plain), base, sub)
    dx = apply(use(gx, plain), dg, sub)
    first = close([pg], apply(left, dx))

    # Common divisor g divides 1. Move D(g*y) to D(1*y), then D(y).
    times = ("t", scaled("t"))
    dy = apply(use(unit, "y"), apply(use(go, times), gy, use(step, "y")))
    second = close([go], apply(right, dy))
    split = apply(use(prime, "g", "Z"), gp, first, second)
    handler = close([gp, gx, gy], split)
    shared = prime, base, sub, step, unit, left, right
    callback = apply(quantify(shared, ["g"], handler), *shared)

    result = apply(use(gcd, "x", times, "Z"), use(initial, "y"),
                   evidence, use(step, "y"), callback)
    return quantify(params, ["x", "y", "Z"], close([left, right, evidence], result))


def power_proof():
    # Reuse both checked proofs. Neither the type nor inputs contain PRIME.
    params = tuple(var(name, t) for name, t in zip("gfbcmsu", ENV))
    result = apply(("use", theorem(), ("a", "b")), apply(product_proof(), *params))
    return quantify(params, ["a", "b"], result)


STEPS = all_of("a", all_of("b", arr(N, V)))


def audit():
    term = check(product_proof(), arr(*ENV, PRIME))
    chain = check(power_proof(), arr(*ENV, STEPS))
    assert (leaves(term), leaves(chain)) == (455, 491)
    inputs = ("gcd", "prime", "base", "sub", "seed", "step", "unit")
    rule, _ = reduce_both(app(term, *inputs))
    assert reduce_both(app(chain, *inputs, "iter"))[0] == reduce_both(
        app("iter", I, (rule, I)))[0]
    # Check the two pieces after composing them, at several iteration counts.
    for n in range(1, 7):
        b, witness = power_evidence(n)
        power = check(witness, subst(N, "b", b))
        target = I
        for _ in range(n - 1):
            target = app(rule, I, target)
        assert reduce_both(app(chain, *inputs, power, "d"))[0] == reduce_both(
            app(target, "d"))[0]

    # Freshness at each assumption, and preservation of difference syntax.
    a = ("K", D("x"), D("y"))
    for v in ("x", "y"):
        must_reject(("range", v, a, 2), arr(D("x"), D("y"), all_of(v, D("x"))))
    must_reject(("range", "g", a, 3), arr(D("x"), D("y"), D("x")))
    must_reject(("range", "g", a, -1), arr(D("x"), D("y"), D("x")))
    must_reject(product_proof(), arr(GCD, *ENV[2:], PRIME))
    must_reject(product_proof(), arr(*ENV, STEPS))
    must_reject(var("pending", PRIME), PRIME)
    assert subst(P(diff("p", "x")), "P", ("t", scaled("t"))) == scaled(diff("p", "x"))
    print("Product and positive powers:", leaves(term), leaves(chain),
          "leaves, 6 open replays, 7 rejections")


if __name__ == "__main__":
    audit()
