"""Compile a list of waiting laws to a shortest equivalent axiom in SK."""
from book_replay import I, K, app
from clock_bit import abstract
from natural_numbers import numeral
from sk_certificate import ALL_ROWS, BUMP, NOT, PRED, TEST, VALUE
from sk_consequence import (ADD, DIFF, FIRST, FOLD, FOREVER, MIN, SUCC, ZERO,
                            fix, premises)
from sk_equations import END, FALSE, LEAF, NODE, TRUE

X, Z = (LEAF, numeral(0)), (LEAF, numeral(1))
POWER = fix("d", app("d", X, abstract("e", app(NODE, app("g", "g", "e"), Z))))
SINGLE = abstract("ab", app(ADD, "a", "b", END))


def shortest():
    # d is finite and e chooses the branch preserving variable support.
    trivial = app(SINGLE, X, Z)
    commute = app(SINGLE, app(NODE, X, Z), app(NODE, Z, X))
    positive = abstract("u", app(SINGLE, "u", app("e", app(NODE, "u", Z), Z)))
    return abstract("de", app("d", app("e", commute, trivial),
                               (K, (positive, (POWER, "d")))))


LAW = shortest()


def compiler():
    finite = app(FOLD, app("p", MIN, ZERO), MIN, "l")
    support = app(FOLD, app("p", FIRST, FOREVER), FIRST, "l", TRUE, (K, (K, FALSE)))
    found = abstract("di", app(LAW, "d", support))
    return abstract("pl", app(finite, END, found)), DIFF


SHRINK = compiler()


# Observation only. The generated list can be used directly by the
# previous solvers without observing its contents in the host language.
def notation():
    var = abstract("i", ("var", app("i", "f", "x")))
    node = abstract("lr", app("node", app("g", "g", "l"), app("g", "g", "r")))
    return fix("t", app("t", var, node))


SHOW = notation()
ROW = abstract("abr", app("row", (SHOW, "a"), (SHOW, "b"), "r"))


def display(laws):
    return app(laws, ROW, "end")


def compile_laws(equations):
    return SHRINK, premises(equations)


# With equal support the possible optimal costs are 2,3,5,7,...
# Split a cost back into the unique possible level, or reject.
PAIRS = fix("unf", app("u", ("f", "n"), abstract("p",
            app("p", FALSE, abstract("q", app("g", "g", "q", (SUCC, "n"), "f"))))))


def decode_cost():
    third = abstract("r", app(PAIRS, "r", (SUCC, ZERO), "f"))
    second = abstract("q", app("q", ("f", ZERO), third))
    first = abstract("p", app("p", FALSE, second))
    return abstract("mf", app("m", FALSE, first))


LEVEL = decode_cost()
SIZE = abstract("ab", (PRED, (PRED, app(BUMP, "a", app(BUMP, "b", ZERO)))))


def conjunction(*terms):
    result = terms[-1]
    for t in reversed(terms[:-1]):
        result = app(t, result, FALSE)
    return result


def certify_program():
    # Verify from finite tables only. c tests C_n and j tests J.
    def valid(n):
        return app("c", n, "a", "b")

    def rows(n):
        return app(ALL_ROWS, "l", ("c", n))

    upper = SUCC, "d"
    exact = abstract("d", conjunction(valid("d"), (NOT, valid(upper)),
                                      rows("d"), (NOT, rows(upper))))
    size = app(SIZE, "a", "b")
    join = app(ALL_ROWS, "l", "j")
    keep = conjunction(join, app(LEVEL, size, "f"))
    erase = conjunction((NOT, join), ("f", size))
    one = abstract("f", app("j", "a", "b", keep, erase)), exact
    # Church list fold. At the start, accept zero or one output row.
    # In the recursive call only an empty tail is admissible.
    row = abstract("abrt", app("t", conjunction(("r", FALSE), one), FALSE))
    total = app(BUMP, "a", app(BUMP, "b", ZERO))
    redundant = app(ALL_ROWS, "l", abstract("ab", valid(total)))
    end = abstract("t", app("t", redundant, TRUE))
    body = abstract("cjlw", app("w", row, end, TRUE))
    bind = abstract("v", app(body, ("v", PRED), app("v", I, (SUCC, ZERO))))
    return bind, abstract("ph", (TEST, app(VALUE, "p", "h")))


OPTIMAL = certify_program()


def certify(equations):
    """No host decoding between compilation and verification."""
    inputs = premises(equations)
    return app(OPTIMAL, inputs, (SHRINK, inputs))
