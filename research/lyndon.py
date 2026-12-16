"""Lyndon factorization over a word whose letters are the actual K and S."""
from functools import lru_cache
from itertools import product

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import I, K, S, app
from sk_engine import reduce_both

T, F = K, (K, I)
EMPTY = F                         # Church word
ONE = abstract("ac", ("c", "a"))
CAT = abstract("uvcz", app("u", "c", app("v", "c", "z")))
NIL = K                           # Scott stack
CONS = abstract("htnc", app("c", "h", "t"))
TAG = abstract("a", app("a", K, I, K, I))
CMP = abstract("abp", app(TAG, "a", app(TAG, "b", "p", T), app(TAG, "b", F, "p")))
NONEMPTY = abstract("r", app("r", F, abstract("bt", T)))
COMPARE = abstract("agr", app("r", F, abstract("bt", app(CMP, "a", "b", ("g", "t")))))
LT = abstract("uv", app("u", COMPARE, NONEMPTY, app("v", CONS, NIL)))
SAFE = abstract("duv", app(LT, app("d", "u", app(CAT, "u", "v")), "v"))


def word(w):
    out = EMPTY
    for letter in reversed(w):
        out = app(CAT, (ONE, {"K": K, "S": S}[letter]), out)
    return out


def words(limit):
    for n in range(limit+1):
        for letters in product("KS", repeat=n):
            yield "".join(letters)


def check_order():
    for a, b in ((K, "x"), (S, "y")):
        assert reduce_both(app(TAG, a, "x", "y"))[0] == b
    for u, v in product(words(3), repeat=2):
        term = app(LT, word(u), word(v), "x", "y")
        assert reduce_both(term)[0] == ("x" if u < v else "y")


# Prepend a Lyndon factor u, absorbing the strictly larger leading factors.
branch = abstract("vt", app(app(LT, "u", "v"),
                            app("g", "g", app(CAT, "u", "v"), "t"),
                            app(CONS, "u", app(CONS, "v", "t"))))
loop = abstract("gur", app("r", app(CONS, "u", NIL), branch))
PUSH = loop, loop
STEP = abstract("a", (PUSH, (ONE, "a")))
ACT = abstract("w", ("w", STEP))

# Expose both list levels on fresh symbols without decoding intermediate words.
emit = abstract("gczpqr", app("r", "q", abstract("vt", app(
    "p", app("v", "c", "z"), app("g", "g", "c", "z", "p", "q", "t")))))
READ = emit, emit


def expected(factors):
    out = "q"
    for w in reversed(factors):
        letters = "z"
        for a in reversed(w):
            letters = app("c", a.lower(), letters)
        out = app("p", letters, out)
    return out


def check(stack, factors):
    result, steps = reduce_both(app(READ, "c", "z", "p", "q", stack), 500000)
    assert result == expected(factors)
    return steps


def split(w):
    stack = []
    for u in reversed(w):
        while stack and u < stack[-1]:
            u += stack.pop()
        stack.append(u)
    return tuple(reversed(stack))


def push(u, stack):
    while stack and u < stack[0]:
        u += stack[0]
        stack = stack[1:]
    return (u,) + stack


@lru_cache(None)
def lyndon(w):
    return bool(w) and all(w < w[i:]+w[:i] for i in range(1, len(w)))


def cuts(w):
    """Independent oracle. Only cut off a rotation minimum in descending order."""
    if not w:
        yield ()
    for i in range(1, len(w)+1):
        u = w[:i]
        if lyndon(u):
            for rest in cuts(w[i:]):
                if not rest or u >= rest[0]:
                    yield (u,) + rest


def audit():
    blocks = list(words(4))[1:]
    tails = [()] + [(w,) for w in blocks] + list(product(blocks, repeat=2))
    canonical = [r for r in tails if all(map(lyndon, r)) and
                 all(x >= y for x, y in zip(r, r[1:]))]
    for w in words(10):
        assert list(cuts(w)) == [split(w)]
    weak = strong = 0
    costs = []
    for u, v in product(blocks, repeat=2):
        for domain, ok in ((T, u < v), (F, u+v < v)):
            term = app(SAFE, domain, word(u), word(v), "x", "y")
            result, cost = reduce_both(term, 500000)
            assert result == ("x" if ok else "y")
            costs.append(cost)

        def same(r):
            return push(u, push(v, r)) == push(u+v, r)

        assert all(same(r) for r in canonical) == (u < v)
        # Include the constructed witness even if it is longer than four.
        assert same(()) == (u < v)
        assert same((u+v,)) == (u+v < v)
        assert (all(same(r) for r in tails) and same((u+v,))) == (u+v < v)
        weak += u < v
        strong += u+v < v
    print("SAFE leaves", leaves(SAFE), "decisions", len(costs), "max", max(costs))
    print("2047 words, 900 pairs, stacks", len(canonical), len(tails),
          "fusion counts", weak, strong)


def encoded(parts):
    out = NIL
    for part in reversed(parts):
        out = app(CONS, word(part), out)
    return out


def replay():
    costs = []
    for w in words(7):
        costs.append(check(app(ACT, word(w), NIL), split(w)))
    for u, v in product(list(words(2))[1:], repeat=2):
        for r in ((), (u+v,), split(u+v)):
            stack = encoded(r)
            a = app(PUSH, word(u), app(PUSH, word(v), stack))
            b = app(PUSH, word(u+v), stack)
            costs.append(check(a, push(u, push(v, r))))
            costs.append(check(b, push(u+v, r)))
    for u, v in (("KKSKS", "KSKS"), ("K", "KSKS")):
        assert lyndon(u)
        tail = app(ACT, word(v), NIL)
        pair = [check(app(op, word(u), tail), split(u+v)) for op in (ACT, PUSH)]
        costs.extend(pair)
        print(u, "on", v, pair)
    print("ACT leaves", leaves(ACT), "stack observations", len(costs), "max", max(costs))


def build():
    return {name: fmt(t).upper() for name, t in
            (("safe", SAFE), ("empty", EMPTY), ("one", ONE), ("cat", CAT), ("cons", CONS),
             ("push", PUSH), ("act", ACT), ("read", READ))}


if __name__ == "__main__":
    check_order()
    audit()
    replay()
