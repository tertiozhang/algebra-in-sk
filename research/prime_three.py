"""A checked SK proof selecting one of three subproducts for a two-prime divisor."""
from itertools import product

from clock_bit import abstract, leaves
from natural_numbers import I, K, app
from prime_proof import D, mul, must_reject
from proof_builder import close, quantify, use, var
from sk_engine import reduce_both
from sk_evidence import all_of, apply, arr, check


def at(w, x):
    return D(mul(w, x))


def split(w):
    return all_of("u", all_of("v", all_of("Z", arr(
        arr(at(w,"u"), "Z"), arr(at(w,"v"), "Z"), at(w,mul("u","v")), "Z"))))


def restrict(w):
    return all_of("u", arr(D("u"), at(w,"u")))


def lift(which):
    return all_of("w", all_of("u", all_of("v",
        arr(at("w",which), at("w",mul("u","v"))))))


MERGE = all_of("u", arr(at("s","u"), at("t","u"), D("u")))
ENV = split("s"), split("t"), restrict("s"), restrict("t"), lift("u"), lift("v"), MERGE
XYZ = mul("x", mul("y", "z"))
PAIRS = ("xy", "xz", "yz")
CASES = tuple(arr(D(mul(*pair)), "Z") for pair in PAIRS)
GOAL = all_of("x", all_of("y", all_of("z", all_of("Z", arr(*CASES, D(XYZ), "Z")))))


def proof():
    qs, qt, rs, rt, left, right, join = env = tuple(
        var(name, t) for name,t in zip("abcdefg", ENV))
    routes = {pair: var(pair, case) for pair,case in zip(PAIRS,CASES)}
    source = var("source", D(XYZ))

    def pick(i, j):
        pair = next(pair for pair in PAIRS if i in pair and j in pair)
        a, b = var("a"+i, at("s",i)), var("b"+j, at("t",j))
        lift_a = use(left if i==pair[0] else right, "s", *pair)
        lift_b = use(left if j==pair[0] else right, "t", *pair)
        whole = apply(use(join, mul(*pair)), apply(lift_a,a), apply(lift_b,b))
        return a, close([b], apply(routes[pair], whole))

    def choose(q, r, branches):
        tail = use(q, "y", "z", "Z")
        outer = use(q, "x", mul("y","z"), "Z")
        return apply(outer, branches[0], apply(tail, *branches[1:]),
                     apply(use(r, XYZ), source))

    handlers = []
    for i in "xyz":
        choices = [pick(i,j) for j in "xyz"]
        handlers.append(close([choices[0][0]], choose(qt, rt, [b for _,b in choices])))
    final = choose(qs, rs, handlers)
    return quantify(env, "xyzZ", close([*routes.values(),source], final))


# An occurrence certificate says which branch holds, then supplies a proof there.
FIRST = abstract("elr", ("l","e"))
SECOND = abstract("elr", ("r","e"))
PACK = abstract("abh", app("h","a","b"))
CASE = abstract("lre", app("e","l","r"))


def locate(i, evidence):
    if i == "x":
        return FIRST, evidence
    return SECOND, (FIRST if i=="y" else SECOND, evidence)


def audit():
    cert = proof()
    term = check(cert, arr(*ENV, GOAL))
    assert leaves(term) == 2038
    must_reject(cert, arr(*ENV[:-1], GOAL))
    must_reject(cert, arr(*ENV, all_of("Z", arr(*CASES, D(XYZ), "Z"))))
    # First and second components prove the two different prime divisibilities.
    rs = abstract("d", ("d", K))
    rt = abstract("d", ("d", (K,I)))
    env = CASE, CASE, rs, rt, "first", "second", "both"
    costs = []
    for i,j in product("xyz", repeat=2):
        d = app(PACK, locate(i,"alpha"), locate(j,"beta"))
        actual, steps = reduce_both(app(term, *env, *PAIRS, d))
        pair = next(t for t in PAIRS if i in t and j in t)
        a = ("first" if pair[0]==i else "second", "alpha")
        b = ("first" if pair[0]==j else "second", "beta")
        assert actual == (pair, app("both", a, b))
        costs.append(steps)
    print(leaves(term), "leaves, 9 paths", min(costs), max(costs))
    # A counterexample to the same implication for three distinct primes.
    assert (2*3*5)%30 == 0 and all(m%30 for m in (2*3,2*5,3*5))


if __name__ == "__main__":
    audit()
