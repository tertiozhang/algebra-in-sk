"""Natural numbers as iteration. Check both symbolic laws and displayed examples."""
from analyze import fmt, next_sk
from book_replay import A, B, I, K, S, TWO, app
from check_synthesis import upper
from transfer.terms import step

NEXT = (S, B)
PLUS = app(B, S, (B, B))
TIMES = B
LIMIT = 5


def numeral(n):
    assert n >= 0
    if not n:
        return K, I
    term = I
    for _ in range(1, n):
        term = NEXT, term
    return term


def check(term, goal):
    other = upper(term)
    for n in range(501):
        after = next(next_sk(term), None)
        if after is None:
            assert step(other) is None and term == goal, (term, goal)
            return n
        other = step(other)
        assert other == upper(after)
        term = after
    raise RuntimeError("Unknown after 500 SK steps")


def layers(n):
    term = "x"
    for _ in range(n):
        term = "f", term
    return term


def build():
    assert numeral(2) == TWO
    laws = [
        (app(NEXT, "n"), ("f", app("n", "f", "x"))),
        (app(PLUS, "m", "n"), app("m", "f", app("n", "f", "x"))),
        (app(TIMES, "m", "n"), app("m", ("n", "f"), "x")),
    ]
    assert check(app(A, "m", "n", "f", "x"), laws[1][1]) > 0
    law_steps = [check(app(op, "f", "x"), target) for op, target in laws]
    for n in range(LIMIT ** 2 + 1):
        check(app(numeral(n), "f", "x"), layers(n))

    cases = {}
    for m in range(LIMIT + 1):
        for op, args, result in [("read", (m,), m), ("next", (m,), m + 1)] + [
            (name, (m, n), value)
            for n in range(LIMIT + 1)
            for name, value in (("add", m + n), ("multiply", m * n))
        ]:
            term = numeral(m) if op == "read" else app(
                {"next": NEXT, "add": PLUS, "multiply": TIMES}[op],
                *(numeral(i) for i in args))
            steps = check(app(term, "f", "x"), layers(result))
            cases["-".join(map(str, (op, *args)))] = [result, steps]
    return dict(limit=LIMIT, laws=law_steps, cases=cases,
                terms={name: fmt(t).upper() for name, t in
                       (("I", I), ("B", B), ("N", NEXT), ("A", PLUS))})


if __name__ == "__main__":
    data = build()
    print(len(data["cases"]), "examples, symbolic law steps", data["laws"])
    for key in ("read-0", "next-0", "add-2-3", "multiply-2-3"):
        print(key, data["cases"][key])
