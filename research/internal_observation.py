"""Keep a common external reader while preventing every internal readout."""
from itertools import product

from coupled_holes import rows
from rewrite_scope import A, C, E, POINTS, PROBE, READER, Z, app, close, replay


# The input map fixes e, a, z and the external probe d.
U = ("K", ("K", E))
V = close("t", app("t", ("K", ("K", PROBE)), A, A))
N = close("x", app("x", U, V, Z))
J = close("wxy", app(C, "w", (N, "x"), (N, "y")))
B = (A, Z)  # Another term of the form a t.


def check(t, goal):
    return replay(t, goal, max_leaves=6144)


def demonstrate(w):
    j = (J, w)
    steps = [check(app(j, x, y), goal) for x, y, goal in rows()]
    external = check((READER, j), w)
    internal = check(app(j, E, (j, A)), E)
    return j, steps, external, internal


def certificate():
    # Reductions on open terms can be instantiated before reducing their arguments.
    j = (J, "w")
    for x in (*POINTS, PROBE):
        check((N, x), x)
    check((N, U), Z)
    check((N, (A, "t")), E)
    check((N, j), A)
    check(app(Z, V, Z), B)
    check(app(A, "t", "s"), "s")
    check((Z, "s"), A)
    # N (j t) reduces to (C w (N t) z) V z. Every allowed N t gives z
    # at the parenthesized call, so the result is b, independently of w.
    images = (E, A, Z, B)
    table = ((E, A, Z, E), (A, E, Z, A), (Z, Z, Z, Z), (B, A, Z, B))
    for i, x in enumerate(images):
        for k, y in enumerate(images):
            check(app(C, "w", x, y), table[i][k])
        assert table[i][2] == Z
        check((N, (j, x)), B)
    return table


def machine(table):
    # The seven states are a t, a, z, j, and j t grouped by the class of N t.
    # E and B have the same class. Retain their exact forms in the certificate.
    cls = {E: 0, B: 0, A: 1, Z: 2}
    images = (E, A, Z, A, B, B, B)
    for i, k in product(range(4), repeat=2):
        assert cls[table[i][k]] == cls[table[i % 3][k % 3]]

    def apply(x, y):
        n = cls[images[y]]
        if x < 4:
            return (y, 0, 1, 4 + n)[x]
        return cls[table[x - 4][n]]

    states = range(7)
    # Observe T z z. Its three exact answers are a, z, and b respectively.
    answers = (A, Z, B, Z, A, A, A)
    j = (J, "w")
    reps = (E, A, Z, j, (j, E), (j, A), (j, Z))
    for x in states:
        check(app(reps[x], Z, Z), answers[x])
        for y in states:
            check(app(reps[x], reps[y], Z, Z), answers[apply(x, y)])

    # Refine by every one-hole application on either side. Each state has a
    # reachable representative, so every split has a distinguishing context.
    colors = list(answers)
    sizes = [len(set(colors))]
    while True:
        keys = [(colors[x], tuple((colors[apply(x, y)], colors[apply(y, x)])
                                  for y in states)) for x in states]
        colors = [keys.index(key) for key in keys]
        count = len(set(colors))
        if count == sizes[-1]:
            break
        sizes.append(count)
    assert sizes == [3, 5, 7]
    return sizes


if __name__ == "__main__":
    print("observation classes", machine(certificate()))
    for w in ("w", *POINTS):
        _, steps, external, internal = demonstrate(w)
        assert (external, internal) == (134, 196)
        assert check(app(C, w, E, app(C, w, A)), w) == 95
        print("products", steps, "external", external, "internal", internal)
