"""Finite rewrite-closed tree languages for the open threefold iterator."""
from collections import Counter, defaultdict
from math import comb

from analyze import fmt, next_sk, parse
from clock_bit import app, leaves
from first_last import normalize
from joint_groups import lower
from program_group import CUBE, candidates, synthesize
from require_idempotence import refine
from square import compose, sk_actions
from transfer.terms import size


def grammar(term):
    # Each production is either a terminal or a pair of child states.
    rules, copies = [], {}

    def state(*productions):
        rules.append(set(productions))
        return len(rules) - 1

    def read(t):
        if isinstance(t, tuple):
            return state((read(t[0]), read(t[1])))
        if t == "S":
            tag = "S" + str(len(rules))
            copies[tag] = state(), state()
            return state(tag)
        return state(t)

    root = read(term)

    def consequences():
        for q, productions in enumerate(rules):
            for top in productions:
                if isinstance(top, str):
                    continue
                b, z = top
                for mid in rules[b]:
                    if isinstance(mid, str):
                        continue
                    c, y = mid
                    if "K" in rules[c]:
                        for rhs in rules[y]:
                            yield q, rhs
                    for left in rules[c]:
                        if isinstance(left, str):
                            continue
                        h, x = left
                        for tag in copies.keys() & rules[h]:
                            lstate, rstate = copies[tag]
                            yield q, (lstate, rstate)
                            yield lstate, (x, z)
                            yield rstate, (y, z)

    while True:
        delta = {(q, rhs) for q, rhs in consequences() if rhs not in rules[q]}
        if not delta:
            break
        for q, rhs in delta:
            rules[q].add(rhs)
    # Erase occurrence labels. The independent verifier sees only ordinary SK.
    return root, [{"S" if p in copies else p for p in prods} for prods in rules]


def verify(term, goal, certificate):
    """Read the grammar bottom up. Check both SK rules at every possible root."""
    root, rules = certificate
    parents = defaultdict(set)
    for q, rhs in enumerate(rules):
        for production in rhs:
            parents[production].add(q)

    def apply(xs, ys):
        return {q for x in xs for y in ys for q in parents.get((x, y), ())}

    def states(t):
        if isinstance(t, str):
            return parents[t]
        return apply(states(t[0]), states(t[1]))

    assert root in states(term)
    assert root not in states(goal)
    edges = defaultdict(list)
    for pair, qs in parents.items():
        if isinstance(pair, tuple):
            for q in qs:
                edges[pair[0]].append((pair[1], q))
    for k in parents["K"]:
        for x, kx in edges[k]:
            for _, q in edges[kx]:
                assert rules[x] <= rules[q]
    for s in parents["S"]:
        for x, sx in edges[s]:
            for y, sxy in edges[sx]:
                for z, q in edges[sxy]:
                    assert q in apply(parents[x, z], parents[y, z])


def certify():
    args, goal, bound = CUBE
    hits, _, unknown = candidates(CUBE)
    assert Counter(map(size, unknown)) == {10: 12, 11: 98}
    assert len(hits) == 10 and {size(t) for t in hits} == {bound}
    for t in unknown:
        u = app(t, *args)
        verify(u, goal, grammar(u))
    print("Certified exclusions", len(unknown), "shortest normal forms", len(hits), "size", bound)


# Witness saved by the raw search. Recheck its open behavior on every atlas build.
SHORT = parse("(((ss)((ss)(sk)))((s(ks))k))")


def compare():
    points, programs = sk_actions()
    short_nf = normalize(SHORT)
    assert (leaves(SHORT), leaves(short_nf)) == (10, 16)
    rows = []
    for t in (synthesize(CUBE), SHORT, short_nf):
        assert normalize(app(t, "f", "x")) == CUBE[1]
        steps = 0
        for p, f in programs.items():
            for i, x in enumerate(points):
                u = app(t, f, x)
                expected = points[compose(p, compose(p, p))[i]]
                assert normalize(u) == expected
                while u != expected:
                    u = next(next_sk(u))
                    steps += 1
        rows.append(dict(term=fmt(t).upper(), leaves=leaves(t), steps=steps))
    return rows


def raw_search():
    bound = 10
    hits, stats, unknown = candidates((*CUBE[:2], bound), normal=False)
    assert [lower(t) for t in hits] == [SHORT]
    assert Counter(map(size, unknown)) == {7: 2, 8: 60, 9: 805, 10: 9286}
    # Verify the alternative grammar counts every shape before pruning.
    for n in range(1, 7):
        terms, _ = refine([], n, lambda t: True, normal=False)
        assert len(terms) == len(set(terms)) == raw_count(n)
    print("Raw trees", raw_count(bound), "fully built", stats["complete"],
          "unresolved at 48 steps", len(unknown))


def raw_count(bound):
    return sum(2**n * comb(2*n-2, n-1) // n for n in range(1, bound+1))


if __name__ == "__main__":
    certify()
    raw_search()
    for row in compare():
        print(row)
