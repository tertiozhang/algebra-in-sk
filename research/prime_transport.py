"""Synthesize checked implications between symbolic products, in pure SK."""
from functools import cache
from itertools import product
from math import prod

from clock_bit import leaves
from natural_numbers import I, K, app
from prime_checksum import GROUPS, large_pair
from prime_partners import compare, record
from prime_proof import D, PRIME, forward, mul, power_evidence, theorem
from prime_readings import factors
from sk_engine import reduce_both
from sk_evidence import (Invalid, all_of, apply, arr, check, compose, identity,
                         infer, specialize)


def closed(side):
    return all_of("x", all_of("v", arr(D(side), D(mul("x", "v")))))


ENV = (PRIME, closed("x"), closed("v"))


def constant(proof, env=ENV):
    for arg in reversed(env):
        proof = apply(("K", infer(proof)[1], arg), proof)
    return proof


@cache
def premise(i, ws):
    """Specialize the i-th input and ignore the others, all with K and S."""
    operand = ENV[i]
    t = specialize(operand, ws)
    f = ("domain", identity(t), operand, ws)
    for arg in reversed(ENV[i+1:]):
        f = compose(("K", infer(f)[1][2], arg), f)
    return constant(f, ENV[:i])


def under(fn, arg, env=ENV):
    """Lift application over shared inputs. No new inference rule."""
    if not env:
        return apply(fn, arg)
    t = infer(fn)[1]
    for e in env:
        assert t[:2] == ("->", e)
        t = t[2]
    _, x, y = t
    rest = env[:-1]
    s = constant(("S", env[-1], x, y), rest)
    return under(under(s, fn, rest), arg, rest)


def compose_under(g, f):
    # B = S (K S) K, built here with the types at this composition site.
    left, right = infer(f)[1], infer(g)[1]
    for _ in ENV:
        left, right = left[2], right[2]
    _, x, y = left
    _, w, z = right
    assert y == w
    yz = arr(y, z)
    b = apply(("S", yz, arr(x, y, z), arr(arr(x, y), x, z)),
              apply(("K", arr(arr(x, y, z), arr(x, y), x, z), yz),
                    ("S", x, y, z)), ("K", yz, x))
    return under(under(constant(b), g), f)


def atoms(t):
    return {t} if isinstance(t, str) else atoms(t[1]) | atoms(t[2])


def block(t):
    """Recognize the shape a*(a*(...*a)) used in power_evidence."""
    if isinstance(t, str):
        return None
    base, n = t[1], 1
    while not isinstance(t, str):
        if t[1] != base:
            return None
        n += 1
        t = t[2]
    if base != t:
        return None
    _, witness = power_evidence(n)
    return base, ("use", ("generalize", "a", witness), (base,))


def contraction(t, base, witness):
    e = ("use", theorem(), (base, t))
    return under(under(constant(e), premise(0, ())), constant(witness))


def expansion(t, base, witness):
    f = apply(("use", forward(), (base, t)), witness)
    step = infer(f)[1][2][1]
    use_step = apply(("S", D(base), step, D(t)), f)
    hold = under(constant(("K", step, D(base))), premise(2, (base,)))
    return under(constant(use_step), hold)


def shorter(f, g):
    assert infer(f)[1] == infer(g)[1]
    return min((f, g), key=lambda p: leaves(infer(p)[0]))


@cache
def embed(x, target, reuse):
    if x == target:
        return constant(identity(D(x)))
    if reuse and (hit := block(target)):
        f = expansion(target, *hit)
        if reuse is True:
            return f
        return shorter(f, embed(x, target, False))
    _, l, r = target
    if x in atoms(l):
        return compose_under(premise(1, (l, r)), embed(x, l, reuse))
    return compose_under(premise(2, (l, r)), embed(x, r, reuse))


@cache
def derive(source, target, reuse=True):
    if source == target:
        return constant(identity(D(source)))
    if isinstance(source, str):
        return embed(source, target, reuse)
    by_power = None
    if reuse and (hit := block(source)):
        by_power = compose_under(embed(hit[0], target, reuse), contraction(source, *hit))
        if reuse is True:
            return by_power
    _, l, r = source
    branch = premise(0, (l, r, D(target)))
    split = under(under(branch, derive(l, target, reuse)), derive(r, target, reuse))
    return shorter(by_power, split) if by_power else split


