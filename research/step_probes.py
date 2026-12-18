"""Exact worst-case questions for any compatible square and cube."""
from collections import defaultdict
from itertools import product

from missing_step import analyze, observe
from step_questions import fixed_minimum, minimax


def cost(plan):
    fixed = adaptive = 0
    for z, children in plan.parents.items():
        s = plan.spare(z)
        r = len(plan.needed[z])
        if not children:
            continue
        if not s:
            fixed += max(0, r-1)
            adaptive += max(0, r-1)
            continue
        if len(children) == 1 and children[0] == z and s == 1:
            continue
        adaptive += r + (s if len(children) >= 2 else 0)
        if len(children) >= 2:
            fixed += s+r
        weights = []
        for y in children:
            if not plan.parents[y]:
                fixed += len(plan.outside[y])
                weights.append(len(plan.outside[y])-1)
            elif len(plan.parents[y]) == 1 and plan.spare(y):
                fixed += len(plan.outside[y])
                weights.append(plan.spare(y))
        adaptive += sum(sorted(weights, reverse=True)[:s])
    return fixed, adaptive


def recover(plan, ask, *, fixed=False):
    """Construct a minimum fixed or worst-case optimal adaptive interrogation."""
    h = plan.step
    row = h.copy()
    par = plan.parents
    out = plan.outside
    marked = set()
    # Determine every tight matching. For branching vertices, read one
    # reverse witness per mandatory target, then scan only the spare slots.
    for z, children in par.items():
        if not children:
            continue
        if not plan.spare(z):
            if out[z]:
                targets = set(plan.needed[z])
                for t in out[z][:-1]:
                    row[t] = ask(t)
                    targets.remove(row[t])
                row[out[z][-1]], = targets
            continue
        if not fixed:
            for y in plan.needed[z]:
                x = out[y][0]
                t = ask(x)
                row[x] = t
                row[t] = y
        if len(children) > 1:
            for t in out[z]:
                if t not in row:
                    row[t] = ask(t)
                    marked.add(row[t])

    # With a unary parent there is only one possible group to activate.
    for y, children in par.items():
        if len(children) != 1 or not plan.spare(y):
            continue
        z = h[y]
        possible = plan.spare(z) and (z != y or len(out[z]) > 1)
        read = possible and (fixed or len(par[z]) == 1 or y in marked)
        for t in out[y]:
            if t not in row:
                row[t] = ask(t) if read else children[0]

    first = {}
    for slots in out.values():
        for t in slots:
            if t in row:
                first.setdefault(row[t], t)
    for y, children in par.items():
        if children:
            continue
        z = h[y]
        for x in out[y]:
            if x not in row:
                read = plan.spare(z) and (fixed or len(par[z]) == 1 or y in marked)
                row[x] = ask(x) if read else first[y]
    f = tuple(row[i] for i in range(len(plan.a)))
    assert observe(f) == (plan.a, plan.b)
    return f


def run_pair(p, fs):
    plan = analyze(*p)
    fixed, adaptive = cost(plan)
    paths = set()
    worst = 0
    for f in fs:
        for static in (False, True):
            path = []

            def ask(x):
                path.append(x)
                return f[x]

            assert recover(plan, ask, fixed=static) == f
            assert len(set(path)) == len(path)
            if static:
                paths.add(tuple(path))
                assert len(path) == fixed
            else:
                worst = max(worst, len(path))
    assert len(paths) == 1 and worst == adaptive, (plan, worst, adaptive)
    return fixed, adaptive


def audit(n):
    pairs = defaultdict(list)
    for f in product(range(n), repeat=n):
        pairs[observe(f)].append(f)
    saved = 0
    for p, fs in pairs.items():
        fixed, adaptive = run_pair(p, fs)
        if len(fs) > 1:
            assert fixed_minimum(fs) == fixed
            assert minimax(fs) == adaptive
        saved += fixed > adaptive
    print("States, pairs, strict savings:", n, len(pairs), saved)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seven", action="store_true", help="include all seven-state policies")
    args = parser.parse_args()
    for i in range(1, 8 if args.seven else 7):
        audit(i)
