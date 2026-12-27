"""Cross-check joint synthesis, including every default ordered-pair solution."""
from itertools import product

from check_synthesis import nf, upper
from equation_holes import Domain, constraints
from equation_terms import Combinator, Free, Hole, Unknown
from paradox import I, K, S, app
from synthesize import atoms, candidates, check_law, parse, proof, solve, subst, trace
from transfer.terms import step

PAIR = ["F(G(x,y))=x", "H(G(x,y))=y"]
SWAP = ["F(G(x,y),G(y,x))=x", "G(x,x)=x"]
STRATEGIES = ("enumerate", "holes", "adaptive")


def names():
    # No spelling, prefix or change of case can capture another kind of atom.
    assert len({K, Combinator.K, Unknown("k"), Free("k"), Hole("k")}) == 5
    env = {"k": S, "s": K, "x": I}
    t = (Unknown("k"), (Free("k"), (Hole("k"), Combinator.K)))
    assert subst(t, env) == (S, (Free("k"), (Hole("k"), K)))
    assert subst((S, K), env) == (S, K)
    eq = parse("k(K,x)=S(k,K,x)", {"k"}, {})
    assert subst(eq[0], env) == app(S, K, Free("x"))
    assert subst(eq[1], env) == app(S, S, Free("K"), Free("x"))
    # The AST would normalize both K to K and 𝑘 to k.
    for strategy in STRATEGIES:
        for var, literal in (("s", S), ("k", K), ("K", K), ("𝑘", K)):
            got, _, _ = solve([var], [var+"="+literal.upper()], bound=1,
                              limit=None, strategy=strategy)
            assert got == [{var: literal}]
        got, _, _ = solve(["k"], ["K(x,y)=x", "k=S"], bound=1,
                          limit=None, strategy=strategy)
        assert got == [{"k": S}]
        got, _, _ = solve(["s", "k"], ["s=K", "k=S", "k(s,x,y)=S(K,x,y)"],
                          bound=1, limit=None, strategy=strategy)
        assert got == [{"s": K, "k": S}]
        got, _, _ = solve(["F"], ["F(k)=k", "F(s)=s", "F(α)=α"],
                          bound=1, limit=None, strategy=strategy)
        assert got == [{"F": I}]


def hole_roles():
    # F = K □. One law permits every filling, another constrains the same hole.
    constant = parse("F(x)=F(y)", {"F"}, {})
    target = parse("F(x)=K", {"F"}, {})
    hole = Hole("F", "1")
    env = {"F": (K, hole)}
    status, paths = check_law(constant, env)
    assert status == "proved" and paths[0][-1] == paths[1][-1] == hole
    assert check_law(target, env) == ("unknown", None)
    assert check_law(target, {"F": (K, K)})[0] == "proved"
    assert check_law(target, {"F": (K, S)})[0] == "refuted"


def application_arities():
    # All groupings build the same left-associated tree. An argument starts
    # a fresh application spine. The largest use can be on either side.
    names = {"F", "G", "K", "Bare"}
    expected = parse("F(G(a,b),c,d)=K(Bare,x)", names, {})
    for law in ("F(G(a)(b))(c,d)=K(Bare)(x)",
                "F(G(a,b),c)(d)=K(Bare,x)",
                "F(G(a)(b))(c)(d)=K(Bare,x)"):
        arities = {}
        assert parse(law, names, arities) == expected
        assert arities == {"F": 3, "G": 2, "K": 2, "Bare": 0}
        parse("F=K(G(a),b)(F(a))", names, arities)
        assert arities == {"F": 3, "G": 2, "K": 2, "Bare": 0}
        parse("G(x)=G(x,y)(z)", names, arities)
        assert arities["G"] == 3

    for strategy in STRATEGIES:
        for law in ("F(x,y)=y", "F(x)(y)=y"):
            hits, stats = checked("F", [law], strategy, bound=1, extra=0)
            assert hits == [{"F": (K, I)}]
            assert stats["product"] == 8 and not stats["unresolved"]


