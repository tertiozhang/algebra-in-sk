"""Typed bracket abstraction. Temporary names never reach sk_evidence.check."""
from functools import cache

from sk_evidence import apply, arr, identity, infer, require, specialize


def var(name, formula):
    return ("input", name, formula)


@cache
def context(expr):
    if expr[0] == "input":
        return frozenset((expr,)), expr[2]
    if expr[0] == "app":
        left, function = context(expr[1])
        right, operand = context(expr[2])
        require(function[0] == "->" and function[1] == operand)
        return left | right, function[2]
    return frozenset(), infer(expr)[1]


def use(expr, *ws):
    """Use a polymorphic argument, retaining its original input type."""
    arg = context(expr)[1]
    result = specialize(arg, ws)
    return apply(("domain", identity(result), arg, ws), expr)


def close(params, body):
    for x in reversed(params):
        body = abstract(x, body)
    return body


@cache
def abstract(x, body):
    inputs, result = context(body)
    t = x[2]
    if x == body:
        return identity(t)
    if x not in inputs:
        return apply(("K", result, t), body)
    _, f, arg = body
    if arg == x and x not in context(f)[0]:
        # Eta-short construction, checked by ordinary application typing.
        return f
    return apply(("S", t, context(arg)[1], result), abstract(x, f), abstract(x, arg))


def quantify(params, variables, body):
    """Quantify at the result after abstracting all the indicated assumptions."""
    proof = close(params, body)
    for x in reversed(variables):
        proof = ("range", x, proof, len(params))
    infer(proof)
    return proof
