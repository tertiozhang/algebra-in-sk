"""Integer complexity, with all optimal last steps and their polynomial readings."""
from functools import lru_cache
from math import isqrt

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, PLUS, app, numeral
from partitions import number, reduce_both


@lru_cache(None)
def ceiling(m):
    """Maximum value attainable with m ones."""
    if m <= 1:
        return m
    q, r = divmod(m, 3)
    if r == 1:
        return 4 * 3**(q-1)
    return (1 if not r else 2) * 3**q


@lru_cache(None)
def caps(m):
    # Smaller expenditure need not correspond to the smaller integer.
    return [(ceiling(t)+ceiling(m-t), ceiling(t)) for t in range(m//2, 0, -1)]


def solve(limit, prune=True):
    costs = [0, 1]
    roots = [(), ()]
    examined = 0
    for n in range(2, limit+1):
        bound = costs[n-1]+1
        options = []
        for a in range(2, isqrt(n)+1):
            if n % a == 0:
                b = n//a
                total = costs[a]+costs[b]
                if total <= bound:
                    bound = total
                    options.append((total, '*', a, b))
        end = n//2
        if prune:
            end = min(end, next((a for s, a in caps(bound) if s >= n), 0))
        examined += end
        for a in range(1, end+1):
            total = costs[a]+costs[n-a]
            if total <= bound:
                bound = total
                options.append((total, '+', a, n-a))
        costs.append(bound)
        roots.append(tuple((op, a, b) for m, op, a, b in options if m == bound))
        assert roots[-1]
    return costs, roots, examined


def combine(op, u, v):
    # Coefficient tuples omit the zero constant term.
    if op == '+':
        z = [0]*max(len(u), len(v))
        for w in (u, v):
            for i, a in enumerate(w):
                z[i] += a
    else:
        z = [0]*(len(u)+len(v))
        for i, a in enumerate(u):
            for j, b in enumerate(v):
                z[i+j+1] += a*b
    return tuple(z)


def formulae(roots):
    """Keep one tree for each distinct polynomial, not just each value."""
    @lru_cache(None)
    def forms(n):
        if n == 1:
            return {(1,): 1}
        out = {}
        for op, a, b in roots[n]:
            for u, x in forms(a).items():
                for v, y in forms(b).items():
                    out.setdefault(combine(op, u, v), (op, x, y))
        return out
    return forms


def triple(poly):
    return (0,)+tuple(3*x for x in poly)


def evaluate(poly, x):
    s = 0
    for a in reversed(poly):
        s = (s+a)*x
    return s


def digits(n):
    assert n > 0
    power = s = 0
    t = n
    while t % 3 == 0:
        power += 1
        t //= 3
    while t:
        t, r = divmod(t, 3)
        s += r
    return power, s


def allowance(n, m):
    top, bottom = 3**m, n**3
    assert top >= bottom
    w = 1
    while 8*top >= 9*bottom:
        top *= 8
        bottom *= 9
        w *= 2
    return w


def exposed(roots, costs):
    # Fewest exposed threes among all optimal trees. The product case adds.
    minimum = [0, 0]
    for n in range(2, len(roots)):
        e = min((minimum[a]+minimum[b] if op == '*' else int(n == 3))
                for op, a, b in roots[n])
        minimum.append(e)
        v, s = digits(n)
        assert 0 <= e <= v
        assert s+2*(v-e) <= allowance(n, costs[n])
        if e and n > 3:
            assert costs[n] == costs[n//3]+3
    return minimum

# A formula is a consumer of a leaf and two operations.
def body(tree):
    if tree == 1:
        return "x"
    op, left, right = tree
    return app("a" if op == '+' else "m", body(left), body(right))


def program(tree):
    return abstract("xam", body(tree))


def pretty(tree):
    if tree == 1:
        return "x"
    op, left, right = tree
    return "("+pretty(left)+(" + " if op == "+" else " × ")+pretty(right)+")"


x3 = app("a", "x", app("a", "x", "x"))
LIFT = abstract("fxam", app("m", x3, app("f", "x", "a", "m")))


def observe(term, x, times=B):
    nf, steps = reduce_both(app(term, numeral(x), PLUS, times, "f", "x"))
    return number(nf), steps


def build():
    _, roots, _ = solve(33)
    forms = formulae(roots)
    records = []
    for n in (11, 33):
        for poly, tree in sorted(forms(n).items(), key=lambda t: evaluate(t[0], 2)):
            records.append(dict(n=n, coefficients=poly, formula=pretty(tree),
                                term=fmt(program(tree)).upper()))
    return dict(lift=fmt(LIFT).upper(), records=records)

def audit_allowance():
    # Include nonoptimal formulas too. At fixed size and value the fewest
    # exposed threes give the strongest check, and suffice for both parents.
    states = [{}, {1: 0}]
    for m in range(2, 17):
        level = {}
        for i in range(1, m//2+1):
            for a, p in states[i].items():
                for b, q in states[m-i].items():
                    level[a+b] = min(level.get(a+b, m), int(a+b == 3))
                    level[a*b] = min(level.get(a*b, m), p+q)
        assert max(level) == ceiling(m)
        states.append(level)
    for m, level in enumerate(states):
        for n, e in level.items():
            v, s = digits(n)
            assert s+2*(v-e) <= allowance(n, m)
    print("all reachable size/value pairs through 16 ones", sum(map(len, states)))


def audit_search():
    # Exhaustive root comparison includes equal optima, not just the costs.
    costs, roots, examined = solve(50000)
    exact, all_roots, full = solve(2048, False)
    assert costs[:2049] == exact and roots[:2049] == all_roots
    assert all(ceiling(m) == max(max(ceiling(i)+ceiling(m-i),
                                     ceiling(i)*ceiling(m-i))
                                 for i in range(1, m)) for m in range(2, 81))
    print("sum splits through 2048", solve(2048)[2], "of", full)
    print("sum splits through 50000", examined, "of", sum(n//2 for n in range(2,50001)))
    minimum = exposed(roots, costs)
    forms = formulae(roots)
    changed = []
    for n in range(2, 1001):
        old = {triple(p) for p in forms(n)}
        new = set(forms(3*n))
        if minimum[3*n]:
            assert old == new
        if costs[3*n] == costs[n]+3:
            assert old <= new
            if old != new:
                changed.append(n)
    assert changed[0] == 11
    cheaper = next(n for n in range(2, 1001) if costs[3*n] < costs[n]+3)
    assert cheaper == 107 and (costs[107], costs[321]) == (16, 18)
    print("same price increment, new polynomials", len(changed), changed[:8])
    print("first cheaper", cheaper, costs[107], costs[321])
    for t in range(8):
        n = 11*3**t
        assert costs[n] == 8+3*t and minimum[n] == max(0, t-1)
        assert len(forms(n)) == (6 if t else 3)
        print(n, costs[n], minimum[n], len(forms(n)))
    return forms, costs


def by_size(limit):
    # Independent bottom-up closure: all polynomial readings at a given cost,
    # including nonminimal trees. Reuse is for computation only.
    levels = [set(), {(1,)}]
    first = {1: (1, {(1,)})}
    for m in range(2, limit+1):
        level = set()
        for i in range(1, m//2+1):
            for p in levels[i]:
                for q in levels[m-i]:
                    for op in "+*":
                        level.add(combine(op, p, q))
        levels.append(level)
        for p in level:
            cost, forms = first.setdefault(sum(p), (m, set()))
            if cost == m:
                forms.add(p)
    return first


def audit_programs(forms, costs):
    seen = by_size(12)
    for n, (cost, polys) in seen.items():
        assert costs[n] == cost and set(forms(n)) == polys
    print("whole size layers through 12 ones", len(seen))
    checks = []

    def check(term, x, goal, op=B):
        value, steps = observe(term, x, op)
        assert value == goal, (x, goal, value)
        checks.append(steps)

    for n in range(1, 101):
        for p, tree in forms(n).items():
            f = program(tree)
            check(f, 1, n)
            check(f, 1, costs[n], PLUS)
            if n in (11, 33, 99):
                check(f, 2, evaluate(p, 2))
            if n in (11, 33):
                g = (LIFT, f)
                check(g, 1, 3*n)
                check(g, 1, costs[n]+3, PLUS)
                check(g, 2, 6*evaluate(p, 2))
    for n in (11, 33, 99):
        print("replace one by two", n, sorted(evaluate(p, 2) for p in forms(n)))
    print("Lift leaves", leaves(LIFT), "SK observations", len(checks), "maximum", max(checks))


if __name__ == "__main__":
    audit_allowance()
    audit_programs(*audit_search())
