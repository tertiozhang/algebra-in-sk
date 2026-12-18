"""Shortest closed SK triple for two open elimination laws."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb

from alternating_zeros import PAIR, moves
from analyze import fmt
from clock_bit import leaves, occurs
from natural_numbers import K, S, app
from partitions import reduce_both


# These names do not guide the enumeration. Check them after the search.
J = app(S, S, K)
E = S, K
D = app(S, (K, (S, (S, (K, K)))), K)
P = S, J
LOOP = J, P
OTHER = app(S, (S, S), S, J)


@cache
def trees(n):
    """Every raw ordered application tree. No normalization restriction."""
    if n == 1:
        return K, S
    return tuple(t for i in range(1, n) for t in product(trees(i), trees(n-i)))


def head(t, budget=100):
    stack = []
    for i in range(budget+1):
        while isinstance(t, tuple):
            stack.append(t[1])
            t = t[0]
        if t == K and len(stack) >= 2:
            t = stack.pop()
            stack.pop()
        elif t == S and len(stack) >= 3:
            t, y, z = stack.pop(), stack.pop(), stack.pop()
            stack.extend(((y, z), z))
        else:
            return t, stack
    return None, []


def plug(term, key, value):
    if isinstance(term, tuple):
        return plug(term[0],key,value), plug(term[1],key,value)
    return value if term == key else term


def inspect(j, e, d, limit):
    """Ask only for a hole that currently blocks one of the head tests."""
    h, args = head(app(j, "p", "f"), limit)
    if type(h) is int or h is None:
        return h
    if h != "p":
        return "fail"
    h, args = head(app(j, (d, "x"), "f"), limit)
    if type(h) is int or h is None:
        return h
    if h != "f" or len(args) != 1:
        return "fail"
    h, args = head(args[0], limit)
    if type(h) is int or h is None:
        return h
    if h != "x" or args:
        return "fail"
    todo = [(app(j,e,"f"),e)]
    for _ in range(limit):
        if not todo:
            return "pass"
        a, b = todo.pop()
        if a == b:
            continue
        h, xs = head(a, limit)
        if h == "f":
            return "fail"
        k, ys = head(b, limit)
        if type(h) is int:
            return h
        if type(k) is int:
            return k
        if h is None or k is None:
            return None
        if h != k or len(xs) != len(ys):
            return "fail"
        todo.extend(zip(xs,ys))
    return None


@cache
def volume(holes, spare):
    if not holes:
        return 1
    return sum(2**n*holes*comb(2*n-holes,n)//(2*n-holes)
               for n in range(holes, holes+spare+1))


def discover(cap=12, limit=24):
    # Candidate trees themselves contain each hole just once. During
    # reduction a hole can be copied, and every copy gets the same filling.
    stack = [((0,1,2), 3, cap-3, 3)]
    counts = Counter()
    hits = []
    while stack:
        row, key, spare, holes = stack.pop()
        answer = inspect(*row,limit)
        if type(answer) is int:
            counts["splits"] += 1
            if spare:
                expanded = tuple(plug(t,answer,(key,key+1)) for t in row)
                stack.append((expanded,key+2,spare-1,holes+1))
            for name in (S,K):
                stack.append((tuple(plug(t,answer,name) for t in row),key,spare,holes-1))
        elif answer == "pass":
            assert not holes
            hits.append(row)
        elif answer is None:
            counts["stopped"] += 1
            counts["unknown"] += volume(holes,spare)
        else:
            counts["excluded"] += volume(holes,spare)
    assert len(hits)+counts["excluded"]+counts["unknown"] == volume(3,cap-3)
    print("Raw discovery:", len(hits), counts)
    return hits


def expose(t, fresh=0, depth=40):
    """A sufficient impossibility test in the beta translation.

    A bare x on the outside cannot dispatch. An applied x protects its
    entire subtree. Stop under that head, even if arguments have no NF.
    """
    if not depth:
        return "unknown"
    for _ in range(20):
        h, args = head(t)
        if h is None:
            return "unknown"
        if h == "x":
            return "protected" if args else "bare"
        if h not in (K, S):
            children = [expose(a, fresh, depth-1) for a in args]
            if any(c in ("bare", "possible") for c in children):
                return "possible"
            return "unknown" if "unknown" in children else "protected"
        # An unsaturated primitive has a lambda at the front of its
        # translation. Observe its body with a fresh formal parameter.
        t = t, fresh
        fresh += 1
    return "unknown"


def lambda_check(d):
    """Independent weak-head evaluation of the lambda translation by thunks."""
    def apply(f,x):
        return f(x) if callable(f) else (f,x)

    def interp(t):
        if t == K:
            return lambda a: lambda b: a()
        if t == S:
            return lambda a: lambda b: lambda c: apply(apply(a(),c),lambda:apply(b(),c))
        l,r = t
        return apply(interp(l),lambda:interp(r))

    def classify(v):
        while callable(v):
            name = object()
            v = v(lambda name=name: name)
        if v == "x":
            return "bare"
        args = []
        while isinstance(v,tuple):
            v,a = v
            args.append(a)
        if v == "x":
            return "protected"
        if any(classify(a()) != "protected" for a in args):
            return "possible"
        return "protected"

    return classify(apply(interp(d),lambda:"x"))


def readers():
    found = []
    checked = 0
    for size in range(2, 6):
        for n in range(1, size):
            for j in trees(n):
                h, args = head(app(j, "t", "f"))
                assert h is not None
                for e in trees(size-n):
                    checked += 1
                    if h != "t" or not any(occurs("f", a) for a in args):
                        continue
                    lhs = reduce_both(app(j, e, "f"), 128)[0]
                    if lhs == reduce_both(e, 128)[0]:
                        found.append((j,e))
    print("Reader/empty pairs, survivors:", checked, len(found))
    assert found == [(J,E)]
    return found


def constructor_candidates():
    for n in range(1,8):
        totals = Counter()
        for d in trees(n):
            status = expose((d,"x"))
            if n < 7:
                assert status == lambda_check(d)
            totals[status] += 1
            if status in ("unknown","possible"):
                yield d
        print(n, len(trees(n)), totals)
        if n < 7:
            assert not totals["unknown"] and not totals["possible"]


def audit():
    js = readers()
    ds = list(constructor_candidates())
    assert len(ds) == 15 and LOOP in ds and OTHER in ds
    solutions = []
    for (j,e),d in product(js,ds):
        if d in (LOOP, OTHER):
            # The two infinite head computations are handled by the
            # symbolic argument in minimal_option.md, not a timeout.
            continue
        lhs = app(j,(d,"x"),"f")
        out, steps = reduce_both(lhs, 1000)
        if out == ("f","x"):
            solutions.append((j,e,d))
    assert solutions == [(J,E,D)]
    u, v = moves(J,E,D)
    empty = app(PAIR,E,E)
    left = lambda x: app(PAIR,(D,x),E)
    right = lambda x: app(PAIR,E,(D,x))
    costs = []
    for lhs,rhs in ((app(u,"f",app(u,"g","t")),empty),
                    (app(v,"g",app(v,"f","t")),empty),
                    (app(u,"f",left("x")),right(("f","x"))),
                    (app(v,"g",right("x")),left(("g","x")))):
        out, steps = reduce_both(lhs,1000)
        assert out == reduce_both(rhs,1000)[0]
        costs.append(steps)
    print("Move sizes and steps:", leaves(u), leaves(v), costs)
    print("Unique shortest:", *(fmt(t).upper() for t in solutions[0]))
    print("Leaves:", *(leaves(t) for t in solutions[0]))
    print("Steps:", reduce_both(app(J,E,"f"),32)[1], reduce_both(app(J,(D,"x"),"f"),32)[1])


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--discover", action="store_true", help="also rerun the original partial-tree search")
    if parser.parse_args().discover:
        assert discover() == [(J,E,D)]
    audit()
