"""Construct and check equational proofs from two laws of waiting numbers."""
from dataclasses import dataclass
from functools import cache

from waiting_identities import (CONTRACTION, DISTRIBUTION, EXCHANGE, H, ID, leaves,
                                normal, rename, separate, show, spine, stack, x, z)


@dataclass(frozen=True)
class Move:
    law: str
    path: str = ""
    reverse: bool = False


@dataclass(frozen=True)
class Proof:
    start: object
    goal: object
    steps: tuple


def match(pattern, term, env):
    if isinstance(pattern, str):
        return env.setdefault(pattern, term) == term
    return (isinstance(term, tuple)
            and match(pattern[0], term[0], env)
            and match(pattern[1], term[1], env))


def rewrite(term, move, rules):
    """Local syntactic checker. No arithmetic, canonical forms or test cases."""
    if move.law not in rules:
        raise ValueError("unproved law")
    lhs, rhs = rules[move.law]
    if move.reverse:
        lhs, rhs = rhs, lhs
    pending = []
    for letter in move.path:
        if not isinstance(term, tuple) or letter not in ("L", "R"):
            raise ValueError("invalid path")
        side = int(letter == "R")
        pending.append((side, term[1-side]))
        term = term[side]
    env = {}
    if not match(lhs, term, env):
        raise ValueError(f"pattern mismatch at {move} in {show(term)}")
    result = rename(rhs, env)
    while pending:
        side, other = pending.pop()
        result = (other, result) if side else (result, other)
    return result


def check(proof, rules):
    current = proof.start
    for move in proof.steps:
        current = rewrite(current, move, rules)
    if current != proof.goal:
        raise ValueError("proof did not reach its goal")


def certify(lemmas, axiom=H):
    """Only I and H are trusted. Check each reusable derivation in dependency order."""
    rules = dict(I=ID, H=axiom)
    for name, proof in lemmas:
        if name in rules:
            raise ValueError("duplicate name")
        check(proof, rules)
        rules[name] = proof.start, proof.goal
    return rules


def prefix(moves, direction):
    return tuple(Move(m.law, direction+m.path, m.reverse) for m in moves)


def collapse(t):
    """Bottom-up idempotence with a path for each discarded occurrence."""
    if isinstance(t, str):
        return t, ()
    a, p = collapse(t[0])
    b, q = collapse(t[1])
    moves = prefix(p, "L") + prefix(q, "R")
    if a == b:
        return a, moves + (Move("I"),)
    return (a, b), moves


def fits(pattern, term, env):
    """Try matching against a reduced term, including an implicit duplicated node."""
    if isinstance(pattern, str):
        if pattern not in env:
            yield {**env, pattern: term}
        elif env[pattern] == term:
            yield env
        return
    choices = [term, (term, term)] if isinstance(term, tuple) else [(term, term)]
    for u, v in choices:
        for sub in fits(pattern[0], u, env):
            yield from fits(pattern[1], v, sub)


def neighbors(term, rules):
    """Every edge carries a literal derivation, even across implicit duplications."""
    for name, eq in rules.items():
        if name == "I":
            continue
        for rev in (False, True):
            a, b = eq[::-1] if rev else eq
            for env in fits(a, term, {}):
                start, before = collapse(rename(a, env))
                end, after = collapse(rename(b, env))
                if start != term:
                    raise ValueError("invalid implicit match")
                if end != term:
                    yield end, tuple(inverse(before)) + (Move(name, reverse=rev),) + after
    if isinstance(term, tuple):
        a, b = term
        for u, way in neighbors(a, rules):
            path = prefix(way, "L")
            yield (b, path + (Move("I"),)) if u == b else ((u, b), path)
        for v, way in neighbors(b, rules):
            path = prefix(way, "R")
            yield (a, path + (Move("I"),)) if v == a else ((a, v), path)


def chain(key, parents):
    ways = []
    while parents[key] is not None:
        key, path = parents[key]
        ways.append(path)
    return tuple(m for path in reversed(ways) for m in path)


def meet(eq, rules, limit, nodes=12000):
    """Expand two frontiers among reduced terms. Failure is inconclusive."""
    start, goal = eq
    left, right = {start: None}, {goal: None}
    side, other = [start], [goal]
    direct = True
    while side and other and len(left)+len(right) < nodes:
        if len(side) > len(other):
            left, right, side, other = right, left, other, side
            direct = not direct
        following = []
        for term in side:
            for end, moves in neighbors(term, rules):
                if end in left or sum(1 for _ in leaves(end)) > limit:
                    continue
                left[end] = term, moves
                if end in right:
                    path = chain(end, left) + tuple(inverse(chain(end, right)))
                    proof = Proof(start, goal, path if direct else tuple(inverse(path)))
                    check(proof, rules)
                    return proof
                following.append(end)
        side = following
    return None


