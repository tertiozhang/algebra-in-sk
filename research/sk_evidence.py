"""A small annotated SK proof checker for implication and universal quantifiers.

Object variables are lowercase names. D is a fixed unary predicate, P a
predicate variable and Z a proposition variable. Products and differences
are object syntax only. No arithmetic oracle.
"""
from functools import cache
from natural_numbers import K, S

class Invalid(ValueError):
    pass


def require(ok):
    if not ok:
        raise Invalid("ill-formed certificate or type mismatch")


def arr(a, *rest):
    return ("->", a, arr(*rest)) if rest else a


def all_of(x, body):
    return ("all", x, body)


def name(x):
    return isinstance(x, str) and x.isalpha() and x.islower()


def objects(t):
    if name(t):
        return {t}
    require(isinstance(t, tuple) and len(t) == 3 and t[0] in ("*", "-"))
    return objects(t[1]) | objects(t[2])


@cache
def free(f):
    if f == "Z":
        return frozenset({"Z"})
    require(isinstance(f, tuple))
    match f:
        case ("D" | "P", t):
            return frozenset(objects(t) | ({"P"} if f[0] == "P" else set()))
        case ("->", a, b):
            return free(a) | free(b)
        case ("all", x, body):
            require(name(x) or x in ("P", "Z"))
            return free(body) - {x}
    raise Invalid("unknown formula")


def subst(body, x, value):
    """Substitution. Reject potential capture instead of silently renaming."""
    if x == "Z":
        avoid = free(value)
    elif x == "P":
        require(isinstance(value, tuple) and len(value) == 2 and name(value[0]))
        avoid = free(value[1]) - {value[0]}
    else:
        require(name(x))
        avoid = objects(value)

    def obj(t):
        if name(t):
            return value if t == x else t
        return (t[0], obj(t[1]), obj(t[2]))

    def visit(f):
        if x not in free(f):
            return f
        if f == "Z":
            return value
        if f[0] == "all":
            require(f[1] not in avoid)
            return all_of(f[1], visit(f[2]))
        if f[0] == "->":
            return arr(visit(f[1]), visit(f[2]))
        if x == "P":
            return subst(value[1], value[0], f[1])
        return (f[0], obj(f[1]))
    return visit(body)


def specialize(formula, witnesses):
    for w in witnesses:
        require(isinstance(formula, tuple) and formula[0] == "all")
        formula = subst(formula[2], formula[1], w)
    return formula


def quantify_result(f, x, depth):
    """Move generalization past exactly depth fixed assumptions."""
    require(type(depth) is int and depth >= 0)
    if not depth:
        return all_of(x, f)
    require(f[0] == "->" and x not in free(f[1]))
    return arr(f[1], quantify_result(f[2], x, depth-1))


@cache
def infer(proof):
    """Return the erased pure SK tree and the exact formula it proves.

    All proof nodes are closed terms. Open object names denote parameters.
    Quantifier rules leave the computation unchanged.
    """
    require(isinstance(proof, tuple))
    match proof:
        case ("K", a, b):
            term, result = K, arr(a, b, a)
        case ("S", a, b, c):
            term, result = S, arr(arr(a, b, c), arr(a, b), a, c)
        case ("app", left, right):
            u, f = infer(left)
            v, arg = infer(right)
            require(isinstance(f, tuple) and f[0] == "->" and f[1] == arg)
            term, result = (u, v), f[2]
        case ("generalize", x, child):
            term, f = infer(child)
            result = all_of(x, f)
        case ("use", child, ws):
            term, f = infer(child)
            result = specialize(f, ws)
        case ("domain", child, universal, ws):
            # If A specializes to B, a proof of B -> C also takes A.
            term, f = infer(child)
            free(universal)
            require(f[0] == "->" and specialize(universal, ws) == f[1])
            result = arr(universal, f[2])
        case ("range", x, child):
            # From A -> B(x) infer A -> forall x. B(x) if x is fresh for A.
            term, f = infer(child)
            result = quantify_result(f, x, 1)
        case ("range", x, child, depth):
            term, f = infer(child)
            result = quantify_result(f, x, depth)
        case _:
            raise Invalid("unknown proof rule")
    free(result)
    return term, result


def check(proof, claim):
    term, formula = infer(proof)
    require(formula == claim)
    return term


def apply(f, *args):
    for t in args:
        f = ("app", f, t)
    return f


def identity(a):
    return apply(("S", a, arr(a, a), a),
                 ("K", a, arr(a, a)), ("K", a, a))


def compose(g, f):
    """A builder. The trusted check still sees all S, K and application nodes."""
    _, (op, a, b) = infer(f)
    _, (op2, b2, c) = infer(g)
    require(op == op2 == "->" and b == b2)
    return apply(("S", a, b, c), apply(("K", arr(b, c), a), g), f)
