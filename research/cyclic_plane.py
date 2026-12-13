"""Cyclic perfect difference sets. One SK operation for joins and meets."""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import K, I, NEXT, app, numeral
from partitions import reduce_both, number


def primes(q):
    for p in range(2,q+1):
        if q % p == 0:
            yield p
            while q % p == 0:
                q //= p
            if q == 1:
                break


def orbits(q):
    v = q*q+q+1
    factors = list(primes(q))
    unseen = set(range(v))
    while unseen:
        todo = [min(unseen)]
        orbit = set()
        while todo:
            i = todo.pop()
            if i in orbit:
                continue
            orbit.add(i)
            todo.extend(i*p % v for p in factors)
        unseen -= orbit
        yield tuple(sorted(orbit))


def gaps(v, block):
    return {(j-i) % v for i,j in permutations(block,2)}


def search(q):
    v, k = q*q+q+1, q+1
    blocks = sorted((o for o in orbits(q) if len(o) <= k),key=len,reverse=True)
    answers, stats = [], Counter()
    def extend(start, chosen):
        stats["nodes"] += 1
        if len(chosen) == k:
            if sum(chosen) % v == 0:
                answers.append(tuple(sorted(chosen)))
            return
        for i in range(start,len(blocks)):
            trial = chosen + blocks[i]
            m = len(trial)
            if m > k:
                continue
            if len(gaps(v,trial)) != m*(m-1):
                stats["collisions"] += 1
                continue
            extend(i+1,trial)
    extend(0, ())
    return sorted(answers), stats


def display(v, block):
    a,_ = next((i,j) for i,j in permutations(block,2) if (j-i) % v == 1)
    return tuple(sorted((j-a) % v for j in block))


def center(v, block):
    offset = sum(block) * pow(len(block), -1, v)
    return tuple(sorted((x-offset) % v for x in block))


def audit():
    total = 0
    for q in range(2,17):
        v, k = q*q+q+1, q+1
        solutions, stats = search(q)
        total += len(solutions)
        assert bool(solutions) == (q not in (6,10,12,14,15))
        assert len(set(solutions)) == len(solutions)
        if q <= 4:
            # No multiplier, centering or distance pruning before the full test.
            raw = [d for d in combinations(range(v),k) if len(gaps(v,d)) == v-1]
            assert len(raw) == len(solutions)*v
            assert {center(v,d) for d in raw} == set(solutions)
        if solutions:
            # Unit equivalence is a conclusion of this small run.
            images = {tuple(sorted(x*u % v for x in solutions[0]))
                      for u in range(1,v) if gcd(u,v) == 1}
            assert images == set(solutions)
        for d in solutions:
            assert center(v,d) == d and len(d) == k
            rows = [{(a-x) % v for a in d} for x in range(v)]
            assert all(len(r & s) == 1 for r,s in combinations(rows,2))
            for p in primes(q):
                assert {p*x % v for x in d} == set(d)
        print(q, v, len(solutions), stats["nodes"], stats["collisions"],
              min((display(v,d) for d in solutions), default=None))
    print(total, "centered sets")


# Use Church lists. [i] passes i and the remaining fold to its handler.
TAG = abstract("xhz", app("h", "x", "z"))
READ = abstract("it", app("pair", app("i", "f", "x"), "t"))


def machine(v, marks):
    """Compile a dial. Only two widths are exported in this experiment."""
    if v not in (7,13) or not set(marks) <= set(range(v)):
        raise ValueError("Unsupported dial")
    names = "abcdefgjlmopq"[:v]
    head = abstract(names, names[0])
    turn = abstract("uh", ("u", abstract(names, app("h", *names[1:], names[0]))))
    mask = abstract("h", app("h", *(K if i in marks else (K,I) for i in range(v))))
    on = abstract("xi", app("x", turn, app("i", turn, mask), head))
    take = abstract("xyhri", app(app(on,"x","i"), app(app(on,"y","i"), ("h","i"), I),
                                 I, ("r",(NEXT,"i"))))
    common = abstract("xyhz", app(numeral(v), app(take,"x","y","h"), (K,"z"), numeral(0)))
    # Bind the two lists of labels directly, so the result is another input.
    inner = abstract("yw", app(common, "x", "y", "h", "w"))
    cross = abstract("abhz", app("a", abstract("xu", app("b", inner, "u")), "z"))
    return dict(head=head, turn=turn, mask=mask, on=on, take=take, common=common, cross=cross)


def tag(x):
    return TAG, numeral(x)


def read(t):
    r, steps = reduce_both(app(t, READ, "nil"))
    out = []
    while r != "nil":
        (pair,j), r = r
        assert pair == "pair"
        out.append(number(j))
    return out, steps


def closed(t):
    leaves(t)  # Reject free variables before uppercasing.
    return fmt(t).upper()


def dials():
    for q in (2,3):
        v = q*q+q+1
        marks = min(display(v,d) for d in search(q)[0])
        yield v, marks, machine(v,marks)["cross"]


def build():
    return dict(tag=closed(TAG), rows=[dict(v=v, marks=marks, cross=closed(c))
                                      for v,marks,c in dials()])


def check_sk():
    for v, marks, cross in dials():
        assert len(gaps(v, marks)) == v-1
        answers = {}
        peak = 0
        for a,b in product(range(v),repeat=2):
            actual, cost = read(app(cross, tag(a), tag(b)))
            want = [i for i in range(v) if (a+i)%v in marks and (b+i)%v in marks]
            assert actual == want and len(want) == (len(marks) if a == b else 1)
            answers[a,b] = want
            peak = max(peak, cost)
        # No readback or re-encoding between the inner and outer calls.
        for x,y,z in [(2,5,6), (0,1,3), (v-1,0,1)]:
            u,vv = answers[x,y][0], answers[x,z][0]
            left = app(cross, tag(x), tag(y))
            right = app(cross, tag(x), tag(z))
            result, cost = read(app(cross, left, right))
            assert result == answers[u,vv] and x in result
            print(v, (x,y,z), (u,vv), result, cost)
        print(v, len(answers), "pairs, max single call", peak, "Cross leaves", leaves(cross))

    # A rejected trial can return both too many and too few answers.
    bad = machine(7,(0,1,2))["cross"]
    assert read(app(bad, tag(0), tag(1)))[0] == [0,1]
    assert read(app(bad, tag(0), tag(3)))[0] == []


if __name__ == "__main__":
    audit()
    check_sk()
