"""One fixed partial application realizes any prescribed finite successor map."""
from itertools import product

from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import I, K, abstract, app, leaves
from partial_extensions import E, canonical
from transfer.terms import step


# E x = x I, unchanged from the earlier right-projection experiment.
U = abstract("abcd", I)
D = abstract("x", ("x", U))
V = abstract("abcde", "a")
PROBE = abstract("dtx", ("t", V))
READ = abstract("a", ("a", PROBE))

# Delay self-application behind y. The transition path supplies I.
NEXT = abstract("y", app("y", "w", "w", "h", ("h", "i")))
TAG = abstract("v", app("v", "i", K, K, K, NEXT))
W = abstract("whix", app("x", D, TAG, "x"))


def state(h, i):
    return app(W, W, h, i)


def normalize(t, limit=500):
    """Run both reducers independently. Compare step counts and normal forms."""
    other = upper(t)
    for used in range(limit + 1):
        u, v = next(next_sk(t), None), step(other)
        assert (u is None) == (v is None)
        if u is None:
            assert upper(t) == other
            return t
        if used == limit:
            break
        t, other = u, v
    raise RuntimeError("reduction budget exceeded")


def symbolic():
    # Independent variables in the two states allow even different transition maps.
    a, b = state("h", "i"), state("g", "j")
    assert normalize(app(D, D, "t", D)) == (K, I)
    assert normalize((a, D)) == (K, I)
    assert normalize((a, b)) == normalize(b)
    assert normalize((READ, a)) == "i"
    assert normalize((E, a)) == normalize(state("h", ("h", "i")))
    assert normalize(app(E, a, b)) == normalize(b)
    for t in (U, D, V, PROBE, READ, E, W):
        assert leaves(t) > 0 and normalize(t) == t


def selector(n, i):
    """Return the zero-based i-th argument from n inputs."""
    assert 0 <= i < n
    t = "a"
    for _ in range(n - i - 1):
        t = K, t
    t = abstract("a", t)
    for _ in range(i):
        t = K, t
    return t


def realize(mapping):
    n = len(mapping)
    labels = [selector(n, i) for i in range(n)]
    h = abstract("u", app("u", *(labels[j] for j in mapping)))
    states = [normalize(state(h, i)) for i in labels]
    assert len(set(states)) == n
    actual = []
    table = []
    for i, a in enumerate(states):
        assert normalize((READ, a)) == labels[i]
        for j in range(n):
            choices = [K if k == j else (K, I) for k in range(n)]
            assert normalize(app(READ, a, *choices)) == choices[i]
        result = normalize((E, a))
        actual.append(states.index(result))
        assert normalize((READ, result)) == labels[mapping[i]]
        table.append([states.index(normalize(app(E, a, b))) for b in states])
    assert tuple(actual) == mapping
    assert all(row == list(range(n)) for row in table)
    return dict(action=actual, table=table, transition=fmt(h).upper())


def build():
    examples = [realize(t) for t in product(range(3), repeat=3)]
    assert len({canonical(tuple(m["action"])) for m in examples}) == 7
    table = examples[0]["table"]
    for example in examples:
        binary = example.pop("table")
        assert binary == table
    return dict(operator=fmt(E).upper(), reader=fmt(READ).upper(),
                builder=fmt(W).upper(), table=table, examples=examples)


if __name__ == "__main__":
    symbolic()
    print("Fixed E, reader, builder (leaves)", *(leaves(t) for t in (E, READ, W)), flush=True)
    for n in (1, 2):
        for mapping in product(range(n), repeat=n):
            realize(mapping)
    data = build()
    print(len(data["examples"]), "three-state maps, 7 classes, 243 binary checks")
