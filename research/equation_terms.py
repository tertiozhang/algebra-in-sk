"""Equation syntax. A name's spelling never determines a term's role after parsing."""
import ast
from dataclasses import dataclass
from enum import Enum

import paradox
from paradox import app


class Combinator(Enum):
    S = paradox.S
    K = paradox.K


@dataclass(frozen=True, slots=True)
class Unknown:
    """Operator to solve for, with one binding shared across all equations."""

    name: str


@dataclass(frozen=True, slots=True)
class Free:
    """Arbitrary input. The equations must hold for every substitution."""

    name: str


@dataclass(frozen=True, slots=True)
class Hole:
    """Unfilled subtree. The constraints determine how much must be specified.

    Copies with the same owner and path share a filling. Leaving a hole
    open is no evidence that every legal filling satisfies all equations.
    """

    owner: str
    path: str = ""

    def left(self):
        return Hole(self.owner, self.path + "0")

    def right(self):
        return Hole(self.owner, self.path + "1")


def parse(text, names, arities):
    def read(node, source):
        if isinstance(node, ast.Name):
            # Python normalizes ast.Name.id (e.g. the Kelvin sign to K).
            # Mathematical symbols here are identified by their exact spelling.
            name = ast.get_source_segment(source, node)
            if name in Combinator.__members__:
                return Combinator[name]
            if name in names:
                return Unknown(name)
            return Free(name)
        if isinstance(node, ast.Call) and not node.keywords and node.args:
            head = read(node.func, source)
            return app(head, *(read(a, source) for a in node.args))
        raise ValueError("Expected a symbol or application such as F(x,y)")

    if text.count("=") != 1:
        raise ValueError("Expected a single equality")
    sides = (s.strip() for s in text.split("="))
    equation = tuple(read(ast.parse(s, mode="eval").body, s) for s in sides)

    # Count arguments on the SK tree so F(x,y) and F(x)(y) have the same
    # candidate domain. Each argument begins a separate application spine.
    pending = list(equation)
    while pending:
        head = pending.pop()
        count = 0
        while isinstance(head, tuple):
            head, argument = head
            pending.append(argument)
            count += 1
        if isinstance(head, Unknown):
            arities[head.name] = max(arities.get(head.name, 0), count)
    return equation


def atoms(t):
    if isinstance(t, tuple):
        return atoms(t[0]) | atoms(t[1])
    return {t}


def subst(t, env):
    """Lower literals to the SK kernel and instantiate only Unknown nodes."""
    if isinstance(t, Unknown):
        return env.get(t.name, t)
    if isinstance(t, Combinator):
        return t.value
    if isinstance(t, tuple):
        return subst(t[0], env), subst(t[1], env)
    return t


def show(t):
    if isinstance(t, tuple):
        return "(" + show(t[0]) + " " + show(t[1]) + ")"
    if isinstance(t, Hole):
        return "□" + t.owner + (":" + t.path if t.path else "")
    if isinstance(t, (Combinator, Free, Unknown)):
        return t.name
    return t.upper() if t in (paradox.S, paradox.K) else t