@cache
def derivations(axiom=H):
    """Search for C, E and D. The remaining absorption is E followed by I."""
    rules, lemmas = certify((), axiom), []
    for name, eq in (("C", CONTRACTION), ("E", EXCHANGE), ("D", DISTRIBUTION)):
        for bound in range(4, 8):
            proof = meet(eq, rules, bound)
            if proof:
                break
        else:
            raise RuntimeError(f"{name} unresolved for this basis and search budget")
        lemmas.append((name, proof))
        rules[name] = eq
    lemmas.append(("drop", Proof(stack(x, (x, z), z), (x, z), (Move("E"), Move("I")))))
    certify(lemmas, axiom)
    return tuple(lemmas)


def inverse(moves):
    for m in reversed(moves):
        yield Move(m.law, m.path, not m.reverse)


def expand(steps, library=None):
    """Inline lemmas as I and H moves, carrying the enclosing context through."""
    if library is None:
        library = dict(derivations())
    for move in steps:
        if move.law in ("I", "H"):
            yield move
        else:
            body = library[move.law].steps
            for m in expand(inverse(body) if move.reverse else body, library):
                yield Move(m.law, move.path + m.path, m.reverse)


def normalization(term):
    """Derive the unique representative using E, D, C, I and drop.

    The argument can be any binary tree of variable names. A left factor
    u with exponent k means the expression R_z^k(u) with R_z(a) = a z.
    """
    target = normal(term)
    if term == target:
        return Proof(term, target, ())
    *branches, last = spine(term)
    steps = []

    def at(i, law, path="", reverse=False):
        steps.append(Move(law, "R"*i + path, reverse))

    flat = []

    def split(u, k, after):
        i = len(flat)
        if isinstance(u, str):
            flat.append((u, k))
            return
        # R_z^k(a b) -> (R_z^k a) (R_z^k b) by k distributions.
        for j in range(k, 0, -1):
            at(i, "D", "L"*j)
        # Move this product down to z, split it, move both factors back.
        for j in range(after):
            at(i+j, "E")
        at(i+after, "D")
        for j in reversed(range(after)):
            at(i+j, "E")
            at(i+j+1, "E")
        split(u[0], k+1, after+1)
        split(u[1], k, after)

    for i, branch in enumerate(branches):
        split(branch, 0, len(branches)-i-1)

    def move_right(start, stop):
        for j in range(start, stop):
            flat[j], flat[j+1] = flat[j+1], flat[j]
            at(j, "E")

    def absorb(i, gap):
        # A (R_z^gap(A) z) -> A z. Make one intermediate power when needed.
        if gap < 2:
            at(i, "C" if gap == 0 else "drop")
        else:
            at(i, "E")
            at(i+1, "drop", reverse=True)
            at(i, "E")
            at(i+1, "E")
            absorb(i+1, gap-1)
            at(i, "drop")

    # Remove powers of the final letter at the end of the stack.
    for i in reversed(range(len(flat))):
        if flat[i][0] == last:
            move_right(i, len(flat)-1)
            _, k = flat.pop()
            for j in range(k, 0, -1):
                at(len(flat), "I", "L"*j)
            at(len(flat), "I")

    # Keep just the least power for variables with multiple occurrences.
    for name in sorted({a for a, _ in flat}):
        if sum(a == name for a, _ in flat) == 1:
            continue
        best = min(u for u in flat if u[0] == name)
        move_right(flat.index(best), len(flat)-1)
        while True:
            j = next((j for j, v in enumerate(flat[:-1]) if v[0] == name), None)
            if j is None:
                break
            move_right(j, len(flat)-1)
            _, k = flat.pop()
            absorb(len(flat)-1, k-best[1])
    for pos in reversed(range(len(flat))):
        move_right(flat.index(max(flat[:pos+1])), pos)
    return Proof(term, target, tuple(steps))


def prove(a, b):
    """Return either an equational derivation or a concrete assignment refuting it."""
    witness = separate(a, b)
    if witness is not None:
        return witness
    p, q = normalization(a), normalization(b)
    return Proof(a, b, p.steps + tuple(inverse(q.steps)))
