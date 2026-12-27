"""Which partial operations change when infinite waiting becomes a value?"""
from dataclasses import dataclass
from itertools import combinations
from math import inf

from book_replay import K
from clock_bit import abstract
from waiting_numbers import Profile, analyze, inputs, require_count, shift


def active(p):
    return frozenset(i for i, a in enumerate(p.shifts) if a is not None)


def optional(p):
    return frozenset(i for i, u in enumerate(p.bounds)
                     if u is not None and p.shifts[i] is None)


@dataclass(frozen=True)
class Extension:
    """Nonempty finite restriction. None means undefined, inf is an actual value."""
    finite: Profile
    root: frozenset

    def __post_init__(self):
        p = self.finite
        root = frozenset(self.root)
        if any(type(i) is not int for i in root) or not active(p) <= root <= active(p) | optional(p):
            raise ValueError("incompatible root visits")
        object.__setattr__(self, "root", root)

    def __call__(self, *xs):
        p = self.finite
        if len(xs) != p.arity:
            raise ValueError("wrong number of inputs")
        for n in xs:
            if n != inf:
                require_count(n)
        if any(xs[i] == inf for i in self.root):
            return inf
        if any(u is not None and n > u for u, n in zip(p.bounds, xs, strict=True)):
            return None
        return p(*(0 if n == inf else n for n in xs))

    def wrap(self, term, names, budget=10000):
        """Add visits to a compatible expression without removing existing ones."""
        names = tuple(names)
        old = describe(term, names, budget)
        if old.finite != self.finite or not old.root <= self.root:
            raise ValueError("cannot realize this extension by adding root visits")
        return self._add(term, names, old.root)

    def _add(self, term, names, present):
        p = self.finite
        for i in sorted(self.root - present):
            k = max(0, p.bounds[i] - p.floor - 1)
            term = shift(names[i], -k), term
        return term

    def expression(self):
        """Use the ordinary compiler, then supply exactly the missing root tests."""
        p = self.finite
        return self._add(p.expression(), inputs(p.arity), active(p))

    def program(self):
        return abstract(inputs(self.finite.arity), self.expression())


def extensions(p):
    """Generate every possible extension of a nonempty finite profile once."""
    required = active(p)
    extra = sorted(optional(p))
    for width in range(len(extra)+1):
        for added in combinations(extra, width):
            yield Extension(p, required.union(added))


def from_analysis(r):
    """Read the root visits from a traced successful all-zero run."""
    if r.status != "proved" or r.visits is None:
        raise ValueError("expected a traced, proved nonempty finite restriction")
    root = frozenset(v.index for v in r.visits if not v.child)
    return Extension(r.profile, root)


def describe(t, names, budget=10000):
    """Only classifies expressions with certified nonempty finite restriction."""
    return from_analysis(analyze(t, names, budget, trace=True))


@dataclass(frozen=True)
class EmptyExtension:
    """No finite readings on finite inputs. A missing root means always infinite."""
    arity: int
    root: frozenset | None

    def __post_init__(self):
        require_count(self.arity)
        if self.root is not None:
            root = frozenset(self.root)
            if any(type(i) is not int or not 0 <= i < self.arity for i in root):
                raise ValueError("invalid root visits")
            object.__setattr__(self, "root", root)

    def __call__(self, *xs):
        if len(xs) != self.arity:
            raise ValueError("wrong number of inputs")
        for n in xs:
            if n != inf:
                require_count(n)
        if self.root is None or any(xs[i] == inf for i in self.root):
            return inf
        return None

    def expression(self):
        from waiting_infinity import P
        if self.root is None:
            return P
        names = inputs(self.arity)
        value = K
        for i in sorted(self.root):
            value = names[i], value
        return value

    def program(self):
        return abstract(inputs(self.arity), self.expression())


def empty_extensions(arity):
    """Every extension of the empty finite operation, including constant infinity."""
    require_count(arity)
    yield EmptyExtension(arity, None)
    for width in range(arity+1):
        for subset in combinations(range(arity), width):
            yield EmptyExtension(arity, frozenset(subset))