def certify(source, target, *, reuse=True):
    if not atoms(source) <= atoms(target):
        raise ValueError("a source factor has no target occurrence")
    claim = arr(*ENV, D(source), D(target))
    proof = derive(source, target, reuse)
    for x in sorted(atoms(target)):
        proof = ("generalize", x, proof)
        claim = all_of(x, claim)
    return check(proof, claim)

def join(ts):
    it = list(reversed(ts))
    result = it[0]
    for t in it[1:]:
        result = mul(t, result)
    return result


def pair(u, v):
    assert u.keys() == v.keys()
    # Fresh atom names avoid all binders used in the two imported theorems.
    names = {p: "f"+chr(97+i) for i, p in enumerate(sorted(u))}
    return tuple(join([join([names[p]]*counts[p]) for p in sorted(names)])
                 for counts in (u, v))


def samples():
    for p, n in compare(GROUPS)[0]:
        yield p, pair(record(p), record(n))
    p, n, delta = large_pair()
    r = dict(factors(p+1))
    r[p] = 1
    s = {q: e+delta.get(q, 0) for q, e in r.items()}
    assert prod(q**e for q, e in s.items()) == n*(n+1)
    yield p, pair(r, s)


def endpoint(t, choose):
    while not isinstance(t, str):
        t = t[choose]
    return t


def trace(t, d):
    """Read a formal injection from one occurrence, with l and r still open."""
    while d != "d":
        letter, d = d
        assert letter in ("l", "r")
        t = t[1 if letter == "l" else 2]
    return t

def audit():
    lengths, costs, simple, direct = [], [], [], []
    hybrid, steps = [], []
    for _, (a, b) in samples():
        for x, y in ((a, b), (b, a)):
            t = certify(x, y)
            plain = certify(x, y, reuse=False)
            simple.append(leaves(plain))
            direct.append(reduce_both(app(plain, 'q', 'l', 'r', 'd'))[1])
            lengths.append(leaves(t))
            _, cost = reduce_both(app(t, "q", "l", "r", "d"))
            costs.append(cost)
            chosen = certify(x, y, reuse="short")
            hybrid.append(leaves(chosen))
            assert hybrid[-1] <= min(lengths[-1], simple[-1])
            steps.append(reduce_both(app(chosen, "q", "l", "r", "d"))[1])
            # Diagnostic substitutions for q, not universal proofs of primality.
            for i, choose in ((1, K), (2, (K, I))):
                d, _ = reduce_both(app(t, choose, "l", "r", "d"))
                assert endpoint(trace(y, d), i) == endpoint(x, i)
    print(len(lengths), "implications, largest SK tree", max(lengths),
          "largest open reduction", max(costs), "total contractions", sum(costs))
    assert len(lengths) == 44
    for units, old, new in (("leaves", simple, lengths), ("contractions", direct, costs)):
        print(units, "direct", sum(old), "powers", sum(new),
              "strict savings", sum(a>b for a, b in zip(old, new)),
              "best of two", sum(min(a, b) for a, b in zip(old, new)))
    print("Local choice by size", sum(hybrid), "leaves", sum(steps), "contractions")
    xs = [join(row) for k in range(1, 5) for row in product(("fa", "fb"), repeat=k)]
    valid = 0
    for x, y in product(xs, repeat=2):
        if atoms(x) <= atoms(y):
            certify(x, y)
            valid += 1
        else:
            try:
                certify(x, y)
            except ValueError:
                continue
            raise AssertionError("missed a distinguishing assignment")
    assert valid == 692
    # A nontrivial inclusion, its false converse and a forged derivation.
    a, b = "fa", "fb"
    certify(a, mul(a, b))
    try:
        certify(mul(a, b), a)
    except ValueError:
        pass
    else:
        raise AssertionError("missing factor")
    try:
        check(derive(a, a), arr(*ENV, D(mul(a, b)), D(a)))
    except Invalid:
        pass
    else:
        raise AssertionError("forged type")


if __name__ == "__main__":
    audit()
