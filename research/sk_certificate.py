"""Check small certificates for waiting equations via direct finite arithmetic."""
from book_replay import I, K, app
from clock_bit import abstract
from sk_consequence import SUCC, ZERO, fix, premises
from sk_equations import FALSE, TRUE, endpoints
from strong_divisibility import EQUAL

# Directly evaluate one coordinate. The top value h is assigned only
# to variable i. Operation is max(p(a), b), with p the predecessor
# for a waiting chain or identity for the two-point join.
PRED = abstract("u", app("u", ZERO, I))
MAX = fix("ab", app("a", "b", abstract("u",
          (SUCC, app("g", "g", "u", (PRED, "b"))))))
SAME_NUM = fix("ab", app("a", app("b", TRUE, (K, FALSE)), abstract("u",
                     app("b", FALSE, abstract("v", app("g", "g", "u", "v"))))))


def arithmetic():
    leaf = abstract("j", app(EQUAL, "i", "j", "h", ZERO))
    left = "p", app("g", "g", "p", "h", "i", "l")
    right = app("g", "g", "p", "h", "i", "r")
    node = abstract("lr", app(MAX, left, right))
    return fix("phit", app("t", leaf, node))


VALUE = arithmetic()
EVERY = fix("ft", app("t", "f", abstract("lr",
            app("g", "g", "f", "l", app("g", "g", "f", "r"), FALSE))))
BUMP = fix("td", app("t", (K, (SUCC, "d")), abstract("lr",
           app("g", "g", "l", app("g", "g", "r", "d")))))


def universal():
    compare = abstract("i", app(SAME_NUM, app("v", "i", "a"), app("v", "i", "b")))
    both = abstract("t", app(EVERY, "t", "a", app(EVERY, "t", "b"), FALSE))
    return abstract("vab", (both, compare))


TEST = universal()
NOT = abstract("f", app("f", FALSE, TRUE))
# A Church list can be traversed with a Scott index. At zero test
# this row. At a successor pass its predecessor along to the tail.
PICK = abstract("lif", app("l", abstract("abrn", app("n", app("f", "a", "b"), "r")),
                            (K, FALSE), "i"))
REFUTE = abstract("lvdi", app(PICK, "l", "i", abstract("ab",
                  (NOT, app("v", "d", "a", "b")))))


ALL_ROWS = abstract("lf", app("l", abstract("uvr", app("f", "u", "v", "r", FALSE)), TRUE))


def countercheck(strict):
    # u is the evaluator, i the proposed label. h=0 signals J.
    distinguish = abstract("t", app(SAME_NUM, app("t", "i", "a"),
                                     app("t", "i", "b"), FALSE, TRUE))
    joins = app(ALL_ROWS, "l", "j")
    actual_join = app(joins, (distinguish, app("u", I, (SUCC, ZERO))), FALSE)
    # A chain h admits no smaller chain witness exactly when the
    # conclusion holds on h-1. J is strictly smaller only for h > 1.
    test_j = app("j", "a", "b", TRUE, (NOT, joins))
    smaller = app("v", "d", "a", "b", app("d", TRUE, (K, test_j)), FALSE)
    chain = distinguish, app("u", PRED, "h")
    if strict:
        chain = app(chain, smaller, FALSE)
    finite = abstract("d", app(ALL_ROWS, "l", ("v", "h"), chain, FALSE))
    return abstract("ih", app("h", actual_join, finite))


def checker(strict=True):
    # v is the chain predicate indexed by its top. j tests the join.
    total = app(BUMP, "a", app(BUMP, "b", ZERO))
    base = app("v", total, "a", "b")
    join = app("j", "a", "b")
    forbid = abstract("i", app(PICK, "l", "i", abstract("ab",
                      (NOT, app("j", "a", "b")))))
    blocked = app(REFUTE, "l", "v", (SUCC, "d"), "i")
    mismatch = app("v", (SUCC, "d"), "a", "b", FALSE, blocked)
    cutoff = abstract("di", app("v", "d", "a", "b",
                       mismatch if strict else blocked, FALSE))
    # No individual row may rule out both obstructions in a two-row proof.
    step = abstract("uvr", app("j", "u", "v", "r",
                    app("vtest", "u", "v", "r", FALSE)))
    separate = abstract(("vtest",), app("l", step, TRUE))
    no_single = separate, ("v", (SUCC, "d"))
    one = abstract("di", app("c", "d", "i",
                   app(join, TRUE, ("q", "i")), FALSE))
    second = app("q", "r", no_single, FALSE) if strict else ("q", "r")
    both = app("c", "d", "i", second, FALSE)
    pair = abstract("dir", app(join, FALSE, both) if strict else both)
    use = abstract("cq", app("p", base, one, pair, countercheck(strict)))
    body = abstract("uvjlabp", app(use, cutoff, forbid))
    two = abstract("uf", app(body, "u", ("f", PRED), app("f", I, (SUCC, ZERO))))
    valid = abstract("ph", (TEST, app("u", "p", "h")))
    return abstract("u", app(two, "u", valid)), VALUE


CHECK = checker()
SOUND = checker(False)


def verify(assumptions, goal, certificate, *, strict=True):
    program = CHECK if strict else SOUND
    return app(program, premises(assumptions), *endpoints(*goal), certificate)
