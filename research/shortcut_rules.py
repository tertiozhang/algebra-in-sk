"""Guarded SK-to-SK substitutions. IDs refer to shortcuts.md.

Match the input syntax, never run a recognizer by reducing an unknown argument.
Only rewrite fully observed results, not bare functions or underapplied data.
"""
from math import gcd, lcm

from alternating_zeros import RUN as ALTERNATING
from clock_bit import abstract
from lyndon import ACT, CAT, CONS, EMPTY, NIL, ONE, PUSH, READ, split
from natural_numbers import B, I, K, NEXT, S, TIMES, app, numeral
from number_division import DIV
from shuffle_probe import FAST, ODD, PROBE, RECOVER

DOWN = abstract("dx", app(TIMES, "d", app(DIV, "x", "d", K)))


def _pair(t):
    return type(t) is tuple and len(t) == 2


def _args(t, op, n):
    args = []
    for _ in range(n):
        if not _pair(t):
            return None
        args.append(t[1])
        t = t[0]
    if t is op or t == op:
        return args[::-1]


def _nat(t):
    if t == (K, I):
        return 0
    n = 1
    while _pair(t) and t[0] == NEXT:
        t = t[1]
        n += 1
    return n if t == I else None


def _word(t):
    letters = []
    while t != EMPTY:
        args = _args(t, CAT, 2)
        if not args:
            return None
        head, t = args
        if not _pair(head) or head[0] != ONE or head[1] not in (S, K):
            return None
        letters.append(head[1].upper())
    return "".join(letters)


def _parity(t):
    # Recover queries only at 1,2,4,... . Odd alone has no such promise.
    recovery = _args(t, RECOVER, 2)
    if recovery:
        depth, oracle = recovery
        if not _nat(depth):
            return None
        arg = _args(oracle, ODD, 1)
        if not arg:
            return None
        probe = arg[0]
    else:
        direct = _args(t, ODD, 2)
        if not direct:
            return None
        probe, copies = direct
        r = _nat(copies)
        if not r or r & (r-1):
            return None
    inputs = _args(probe, PROBE, 2)
    if not inputs:
        return None
    factor, packet = map(_word, inputs)
    if not factor or packet is None or split(factor) != (factor,):
        return None
    fast = app(FAST, *inputs)
    return app(RECOVER, depth, fast) if recovery else (fast, copies)


def _rounds(t):
    if not _pair(t) or not _pair(t[0]):
        return None
    (times, op), x = t
    pair = _args(op, B, 2)
    if not pair or not all(_pair(v) and v[0] == DOWN for v in pair):
        return None
    a, b = (_nat(v[1]) for v in pair)
    h, n = _nat(times), _nat(x)
    if not a or not b or a == b or not h or n is None:
        return None
    if h < min(a, b)//gcd(a, b):
        return None
    unit = lcm(a, b)
    # Do not materialize a potentially huge Church divisor for a zero result.
    return numeral(0) if unit > n else app(DOWN, numeral(unit), x)


def _stack_kind(t):
    """None if unrecognized, otherwise whether the stack is canonical."""
    prev, canonical = None, True
    while t != NIL:
        action = _args(t, ACT, 2)
        if action and action[1] == NIL:
            w = _word(action[0])
            if w is None:
                return None
            parts = split(w)
            return canonical and (not parts or prev is None or prev >= parts[0])
        cell = _args(t, CONS, 2)
        if not cell:
            return None
        w = _word(cell[0])
        if not w:
            return None
        canonical = canonical and (prev is None or prev >= w) and split(w) == (w,)
        prev, t = w, cell[1]
    return canonical


def _whole(stack):
    args = _args(stack, ACT, 2)
    if args:
        w = _word(args[0])
        if w and len(w) > 1 and split(w) == (w,) and _stack_kind(args[1]) is not None:
            return app(PUSH, *args)


def _fuse(stack):
    outer = _args(stack, PUSH, 2)
    inner = outer and _args(outer[1], PUSH, 2)
    if not inner:
        return None
    u, v = _word(outer[0]), _word(inner[0])
    if not u or not v or u >= v:
        return None
    canonical = _stack_kind(inner[1])
    if canonical is not None and (canonical or u+v < v):
        return app(PUSH, app(CAT, outer[0], inner[0]), inner[1])


def _alternating(t):
    # Only the literal iteration numerals guarantee n cycles.
    for arity in (1, 3):
        args = _args(t, ALTERNATING, arity)
        if args and _nat(args[0]) is not None:
            return app(*args) if arity == 3 else args[0]


# The register is indexed by readout. Each guard returns a replacement or None.
RULES = {"number_or_flag": (("A01", _parity), ("A05", _rounds), ("A30", _alternating)),
         "stack": (("A03", _whole), ("A04", _fuse))}


def _free(t):
    return type(t) is str and t not in (S, K)


def _match(t):
    head, last = t
    if _free(last) and _pair(head) and _free(head[1]):
        for name, rule in RULES["number_or_flag"]:
            result = rule(head[0])
            if result is not None:
                return name, app(result, head[1], last)
    if _pair(head) and _free(head[1]):
        keys = _args(head, READ, 4)
        if keys and all(map(_free, keys)):
            for name, rule in RULES["stack"]:
                result = rule(last)
                if result is not None:
                    return name, (head, result)


# These exact closed constants contain no free readout, hence no eligible match.
# Keep strong references as well as ids. Copied syntax is still checked normally.
_CLOSED = (K, S, I, NEXT, B, EMPTY, ONE, CAT, CONS, PUSH, ACT, READ,
           FAST, ODD, PROBE, RECOVER, DOWN, ALTERNATING)
_SKIP = frozenset(map(id, _CLOSED))


def optimize(term):
    """Single outermost pass. A shared node is planned once, never by hash alone."""
    pending, done, hits = [(term, False)], {}, []
    while pending:
        t, ready = pending.pop()
        key = id(t)
        if key in done:
            continue
        if key in _SKIP or not _pair(t):
            done[key] = t
        elif ready:
            a, b = done[id(t[0])], done[id(t[1])]
            done[key] = t if a is t[0] and b is t[1] else (a, b)
        else:
            hit = _match(t)
            if hit:
                name, done[key] = hit
                hits.append(name)
            else:
                pending.extend(((t, True), (t[1], False), (t[0], False)))
    return done[id(term)], tuple(hits)
