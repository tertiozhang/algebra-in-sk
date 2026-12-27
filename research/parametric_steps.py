"""Certify exact SK step counts for families of repeated contexts.

Repeat("r", f, x) stands for f^r x (nesting the application of f).
A return to the open tail with the entire argument stack unchanged
certifies one iteration, including the cost of any nested iterations.
See sk_law_compression.md for the induction.
"""
from collections import Counter
from dataclasses import dataclass
from math import prod


class Unresolved(RuntimeError):
    """No certificate with this method and budget. No negative conclusion."""


def validate(term, repeats):
    todo, seen = [term], set()
    while todo:
        t = todo.pop()
        if isinstance(t, tuple) and len(t) == 2:
            if id(t) not in seen:
                seen.add(id(t))
                todo.extend(t)
        elif not (isinstance(t, str) or (repeats and isinstance(t, Repeat))):
            raise ValueError("expected an SK expression with optional inert symbols")


@dataclass(frozen=True, eq=False)
class Repeat:
    name: str
    prefix: object
    seed: object

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name:
            raise ValueError("give the repetition parameter a name")
        validate(self.prefix, False)
        validate(self.seed, False)

    def at(self, n):
        if type(n) is not int or n < 0:
            raise ValueError("natural repetition count required")
        t = self.seed
        for _ in range(n):
            t = self.prefix, t
        return t


@dataclass
class Certificate:
    normal: object
    coefficients: Counter
    traces: Counter

    def steps(self, **counts):
        if any(type(n) is not int or n < 0 for n in counts.values()):
            raise ValueError("natural repetition counts required")
        return sum(c * prod(counts[var] for var in monomial)
                   for monomial, c in self.coefficients.items())


def same_stack(a, b):
    """Check syntax, including the identities of open tails and parameters."""
    if len(a) != len(b):
        return False
    todo = list(zip(a, b))
    seen = set()
    while todo:
        x, y = todo.pop()
        if x is y:
            continue
        if isinstance(x, tuple) and isinstance(y, tuple):
            key = id(x), id(y)
            if key not in seen:
                seen.add(key)
                todo.extend(zip(x, y))
        elif x != y:
            return False
    return True


def certify(term, budget=3000000, layers=12):
    """Return a checked multivariate cost polynomial or raise Unresolved.

    The budget is for the finite symbolic replay (including all its open
    tests). It imposes no bound on the parameter values certified.
    """
    if any(type(n) is not int or n < 0 for n in (budget, layers)):
        raise ValueError("natural budgets required")
    validate(term, True)
    costs, traces = Counter(), Counter()
    left = budget

    def head(t, stack, powers):
        nonlocal left
        if len(powers) > layers:
            raise Unresolved("nested tests exceed the layer budget")
        args = list(stack)
        steps = 0
        while True:
            while isinstance(t, tuple):
                t, z = t
                args.append(z)
            if isinstance(t, Repeat):
                tail = object()
                nested = tuple(sorted((*powers, t.name)))
                end, after = head((t.prefix, tail), args, nested)
                if end is not tail or not same_stack(args, after):
                    raise Unresolved("the open iteration did not restore the stack")
                t = t.seed
                continue
            if t == "k" and len(args) >= 2:
                t = args.pop()
                args.pop()
            elif t == "s" and len(args) >= 3:
                t, y, z = args.pop(), args.pop(), args.pop()
                args.extend(((y, z), z))
            else:
                costs[powers] += steps
                traces[powers, steps] += 1
                return t, args
            if left == 0:
                raise Unresolved("symbolic contraction budget exhausted")
            left -= 1
            steps += 1

    # A neutral head has no redex above any of its children.
    pending, values, join = [term], [], object()
    while pending:
        t = pending.pop()
        if t is join:
            right = values.pop()
            values[-1] = values[-1], right
        else:
            atom, stack = head(t, (), ())
            values.append(atom)
            for child in stack:
                pending.extend((join, child))
    if len(values) != 1:
        raise AssertionError("unfinished syntax reconstruction")
    return Certificate(values[0], costs, traces)
