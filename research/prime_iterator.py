"""Use a checked proof as a quotient program, then substitute an endless iterator."""
from clock_bit import abstract, leaves
from euclid import decode
from natural_numbers import I, K, S, app, numeral
from prime_proof import CLAIM, N, PRIME, V, power, power_evidence, theorem
from prime_questions import prime
from prime_witness import FUSED
from sk_engine import reduce_both
from sk_evidence import all_of, arr, check, specialize

LOCAL = all_of("a", all_of("b", arr(specialize(PRIME, ("a",)), N, V)))
E = check(theorem(fixed_left=True), LOCAL)
# Feed a fixed left factor and a quotient to the two-field program.
Q = abstract("alrd", app(FUSED, "d", "a", "l", "r"))
SELF = app(S, I, I)
# M z f ->* B B where B = S (K f) SELF, so B B ->* f (B B).
M = K, abstract("f", (SELF, app(S, (K,"f"), SELF)))


def finite(n):
    b, proof = power_evidence(n)
    return check(proof, power(b))


def compute(a, d, iterator):
    """No prime, exponent or host arithmetic in the SK call."""
    if a < 2 or d < 1:
        raise ValueError("use a >= 2, d >= 1")
    query = app(E, (Q,numeral(a)), iterator, numeral(d), "f", "x")
    result, cost = reduce_both(query)
    return decode(result), cost


def audit(extended=False):
    assert E == check(theorem(), CLAIM)
    assert (leaves(E), leaves(Q), leaves(M)) == (22,327,23)
    assert reduce_both(app(M,"seed",(K,"stop")))[0] == "stop"
    cases = [(2,4,1), (2,4,2), (2,4,3), (3,3,3), (3,6,2)]
    if extended:
        cases = [(p,a,n) for a in range(2,13) for p in range(2,a+1)
                 if prime(p) and a%p == 0 for n in range(1,10) if a**n//p <= 160]
    trials = steps = 0
    for p,a,n in cases:
        d = a**n//p
        results = []
        for k in range(1,n+2):
            b,cost = compute(a,d,finite(k))
            # Only k=n is an instance of the stated proof on this input.
            assert b == a**max(1,n-k+1)//p
            results.append((b,cost))
        b,cost = compute(a,d,M)
        assert b == a//p
        results.append((b,cost))
        if not extended:
            print((p,a,n),d,results)
        trials += len(results)
        steps += sum(c for _,c in results)
    if extended:
        assert (len(cases), trials, steps) == (45, 203, 409014)
    print(len(cases), "triples", trials, "runs", steps, "contractions")


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true")
    audit(parser.parse_args().full)