def branches():
    for arity in (1, 2):
        terms = candidates(arity, 3, 1)
        domain = Domain("Op", terms)
        stack, found = [domain.full], set()
        while stack:
            mask = stack.pop()
            t = domain.pattern(mask)
            holes = [h for h in atoms(t) if isinstance(h, Hole)]
            if not holes:
                assert mask.bit_count() == 1 and t not in found
                found.add(t)
                continue
            # Split away from the left edge as well. Siblings must stay correlated.
            parts = list(domain.split(mask, max(holes, key=lambda h: h.path)))
            assert len(parts) >= 2 and sum(parts) == mask
            stack.extend(parts)
        assert found == set(terms)

    x, y = Free("x"), Free("y")
    g = Hole("G")
    t = app(g, x, y)
    rows = [(app(S, K, Hole(name, "1"), t), goal)
            for name, goal in (("F", x), ("H", y))]
    assert constraints([(trace(a, 1)[-1], b) for a,b in rows])[0] is None
    assert constraints([(trace(a, 2)[-1], b) for a,b in rows])[0] == "shared"
    assert constraints([((g,x), x), ((g,y), y)])[0] is None
    assert constraints([((g,x), (g,y))])[0] is None
    assert constraints([((g,x), y)])[0] == "erased"
    assert trace(app(S, K, K, g), 1)[-1] == ((K,g), (K,g))
    # Don't recurse forever on cyclic constraints or assume an occurs check.
    h = Hole("H")
    assert constraints([(g,(K,g)), (h,(K,h)), (g,h)])[0] is None
    for strategy in STRATEGIES:
        hits, s, _ = solve("F", ["F(x)=x"], bound=1, fuel=1, strategy=strategy)
        assert not hits and s["unknown"] == s["unresolved"] == 1
        hits, s, _ = solve("F", ["F(x)=x"], bound=1, fuel=1, max_fuel=2,
                           strategy=strategy)
        assert hits == [{"F": I}] and s["unknown"] == 0
    assert check_law(parse("F(x)=x", {"F"}, {}), {}) == ("unknown", None)
    assert check_law(((g,x), x), {}) == ("unknown", None)
    hits, s, _ = solve("FG", ["F(x,y)=G(x,y)", "G(x,y)=x", "F(x,y)=y"])
    assert not hits and s["shared"] == 1 and not s["tested"]


def checked(names, laws, strategy, limit=None, **kwargs):
    hits, s, eqs = solve(names, laws, strategy=strategy, limit=limit, **kwargs)
    assert s["tested"] == s["proved"] + s["refuted"] + s["unknown"]
    assert s["product"] == len(hits) + s["excluded"] + s["unresolved"] + s["unvisited"]
    assert s["unvisited"] >= 0 and (limit is not None or not s["unvisited"])
    for env in hits:
        assert all(atoms(t) <= {S, K} for t in env.values())
        for eq in eqs:
            paths = proof(eq, env, kwargs.get("fuel", 64), max_fuel=kwargs.get("max_fuel"))
            assert paths and paths[0][-1] == paths[1][-1]
            for term, path in zip(eq, paths):
                assert path[0] == subst(term, env)
                assert all(step(upper(x)) == upper(y) for x, y in zip(path, path[1:]))
    return hits, s


def pair_control():
    # Separate exhaustive join with the uppercase reducer. A closed projection
    # cannot recover a symbol absent from the normal form of its input.
    x, y = Free("x"), Free("y")
    hits = []
    retained = 0
    for g in candidates(2, 3, 1):
        packed = nf(app(upper(g), x, y))
        if not {x, y} <= atoms(packed):
            continue
        retained += 1
        first, second = [], []
        for p in candidates(1, 3, 1):
            value = nf((upper(p), packed))
            if value == x:
                first.append(p)
            if value == y:
                second.append(p)
        hits.extend(dict(G=g, F=f, H=h) for f, h in product(first, second))
    assert retained == 115 and len(hits) == 2
    return hits


