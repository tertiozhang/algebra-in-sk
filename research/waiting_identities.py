"""Equations using application alone on waiting numbers.

Every leaf is an input name. Literal S, K and a zero constant are
intentionally absent from this language of numerical expressions.
"""


def stack(*terms):
    """x, y, z -> x (y z)."""
    result = terms[-1]
    for t in reversed(terms[:-1]):
        result = t, result
    return result


def spine(t):
    """The left branches along the right edge, followed by the final variable."""
    while isinstance(t, tuple):
        u, t = t
        yield u
    yield t


def leaves(t):
    if isinstance(t, str):
        yield t
    else:
        yield from leaves(t[0])
        yield from leaves(t[1])


def power(x, z, n):
    """Apply the right translation u -> u z exactly n times."""
    for _ in range(n):
        x = x, z
    return x


def depths(t):
    """Minimum number of left turns to each variable, with missing keys absent."""
    pending = [(t, 0)]
    found = {}
    while pending:
        u, d = pending.pop()
        if isinstance(u, tuple) and len(u) == 2:
            pending.extend(((u[0], d+1), (u[1], d)))
        elif isinstance(u, str):
            found[u] = min(found.get(u, d), d)
        else:
            raise ValueError("expected variables and binary applications")
    return found


def normal(t):
    d = depths(t)
    z, = [x for x in d if d[x] == 0]
    return stack(*(power(x, z, d[x]-1) for x in sorted(d) if x != z), z)


def value(t, env):
    """Evaluate directly using the numerical law rather than the depth test."""
    if isinstance(t, str):
        return env[t]
    return max(value(t[0], env) - 1, value(t[1], env))


def separate(a, b):
    """A least possible largest input separating two terms, or None for equality."""
    p, q = depths(a), depths(b)
    labels = set(p) | set(q)
    candidates = [(d+1, x) for u, v in ((p, q), (q, p)) for x, d in u.items()
                  if d < v.get(x, float("inf"))]
    if not candidates:
        return None
    n, x = min(candidates)
    return {y: n if y == x else 0 for y in sorted(labels)}


def show(t):
    """Fully parenthesized notation for single-letter variables."""
    return t if isinstance(t, str) else f"({show(t[0])}{show(t[1])})"


def render(eq):
    return " = ".join(show(t) for t in eq)


def rename(t, env):
    if isinstance(t, str):
        return env[t]
    return rename(t[0], env), rename(t[1], env)


x, y, z, t = "xyzt"
ID = ((x, x), x)
H = (((x, y), (z, t)), (z, ((x, z), (y, t))))
EXCHANGE = ((x, (y, z)), (y, (x, z)))
CONTRACTION = ((x, (x, y)), (x, y))
DISTRIBUTION = (((x, y), z), ((x, z), (y, z)))
