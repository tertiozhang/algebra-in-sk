"""Compare Church numerals by matching one step from each side."""
from itertools import product

from check_synthesis import upper
from cube_certificate import grammar, raw_count, verify as certify
from joint_groups import lower
from natural_numbers import LIMIT, NEXT, app, check, layers, numeral
from number_steps import D, P, T, Z, ZERO
from require_idempotence import demand, refine
from transfer.terms import show, size, step


def match(m, n, turn=T):
    return app(m, turn, ZERO, app(n, turn, D))


def equations(u):
    return ((app(u, "a", upper(D)), upper(ZERO)),
            (app(u, "a", (u, "b")), ("a", "b")))


def synthesize():
    """Demand the boundary before building both copies for cancellation."""
    unresolved = []

    def complete(u):
        for call, goal in equations(u):
            verdict = demand(call, goal, [80], {})
            if verdict is None:
                unresolved.append((call, goal))
            if verdict is not True:
                return False
        return True

    tests = [(("a", upper(D)), upper(ZERO))]
    answers, stats = refine(tests, 7, complete, fuel=80, normal=False)
    # A timeout alone cannot reject a program. Check a closed tree language
    # containing the call, closed under S and K, and excluding its target.
    for call, goal in unresolved:
        certify(call, goal, grammar(call))
    assert len(unresolved) == 13
    assert upper(T) in answers and len(answers) == 4
    for u in answers:
        assert size(u) == 7
        for lhs, rhs in equations(u):
            check(lower(lhs), lower(rhs))
        check(app(lower(u), "a", "g"), ("g", "a"))
    return answers, stats, len(unresolved)


def audit():
    """Independent enumeration and unpruned reduction below the optimum."""
    levels = [[], ["S", "K"]]
    for s in range(2, 7):
        levels.append([t for i in range(1, s) for t in product(levels[i], levels[s-i])])
    assert sum(map(len, levels)) == raw_count(6)
    for level in levels:
        for u in level:
            for call, goal in equations(u):
                for _ in range(81):
                    v = step(call)
                    if v is None:
                        break
                    call = v
                else:
                    raise RuntimeError("Unresolved small-tree audit")
                if call != goal:
                    break
            else:
                raise AssertionError("Unexpected shorter solution")


def read(t, result):
    return check(app(t, "f", "x"), layers(result))


def extend(data):
    assert data["limit"] == LIMIT
    for i, j in product(range(LIMIT + 1), repeat=2):
        m, n = numeral(i), numeral(j)
        diff = app(n, P, m)
        for name, term, result in (("subtract", diff, max(i-j, 0)),
                                   ("leq", match(m, n), int(i <= j)),
                                   ("via", (Z, diff), int(i <= j))):
            data["cases"][f"{name}-{i}-{j}"] = [result, read(term, result)]
    return data


def tails():
    # q is completely unspecified. The result is independent of that suffix.
    a, b = ZERO, "q"
    for i in range(21):
        assert read(match(a, b), 1) == (6 if not i else 22*i + 5)
        assert read(match((NEXT, b), a), 0) == 22*i + 17
        a, b = (NEXT, a), (NEXT, b)


if __name__ == "__main__":
    answers, stats, certificates = synthesize()
    print(raw_count(7), "raw trees", stats, certificates, "certified exclusions")
    print("all minimal turns", [show(u) for u in answers])
    audit()
    tails()
    cases = extend(dict(limit=LIMIT, cases={}))["cases"]
    counts = []
    for i, j in product(range(LIMIT + 1), repeat=2):
        for u in answers:
            read(match(numeral(i), numeral(j), lower(u)), int(i <= j))
        counts.append(tuple(cases[f"{key}-{i}-{j}"][1] for key in ("via", "leq")))
    assert (sum(a for a, b in counts), sum(b for a, b in counts)) == (3869, 1396)
    print("subtraction vs matching", counts)
    print("matching costs fewer steps on", sum(a > b for a, b in counts), "of", len(counts))
