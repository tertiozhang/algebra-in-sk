"""An SK term solves universal implications over waiting application.

Inputs are quoted equations, without a depth bound or diagram of a model.
The output selects success or supplies a variable and a *waiting term*.
The latter can be fed directly into another SK term to test the conclusion.
"""
from book_replay import B, I, K, app
from clock_bit import abstract
from sk_equations import END, FALSE, NODE, TRUE, endpoints
from strong_divisibility import EQUAL
from waiting_infinity import P

# Scott naturals for a path budget. This infinity can keep giving a predecessor.
ZERO = K
SUCC = abstract("nuv", ("v", "n"))
NEXT_FOREVER = abstract("g", (SUCC, ("g", "g")))
FOREVER = NEXT_FOREVER, NEXT_FOREVER

# An empty search result chooses the first handler. A hit passes two fields.
EMPTY = K
HIT = NODE
ADD = abstract("uvlpq", app("p", "u", "v", app("l", "p", "q")))


def fix(names, body):
    """A recursive worker whose recursive calls have head (g g)."""
    worker = abstract(("g", *names), body)
    return worker, worker


# Compare finite path budgets and build the actual W_(d+1) on a finite hit.
LT = fix("de", app("e", FALSE, abstract("v", app(
    "d", TRUE, abstract("u", app("g", "g", "u", "v"))))))
WAIT = fix("d", app("d", I, abstract("u", (B, app("g", "g", "u")))))


def reach():
    """Is there an occurrence of label i within d more left turns?"""
    left = app("d", FALSE, abstract("u", app("g", "g", "i", "u", "l")))
    node = abstract("lr", app("g", "g", "i", "d", "r", TRUE, left))
    return fix("idt", app("t", (EQUAL, "i"), node))


def minimum():
    """Keep the first hit among those of least depth. No comparison at infinity."""
    first, second = app(HIT, "d", "i"), app(HIT, "e", "j")
    both = abstract("ej", app(LT, "e", "d", second, first))
    one = abstract("di", app("b", first, both))
    return abstract("ab", app("a", "b", one))


REACH = reach()
MIN = minimum()
FIRST = abstract("ab", app("a", "b", HIT))


def scan():
    """Visit a, checking each of its occurrences against b. m combines hits."""
    failure = app(HIT, "d", "i")
    leaf = abstract("i", app(REACH, "i", "d", "b", EMPTY, failure))
    left = app("g", "g", "m", "b", (SUCC, "d"), "l")
    right = app("g", "g", "m", "b", "d", "r")
    node = abstract("lr", app("m", left, right))
    return fix("mbda", app("a", leaf, node))


SCAN = scan()
DIFF = abstract("fmdab", app("m", app("f", "m", "b", "d", "a"),
                             app("f", "m", "a", "d", "b"))), SCAN
LIMIT = app(DIFF, MIN, ZERO)
MISSING = app(DIFF, FIRST, FOREVER)
FOLD = abstract("fml", app("l", abstract("abr", app("m", app("f", "a", "b"), "r")), EMPTY))


def solver():
    """First try J, then the smallest finite obstruction, if any."""
    # A finite countermodel of depth d+1 is allowed just when d is
    # strictly smaller than the first discrepancy of any premise.
    negative = app(HIT, "i", (B, (WAIT, "d")))
    ok = abstract("ej", app(LT, "d", "e", negative, EMPTY))
    finite_hit = abstract("di", app(FOLD, "f", MIN, "l", negative, ok))
    finite = app("f", "a", "b", EMPTY, finite_hit)
    # J satisfies all the premises exactly when their supports match.
    missing = abstract("di", app(FOLD, "h", FIRST, "l", app(HIT, "i", P),
                                 abstract("ej", "resume")))
    test = abstract(("resume",), app("h", "a", "b", "resume", missing))
    # Abstract the common scanner once. Its two uses have different path
    # budgets and different ways to combine witnesses.
    core = abstract("fhlab", (test, finite))
    both = abstract("p", app(core, app("p", MIN, ZERO), app("p", FIRST, FOREVER)))
    return both, DIFF


SOLVE = solver()


def interpret():
    """Evaluate quoted syntax by ordinary application with the indicated input."""
    leaf = abstract("j", app(EQUAL, "i", "j", "w", I))
    node = abstract("lr", app("g", "g", "i", "w", "l",
                              app("g", "g", "i", "w", "r")))
    return fix("iwt", app("t", leaf, node))


READ = interpret()


def premises(equations):
    data = END
    for a, b in reversed(tuple(equations)):
        data = app(ADD, *endpoints(a, b), data)
    return data


def call(assumptions, conclusion):
    return app(SOLVE, premises(assumptions), *endpoints(*conclusion))


def observe(answer):
    hit = abstract("iw", app("counter", app("i", "f", "x"), "w"))
    return app(answer, "follows", hit)


def evaluate(assumptions, conclusion):
    """Pass solver output to the interpreter without decoding the answer."""
    a, b = endpoints(*conclusion)
    results = abstract("iw", app("values", app(READ, "i", "w", a),
                                 app(READ, "i", "w", b)))
    return app(SOLVE, premises(assumptions), a, b, "follows", results)
