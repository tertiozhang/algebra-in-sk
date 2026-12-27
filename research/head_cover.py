"""Finite certificates that a closed SK term never exposes an input.

A stack prefix is kept, and a finite grammar describes the terms at
each position. The checker treats all grammar choices as possible.
"""
from collections import defaultdict, deque
from dataclasses import dataclass
from enum import Enum

from book_replay import I, K, S, app
from equation_terms import atoms
from sk_engine import try_reduce


class Rule(Enum):
    IDENTITY = 1


ID = Rule.IDENTITY


@dataclass(frozen=True)
class Cover:
    width: int
    root: int
    rules: tuple
    states: frozenset


def build(t, width, depth, limit):
    """Try to cover every head transition. Failure is inconclusive.

    Give each original occurrence a private grammar symbol. A newly
    constructed y z in an S step receives a symbol based on the site
    and bounded histories of the three arguments. A symbol can come
    to stand for several possible pairs.
    """
    if min(width, depth, limit) < 1:
        raise ValueError("use positive bounds")
    rules = []

    def read(u):
        if u == I:
            rhs = ID
        elif isinstance(u, str):
            rhs = u
        else:
            rhs = {(read(u[0]), read(u[1]))}
        rules.append(rhs)
        return len(rules)-1

    root = read(t)
    original = len(rules)
    labels = [(i,)*depth for i in range(original)]
    names, history = {}, {}
    seen, pending, uses = set(), deque(), defaultdict(set)

    def schedule(q, args):
        state = (q, args[:width])
        if state not in seen:
            seen.add(state)
            pending.append(state)

    def create(h, x, y, z):
        def tag(k):
            return h, labels[x][k], labels[y][k], labels[z][k]

        key = tag(depth-1)
        if key not in names:
            names[key] = len(rules)
            rules.append(set())
            ids = [original+h]
            for k in range(depth-1):
                ids.append(history.setdefault(tag(k), 2*original+len(history)))
            labels.append(tuple(ids))
        q = names[key]
        if (y, z) not in rules[q]:
            rules[q].add((y, z))
            # Revisit every earlier demand for this newly enlarged language.
            for args in uses[q]:
                schedule(y, (z,) + args)
        return q

    schedule(root, ())
    while pending:
        if len(seen) > limit:
            return None
        h, args = pending.popleft()
        rule = rules[h]
        if isinstance(rule, set):
            uses[h].add(args)
            for left, right in rule:
                schedule(left, (right,) + args)
        elif rule == S and len(args) >= 3:
            x, y, z = args[:3]
            pair = create(h, x, y, z)
            schedule(x, (z, pair) + args[3:])
        elif rule == K and args:
            # With just x known, K x either waits or discards the first
            # unknown argument. After that, x faces an arbitrary suffix.
            schedule(args[0], args[2:])
        elif rule is ID and args:
            schedule(args[0], args[1:])
        else:
            return None
    frozen = tuple(frozenset(r) if isinstance(r, set) else r for r in rules)
    return Cover(width, root, frozen, frozenset(seen))


def verify(term, cert):
    """Independent check using only the final grammar and covered states."""
    def require(condition):
        if not condition:
            raise ValueError("invalid head cover")

    n = len(cert.rules)
    require(cert.width > 0 and 0 <= cert.root < n)
    parents = defaultdict(set)
    for q, rhs in enumerate(cert.rules):
        if isinstance(rhs, frozenset):
            require(len(rhs) > 0)
            for x, y in rhs:
                require(0 <= x < n and 0 <= y < n)
                parents[x, y].add(q)
        else:
            require(rhs is ID or isinstance(rhs, str))
            parents[rhs].add(q)

    def accepts(u):
        if not isinstance(u, tuple):
            return parents[u]
        lhs, rhs = accepts(u[0]), accepts(u[1])
        possible = set(parents[ID]) if u == I else set()
        for x in lhs:
            for y in rhs:
                possible.update(parents[x, y])
        return possible

    require(cert.root in accepts(term))
    require((cert.root, ()) in cert.states)
    for q, stack in cert.states:
        require(0 <= q < n and len(stack) <= cert.width)
        require(all(0 <= v < n for v in stack))
        rule = cert.rules[q]
        if rule is ID:
            require(len(stack) >= 1 and (stack[0], stack[1:]) in cert.states)
        elif rule == K:
            require(len(stack) >= 1 and (stack[0], stack[2:]) in cert.states)
        elif rule == S:
            require(len(stack) >= 3)
            x, y, z = stack[:3]
            require(any((x, (z, yz, *stack[3:])) in cert.states for yz in parents[y, z]))
        else:
            require(isinstance(rule, frozenset))
            for f, x in rule:
                require((f, (x, *stack[:cert.width-1])) in cert.states)


@dataclass(frozen=True)
class NonExposure:
    supplied: int
    body: object
    steps: int


def find(t, *, probes=3, steps=128, limit=5000,
         plans=((4, 1), (5, 1), (5, 2), (6, 2), (6, 3), (6, 4), (8, 4))):
    """Seek an absorbing normal form or a cover excluding every free head."""
    if probes < 0 or steps < 0 or not atoms(t) <= {S, K}:
        raise ValueError("expect a closed SK term and nonnegative budgets")
    trials = [app(t, *(f"probe{j}" for j in range(i))) for i in range(probes+1)]
    for i, source in enumerate(trials):
        r = try_reduce(source, steps)
        if r.status == "unknown" or not atoms(r.value) <= {S, K}:
            continue
        u = try_reduce((r.value, "fresh"), steps)
        if u.status != "unknown" and u.value == r.value:
            return NonExposure(i, r.value, steps)
    for width, depth in plans:
        for i, source in enumerate(trials):
            result = build(source, width, depth, limit)
            if result is not None:
                return NonExposure(i, result, 0)
    return None


def check(t, proof):
    """Check without access to the search history or its choice of tags."""
    if proof.supplied < 0 or not atoms(t) <= {S, K}:
        raise ValueError("expected a closed SK term and nonnegative arity")
    original = app(t, *(f"probe{j}" for j in range(proof.supplied)))
    if isinstance(proof.body, Cover):
        verify(original, proof.body)
    else:
        v = proof.body
        if not atoms(v) <= {S, K}:
            raise ValueError("absorber must be closed")
        for u in (original, (v, "fresh")):
            r = try_reduce(u, proof.steps)
            if r.status == "unknown" or r.value != v:
                raise ValueError("invalid absorption proof")
