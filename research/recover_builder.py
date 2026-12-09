"""Recover a state's own constructor, then reuse it in the six-state color probe."""
from collections import Counter
from math import comb

from analyze import fmt, next_sk
from check_synthesis import upper
from clock_bit import S, K, I, app, abstract, leaves
from color_capacity import operations
from joint_groups import lower
from observable_states import normalize
from require_idempotence import demand, refine
from row_factor import E, builder, compile_states, encode
from transfer.terms import size


# More general than any one carrier: the two copies of W need not even agree.
ADVANCE = abstract("y", app("y", "w", "r", "o"))
TAG = abstract("v", app("v", "i", "l", K, (K, I), ADVANCE))
STATE = upper(abstract("x", app("x", "d", TAG, "x")))
GOAL = ("w", "r")
SUFFIX = ((K, K), (K, (K, S)), (S, (K, K)))
EXTRACT = abstract("a", app("a", *SUFFIX))


def arguments(t):
    parts = []
    while t != STATE:
        t, x = t
        parts.append(x)
    return tuple(reversed(parts))


def raw_count(n):
    # A spine headed by one fixed leaf and n more S/K leaves has Catalan(n) shapes.
    return sum(2**i * comb(2*i, i) // (i+1) for i in range(1, n+1))


def search():
    for n in range(1, 6):
        all_calls, _ = refine([], n, lambda t: True, normal=False, arguments_to=STATE)
        assert len(set(all_calls)) == len(all_calls) == raw_count(n)
    pending = Counter()

    def check(t):
        result = demand(t, GOAL, [160], {})
        if result is None:
            pending[sum(map(size, arguments(t)))] += 1
        return result is True

    hits, stats = refine([((), GOAL)], 8, check, 160, normal=False, arguments_to=STATE)
    suffixes = {tuple(map(lower, arguments(t))) for t in hits}
    assert SUFFIX in suffixes and len(suffixes) == len(hits) == 2
    assert pending == {7: 4, 8: 85}
    assert all(sum(map(leaves, seq)) == 8 for seq in suffixes)
    for t in hits:
        assert normalize(lower(t)) == GOAL
    print("Raw lists:", raw_count(8), "fully generated:", stats["complete"],
          "matches:", len(hits), "unknown:", pending)
    return suffixes


def symbolic():
    assert normalize((EXTRACT, lower(STATE))) == GOAL
    w = builder("h", "m")
    a = normalize(app(w, w, "i"))
    assert normalize(app(EXTRACT, a, "j")) == normalize(app(w, w, "j"))
    assert leaves(EXTRACT) == 17


def probe(suffix, label):
    return abstract("x", (app("x", *suffix, label), (E, "x")))


def measure(p, states):
    costs = []
    for index, state in enumerate(states):
        t = p, state
        target = states[index//3]
        assert normalize(t, limit=800) == target
        for steps in range(800):
            u = next(next_sk(t), None)
            if u is None:
                break
            t = u
        assert t == target
        costs.append(steps)
    return dict(leaves=leaves(p), steps=costs)


def build(suffixes=(SUFFIX,)):
    symbolic()
    ops = list(operations(3, 2))
    reset = tuple(i-i%3 for i in range(6))
    native = tuple(tuple(reset[i] + ops[j//3][i%3][j%3] for j in range(6)) for i in range(6))
    labels, states = compile_states(reset, native)
    w = builder(encode([labels[j] for j in reset]),
                encode([encode([labels[j] for j in row]) for row in native]))
    inline = abstract("x", (states[2], (E, "x")))
    once = abstract("x", (app(S, I, I, w, labels[2]), (E, "x")))
    short = probe(SUFFIX, labels[2])
    rows = [measure(p, states) for p in (inline, once, short)]
    for suffix in suffixes:
        if suffix != SUFFIX:
            assert measure(probe(suffix, labels[2]), states) == rows[-1]
    assert [r["leaves"] for r in rows] == [3015, 722, 37]
    assert all(b-a == 176 for a, b in zip(rows[0]["steps"], rows[-1]["steps"]))
    return dict(extractor=fmt(EXTRACT).upper(), probe=fmt(short).upper(), costs=rows)


if __name__ == "__main__":
    print(build(search())["costs"])