def compare():
    cases = [
        ("FG", ["F(G(x))=x", "G(F(x))=x"]),
        ("FG", ["F(x)=G(x)"]),
        ("F", ["F(x)=F(y)"]),
        ("F", ["F(x)=x", "F(y)=y"]),
        ("FG", ["K(x,G(y))=F(x)"]),
        ("F", ["F(x,x)=x"]),
        ("FG", ["F(G(x))=x", "G(x)=x", "F(y)=y"]),
    ]
    for names, laws in cases:
        for fuel, retry in ((0, None), (1, 5), (8, None)):
            opts = dict(bound=2, fuel=fuel, max_fuel=retry)
            expected, _ = checked(names, laws, "enumerate", **opts)
            for strategy in ("holes", "adaptive"):
                result, _ = checked(names, laws, strategy, **opts)
                assert result == expected, (names, laws, strategy, opts)
                if len(result) > 1:
                    assert checked(names, laws, strategy, 1, **opts)[0] == expected[:1]


def refinement():
    from analyze import next_sk
    from equation_holes import separation, self_application

    x = Free("x")
    delta = app(S, I, I)
    omega = delta, delta
    assert self_application(omega) and self_application((omega, x))
    assert not self_application(app(K, x, omega))
    assert separation(omega, delta, atoms(omega), atoms(delta)) == "divergent_head"
    assert not separation(omega, (I, omega), atoms(omega), atoms(omega))
    # All simultaneous one-step descendants of the same source are convertible.
    level = [[], [S, K, x]]
    checks = 0
    for size in range(2, 7):
        level.append([t for j in range(1, size) for t in product(level[j], level[size-j])])
        for t in level[-1]:
            reducts = [t, *next_sk(t)]
            for i, a in enumerate(reducts):
                for b in reducts[i+1:]:
                    assert not separation(a, b, atoms(a), atoms(b))
                    checks += 1
    for _ in range(30):
        assert self_application(omega) and all(map(self_application, next_sk(omega)))
        omega = next(next_sk(omega))
    for strategy in STRATEGIES:
        # One step is insufficient for I x. Keep a true unknown, but let
        # a second independent contradiction close the same assignment.
        opts = dict(bound=1, extra=0, fuel=1, refine_unknown=True)
        hits, s = checked("F", ["F(x)=x"], strategy, **opts)
        assert not hits and s["unresolved"] == 1
        hits, s = checked("F", ["F(x)=x", "x=y"], strategy, **opts)
        assert not hits and not s["unresolved"]
        laws = ["J(E,f)=E", "J(D(x),f)=f(x)"]
        opts = dict(bound=2, extra=2)
        old, before = checked("JED", laws, strategy, **opts)
        hits, after = checked("JED", laws, strategy, refine_unknown=True, **opts)
        assert old == hits and len(hits) == 2
        assert before["unresolved"] and not after["unresolved"]
        assert after["divergent_head"] and after["lost_input"]
    print("Convertible pairs kept:", checks)


def integration():
    shared = []

    def record(reason, env, pairs, volume):
        if reason == "shared":
            shared.append(volume)

    expected = pair_control()
    for strategy in STRATEGIES:
        hits, s = checked("FGH", PAIR, strategy, on_prune=record)
        assert hits == expected and s["product"] == 430*195*195
        other, counts = checked("FGH", ["F(G(x)(y))=x", "H(G(x)(y))=y"], strategy)
        assert other == hits and counts == s
        if strategy == "holes":
            assert 10750 in shared
        if strategy != "enumerate":
            assert s["shared"] and s["pruned"] and not s["unresolved"]
        print("pair", strategy, s["tested"], "checks,", s["unresolved"], "unresolved")

    demand, a = checked("FG", SWAP, "holes")
    planned, b = checked("FG", SWAP, "adaptive")
    assert demand == planned and len(planned) == 85
    assert not a["unresolved"] and not b["unresolved"]
    assert b["switches"] and b["skipped"] and b["reorders"]
    print("swap symbolic steps", a["symbolic_steps"], b["symbolic_steps"])


if __name__ == "__main__":
    names()
    application_arities()
    hole_roles()
    branches()
    compare()
    refinement()
    integration()
    print("verified typed symbols, shared holes, adaptive search and independent replay")
