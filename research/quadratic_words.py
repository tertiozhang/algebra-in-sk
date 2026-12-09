"""From two partial cancellations to a family of quadratic integer rings."""
from functools import cache
from itertools import product

from analyze import fmt
from clock_bit import K, app, abstract, leaves
from observable_states import normalize, selector
from stream_equality import cell, TAIL, read


LETTERS = "ABab"
MARKS = {c: selector(5, i) for i, c in enumerate(LETTERS + "#")}
RULES = ("a", "A", "", "AB")


def push(c):
    return abstract("x", cell(MARKS[c], "x"))


def pop(c):
    # On a mismatch preserve the entire input and prepend the pending request.
    args = [("x", TAIL) if ch == c else (push(c.lower()), "x") for ch in MARKS]
    return abstract("x", app("x", K, *args))


A, B, a, b = push("A"), push("B"), pop("A"), pop("B")
ADD = abstract("uvABabx", app("u", *LETTERS, app("v", *LETTERS, "x")))
NEG = abstract("uABab", app("u", *LETTERS.swapcase()))


def product_body():
    r = app("r", *LETTERS)
    opposite = app("r", *LETTERS.swapcase())
    return app("u", app("v", *LETTERS), app("v", "B", r, "b", opposite),
               app("v", *LETTERS.swapcase()), app("v", "b", opposite, "B", r))


MUL = abstract("ruvABab", product_body())


def words(n):
    return ["".join(w) for k in range(n+1) for w in product(LETTERS, repeat=k)]


@cache
def word(s):
    t = "x"
    for c in reversed(s):
        t = c, t
    return abstract("ABabx", t)


def decode(t):
    t = normalize(app(t, *LETTERS, "x"), limit=4000)
    out = ""
    while isinstance(t, tuple):
        c, t = t
        assert c in LETTERS
        out += c
    assert t == "x"
    return out


def vector(s):
    return s.count("A") - s.count("a"), s.count("B") - s.count("b")


def substitute(u, v, r):
    times_b = dict(zip(LETTERS, ("B", r, "b", r.swapcase())))
    by_b = "".join(times_b[c] for c in v)
    replacements = dict(zip(LETTERS, (v, by_b, v.swapcase(), by_b.swapcase())))
    return "".join(replacements[c] for c in u)


def from_blank(s):
    out = ""
    for c in reversed(s):
        if c.islower() and out.startswith(c.upper()):
            out = out[1:]
        else:
            out = c + out
    return out


def symbolic():
    for op, letter in zip((A, B, a, b), LETTERS):
        for c, label in MARKS.items():
            x = cell(label, "t")
            goal = "t" if letter.islower() and c == letter.upper() else cell(MARKS[letter], x)
            assert normalize((op, x), limit=1000) == goal
    assert normalize(app(ADD, "u", "v", *LETTERS, "x")) == app("u", *LETTERS, app("v", *LETTERS, "x"))
    assert normalize(app(NEG, "u", *LETTERS)) == app("u", *LETTERS.swapcase())
    assert normalize(app(MUL, "r", "u", "v", *LETTERS), limit=4000) == product_body()
    w = abstract("x", cell(MARKS["#"], ("x", "x")))
    assert normalize((w, "x")) == cell(MARKS["#"], ("x", "x"))
    for s in words(2):
        out = app(word(s), A, B, a, b, (w, w))
        for i, c in enumerate(from_blank(s) + "#"):
            assert normalize(read(out, i), limit=4000) == MARKS[c]


def build():
    symbolic()
    pool = words(2)
    tables = {}
    for r in RULES:
        rows = []
        p, q = vector(r)
        for u in pool:
            row = []
            x, y = vector(u)
            for v in pool:
                z, t = vector(v)
                out = decode(app(MUL, word(r), word(u), word(v)))
                assert out == substitute(u, v, r)
                assert vector(out) == (x*z + p*y*t, x*t + y*z + q*y*t)
                row.append(out)
            rows.append(",".join(row))
        tables[r] = rows
    ops = dict(A=A, B=B, a=a, b=b, Add=ADD, Neg=NEG, Mul=MUL)
    return dict(words=pool, tables=tables, terms={k: fmt(t).upper() for k, t in ops.items()},
                sizes={k: leaves(t) for k, t in ops.items()})


def partition(pool, pairs, swaps=False):
    """Close the supplied local equations at every position within the bound."""
    parent = {s: s for s in pool}

    def find(s):
        while parent[s] != s:
            parent[s] = parent[parent[s]]
            s = parent[s]
        return s

    for s in pool:
        for i in range(len(s)-1):
            block = s[i:i+2]
            if block in pairs:
                t = s[:i] + s[i+2:]
            elif swaps:
                t = s[:i] + block[::-1] + s[i+2:]
            else:
                continue
            parent[find(s)] = find(t)
    return [find(s) for s in pool]


def reduce_free(s):
    out = []
    for c in s:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return "".join(out)


def audit():
    pool = words(6)
    left = {"aA", "bB"}
    both = left | {s.swapcase() for s in left}
    counts = []
    for roots, key in ((partition(pool, left), from_blank),
                       (partition(pool, both), reduce_free),
                       (partition(pool, both, True), vector)):
        classes = {}
        for root, s in zip(roots, pool):
            assert classes.setdefault(root, key(s)) == key(s)
        assert len(classes) == len(set(classes.values()))
        counts.append(len(classes))
    assert counts == [2703, 1457, 85]
    print(len(pool), "words, class counts", counts, flush=True)
    for u in words(2):
        assert decode((NEG, word(u))) == u.swapcase()
        for v in words(2):
            assert decode(app(ADD, word(u), word(v))) == u+v
    # Seek a failure of substituting into aA = identity before commuting.
    for r in words(2):
        assert decode(app(MUL, word(r), word("B"), word("B"))) == r
        first = next(v for v in words(2) if reduce_free(substitute("aA", v, r)))
        assert first == "AB"
        assert decode(app(MUL, word(r), word("aA"), word(first))) == "abAB"
    print("Square words of length <= 2:", len(words(2)), "vectors:", len(set(map(vector, words(2)))))


if __name__ == "__main__":
    audit()
    print(build()["sizes"])
