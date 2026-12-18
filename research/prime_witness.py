"""An arithmetic execution of the checked product proof on supplied numerals."""
from argparse import ArgumentParser
from itertools import permutations, combinations
from math import gcd

from clock_bit import abstract, leaves
from euclid import EUCLID, decode
from natural_numbers import I, K, S, NEXT, app, numeral
from number_division import DIV
from number_steps import P as PRED, ZERO
from prime_euclid import ENV, PRIME, product_proof
from prime_questions import prime
from sk_engine import reduce_both
from sk_evidence import arr, check

# Signed word. Exchange the positive and negative letters in the second operand.
WORD = abstract("nfg", app("n", "f"))
MINUS = abstract("abfgz", app("a", "f", "g", app("b", "g", "f", "z")))
READ = abstract("w", app("w", I, PRED, app("w", NEXT, I, ZERO)))
# Scale n z h builds n copies of z with subtraction h, including n=0.
zero = app("h", "z", "z")
add = abstract("t", app("h", "t", app("h", zero, "z")))
SCALE = abstract("nzh", app("n", add, zero))
PROOF = check(product_proof(), arr(*ENV, PRIME))


def handler(positive):
    # Euclid returns g = pu - xv or xv - pu. Reuse this computation on evidence.
    a, b = app(SCALE, "u", "m", "h"), app(SCALE, "v", "e", "h")
    common = app("h", a, b) if positive else app("h", b, a)
    calc = abstract("mehc", app("c", (SCALE, app(DIV, "p", "g", K)),
                                  (SCALE, app(DIV, "x", "g", K)), common))
    # Since g divides the supplied prime, g>1 means g=p. K is one copy.
    split = abstract("tab", app(PRED, "g", (K, "a"), "b", K))
    return abstract("guv", app(PROOF, calc, split, (WORD, I), MINUS,
                                 (WORD, "y"), MINUS, I, "l", "r", (WORD, "d")))


RUN = abstract("pxydlr", app(EUCLID, "p", "x", handler(True), handler(False)))


# Read d/x as y/p. Only d and x are passed to these two programs.
project = abstract("lguv", ("l", "g"))
left = project, "l"
body = app("t", (K, app(EUCLID, "x", "t", left, left)), ("r", "q"))
RATIO = abstract("dxlr", app(DIV, "d", "x", abstract("qt", body)))


def fuse(order):
    # Divide a by b. With zero remainder use r on the quotient.
    # Otherwise recurse on b,t. The next exact division must return l t.
    nxt = dict(a="b", b="t", l="l", r=(K, ("l", "t")))
    more = app("h", "h", *(nxt[z] for z in order))
    case = abstract("qt", app("t", (K, more), ("r", "q")))
    loop = abstract(("h", *order), app(DIV, "a", "b", case))
    return abstract("ablr", app(S, I, I, loop, *order))


ORDER, FUSED = min(((order, fuse(order)) for order in permutations("ablr")),
                   key=lambda pair: leaves(pair[1]))


def display(label, signed):
    value = (READ, "w") if signed else "w"
    return abstract("w", app(label, app(value, "f", "x")))


def run(program, values, signed):
    t = app(program, *map(numeral, values), display("left", signed), display("right", signed))
    (tag, answer), steps = reduce_both(t, 5000000)
    return tag, decode(answer), steps


def options(row):
    p, x, y, d = row
    assert prime(p) and min(row) > 0 and x*y == p*d
    return {(label, t//p) for label, t in (("left", x), ("right", y)) if t%p == 0}


def obstructions():
    # Same visible columns, disjoint sets of acceptable answers.
    pairs = {
        (0, 1): ((2, 1, 2, 1), (2, 1, 4, 2)),
        (0, 2): ((2, 2, 1, 1), (2, 4, 1, 2)),
        (0, 3): ((2, 1, 2, 1), (2, 2, 1, 1)),
        (1, 2): ((2, 2, 3, 3), (3, 2, 3, 2)),
    }
    assert set(pairs) == set(combinations(range(4), 2)) - {(1, 3), (2, 3)}
    for visible, (a, b) in pairs.items():
        assert all(a[i] == b[i] for i in visible)
        assert options(a).isdisjoint(options(b))


def sample(p, x, y):
    d = x*y//p
    valid = options((p, x, y, d))
    full = run(RUN, (p, x, y, d), True)
    ratio = run(RATIO, (d, x), False)
    fused = run(FUSED, (d, x), False)
    assert full[:2] in valid and fused[:2] in valid and ratio[:2] == fused[:2]
    assert full[0] == ("left" if gcd(p, x) > 1 else "right")
    assert ratio[0] == ("right" if d%x == 0 else "left")
    return full, ratio, fused


def audit(extended):
    obstructions()
    sizes = tuple(map(leaves, (RUN, RATIO, FUSED)))
    assert sizes == (4592, 1135, 289) and "".join(ORDER) == "labr"
    print("SK leaves", *sizes, "".join(ORDER))
    for args in [(2, 2, 1), (2, 1, 2), (3, 2, 3), (7, 3, 14), (7, 14, 3), (7, 7, 14)]:
        print(args, sample(*args))
    if extended:
        rows = [sample(p, x, y) for p in range(2, 14) if prime(p)
                for x in range(1, 17) for y in range(1, 17) if (x*y)%p == 0]
        assert len(rows) == 536
        print(len(rows), "valid inputs")
        assert [sum(c for _, _, c in method) for method in zip(*rows)] == [
            52317466, 689433, 674637]
        for method in zip(*rows):
            print("left", sum(t == "left" for t, _, _ in method),
                  "total", sum(c for _, _, c in method), "max", max(c for _, _, c in method))
        print("fewer steps than proof execution", sum(c[2] < a[2] for a, b, c in rows))
        print("fewer steps than ratio", sum(c[2] < b[2] for a, b, c in rows))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    audit(parser.parse_args().full)
