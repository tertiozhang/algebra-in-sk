"""Bounded synthesis of closed SK operators from equations with free symbols."""
import argparse
import ast
from functools import lru_cache
from itertools import product
from math import prod

from analyze import next_sk
from clock_bit import abstract, leaves
from paradox import S, K, app


def parse(text, names, arities):
    def read(node):
        if isinstance(node, ast.Name):
            if node.id in names:
                arities.setdefault(node.id, 0)
                return node.id
            return {"S": S, "K": K}.get(node.id, "$" + node.id)
        if isinstance(node, ast.Call) and not node.keywords and node.args:
            if isinstance(node.func, ast.Name) and node.func.id in names:
                name = node.func.id
                arities[name] = max(arities.get(name, 0), len(node.args))
            return app(read(node.func), *(read(a) for a in node.args))
        raise ValueError("Expected a symbol or application such as F(x,y)")
    if text.count("=") != 1:
        raise ValueError("Expected a single equality")
    return tuple(read(ast.parse(side.strip(), mode="eval").body) for side in text.split("="))


def atoms(t):
    return {t} if isinstance(t, str) else atoms(t[0]) | atoms(t[1])


def subst(t, env):
    if isinstance(t, str):
        return env.get(t, t)
    return subst(t[0], env), subst(t[1], env)


def trim(t, limit=1500):
    stack = [t]
    while stack and limit:
        u = stack.pop()
        if isinstance(u, tuple):
            stack.extend(u)
        limit -= 1
    return not stack


@lru_cache(maxsize=4096)
def trace(t, fuel):
    result = [t]
    for _ in range(fuel):
        u = next(next_sk(t), None)
        if u is None or not trim(u) or u in result:
            break
        result.append(u)
        t = u
    return tuple(result)


def check_law(eq, env, fuel=64, *, max_fuel=None):
    """Return (status, certificate) for convertibility of open SK terms.

    A common reduct proves equality. Only distinct normal forms refute it.
    Fuel, size and repeated-state stops without a join are inconclusive.
    """
    if fuel < 0 or (max_fuel is not None and max_fuel < fuel):
        raise ValueError("expected 0 <= fuel <= max_fuel")
    a, b = (subst(side, env) for side in eq)
    if a == b:
        return "proved", ((a,), (b,))
    budgets = (fuel,) if max_fuel in (None, fuel) else (fuel, max_fuel)
    for budget in budgets:
        left, right = trace(a, budget), trace(b, budget)
        positions = {t:i for i,t in enumerate(right)}
        for i, t in enumerate(left):
            if t in positions:
                return "proved", (left[:i+1], right[:positions[t]+1])
        if all(next(next_sk(p[-1]), None) is None for p in (left, right)):
            return "refuted", None
        if all(len(p)-1 < budget for p in (left, right)):
            break
    return "unknown", None


def proof(eq, env, fuel, *, max_fuel=None):
    """Legacy certificate-only view. None means no certificate was found."""
    return check_law(eq, env, fuel, max_fuel=max_fuel)[1]


@lru_cache(None)
def candidates(arity, bound, extra):
    # Enumerate short open bodies, then eliminate every parameter by SK abstraction.
    unique = {}
    for n in range(arity + extra + 1):
        params = tuple(chr(0x3b1 + i) for i in range(n))
        level = [[], list(params) + [S, K]]
        for length in range(2, bound+1):
            level.append([t for j in range(1, length)
                          for t in product(level[j], level[length-j])])
        for group in level:
            for term in group:
                sk = abstract(params, term)
                unique.setdefault(sk, (params, term))
    return sorted(unique, key=leaves)


def solve(unknown, laws, bound=3, extra=1, fuel=64, limit=2, *, max_fuel=None):
    if fuel < 0 or (max_fuel is not None and max_fuel < fuel):
        raise ValueError("expected 0 <= fuel <= max_fuel")
    names = set(unknown)
    if not names or names & {"S","K"} or not all(t.isidentifier() for t in names):
        raise ValueError("Use distinct operator names other than S and K")
    arities = {}
    eqs = [parse(law,names,arities) for law in laws]
    if names != set(arities):
        raise ValueError("Each unknown must occur in at least one equation")
    deps = [(atoms(a)|atoms(b)) & names for a,b in eqs]
    domains = {n:candidates(arities[n],bound,extra) for n in names}
    order = sorted(names,key=lambda n:(-sum(n in d for d in deps),len(domains[n]),n))
    stats = dict(product=prod(map(len,domains.values())), tested=0, order=order,
                 proved=0, refuted=0, unknown=0)
    solutions, env = [], {}
    memo = {}
    def visit(depth):
        if depth == len(order):
            solutions.append(env.copy())
            return
        name = order[depth]
        for t in domains[name]:
            env[name] = t
            for i, d in enumerate(deps):
                if not d <= env.keys():
                    continue
                key = i, tuple(env[k] for k in sorted(d))
                if key not in memo:
                    stats["tested"] += 1
                    status, _ = check_law(eqs[i], env, fuel, max_fuel=max_fuel)
                    memo[key] = status
                    stats[status] += 1
                if memo[key] != "proved":
                    break
            else:
                visit(depth+1)
            if len(solutions) >= limit:
                break
        del env[name]
    visit(0)
    return solutions, stats, eqs


def show(t):
    if isinstance(t, str):
        return t[1:] if t.startswith("$") else t.upper()
    return "(" + show(t[0]) + " " + show(t[1]) + ")"


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("names", help="comma-separated unknowns, e.g. F,G,H")
    p.add_argument("laws", nargs="+")
    p.add_argument("--limit", type=int, default=2)
    p.add_argument("--steps", type=int, default=64)
    p.add_argument("--max-steps", type=int, help="retry inconclusive comparisons up to this bound")
    p.add_argument("--body", type=int, default=3)
    p.add_argument("--trace", action="store_true")
    args = p.parse_args()
    if min(args.limit, args.body, args.steps) < 1:
        p.error("Bounds must be positive")
    try:
        sols, stats, eqs = solve(args.names.split(","),args.laws,bound=args.body,
                                 fuel=args.steps,limit=args.limit,max_fuel=args.max_steps)
    except (ValueError, SyntaxError) as err:
        p.error(str(err))
    print(stats)
    if stats["unknown"]:
        print(f'{stats["unknown"]} law checks remain inconclusive. Only verified witnesses are shown.')
    if not sols:
        print("No witness within these search and reduction bounds.")
    for env in sols:
        print("  ".join(f"{k} = {show(v)}" for k,v in env.items()))
        for eq, law in zip(eqs,args.laws):
            left,right = proof(eq,env,args.steps,max_fuel=args.max_steps)
            print(law, "=>", show(left[-1]), f"({len(left)-1}+{len(right)-1} steps)")
            if args.trace:
                for path in (left,right):
                    print(" → ".join(map(show,path)))
