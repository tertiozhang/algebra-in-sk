"""Find a smallest set of premises and a finite-model certificate in pure SK."""
from book_replay import B, K, app
from clock_bit import abstract
from sk_consequence import (DIFF, EMPTY, FIRST, FOREVER, HIT, LT, MIN,
                            SUCC, WAIT, ZERO, fix, premises)
from sk_equations import FALSE, TRUE, endpoints
from waiting_infinity import P

# The selectors are part of the output protocol. Indices start at zero.
# One and Pair carry the goal limit and one or two Scott list indices.
# Counter carries a Church label and Scott height (zero denotes J).
BASE = abstract("bopn", "b")
ONE = abstract("dibopn", app("o", "d", "i"))
PAIR = abstract("dijbopn", app("p", "d", "i", "j"))
COUNTER = abstract("ihbopn", app("n", "i", "h"))
SOME = abstract("iab", ("b", "i"))
SEEN = K, (K, TRUE)


def any_chain():
    # The first premise failing on C_(d+1) suffices for an equal-support goal.
    yes = app(ONE, "d", "i")
    no = "r", (SUCC, "i")
    row = abstract("abri", app("c", "a", "b", yes, no))
    return abstract("lcdx", app("l", row, (K, "x"), ZERO))


def both_tests():
    # Find a common blocker, keeping a last index for each type on the way.
    # The list folds into a function of the current index and the two slots.
    def later(chain, join):
        return app("r", (SUCC, "i"), chain, join)

    slot = SOME, "i"
    stop = app(ONE, "d", "i")
    positive = app("h", "a", "b", stop, later(slot, "v"))
    negative = app("h", "a", "b", later("u", slot), later("u", "v"))
    row = abstract("abriuv", app("c", "a", "b", positive, negative))
    pair = abstract("j", app("u", "x", abstract("i", app(PAIR, "d", "i", "j"))))
    end = abstract("iuv", app("v", "y", pair))
    return abstract("lchdxy", app("l", row, end, ZERO, EMPTY, EMPTY))


SINGLE = any_chain()
BOTH = both_tests()


def core_solver():
    # d is the goal limit. A premise blocks the first possible finite
    # countermodel exactly when its own discrepancy is at most d.
    blocks = abstract("ab", app("f", "a", "b", FALSE,
                                 abstract("ej", app(LT, "d", "e", FALSE, TRUE))))
    unbalanced = abstract("ab", app("h", "a", "b", FALSE, SEEN))
    one = app(SINGLE, "l", "c", "d", "x")
    two = abstract("ej", app(BOTH, "l", "c", unbalanced, "d", "x",
                              app(COUNTER, "j", ZERO)))
    choose = abstract("cx", app("h", "a", "b", one, two))
    negative = app(COUNTER, "i", (SUCC, "d"))
    branch = abstract("di", app(choose, blocks, negative))
    solve = abstract("fhlab", app("f", "a", "b", BASE, branch))
    return abstract("p", app(solve, app("p", MIN, ZERO), app("p", FIRST, FOREVER))), DIFF


CORE = core_solver()
DIGITS = fix("n", app("n", "x", abstract("u", ("f", app("g", "g", "u")))))


def request(assumptions, goal):
    return app(CORE, premises(assumptions), *endpoints(*goal))


def observe_core(cert):
    one = abstract("di", app("one", (DIGITS, "d"), (DIGITS, "i")))
    pair = abstract("dij", app("pair", (DIGITS, "d"), (DIGITS, "i"), (DIGITS, "j")))
    hit = abstract("ih", app("counter", app("i", "f", "x"), (DIGITS, "h")))
    return app(cert, "base", one, pair, hit)


# Forget the certificate fields and deliver the earlier executable answer.
# Height zero denotes J. A positive height denotes the chain with that top.
WITNESS = abstract("ih", app(HIT, "i", app("h", P, abstract("d", (B, (WAIT, "d"))))))
EXECUTE = abstract("p", app("p", EMPTY, (K, (K, EMPTY)),
                             (K, (K, (K, EMPTY))), WITNESS))
