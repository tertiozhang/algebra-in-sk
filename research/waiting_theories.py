"""All extra equational laws on top of the two waiting axioms I and H.

A boundary represents *permitted subalgebras*. The integer limit n allows
chains C_0 through C_n. The flag permits the two-point join J. The common
unbounded case is represented by (inf, True). Read waiting_theories.md.
"""
from dataclasses import dataclass
from math import inf

from waiting_identities import depths, power, x, z


@dataclass(frozen=True)
class Boundary:
    limit: int | float = inf
    join: bool = True

    def __post_init__(self):
        finite = type(self.limit) is int and self.limit >= 0
        top = self.limit == inf and self.join
        if type(self.join) is not bool or not (finite or top):
            raise ValueError("use a natural limit or the common unbounded case")

    def __and__(self, other):
        return Boundary(min(self.limit, other.limit), self.join and other.join)

    def permits(self, other):
        return other.limit <= self.limit and (not other.join or self.join)

    def law(self):
        """One equation defining this boundary relative to I, H, or None."""
        n = self.limit
        if n == inf:
            return None
        if n == 0:
            return ((x, z), (z, x)) if self.join else (x, z)
        p = power(x, z, n)
        return p, (p, z) if self.join else z

    def elements(self):
        """A smallest single model generating this finite-limit theory."""
        if self.limit == inf:
            raise ValueError("the unbounded theory has no finite generator")
        return tuple(range(self.limit+1))+((inf,) if self.join else ())

    def table(self):
        """Integer indices, with the optional last index representing infinity."""
        carrier = self.elements()
        indices = {x: i for i, x in enumerate(carrier)}
        return tuple(tuple(indices[max(i-1, j)] for j in carrier) for i in carrier)


JOIN = Boundary(0, True)
RIGHT = Boundary(1, False)


@dataclass(frozen=True)
class Difference:
    """A chain bound with a witnessing variable and a possible join witness."""
    bound: Boundary
    finite: str | None
    missing: str | None

    def refute(self, assumptions):
        """Return a smallest countermodel, or None for a consequence."""
        if assumptions.join and self.missing is not None:
            return Countermodel(JOIN, self.missing)
        if assumptions.limit > self.bound.limit:
            return Countermodel(Boundary(self.bound.limit+1, False), self.finite)
        return None


@dataclass(frozen=True)
class Countermodel:
    model: Boundary
    variable: str

    def input(self, name):
        top = inf if self.model.join else self.model.limit
        return top if name == self.variable else 0


def difference(a, b):
    p, q = depths(a), depths(b)
    missing = set(p) ^ set(q)
    least, label = min(((d, name) for r, s in ((p, q), (q, p))
                        for name, d in r.items() if d < s.get(name, inf)),
                       default=(inf, None))
    return Difference(Boundary(least, not missing), label, min(missing, default=None))


def classify(axioms=()):
    result = Boundary()
    for pair in axioms:
        result &= difference(*pair).bound
    return result


def refute(axioms, conclusion):
    """Decide universal-law implication relative to I and H.

    Every premise is a separate universal identity, not a hypothesis about
    the same assignment used in the conclusion. None means it follows.
    """
    return difference(*conclusion).refute(classify(axioms))


def extract(table):
    """Find the largest chain and an optional join inside a finite I,H model.

    The table is indexed by integers starting at zero. The promise that this
    is a model of I,H is required. Chains are returned in ascending order.
    """
    if not table:
        raise ValueError("a nonempty model is required")
    chain, join = (0,), ()
    for a, row in enumerate(table):
        for b, t in enumerate(row):
            u = table[b][a]
            if a != b and t == u == b:
                join = (a, b)
            if u == t:
                continue
            path = [u, t]
            while table[path[-1]][b] != path[-1]:
                path.append(table[path[-1]][b])
                if len(path) > len(table):
                    raise ValueError("not a model of the waiting laws")
            if len(path) > len(chain):
                chain = tuple(reversed(path))
    return chain, join


def theory(table):
    chain, join = extract(table)
    return Boundary(len(chain)-1, bool(join))


def cheapest(bound):
    """Additional applications needed, given I,H. No cost for the full class."""
    n = bound.limit
    if n == inf:
        return 0
    if not bound.join:
        return n
    return 2 if n == 0 else 2*n+1


def multiplicity(bound):
    """Number of optimal nonredundant extra laws up to renaming and reversal."""
    if bound.limit == inf:
        return 0  # No extra law is needed.
    if not bound.join or not bound.limit:
        return 1
    counts = [1]
    for _ in range(bound.limit):
        middle = [k*k*counts[k]+counts[k-1] for k in range(1, len(counts))]
        counts = [0, *middle, counts[-1]]
    return sum(k*count for k, count in enumerate(counts))


def shortest(bound):
    """Generate the additional axioms achieving the lower bound, once each."""
    n = bound.limit
    if n == inf:
        return
    if not bound.join or not n:
        yield bound.law()
        return

    def comb(sequence):
        term = x
        for letter in reversed(sequence):
            term = term, letter
        return term

    def grow(a, b, old):
        if len(a) == n:
            for extra in old:
                yield comb(a), comb(b+(extra,))
            return
        fresh = f"v{len(old)}"
        yield from grow(a+(fresh,), b+(fresh,), old+(fresh,))
        for i in old:
            for j in old:
                yield from grow(a+(i,), b+(j,), old)

    yield from grow((), (), ())
