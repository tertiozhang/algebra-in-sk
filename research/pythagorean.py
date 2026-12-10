"""Synthesize the three linear trees on coprime pairs with odd first entry."""
from math import gcd, isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, PLUS, NEXT, app
from partitions import number, reduce_both
from rational_paths import ONE, PAIR, fraction
from number_steps import ZERO

TARGETS = ((1, 2), (1, 3), (3, 1), (3, 2))
PROBES = ((1, 1), (1, 2), (1, 3), (3, 1), (5, 1))


def move(m, pair):
    a, b, c, d = m
    u, v = pair
    return a*u+b*v, c*u+d*v


def pool(probes):
    # A branch hitting (x,y) has row sums at most x and y. Oddness fixes a,b mod 2.
    images = {}
    for x, y in TARGETS:
        for a in range(1, x+1, 2):
            for b in range(0, x-a+1, 2):
                for c in range(y+1):
                    for d in range(y-c+1):
                        m = a, b, c, d
                        if a*d == b*c:
                            continue
                        out = {move(m, t) for t in probes}
                        if (x,y) in out and (1,1) not in out and all(gcd(*t) == 1 for t in out):
                            images[m] = out
    return images


def covers(images):
    # A global tree must include a cover. Do not assume its number of branches.
    def choose(path, seen):
        goal = next((t for t in TARGETS if t not in seen), None)
        if goal is None:
            yield frozenset(path)
            return
        for m, out in images.items():
            if goal in out and seen.isdisjoint(out):
                yield from choose(path+[m], seen | out)
    return set(choose([], set()))


# Names assigned after synthesis. Each tree is a set, up to reordering the moves.
RULES = dict(L=(1,0,1,1), R=(1,2,0,1), M=(1,2,1,1), D=(1,0,0,2),
             A=(1,0,1,2), Q=(1,2,1,0), T=(1,2,0,2))
TREES = ("LMR", "DAQ", "LTQ")


def triple(pair):
    u, v = pair
    return u*(u+2*v), 2*v*(u+v), (u+v)**2+v*v


def generate(tree, limit):
    stack = [((1,1), "")]
    out = {}
    while stack:
        uv, path = stack.pop()
        t = triple(uv)
        if t[2] > limit:
            continue
        assert t not in out and gcd(*uv) == 1 and uv[0] % 2
        out[t] = path
        stack.extend((move(RULES[k], uv), path+k) for k in tree)
    return out


def direct(limit):
    for x in range(1, limit, 2):
        for y in range(2, isqrt(limit**2-x*x)+1, 2):
            z = isqrt(x*x+y*y)
            if z*z == x*x+y*y and gcd(x,y) == 1:
                yield x, y, z


def plus(u, v):
    return app(PLUS, u, v)


double = plus("v", "v")
total = plus("u", "v")
wide = plus("u", double)
FORMS = {(1,0):"u", (0,1):"v", (0,2):double, (1,1):total, (1,2):wide}


def compile_move(m):
    body = app(PAIR, FORMS[m[:2]], FORMS[m[2:]])
    return abstract("p", ("p", abstract("uv", body)))


OPS = {k:compile_move(m) for k, m in RULES.items()}
legs = app("h", app(B, "u", wide), app(B, double, total),
           plus(app(B, total, total), app(B, "v", "v")))
SHAPE = abstract("p", ("p", abstract("uvh", legs)))
READ = abstract("hfxabc", app("h", *(app(x, "f", "x") for x in "abc")))


def route(word):
    body = "z"
    for digit in word:
        body = "ijo"[int(digit)-1], body
    return abstract("ijoz", body)


def replay(tree, word):
    program = route(word)
    t = app(program, *(OPS[k] for k in tree), ONE)
    length, _ = reduce_both(app(program, NEXT, NEXT, NEXT, ZERO, "f", "x"))
    assert number(length) == len(word)
    (((tag, a), b), c), steps = reduce_both(
        app(SHAPE, t, app(READ, "triple", "f", "x")))
    assert tag == "triple"
    return fraction(t), (number(a), number(b), number(c)), steps


def build():
    runs = [generate(tree, 145) for tree in TREES]

    def digits(tree, path):
        return "".join(str(tree.index(k)+1) for k in path)

    examples = [dict(sides=t, words=[digits(tree, run[t]) for tree, run in zip(TREES, runs)])
                for t in sorted(runs[0], key=lambda t:(t[2], t[0]))]
    words = sorted({word for row in examples for word in row["words"]})
    return dict(trees=TREES, examples=examples, shape=fmt(SHAPE).upper(),
                reader=fmt(READ).upper(), routes={w:fmt(route(w)).upper() for w in words},
                ops={k:fmt(op).upper() for k, op in OPS.items()})


def audit():
    images = pool(PROBES)
    expected = {frozenset(RULES[k] for k in tree) for tree in TREES}
    assert len(images) == 9 and covers(images) == expected
    assert len(covers(pool(PROBES[:-1]))) == 5
    print("Four targets, five probes:", len(images), "maps,", len(expected), "covers")
    reference = set(direct(1000))
    for tree in TREES:
        assert set(generate(tree, 1000)) == reference
    print("Primitive triples through hypotenuse 1000:", len(reference))
    tested = peak = 0
    for example in build()["examples"]:
        for tree, path in zip(TREES, example["words"]):
            assert set(path) <= set("123")
            uv, sides, steps = replay(tree, path)
            assert triple(uv) == sides == example["sides"]
            tested += 1
            peak = max(peak, steps)
    print("SK paths through 145, peak steps:", tested, peak)
    print("Leaves:", {k:leaves(t) for k,t in dict(OPS, Shape=SHAPE).items()})


if __name__ == "__main__":
    audit()
