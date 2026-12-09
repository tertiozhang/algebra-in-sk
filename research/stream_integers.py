"""Integer ring from two one-sided stream operations and a change of direction."""
from itertools import product

from analyze import fmt
from clock_bit import I, K, abstract, app, leaves
from observable_states import normalize
from stream_equality import TAIL, cell, read


P = abstract("x", cell(K, "x"))
D = abstract("x", ("x", TAIL))
ADD = abstract("uvpdx", app("u", "p", "d", app("v", "p", "d", "x")))
NEG = abstract("upd", app("u", "d", "p"))
MUL = abstract("uvpd", app("u", app("v", "p", "d"), app("v", "d", "p")))
W = abstract("wx", cell("x", app("w", "w", (K, "x"))))
PROBE = app(W, W, I)


def words(bound):
    return ["".join(s) for n in range(bound+1) for s in product("PD", repeat=n)]


def encode(s):
    t = "x"
    for letter in reversed(s):
        t = letter.lower(), t
    return abstract("pdx", t)


def decode(program):
    """Read the action word by supplying two independent free symbols."""
    t = normalize(app(program, "p", "d", "x"), limit=6000)
    out = ""
    while isinstance(t, tuple):
        letter, t = t
        assert letter in ("p", "d")
        out += letter.upper()
    assert t == "x"
    return out


def flip(s):
    return s.translate(str.maketrans("PD", "DP"))


def simplify(s):
    while "DP" in s:
        s = s.replace("DP", "")
    return s


def delta(s):
    return s.count("P") - s.count("D")


def label(n):
    assert n >= 0
    t = I
    for _ in range(n):
        t = K, t
    return t


def symbolic():
    assert normalize((P, "x")) == cell(K, "x")
    assert normalize((D, (P, "x"))) == "x"
    assert normalize((P, (D, cell("a", "b")))) == cell(K, "b")
    assert normalize(app(W, "w", "x")) == cell("x", app("w", "w", (K, "x")))
    assert (encode("P"), encode("D"), encode("")) == (K, (K, I), (K, (K, I)))
    assert normalize(app(ADD, "u", "v", "p", "d", "x")) == app("u", "p", "d", app("v", "p", "d", "x"))
    assert normalize(app(NEG, "u", "p", "d")) == app("u", "d", "p")
    assert normalize(app(MUL, "u", "v", "p", "d")) == app("u", app("v", "p", "d"), app("v", "d", "p"))


def build():
    symbolic()
    pool = words(3)
    table = []
    for u in pool:
        a = encode(u)
        assert decode(a) == u and decode((NEG, a)) == flip(u)
        sums, products = [], []
        for v in pool:
            b = encode(v)
            joined = decode(app(ADD, a, b))
            nested = decode(app(MUL, a, b))
            assert joined == u+v
            assert nested == "".join(v if c == "P" else flip(v) for c in u)
            assert delta(joined) == delta(u) + delta(v)
            assert delta(nested) == delta(u) * delta(v)
            sums.append(joined)
            products.append(nested)
        table.append(dict(neg=flip(u), add=",".join(sums), mul=",".join(products)))
    for i in range(21):
        assert normalize(read(PROBE, i), limit=6000) == label(i)
    ops = {"P": P, "D": D, "Add": ADD, "Neg": NEG, "Mul": MUL, "Stream": PROBE}
    return dict(words=pool, table=table, terms={k: fmt(t).upper() for k, t in ops.items()},
                sizes={k: leaves(t) for k, t in ops.items()})


def observe(s, m):
    # Independent finite slice of the probe, with -1 marking the prepended K.
    tape = list(range(2*m+1))
    for c in reversed(s):
        tape = [-1] + tape if c == "P" else tape[1:]
    return tuple(tape[:m+1])


def audit(m):
    pool = words(m)
    exact = {}
    parent = {s: s for s in pool}

    def find(s):
        while s != parent[s]:
            parent[s] = parent[parent[s]]
            s = parent[s]
        return s

    for s in pool:
        out = observe(s, m)
        assert out[m] == m - delta(s)
        assert exact.setdefault(out[:m], simplify(s)) == simplify(s)
        # If u and v agree exactly, their direction swaps must agree in the quotient.
        for t in (simplify(s), flip(simplify(flip(s)))):
            parent[find(s)] = find(t)

    reps = set(map(simplify, pool))
    assert set(exact.values()) == reps
    assert len(reps) == len(exact) == (m+1)*(m+2)//2
    assert len({find(s) for s in pool}) == 2*m+1
    assert all(delta(find(s)) == delta(s) for s in pool)
    for s in sorted(reps):
        actual = app(encode(s), P, D, PROBE)
        assert normalize(read(actual, m), limit=6000) == label(m-delta(s))
    print(len(pool), "words,", len(reps), "actions,", 2*m+1, "integer classes")


if __name__ == "__main__":
    print(build()["sizes"], flush=True)
    audit(10)
