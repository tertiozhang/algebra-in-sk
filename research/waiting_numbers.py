"""Classify a closed SK program on numbers represented by argument demand."""
from dataclasses import dataclass

from action_laws import waiting
from book_replay import B, I, K, S, app, bind
from clock_bit import abstract


def require_count(n):
    if type(n) is not int or n < 0:
        raise ValueError("expected a natural number")


def shift(term, amount):
    """Increasing a delay by one uses B. Applying it to I takes one off."""
    for _ in range(abs(amount)):
        term = (B, term) if amount > 0 else (term, I)
    return term


def guard(variable, limit, value):
    """Read this term in a position where no further arguments are available."""
    for _ in range(limit):
        value = K, value
    t = variable, value
    for _ in range(limit):
        t = t, I
    return t


def inputs(arity):
    require_count(arity)
    return tuple(f"input{i}" for i in range(arity))


@dataclass(frozen=True)
class Profile:
    """Nonempty domain. None is an absent shift or an unrestricted coordinate."""
    floor: int
    shifts: tuple
    bounds: tuple

    def __post_init__(self):
        require_count(self.floor)
        if len(self.shifts) != len(self.bounds):
            raise ValueError("use one shift and one bound per input")
        canonical = []
        for a, u in zip(self.shifts, self.bounds, strict=True):
            if u is not None:
                require_count(u)
                if self.floor == 0:
                    raise ValueError("a partial map needs a positive floor")
            if a is not None:
                if type(a) is not int or a > self.floor:
                    raise ValueError("a shift cannot exceed the floor")
                if u is not None and u + a <= self.floor:
                    a = None
            canonical.append(a)
        object.__setattr__(self, "shifts", tuple(canonical))
        object.__setattr__(self, "bounds", tuple(self.bounds))

    @property
    def arity(self):
        return len(self.bounds)

    @property
    def total(self):
        return all(u is None for u in self.bounds)

    def __call__(self, *xs):
        if len(xs) != self.arity:
            raise ValueError("wrong number of inputs")
        for n in xs:
            require_count(n)
        result = self.floor
        for n, a, u in zip(xs, self.shifts, self.bounds, strict=True):
            if u is not None and n > u:
                return None
            if a is not None:
                result = max(result, n + a)
        return result

    def expression(self):
        """Build one SK expression realizing this whole partial operation."""
        variables = inputs(self.arity)
        t = waiting(self.floor)
        for x, a in zip(variables, self.shifts, strict=True):
            if a is not None:
                t = app(B, t, shift(x, a))
        if not self.total:
            # Once the first free letter is exposed, no new arguments
            # can ever reach its second letter. Put all finite tests there.
            child = "b"
            for x, u in zip(variables, self.bounds, strict=True):
                if u is not None:
                    child = guard(x, u, child)
            t = bind("ab", app(t, "a", child))
        return t

    def program(self):
        """A closed witness. No guarantee of a shortest spelling."""
        return abstract(inputs(self.arity), self.expression())


@dataclass(frozen=True)
class Visit:
    index: int
    child: int
    supplied: int
    available: int


@dataclass(frozen=True)
class Analysis:
    status: str
    steps: int
    reason: str
    profile: Profile | None = None
    visits: tuple | None = None


def validate(term, names):
    allowed = set(names) | {S, K}
    if len(allowed) != len(names) + 2 or not all(isinstance(x, str) for x in names):
        raise ValueError("input names must be distinct strings other than the kernel s and k")
    todo, seen = [term], set()
    while todo:
        node = todo.pop()
        if isinstance(node, tuple) and len(node) == 2:
            if id(node) not in seen:
                seen.add(id(node))
                todo.extend(node)
        elif not isinstance(node, str) or node not in allowed:
            raise ValueError("expected a term over S, K and the declared inputs")


def analyze(term, names=(), budget=10000, *, trace=False):
    """Run at the all-zero input. Add fresh arguments only on root demand.

    Return a proof of an empty domain, a complete numeric profile, or
    an inconclusive budget stop. A step is one S, K or input-identity rule.
    The integers used for probes are internal and cannot occur in the input.
    """
    require_count(budget)
    names = tuple(names)
    validate(term, names)
    index = {x: i for i, x in enumerate(names)}
    shifts, bounds = [None] * len(names), [None] * len(names)
    visits = []
    steps = supplied = 0
    # child = 0 denotes the root. Child j must literally return fresh probe j.
    pending = [(0, term)]
    while pending:
        child, head = pending.pop()
        args = []
        while True:
            while isinstance(head, tuple):
                head, x = head
                args.append(x)
            if isinstance(head, int):
                if head != child or len(args) != (0 if child else supplied - 1):
                    return Analysis("empty", steps, "wrong free head or arity",
                                    visits=tuple(visits) if trace else None)
                if not child:
                    pending.extend(zip(range(supplied-1, 0, -1), args, strict=True))
                break
            arity = 3 if head == S else 2 if head == K else 1
            if len(args) < arity:
                if child:
                    return Analysis("empty", steps, "stuck in a required child",
                                    visits=tuple(visits) if trace else None)
                missing = arity - len(args)
                args[:0] = reversed(range(supplied, supplied+missing))
                supplied += missing
            if steps == budget:
                return Analysis("unknown", steps, "macro budget exhausted",
                                visits=tuple(visits) if trace else None)
            steps += 1
            if head == S:
                head, y, z = args.pop(), args.pop(), args.pop()
                args.extend(((y, z), z))
            elif head == K:
                head = args.pop()
                args.pop()
            else:
                i = index[head]
                if trace:
                    visits.append(Visit(i, child, supplied, len(args)))
                if child:
                    u = len(args) - 1
                    bounds[i] = u if bounds[i] is None else min(bounds[i], u)
                else:
                    # Further root probes increase both counts equally.
                    a = supplied - len(args)
                    shifts[i] = a if shifts[i] is None else max(shifts[i], a)
                head = args.pop()
    profile = Profile(supplied-1, tuple(shifts), tuple(bounds))
    return Analysis("proved", steps, "exact waiting profile", profile, tuple(visits) if trace else None)


def classify(program, arity, budget=10000, *, trace=False):
    """Use a closed SK term as an operator of the indicated arity."""
    validate(program, ())
    names = inputs(arity)
    return analyze(app(program, *names), names, budget, trace=trace)
