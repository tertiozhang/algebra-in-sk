"""Maximum divisibility antichains from guarded halvings. See primitive_moves.md."""
from collections import deque
from itertools import combinations, product
from math import comb, isqrt

from analyze import fmt
from clock_bit import abstract
from natural_numbers import K, NEXT, app, numeral
from number_steps import ZERO
from partitions import reduce_both, number


def log_floor(q, base):
    exponent = 0
    while q >= base:
        exponent += 1
        q //= base
    return exponent


def plan(n):
    if type(n) is not int or n < 1:
        raise ValueError("Use a positive integer n")
    # An event named x changes 2x to x.
    primes = [p for p in range(3, n+1, 2) if all(p % d for d in range(3, isqrt(p)+1, 2))]
    events = {}
    for m in range(1, 2*n, 2):
        low = log_floor(2*n//m, 3)
        high = log_floor(2*n//m, 2)
        for a in range(low, high):
            x = m << a
            deps = [2*x] if 2*x <= n else []
            if a:
                for p in primes:
                    y = p * (x//2)
                    if y > n:
                        break
                    deps.append(y)
            events[x] = tuple(sorted(deps))
    return dict(sorted(events.items(), reverse=True))


def layers(events):
    dates = {}
    for x, deps in events.items():
        dates[x] = 1 + max((dates[y] for y in deps), default=0)
    return dates


def depth(n):
    s = log_floor(n, 3)
    return s if 3**(s+1) <= 2*n < 4*3**s else s+1


def balanced(n):
    digits = []
    while n:
        n, r = divmod(n+1, 3)
        digits.append(r-1)
    return digits[::-1]


def count_steps(n):
    return (n + sum(balanced(n))) // 2


def solutions(events):
    # Decide a move only after every prerequisite has been processed.
    keys = tuple(events)

    def visit(i, chosen):
        if i == len(keys):
            yield chosen
            return
        x = keys[i]
        yield from visit(i+1, chosen)
        if all(y in chosen for y in events[x]):
            yield from visit(i+1, chosen | {x})
    yield from visit(0, frozenset())


def cards(n, chosen):
    row = set(range(n+1, 2*n+1))
    for x in sorted(chosen, reverse=True):
        row.remove(2*x)
        row.add(x)
    return tuple(sorted(row))


def advance(events, done, request):
    return done | {x for x in request if all(y in done for y in events[x])}


# Ternary digits act on a suffix. The flag asks whether the first
# digit other than 1 in that suffix is 2. Empty suffixes answer no.
END = abstract("h", app("h", ZERO, ZERO, ZERO))
LAST = abstract("ltr", "r")
SPAN = abstract("p", ("p", LAST))


def digit(flag, rounds):
    emit = abstract("ltr", app("h", (NEXT, "l"), flag, rounds))
    return abstract("ph", ("p", emit))


DIGITS = (digit(ZERO, (NEXT, "l")),
          digit("t", app("t", "l", (NEXT, "l"))),
          digit(K, (NEXT, "l")))


def word(n):
    if type(n) is not int or n < 1:
        raise ValueError("Use a positive integer n")
    stream = END
    while n:
        n, d = divmod(n, 3)
        stream = DIGITS[d], stream
    return stream


def bound(n):
    return SPAN, word(n)


def vector(items):
    return abstract("h", app("h", *items))


def flags(events, chosen):
    return vector([K if x in chosen else ZERO for x in events])


def programs(n):
    events = plan(n)
    # One fresh variable per flag. q is the request, p the old state.
    old = {x: chr(0x3b1+i) for i, x in enumerate(events)}
    wanted = {x: chr(0x3b1+len(events)+i) for i, x in enumerate(events)}
    outputs = []
    for x, deps in events.items():
        t = wanted[x]
        for y in reversed(deps):
            t = app(old[y], t, ZERO)
        outputs.append(app(old[x], K, t))
    accept = abstract(list(wanted.values()), app("h", *outputs))
    collect = abstract(list(old.values()), ("q", accept))
    step = abstract("qph", ("p", collect))
    values = []
    for m in range(1, 2*n, 2):
        x = m << log_floor(2*n//m, 2)
        t = numeral(x)
        while x//2 in events and x % 2 == 0:
            x //= 2
            t = app(old[x], numeral(x), t)
        values.append(t)
    read = abstract("ph", ("p", abstract(list(old.values()), app("h", *values))))
    start = flags(events, ())
    run = abstract("rq", app("r", (step, "q"), start))
    return step, read, run


def observe(t):
    result, steps = reduce_both((t, "report"))
    out = []
    while isinstance(result, tuple):
        result, x = result
        out.append(x)
    assert result == "report"
    return out[::-1], steps


EXAMPLES = (4, 5, 9, 13, 14, 18)


def build():
    result = []
    for n in EXAMPLES:
        events = plan(n)
        step, read, run = programs(n)
        terms = [fmt(t).upper() for t in (step, read, run)]
        assert all(set(s) <= set("SK ()") for s in terms)
        result.append(dict(n=n, tasks=list(events), needs=list(events.values()),
                           step=terms[0], read=terms[1], run=terms[2],
                           ways=sum(1 for _ in solutions(events)), depth=depth(n)))
    return dict(rows=result, end=fmt(END).upper(), span=fmt(SPAN).upper(),
                digits=[fmt(t).upper() for t in DIGITS])


def primitive(row):
    return all(b % a for a, b in combinations(sorted(row), 2))


def minimum_rounds(rows, n, jumps):
    # Independent graph on literal sets. Check all possible intermediate sets
    # of a batch, including subsets that would violate the divisibility rule.
    def core_order(row):
        return tuple(sorted(row, key=lambda x: x//(x & -x)))

    states = set(map(core_order, rows))
    start = core_order(range(n+1, 2*n+1))
    distance = {start: 0}
    todo = deque([start])
    while todo:
        old = todo.popleft()
        for new in states - distance.keys():
            if not jumps and any(a != b and a != 2*b for a, b in zip(old, new)):
                continue
            if all(t in states for t in product(*({a, b} for a, b in zip(old, new)))):
                distance[new] = distance[old]+1
                todo.append(new)
    assert distance.keys() == states
    return {tuple(sorted(row)): d for row, d in distance.items()}


def audit():
    trials = states = 0
    for n in range(1, 11):
        events = plan(n)
        dates = layers(events)
        direct = {row for row in combinations(range(1, 2*n+1), n) if primitive(row)}
        trials += comb(2*n, n)
        states += len(direct)
        generated = list(solutions(events))
        rows = {cards(n, s): s for s in generated}
        assert rows.keys() == direct and len(rows) == len(generated)
        assert minimum_rounds(direct, n, False) == {
            row: max((dates[x] for x in s), default=0) for row, s in rows.items()}
        jump = minimum_rounds(direct, n, True)
        assert max(jump.values()) == jump[cards(n, events)] == depth(n)
    print("direct combinations, states in each of two batch graphs", trials, states)
    for n in range(1, 1001):
        events = plan(n)
        assert len(events) == count_steps(n)
        assert max(layers(events).values(), default=0) == depth(n)
    for n in (*EXAMPLES, 20, 40):
        events = plan(n)
        count = 0
        for s in solutions(events):
            assert primitive(cards(n, s))
            count += 1
        print("n, moves, rounds, solutions", n, len(events), depth(n), count)
    print("trillion: moves, rounds", count_steps(10**12), depth(10**12))


def audit_sk():
    costs = []

    def collect(term):
        result, cost = observe(term)
        costs.append(cost)
        return result

    def verify(t, n, done):
        raw = collect(t)
        assert raw == [K if x in done else ZERO for x in plan(n)]

    def value(t):
        result, cost = reduce_both(app(t, "f", "x"))
        costs.append(cost)
        return number(result)

    assert all(set(fmt(t)) <= set("sk ()") for t in (END, SPAN, *DIGITS))
    samples = set(range(1, 1001)) | {10**12, 10**25}
    for j in range(1, 40):
        for boundary in (3**j, (3**(j+1)+1)//2, 2*3**j):
            samples.update((boundary-1, boundary, boundary+1))
    for n in sorted(samples):
        assert value(bound(n)) == depth(n)
    print("ternary words, largest bound reading cost", len(samples), max(costs))

    requests = 0
    for n in sorted(set(range(1, 11)) | set(EXAMPLES)):
        events = plan(n)
        step, read, run = programs(n)
        assert all(set(fmt(t)) <= set("sk ()") for t in (step, read, run))
        if n <= 10:
            queries = [frozenset(x for x, yes in zip(events, bits) if yes)
                       for bits in product((0, 1), repeat=len(events))]
        else:
            queries = [frozenset(), frozenset(events), frozenset(sorted(events)[::2])]
        for request in queries:
            q = flags(events, request)
            done = frozenset()
            t = flags(events, done)
            for _ in range(depth(n)):
                done = advance(events, done, request)
                t = app(step, q, t)
                verify(t, n, done)
            packed = app(run, bound(n), q)
            verify(packed, n, done)
            assert done == frozenset().union(*(s for s in solutions(events) if s <= request))
            row = sorted(map(value, collect((read, packed))))
            assert tuple(row) == cards(n, done)
            requests += 1
    print("SK requests, dual readings, peak contractions", requests, len(costs), max(costs))


if __name__ == "__main__":
    audit()
    audit_sk()
