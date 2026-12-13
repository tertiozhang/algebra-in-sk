"""Finite SK laboratory. Applications use nested pairs; fresh atoms never reduce."""
from itertools import product

S, K = "S", "K"
F, T = (S, K), K
BOOL = tuple(product((F, T), repeat=2))


def show(t):
    return t if isinstance(t, str) else "(" + show(t[0]) + show(t[1]) + ")"


def size(t):
    return 1 if isinstance(t, str) else size(t[0]) + size(t[1])


def forms(max_leaves):
    """All closed SK normal forms: S, K, S a, K a or S a b."""
    levels = [[], [S, K]]
    for n in range(2, max_leaves + 1):
        terms = list(product((S, K), levels[n - 1]))
        for i in range(1, n - 1):
            terms.extend(((S, a), b) for a, b in product(levels[i], levels[n-1-i]))
        levels.append(terms)
    return [t for level in levels for t in level]


def observe(t, a, b, fuel):
    """Return a bit for a bare selector, '-' for a stuck head, '?' for timeout."""
    stack = ["R", "L", b, a]
    while True:
        while isinstance(t, tuple):
            t, arg = t
            stack.append(arg)
        if t in ("L", "R"):
            return "-" if stack else ("1" if t == "L" else "0")
        if t not in (S, K) or len(stack) < (3 if t == S else 2):
            return "-"
        if not fuel:
            return "?"
        fuel -= 1
        x, y = stack.pop(), stack.pop()
        if t == S:
            z = stack.pop()
            stack.extend(((y, z), z))
        t = x


def truth(t, fuel):
    return "".join(observe(t, a, b, fuel) for a, b in BOOL)


def step(t):
    """One leftmost outermost standard SK rewrite, including below the head."""
    if not isinstance(t, tuple):
        return None
    a, z = t
    if isinstance(a, tuple):
        b, y = a
        if b == K:
            return y
        if isinstance(b, tuple) and b[0] == S:
            return (b[1], z), (y, z)
    v = step(a)
    if v is not None:
        return v, z
    v = step(z)
    if v is not None:
        return a, v
    return None


def symbolic(t, fuel):
    """No task-specific examples. Unknowns stay separate by construction."""
    u = ((t, "x"), "y")
    for n in range(fuel + 1):
        v = step(u)
        if v is None:
            return u
        if n == fuel:
            return ("?", t)
        u = v
