"""Classify joint implementations of specified open actions by argument demand.

Each unknown has an equation X(x1,...,xr)=p on distinct free symbols,
with p built from these symbols and application alone. Other observations
also require pure variable trees. The result describes unbounded classes
of closed SK terms, separately from the bounded synthesis API.
"""
import argparse
from collections import deque
from dataclasses import dataclass
from math import prod

from book_replay import I, K, S
from clock_bit import abstract
from equation_terms import Combinator, Free, Unknown, atoms, parse, show
from sk_engine import try_reduce


def waiting(n):
    """A closed SK identity that requires n extra arguments to expose its input."""
    if type(n) is not int or n < 0:
        raise ValueError("expected a natural number")
    value = I
    for _ in range(n):
        value = S, (K, value)
    return value


def spine(t):
    args = []
    while isinstance(t, tuple):
        t, x = t
        args.append(x)
    return t, tuple(reversed(args))


def pure(t):
    return all(isinstance(x, Free) for x in atoms(t))


def instantiate(t, env):
    if isinstance(t, tuple):
        return instantiate(t[0], env), instantiate(t[1], env)
    return env[t]


def kernel(t, env):
    if isinstance(t, tuple):
        return kernel(t[0], env), kernel(t[1], env)
    if isinstance(t, Combinator):
        return t.value
    if isinstance(t, Free):
        # The engine reserves raw "s" and "k". No parsed name can be captured.
        return "var:" + t.name
    if isinstance(t, Unknown):
        return env[t.name]
    raise ValueError("unexpected atom")


@dataclass(frozen=True)
class Action:
    name: str
    arguments: tuple
    result: object
    minimum: int
    prefix: object

    @property
    def maximum(self):
        return len(self.arguments)

    @classmethod
    def read(cls, term, target):
        root, args = spine(term)
        if (not isinstance(root, Unknown) or not args or len(set(args)) != len(args)
                or not all(isinstance(a, Free) for a in args) or not atoms(target) <= set(args)):
            return None
        body = target
        n = len(args)
        while (n > 1 and isinstance(body, tuple) and body[1] == args[n-1]
               and args[n-1] not in atoms(body[0])):
            n -= 1
            body = body[0]
        return cls(root.name, args, target, n, body)

    def body(self, depth):
        if type(depth) is not int or not self.minimum <= depth <= self.maximum:
            raise ValueError("inadmissible argument count")
        term = self.prefix
        for x in self.arguments[self.minimum:depth]:
            term = term, x
        return term

    def witness(self, depth):
        if type(depth) is not int or not self.minimum <= depth <= self.maximum:
            raise ValueError("inadmissible argument count")
        names = tuple(kernel(x, {}) for x in self.arguments[:self.minimum])
        # The prefix cannot expose its head any sooner. Delay its entire spine
        # when a later exposure is requested, keeping the same open action.
        base = abstract(names, kernel(self.prefix, {}))
        if not atoms(base) <= {S, K}:
            raise AssertionError("witness must be closed")
        if depth == self.minimum:
            return base
        if base == I:
            return waiting(depth - 1)
        return waiting(depth), base


@dataclass
class Outcome:
    status: str
    steps: int
    visits: int
    caps: dict
    reason: str


def repeated_need(head, args, recent):
    """Minimum leading stack segment consumed since an earlier head.

    Stack entries at the bottom remain in place. An old checkpoint needs
    only its other arguments to recur. Object identity is sufficient and
    avoids comparing or hashing arbitrarily large copied terms.
    """
    untouched = len(args)
    for period, (old, count, arity, prefix) in enumerate(reversed(recent), 1):
        untouched = min(untouched, count - arity)
        needed = count - untouched
        # The reproduced arguments must all come from the contraction,
        # never from the untouched tail. G G G x -> G G x for G a = a
        # consumes one G even though its first two symbols look unchanged.
        if (head == old and len(args) >= count and needed <= len(prefix)
                and all(prefix[i] is args[-i-1] for i in range(needed))):
            return period, needed
    return None


def demand(term, target, actions, budget, *, detect_loops=True):
    """Compare to a known pure tree. Delay entering arguments until required."""
    steps, visits = 0, 0
    caps = {}
    pending = [(term, target)]
    while pending:
        head, goal = pending.pop()
        recent = deque(maxlen=32)
        args = []
        while True:
            while isinstance(head, tuple):
                head, x = head
                args.append(x)
            if isinstance(head, Free):
                goal_head, children = spine(goal)
                if head != goal_head or len(args) != len(children):
                    return Outcome("refuted", steps, visits, caps, "different free head or arity")
                pending.extend(zip(args, reversed(children), strict=True))
                break
            if isinstance(head, Unknown):
                action = actions[head.name]
                arity = action.minimum
            elif isinstance(head, Combinator):
                arity = 3 if head == Combinator.S else 2
            else:
                raise ValueError("expected a parsed expression")
            if len(args) < arity:
                why = f"{show(head)} needs at least {arity} arguments, received {len(args)}"
                return Outcome("refuted", steps, visits, caps, why)
            if detect_loops:
                cycle = repeated_need(head, args, recent)
                if cycle is not None:
                    period, width = cycle
                    why = f"head repeats with {width} required arguments after {period} steps"
                    return Outcome("refuted", steps, visits, caps, why)
            if steps == budget:
                return Outcome("unknown", steps, visits, caps, "macro budget exhausted")
            if detect_loops:
                recent.append((head, len(args), arity, tuple(reversed(args[-32:]))))
            steps += 1
            if isinstance(head, Unknown):
                visits += 1
                caps[head.name] = min(caps.get(head.name, action.maximum), len(args))
                env = {x: args.pop() for x in action.arguments[:arity]}
                head = instantiate(action.prefix, env)
            elif head == Combinator.K:
                head = args.pop()
                args.pop()
            else:
                head, y, z = args.pop(), args.pop(), args.pop()
                args.extend(((y, z), z))
    return Outcome("proved", steps, visits, caps, "pure target reached")


