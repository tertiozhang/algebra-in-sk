"""Bounded synthesis of closed SK operators from equations with free symbols."""
import argparse
from functools import lru_cache
from itertools import product
from math import prod

from analyze import next_sk
from clock_bit import abstract, leaves
from equation_terms import Hole, Unknown, atoms, parse, show, subst
from paradox import S, K, app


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
            # An open head awaiting a binding is not a final SK constructor.
            if any(isinstance(t, (Unknown, Hole)) for p in (left, right) for t in atoms(p[-1])):
                return "unknown", None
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


def solve(unknown, laws, bound=3, extra=1, fuel=64, limit=2, *, max_fuel=None,
          strategy="adaptive", on_prune=None, refine_unknown=False, infer_units=False):
    """Return certified solutions, counts and parsed equations. None as limit
    exhausts the domain. The strategy changes traversal, never the laws.
    """
    if fuel < 0 or (max_fuel is not None and max_fuel < fuel):
        raise ValueError("expected 0 <= fuel <= max_fuel")
    if bound < 1 or extra < 0 or (limit is not None and limit < 1):
        raise ValueError("expected positive body and limit, nonnegative extra")
    if strategy not in ("adaptive", "holes", "enumerate"):
        raise ValueError("expected adaptive, holes or enumerate")
    unknown = tuple(unknown)
    names = set(unknown)
    if (not names or len(names) != len(unknown) or names & {"S","K"}
            or not all(t.isidentifier() for t in names)):
        raise ValueError("Use distinct operator names other than S and K")
    arities = {}
    eqs = [parse(law,names,arities) for law in laws]
    if names != set(arities):
        raise ValueError("Each unknown must occur in at least one equation")
    deps = [tuple(sorted(t.name for t in atoms(a) | atoms(b) if isinstance(t, Unknown)))
            for a, b in eqs]
    domains = {n:candidates(arities[n],bound,extra) for n in names}
    order = sorted(names,key=lambda n:(-sum(n in d for d in deps),len(domains[n]),n))
    stats = dict(strategy=strategy, product=prod(map(len,domains.values())), tested=0, order=order,
                 proved=0, refuted=0, unknown=0, excluded=0, unresolved=0)
    if infer_units:
        from equation_units import filter_units, head_loop, residual_word
        from equation_terms import Free

        def unit_test(law,binding):
            return check_law(law,binding,fuel,max_fuel=max_fuel)

        if not filter_units(eqs,domains,stats,unit_test):
            stats.update(solutions=0, unvisited=0)
            return [],stats,eqs
        word_tests = [residual_word(eq,stats["forced_identities"]) for eq in eqs]
        cycles = {}
        stats.update(word_probes=0,word_loops=0)
    memo = {}
    if refine_unknown:
        stats.update(lost_input=0, incompatible=0, divergent_head=0)

    def check(i, env):
        key = i, tuple(env[k] for k in deps[i])
        if key not in memo:
            status, _ = check_law(eqs[i], env, fuel, max_fuel=max_fuel)
            if status == "unknown" and refine_unknown:
                from equation_holes import separation
                # A label can also disappear by reducing a subterm first,
                # even when the whole expression keeps copying that subterm.
                def support(t):
                    last = trace(subst(t, env), max_fuel or fuel)[-1]
                    possible = atoms(last)
                    if isinstance(t, tuple) and possible:
                        possible &= support(t[0])[1] | support(t[1])[1]
                    return last, possible

                (a, left), (b, right) = map(support, eqs[i])
                reason = separation(a, b, left, right)
                if reason:
                    stats[reason] += 1
                    status = "refuted"
            if status == "unknown" and infer_units and word_tests[i]:
                t = Free("input")
                for name in reversed(word_tests[i]):
                    t = env[name],t
                if t not in cycles:
                    cycles[t] = head_loop(t, max_fuel or fuel)
                    stats["word_probes"] += 1
                    stats["word_loops"] += int(cycles[t] is not None)
                if cycles[t] is not None:
                    status = "refuted"
            memo[key] = status
            stats["tested"] += 1
            stats[status] += 1
        return memo[key]

    if strategy != "enumerate":
        from equation_holes import search

        def residual(i, env):
            paths = [trace(subst(side,env), fuel) for side in eqs[i]]
            stats["symbolic_steps"] += sum(len(p)-1 for p in paths)
            return paths[0][-1], paths[1][-1]

        solutions = search(domains, order, deps, residual, check, stats, limit, on_prune,
                           strategy == "adaptive", refine_unknown)
    else:
        solutions, env = [], {}

        def visit(depth):
            if depth == len(order):
                solutions.append(env.copy())
                return
            name = order[depth]
            for t in domains[name]:
                env[name] = t
                undecided = False
                for i, d in enumerate(deps):
                    if all(k in env for k in d):
                        status = check(i, env)
                        if status == "unknown" and refine_unknown:
                            undecided = True
                            continue
                        if status != "proved":
                            volume = prod(len(domains[n]) for n in order[depth+1:])
                            stats["excluded" if status == "refuted" else "unresolved"] += volume
                            break
                else:
                    if undecided and depth+1 == len(order):
                        stats["unresolved"] += 1
                    else:
                        visit(depth+1)
                if limit is not None and len(solutions) >= limit:
                    break
            del env[name]
        visit(0)
    stats["solutions"] = len(solutions)
    stats["unvisited"] = stats["product"] - stats["excluded"] - stats["unresolved"] - len(solutions)
    return solutions, stats, eqs


