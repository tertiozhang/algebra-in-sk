"""Which observations distinguish infinite SK streams with the same entries?"""
from collections import Counter

from analyze import fmt
from check_synthesis import upper
from clock_bit import I, K, S, abstract, app, leaves
from cube_certificate import grammar, verify
from cycle_order import run
from joint_groups import lower
from observable_states import normalize
from require_idempotence import demand, refine
from synthesize import trace
from transfer.terms import forms, size


TAIL = K, I


def cell(a, b):
    return app(S, app(S, I, (K, a)), (K, b))


def prefix(n, rest):
    for i in reversed(range(n)):
        rest = cell(I if i % 2 else K, rest)
    return rest


def alternating(block):
    assert block > 0 and block % 2 == 0
    body = prefix(block, ("x", "x"))
    w = abstract("x", body)
    assert normalize((w, "x")) == body
    return w, w


def routers():
    # Free arguments make these selection laws valid even for divergent inputs.
    tests = [((upper(q), "a", "b"), v) for q, v in ((K, "a"), (TAIL, "a"), (S, "b"))]
    pending = []

    def check(t):
        results = [demand(app(t, *args), goal, [64], {}) for args, goal in tests]
        if False in results:
            return False
        if None in results:
            pending.append(t)
            return False
        return True

    hits, stats = refine(tests, 9, check)
    uncertain = set(pending)
    pending.clear()
    all_terms = forms(9)
    assert set(hits) == {t for t in all_terms if check(t)}
    assert set(pending) == uncertain
    assert Counter(map(size, pending)) == {8: 2, 9: 9}
    for t in pending:
        # Overapproximate every descendant on the S test, then exclude b.
        u = app(t, "S", "a", "b")
        verify(u, "b", grammar(u))
    assert [size(t) for t in hits] == [9, 9]
    for t in hits:
        for args, goal in tests:
            assert normalize(lower(app(t, *args))) == goal
    return list(map(lower, hits)), len(all_terms), stats["complete"], len(pending)


def wrap(g, stream, value):
    # wrap(g,m,d) q ->* g q (m q) d
    return app(S, app(S, g, stream), (K, value))


def read(t, i):
    for _ in range(i):
        t = t, TAIL
    return t, K


def cost(t, expected):
    count, out = run(t)
    assert out == normalize(t, limit=6000) == expected
    return count


def build():
    gates, total, complete, certified = routers()
    assert normalize((cell("a", "b"), "q")) == app("q", "a", "b")
    m, longer = alternating(2), alternating(4)
    assert leaves(m) == 66 and leaves(prefix(2, m)) == 84
    assert len(trace((m[0], "x"), 80)) == 14
    for g in gates:
        u = wrap(g, "m", "d")
        for q in (K, TAIL):
            assert normalize((u, q)) == ("m", q)
        assert normalize((u, S)) == "d"
    g = gates[0]
    streams = [m, longer, wrap(g, m, K), wrap(g, m, I)]
    samples = []
    for i in range(17):
        value = K if i % 2 == 0 else I
        # An open tail at exactly the requested index leaves an unsolved call.
        assert normalize(read(prefix(i, "u"), i), limit=6000) == ("u", K)
        assert normalize(read(prefix(i+1, "u"), i), limit=6000) == value
        samples.append([cost(read(t, i), value) for t in streams])
    # A context that actually passes the stream to itself.
    f = abstract("x", app("x", "x", K, K))
    assert normalize((f, prefix(1, "u"))) == ("u", K)
    assert normalize((f, prefix(2, "u"))) == I
    assert [cost((f, t), I) for t in streams[:2]] == [35, 35]
    probes = [cost((t, S), v) for t, v in zip(streams[2:], (K, I))]
    return dict(terms=[fmt(t).upper() for t in streams], sizes=list(map(leaves, streams)),
                gates=[fmt(t).upper() for t in gates], samples=samples, probes=probes,
                total=total, complete=complete, certified=certified)


if __name__ == "__main__":
    data = build()
    for key in ("sizes", "gates", "samples", "probes", "total", "complete", "certified"):
        print(key, data[key])