@dataclass
class Classification:
    status: str
    actions: dict
    caps: dict
    outcomes: tuple
    equations: tuple

    @property
    def total(self):
        return prod(a.maximum - a.minimum + 1 for a in self.actions.values())

    @property
    def count(self):
        if self.status == "unknown":
            return None
        if self.status == "refuted":
            return 0
        return prod(self.caps[k] - a.minimum + 1 for k, a in self.actions.items())

    def witness(self, depths=None):
        """An example at any member of the proved box. Default to its latest corner."""
        if self.status != "proved":
            raise ValueError("no certified witness")
        choices = self.caps if depths is None else depths
        if (choices.keys() != self.actions.keys()
                or any(not a.minimum <= choices[k] <= self.caps[k] for k, a in self.actions.items())):
            raise ValueError("outside the proved box")
        return {k: a.witness(choices[k]) for k, a in self.actions.items()}

    def replay(self, budget=10000, depths=None):
        """Return per-law ordinary SK costs. None is an unresolved replay."""
        env = self.witness(depths)
        results = []
        for term, goal in self.equations:
            observed = try_reduce(kernel(term, env), budget)
            if observed.status == "unknown":
                results.append(None)
            elif observed.value == kernel(goal, {}):
                results.append(observed.steps)
            else:
                raise AssertionError("macro result failed on a concrete SK witness")
        return tuple(results)


def classify(names, laws, budget=10000):
    names = tuple(names)
    symbols = set(names)
    if (type(budget) is not int or budget < 0 or not symbols or len(symbols) != len(names)
            or symbols & {"S", "K"} or not all(x.isidentifier() for x in names)):
        raise ValueError("use distinct operator names other than S and K and a nonnegative budget")
    equations = []
    actions = {}
    for text in laws:
        left, right = parse(text, symbols, {})
        if not pure(right):
            if not pure(left):
                raise ValueError("each equation must have a side made solely of free variables")
            left, right = right, left
        equations.append((left, right))
        action = Action.read(left, right)
        if action is not None:
            old = actions.get(action.name)
            if old is None or action.maximum > old.maximum:
                actions[action.name] = action
    if actions.keys() != symbols:
        missing = ", ".join(sorted(symbols - actions.keys()))
        raise ValueError(f"missing open action on distinct arguments for {missing}")
    outcomes = tuple(demand(t, p, actions, budget) for t, p in equations)
    status = "proved"
    caps = {k: a.maximum for k, a in actions.items()}
    for result in outcomes:
        if result.status == "refuted":
            status = "refuted"
        elif result.status == "unknown" and status != "refuted":
            status = "unknown"
        for k, depth in result.caps.items():
            caps[k] = min(caps[k], depth)
    return Classification(status, actions, caps if status == "proved" else {}, outcomes, tuple(equations))


def main(argv=None, *, prog=None):
    p = argparse.ArgumentParser(prog=prog, description=__doc__, allow_abbrev=False)
    p.add_argument("names", help="comma-separated unknowns")
    p.add_argument("laws", nargs="+")
    p.add_argument("--steps", type=int, default=10000, help="macro steps per equation")
    p.add_argument("--replay", type=int, default=10000, help="ordinary SK steps per witness check")
    p.add_argument("--trace", action="store_true")
    args = p.parse_args(argv)
    try:
        if args.replay < 0:
            raise ValueError("expected a nonnegative replay budget")
        solved = classify(args.names.split(","), args.laws, args.steps)
    except (SyntaxError, ValueError, RecursionError) as exc:
        p.error(str(exc) + ". For general bounded search use synthesize.py without --actions.")
    print(solved.status, "depth profiles", solved.count, "of", solved.total)
    for eq, outcome in zip(args.laws, solved.outcomes, strict=True):
        if args.trace or outcome.status != "proved":
            print(eq, outcome.status, outcome.reason, "steps", outcome.steps, "uses", outcome.caps)
    if solved.status == "proved":
        env = solved.witness()
        for name, a in solved.actions.items():
            print(name, "depth", a.minimum, "through", solved.caps[name], "example", show(env[name]))
        costs = solved.replay(args.replay)
        print("ordinary SK steps", ["unknown" if x is None else x for x in costs])


if __name__ == "__main__":
    main()