if __name__ == "__main__":
    import sys
    if sys.argv[1:2] == ["--actions"]:
        from action_laws import main
        main(sys.argv[2:], prog="synthesize.py --actions")
        sys.exit(0)

    p = argparse.ArgumentParser(
        description=__doc__,
        epilog="For exact joint classes with specified open actions, run "
               "synthesize.py --actions --help. This mode has no term-size bound.")
    p.add_argument("names", help="comma-separated unknowns, e.g. F,G,H")
    p.add_argument("laws", nargs="+")
    stop = p.add_mutually_exclusive_group()
    stop.add_argument("--limit", type=int, default=2)
    stop.add_argument("--all", action="store_true", help="visit the whole bounded domain")
    p.add_argument("--strategy", choices=("adaptive", "holes", "enumerate"), default="adaptive",
                   help="adaptive lookahead (default), demand only, or whole operators")
    p.add_argument("--steps", type=int, default=64)
    p.add_argument("--max-steps", type=int, help="retry inconclusive comparisons up to this bound")
    p.add_argument("--body", type=int, default=3)
    p.add_argument("--extra", type=int, default=1, help="additional parameters in candidate bodies")
    p.add_argument("--refine-unknown", action="store_true",
                   help="check lost inputs and keep testing other laws after an unknown")
    p.add_argument("--infer-units", action="store_true",
                   help="derive necessary identity actions from open word equations")
    p.add_argument("--trace", action="store_true")
    args = p.parse_args()
    if min(args.limit, args.body, args.steps) < 1:
        p.error("Bounds must be positive")
    shown = set()

    def explain(reason, env, pairs, volume):
        if reason in shown:
            return
        shown.add(reason)
        print(f"Prune ({reason}), {volume} assignments")
        print("  ".join(f"{n} = {show(t)}" for n,t in env.items()))
        for left, right in pairs:
            print(" ", show(left), "=", show(right))

    try:
        sols, stats, eqs = solve(args.names.split(","), args.laws, bound=args.body,
                                 fuel=args.steps, limit=None if args.all else args.limit,
                                 max_fuel=args.max_steps, strategy=args.strategy,
                                 extra=args.extra, refine_unknown=args.refine_unknown,
                                 infer_units=args.infer_units, on_prune=explain if args.trace else None)
    except (ValueError, SyntaxError) as err:
        p.error(str(err))
    switch = stats.pop("first_switch", None)
    if args.trace and switch:
        print("First change of plan (rejected assignments / estimated work)")
        for label, (hole, gain, cost) in zip(("Initial", "Chosen"), switch):
            print(f"  {label} {hole}: {gain} / {cost}")
    print(stats)
    if stats["unknown"]:
        print(f'{stats["unknown"]} inconclusive law checks left '
              f'{stats["unresolved"]} assignments unresolved.')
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
