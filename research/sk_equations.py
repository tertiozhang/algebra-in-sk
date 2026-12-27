"""A closed SK program checks a list of equational moves on encoded syntax.

The list contains just a rule, direction and path per move. The term
does the matching, checks repetitions and reconstructs each next tree.
"""
from dataclasses import dataclass
from functools import cache

from book_replay import I, K, app
from clock_bit import abstract
from natural_numbers import numeral
from sk_engine import try_reduce
from strong_divisibility import EQUAL
from waiting_identities import H, ID, leaves

TRUE, FALSE = K, (K, I)
FAIL_ONE, FAIL_TWO = (K, FALSE), (K, (K, FALSE))
LEAF = abstract("xlb", ("l", "x"))
NODE = abstract("xylb", app("b", "x", "y"))


def equality():
    # Compare arbitrary finite syntax trees, including their variable labels.
    at_leaf = abstract("i", app("b", ("eq", "i"), FAIL_TWO))
    both = abstract("uv", app("g", "g", "l", "u", app("g", "g", "r", "v"), FALSE))
    at_node = abstract("lr", app("b", FAIL_ONE, both))
    worker = abstract(("eq", "g", "a", "b"), app("a", at_leaf, at_node)), EQUAL
    return worker, worker


SAME = equality()


def encode(t, labels):
    if isinstance(t, str):
        return LEAF, numeral(labels[t])
    if not isinstance(t, tuple) or len(t) != 2:
        raise ValueError("a variable or an application is required")
    return app(NODE, encode(t[0], labels), encode(t[1], labels))


def endpoints(a, b):
    pending, names = [a, b], set()
    while pending:
        u = pending.pop()
        if isinstance(u, str):
            names.add(u)
        elif isinstance(u, tuple) and len(u) == 2:
            pending.extend(u)
        else:
            raise ValueError("a variable or binary application is required")
    labels = {v: i for i, v in enumerate(sorted(names))}
    return encode(a, labels), encode(b, labels)


def compile_rule(lhs, rhs):
    """Construct a matcher for one orientation without seeing the proof inputs."""
    if set(leaves(lhs)) != set(leaves(rhs)):
        raise ValueError("both directions must preserve variable support")

    def emit(pattern, env):
        if isinstance(pattern, str):
            return env[pattern]
        return app(NODE, emit(pattern[0], env), emit(pattern[1], env))

    def visit(tasks, env, depth):
        if not tasks:
            return "next", emit(rhs, env)
        (p, arg), *remaining = tasks
        if isinstance(p, str):
            if p in env:
                return app(SAME, env[p], arg, visit(remaining, env, depth), FALSE)
            return visit(remaining, {**env, p: arg}, depth)
        u, v = f"a{depth}", f"b{depth}"
        body = visit([(p[0], u), (p[1], v), *remaining], env, depth+1)
        return app(arg, FAIL_ONE, abstract((u, v), body))

    body = visit([(lhs, "root")], {}, 0)
    return abstract(("next", "root"), body)


def descend(left):
    """Lift any checked move f under the left or right child of an application."""
    rebuild = app(NODE, "w", "b") if left else app(NODE, "a", "w")
    again = abstract("w", ("j", rebuild))
    branch = abstract("ab", app("f", again, "a" if left else "b"))
    return abstract("fju", app("u", FAIL_ONE, branch))


LEFT, RIGHT = descend(True), descend(False)
END = abstract("fj", "j")
CONS = abstract("pmfj", app("f", "p", app("m", "f", "j")))
EMPTY = K, TRUE
ROW = abstract(("a", "b", "p", "r", "check"),
               app("check", "a", "b", "p", ("r", "check"), FALSE))


@dataclass(frozen=True)
class Kernel:
    rules: tuple
    program: object
    labels: tuple
    directions: tuple
    paths: tuple

    def instruction(self, move):
        if (move.law not in self.labels or type(move.reverse) is not bool
                or not isinstance(move.path, str)):
            raise ValueError("expected an enabled rule and a direction")
        i = self.labels.index(move.law)
        action = self.directions[2*i+int(move.reverse)]
        for letter in reversed(move.path):
            if letter not in ("L", "R"):
                raise ValueError("paths consist of L and R")
            action = self.paths[int(letter == "R")], action
        return action

    def sequence(self, moves):
        code = END
        for move in reversed(moves):
            code = app(CONS, self.instruction(move), code)
        return code

    def payload(self, proof):
        a, b = endpoints(proof.start, proof.goal)
        return a, b, self.sequence(proof.steps)

    def call(self, proof):
        """A closed term returning a selector. No host execution of the steps."""
        return app(self.program, *self.payload(proof))

    def batch(self, proofs):
        """Check a batch with one occurrence of the kernel in the syntax."""
        rows = EMPTY
        for p in reversed(proofs):
            rows = app(ROW, *self.payload(p), rows)
        return rows, self.program


@cache
def kernel(axiom=H, lemmas=()):
    """Specialize to two axioms, optionally adding explicitly given equations."""
    rules = (("I", ID), ("H", axiom), *lemmas)
    labels = tuple(label for label, _ in rules)
    if len(set(labels)) != len(labels):
        raise ValueError("duplicate rule name")
    ops = [compile_rule(*e) for _, rule in rules for e in (rule, rule[::-1])]
    args = tuple(f"op{i}" for i in range(len(ops))) + ("left", "right")
    directions = tuple(abstract(args, v) for v in args[:-2])
    paths = tuple(abstract(("p", *args), (v, app("p", *args))) for v in args[-2:])
    step = abstract("p", app("p", *ops, LEFT, RIGHT))
    program = abstract("uvp", app("p", step, (SAME, "v"), "u"))
    return Kernel(rules, program, labels, directions, paths)


def run(program, budget=2000000):
    """Expose the selector on two distinct inert letters and retain a budget stop."""
    r = try_reduce(app(program, "valid", "invalid"), budget)
    if r.status != "unknown" and r.value not in ("valid", "invalid"):
        raise ValueError("unexpected output of proof checker")
    return r
