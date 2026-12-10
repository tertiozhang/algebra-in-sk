"""Square roots of finite permutations, and half steps on enlarged carriers."""
from collections import Counter, defaultdict
from itertools import permutations, product
from math import factorial

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import I, K, TWO, app
from partitions import reduce_both
from rational_paths import PAIR

LEFT, RIGHT = K, (K, I)
# A uniform half step, including for actions which are not permutations.
step = app("b", app(PAIR, RIGHT, "x"), app(PAIR, LEFT, ("f", "x")))
HALF = abstract("fp", ("p", abstract("bx", step)))


def cycles(p):
    todo = set(range(len(p)))
    out = []
    while todo:
        j = min(todo)
        row = []
        while j in todo:
            row.append(j)
            todo.remove(j)
            j = p[j]
        assert j == row[0]
        out.append(tuple(row))
    return out


def mapping(rows, n):
    p = [None]*n
    for c in rows:
        for x, y in zip(c, c[1:]+c[:1]):
            p[x] = y
    return tuple(p)


def missing(p):
    sizes = Counter(map(len, cycles(p)))
    return sorted(d for d, m in sizes.items() if d % 2 == 0 and m % 2)


def extend(p):
    q = list(p)
    for d in missing(p):
        start = len(q)
        q.extend(range(start+1, start+d))
        q.append(start)
    return tuple(q)


def weave(rows):
    if not rows:
        yield ()
        return
    a, rest = rows[0], rows[1:]
    d = len(a)
    if d % 2:
        half = tuple(a[i*((d+1)//2) % d] for i in range(d))
        for tail in weave(rest):
            yield (half,) + tail
    for j, b in enumerate(rest):
        if len(b) != d:
            continue
        for i in range(d):
            c = tuple(x for pair in zip(a, b[i:]+b[:i]) for x in pair)
            for tail in weave(rest[:j]+rest[j+1:]):
                yield (c,) + tail


def roots(p):
    if not missing(p):
        for rows in weave(cycles(p)):
            yield mapping(rows, len(p))


def count(p):
    total = 1
    for d, m in Counter(map(len, cycles(p))).items():
        # Either leave the first odd cycle alone or choose its mate and offset.
        old, now = 1, d % 2
        for j in range(2, m+1):
            old, now = now, (d % 2)*now + (j-1)*d*old
        total *= now
    return total


def labels(n):
    # The bracket compiler treats each character as one binder.
    names = "abcdefgijlmnopqrtuvwxyz"
    if n > len(names):
        raise ValueError("More slots than the example compiler's label alphabet")
    return tuple(names[:n])


def router(p):
    names = labels(len(p))
    return abstract(("h",)+names, app("h", *(names[i] for i in p)))


def observe(t, n):
    names = labels(n)
    out, _ = reduce_both(app(t, "h", *names))
    ans = []
    while out != "h":
        out, name = out
        ans.append(names.index(name))
    return tuple(reversed(ans))


CASES = [(1,0), (1,0,3,2), (1,2,0), (1,2,0,4,5,3), (1,0,3,4,5,2), (0,1,2,3)]


def build():
    def term(t):
        return fmt(t).upper()

    def example(p):
        q = extend(p)
        return dict(target=term(router(p)), size=len(p), missing=missing(p),
                    roots=[term(router(r)) for r in roots(p)],
                    extra=term(router(next(roots(q)))) if q != p else None)

    return dict(half=term(HALF), square=term(TWO), examples=list(map(example, CASES)))


def square(r):
    return tuple(r[j] for j in r)


def natural(p):
    """Half steps commuting with renaming. Copy every point on an even cycle."""
    rows = cycles(p)
    even = sorted(x for c in rows if len(c) % 2 == 0 for x in c)
    copy = {x: len(p)+i for i, x in enumerate(even)}
    r = [None]*(len(p)+len(copy))
    for c in rows:
        d = len(c)
        for i, x in enumerate(c):
            if d % 2:
                r[x] = c[(i+(d+1)//2) % d]
            else:
                r[x], r[copy[x]] = copy[x], p[x]
    return tuple(r), copy


def rename(p, a):
    out = [None]*len(p)
    for i, j in enumerate(p):
        out[a[i]] = a[j]
    return tuple(out)


def check_names(p, found):
    n = len(p)
    r, copy = natural(p)
    assert square(r)[:n] == p
    # Rotate one target cycle and leave all other cycles alone.
    rotations = [tuple(p[x] if x in c else x for x in range(n)) for c in cycles(p)]
    assert any(all(rename(t, a) == t for a in rotations) for t in found) == (not copy)
    for i in range(n-1):
        a = list(range(n))
        a[i], a[i+1] = a[i+1], a[i]
        s, new_copy = natural(rename(p, a))
        lifted = a + [new_copy[a[x]] for x in sorted(copy)]
        assert rename(r, lifted) == s
    return int(not copy)


def audit():
    # Both readings of the flag have the same two-step effect on an open f.
    for flag in (LEFT, RIGHT):
        p = app(PAIR, flag, "x")
        first = app("out", RIGHT, "x") if flag == LEFT else app("out", LEFT, ("f", "x"))
        assert reduce_both(app(HALF, "f", p, "out"))[0] == first
        assert reduce_both(app(TWO, (HALF, "f"), p, "out"))[0] == app("out", flag, ("f", "x"))

    targets = checks = possible = canonical = 0
    for n in range(1, 8):
        # Independent oracle groups the whole symmetric group by actual squares.
        by_square = defaultdict(set)
        for r in permutations(range(n)):
            by_square[square(r)].add(r)
        for p in permutations(range(n)):
            found = list(roots(p))
            assert set(found) == by_square.get(p, set())
            assert len(found) == count(p)
            assert bool(found) == (not missing(p))
            possible += bool(found)
            canonical += check_names(p, found)
            targets += 1
            if n <= 6:
                for r in found:
                    t = router(r)
                    assert observe(t, n) == r
                    assert observe((TWO, t), n) == p
                    checks += 1
            q = extend(p)
            assert square(next(roots(q))) == q and q[:n] == p
    print(targets, "targets,", possible, "with roots,", checks, "SK roots and squares")
    print(canonical, "admit a choice on the original set commuting with all renamings")
    r, s = roots(CASES[1])
    assert rename(r, (1,0,2,3)) == s and r != s

    # Even if arbitrary functions are allowed outside the old carrier,
    # no smaller extension may realize a permutation there.
    extensions = 0
    for m in range(1, 6):
        for r in product(range(m), repeat=m):
            q = square(r)
            for n in range(1, m+1):
                p = q[:n]
                if sorted(p) == list(range(n)):
                    assert m-n >= sum(missing(p))
                    extensions += 1
    for p in CASES:
        assert observe(router(p), len(p)) == p
        q = extend(p)
        assert observe((TWO, router(next(roots(q)))), len(q)) == q
        print(cycles(p), count(p), "roots, add", sum(missing(p)))
    many = tuple(i ^ 1 for i in range(20))
    assert count(many) == factorial(10)//factorial(5) == 30240
    print(extensions, "permutation restrictions of arbitrary squares, Half leaves:", leaves(HALF))


if __name__ == "__main__":
    audit()
