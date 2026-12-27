"""Replay every certificate with an independent leftmost SK reducer."""
from itertools import product
from synthesize import solve, proof, subst, atoms, app, S, K
from transfer.terms import step


def upper(t):
    if not isinstance(t,tuple):
        return t.upper() if t in (S,K) else t
    return upper(t[0]),upper(t[1])


def replay(names, laws):
    sols, stats, eqs = solve(names, laws)
    assert len(sols) == 2
    for env in sols:
        assert all(atoms(t) <= {S,K} for t in env.values())
        for eq in eqs:
            paths = proof(eq, env, 64)
            assert paths[0][-1] == paths[1][-1]
            for term, path in zip(eq, paths):
                assert path[0] == subst(term, env)
                assert all(step(upper(x)) == upper(y) for x,y in zip(path,path[1:]))
    print("verified", laws, stats)
    return sols


def nf(t):
    for used in range(101):
        u = step(t)
        if u is None:
            return t
        if used == 100:
            break
        t = u
    raise AssertionError("did not reach normal form")


def exact_budgets():
    from first_last import normalize as first
    from observable_states import normalize as states

    # Each leaf block contracts once. S has only two arguments, so the
    # balanced internal nodes never contract and recursion stays shallow.
    def tree(n):
        if n == 1:
            return app(K, K, K), K
        a, x = tree(n // 2)
        b, y = tree(n - n // 2)
        return app(S, a, b), app(S, x, y)

    def exhausted(run, *args):
        try:
            run(*args)
        except RuntimeError as exc:
            assert str(exc) == "reduction budget exceeded"
        else:
            raise AssertionError("accepted a reducible term at the budget boundary")

    assert states(K, 0) == K
    term, expected = tree(1)
    exhausted(states, term, 0)
    assert states(term, 1) == expected
    for n in (499, 500, 501):
        term, expected = tree(n)
        if n > 500:
            exhausted(first, term)
        else:
            assert first(term) == expected
        if n == 500:
            assert states(term) == expected
            exhausted(states, term, n - 1)


if __name__ == "__main__":
    exact_budgets()
    laws = ["F(x,x)=x","F(F(x,y),z)=F(x,F(y,z))"]
    solutions = replay("F",laws)
    assert [nf(app(upper(e["F"]),"x","y")) for e in solutions] == ["x","y"]
    hits, stats, _ = solve("F",laws+["F(x,y)=F(y,x)"])
    assert not hits and stats["unknown"] == 0
    a = (("S","S"),"K")
    assert nf(app(a,"x","x")) == (("x","x"),"x")
    booleans = ("K",("S","K"))
    for x,y,z in product(booleans,repeat=3):
        assert nf(app(a,x,y)) == (y if x=="K" else ("S","K"))
        assert nf(app(a,x,x)) == x
        assert nf(app(a,x,y)) == nf(app(a,y,x))
        assert nf(app(a,app(a,x,y),z)) == nf(app(a,x,app(a,y,z)))
    replay("FGH",["F(G(x,y))=x","H(G(x,y))=y"])
    print("verified Boolean subdomain, free-variable contrast and closed SK witnesses")
