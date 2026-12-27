"""Short, independently replayable certificates of a repeated head prefix."""
from dataclasses import dataclass

from action_laws import spine
from analyze import next_sk
from book_replay import K, S, app
from check_synthesis import upper
from equation_terms import atoms
from sk_engine import try_reduce
from synthesize import trim
from transfer.terms import step


def checked_step(t):
    v = next(next_sk(t), None)
    if v is None or step(upper(t)) != upper(v):
        raise ValueError("no verified step")
    return v


def erased(t, limit=32):
    """A reduct with no first probe cannot return that probe at any depth."""
    if not atoms(t) <= {K, S}:
        raise ValueError("closed term required")
    v = t, "a"
    for i in range(limit):
        if not trim(v, 2000) or next(next_sk(v), None) is None:
            break
        v = checked_step(v)
        if "a" not in atoms(v):
            return i+1
    return None


def simplify(t, budget, *, replay=False):
    r = try_reduce(t, budget)
    if r.status == "unknown":
        return t
    if replay:
        for _ in range(r.steps):
            t = checked_step(t)
        if t != r.value:
            raise ValueError("incorrect argument simplification")
    return r.value


@dataclass(frozen=True)
class Loop:
    start: int
    period: int
    width: int
    budget: int


def search(t, limit=90, budget=72):
    """Track how many leading arguments a candidate period needed to consume."""
    history = []
    for j in range(limit+1):
        if not trim(t, 4300):
            break
        h, args = spine(t)
        arity = 2 if h == K else 3
        if h not in (S, K) or len(args) < arity:
            break
        vs = tuple(simplify(u, budget) for u in args)
        unused = len(vs)
        for i in reversed(range(j)):
            old, seq, need = history[i]
            unused = min(len(seq)-need, unused)
            k = len(seq)-unused
            if h == old and len(vs) >= len(seq) and seq[:k] == vs[:k]:
                return Loop(i, j-i, k, budget)
        history.append((h, vs, arity))
        if h == S:
            x, y, z, *rest = vs
            t = app(x, z, (y, z), *rest)
        else:
            t = app(vs[0], *vs[2:])
    return None


def check_loop(t, proof):
    """Replay only actual steps and verify the period without the unused tail."""
    if min(proof.start, proof.budget) < 0 or min(proof.width, proof.period) < 1:
        raise ValueError("invalid period")

    def prepare(u):
        h, args = spine(u)
        return app(h, *(simplify(v, proof.budget, replay=True) for v in args))

    def advance(u, count):
        for _ in range(count):
            h, args = spine(u)
            if h not in (S, K) or len(args) < (2 if h == K else 3):
                raise ValueError("no head redex")
            u = prepare(checked_step(u))
        return u

    h, args = spine(advance(prepare(t), proof.start))
    if len(args) < proof.width:
        raise ValueError("prefix too short")
    first = app(h, *args[:proof.width])
    v = advance(first, proof.period)
    while v != first:
        if not isinstance(v, tuple):
            raise ValueError("prefix did not return")
        v = v[0]
    return first
