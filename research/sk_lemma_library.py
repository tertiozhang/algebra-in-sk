"""Measure the cost of deriving, loading and using a library of waiting laws."""
import argparse
from collections import Counter
from dataclasses import replace
from functools import cache
from itertools import permutations, product

from book_replay import app
from sk_engine import reduce_both
from sk_equations import FALSE, kernel, run
from waiting_basis import trees
from waiting_identities import H, leaves
from waiting_proofs import Move, Proof, derivations, expand, inverse, normalization

ORDER = ("C", "E", "D", "drop")
SHORT = ("D", "E")
FAST = ("C", "D", "E")
PLANS = ((), SHORT, FAST, ORDER)


def restrict(moves, names, lib):
    """Keep calls to the selected lemmas and inline all others."""
    for m in moves:
        if m.law in ("I", "H") or m.law in names:
            yield m
        else:
            body = lib[m.law].steps
            inner = inverse(body) if m.reverse else body
            for k in restrict(inner, names, lib):
                yield Move(k.law, m.path+k.path, k.reverse)


@cache
def header(names):
    """The primitive checker sees all definitions before the extended one runs."""
    lib = dict(derivations())
    if len(set(names)) != len(names) or not set(names) <= set(lib):
        raise ValueError("ambiguous or unavailable lemma")
    extra = tuple((k, (lib[k].start, lib[k].goal)) for k in names)
    extended = kernel(H, extra)
    primitive = [replace(lib[k], steps=tuple(expand(lib[k].steps, lib)))
                 for k in ORDER if k in names]
    guard = kernel().batch(primitive) if primitive else None
    return extended, guard


def shorten(names, proofs):
    lib = dict(derivations())
    return [replace(p, steps=tuple(restrict(p.steps, names, lib))) for p in proofs]


def package(names, proofs):
    checker, guard = header(names)
    body = checker.batch(shorten(names, proofs))
    return app(guard, body, FALSE) if guard is not None else body


def length(t):
    """Count every occurrence, including repeated subtrees, without recursion."""
    total, todo = 0, [t]
    while todo:
        t = todo.pop()
        if isinstance(t, tuple):
            todo.extend(t)
        else:
            if t not in ("s", "k"):
                raise ValueError("expected a closed SK term")
            total += 1
    return total


def score(names, proofs):
    term = package(names, proofs)
    r = run(term, 3500000)
    if r.value != "valid":
        raise RuntimeError((names, len(proofs), r))
    return length(term), r.steps


def all_plans():
    for r in range(len(ORDER)+1):
        yield from permutations(ORDER, r)


def four():
    for n in range(1, 5):
        alphabet = "xyzt"[:n]
        for word in product(alphabet, repeat=4):
            if set(word) == set(alphabet):
                yield "".join(word), "balanced" if n == 2 and word.count("x") == 2 else str(n)


def five(n):
    if n not in (4, 5):
        raise ValueError("four or five variables required")
    alphabet = "abcde"[:n]
    for row in product(alphabet, repeat=5):
        if set(row) != set(alphabet):
            continue
        word = "".join(row)
        groups = [[], [], []]
        for t in trees(word):
            width = sum(1 for _ in leaves(t[0]))
            group = 0 if width == 1 else 2 if width == 4 else 1
            groups[group].append(normalization(t))
        assert [len(g) for g in groups] == [5, 4, 5]
        yield word, groups


def try_five(n):
    total = {plan: [0, 0] for plan in PLANS}
    packages = 0
    for word, groups in five(n):
        for g in groups:
            for plan in PLANS:
                try:
                    space, steps = score(plan, g)
                except RuntimeError as exc:
                    raise RuntimeError((word, packages)) from exc
                total[plan][0] += space
                total[plan][1] += steps
            packages += 1
    print("fresh words", n, packages, total, flush=True)
    return total


def controls():
    no_step = Proof("x", "x", ())
    missing = Proof(("x", "x"), "x", ())
    assert run(package((), [no_step])).value == "valid"
    assert run(package(ORDER, [missing])).value == "invalid"
    body = kernel().batch([no_step])
    assert run(app(kernel().batch([missing]), body, FALSE)).value == "invalid"
    try:
        header(("E", "E"))
    except ValueError:
        pass
    else:
        raise AssertionError("duplicate declaration")
    for names in PLANS:
        k, _ = header(names)
        n = len(k.directions)+2
        for i, selector in enumerate(k.directions):
            # This selector receives N operators and returns the i-th.
            letters = [f"arg{j}" for j in range(n)]
            assert length(selector) == 3*n-5-2*i
            assert reduce_both(app(selector, *letters)) == (letters[i], length(selector))


def charge(names, frequencies):
    """Position-dependent part of the two costs for a fixed subset."""
    return -4*sum(j*frequencies[name] for j, name in enumerate(names))


def measure(proofs, plans):
    observed, reps = {}, {}
    for names in plans:
        pair = score(names, proofs)
        group = frozenset(names)
        if group not in reps:
            frequencies = Counter(m.law for p in shorten(names, proofs) for m in p.steps)
            reps[group] = names, pair, frequencies
        base, first, f = reps[group]
        delta = charge(names, f) - charge(base, f)
        assert pair == (first[0]+delta, first[1]+delta)
        observed[names] = pair
    return observed


def train(full):
    plans = tuple(all_plans()) if full else PLANS
    sets, words = {}, Counter()
    for word, key in four():
        if not full and key != "balanced":
            continue
        batch = [normalization(t) for t in trees(word)]
        costs = measure(batch, plans)
        words[key] += 1
        if key not in sets:
            sets[key] = {plan: [0, 0] for plan in plans}
        for plan, (space, steps) in costs.items():
            sets[key][plan][0] += space
            sets[key][plan][1] += steps
    for key, costs in sets.items():
        winners = [min((v[i], plan) for plan, v in costs.items()) for i in (0, 1)]
        print("four slots", key, words[key], "best", winners,
              "fixed plans", [costs[p] for p in PLANS], flush=True)
        if key == "balanced":
            assert words[key] == 6
            assert winners == [(77578, SHORT), (252046, FAST)]
            assert costs[()] == [279242, 2780668] and costs[ORDER] == [101008, 328866]
    if full:
        assert len(plans) == 65 and sum(words.values()) == 75
    return sets


def holdout():
    four_labels = try_five(4)
    five_labels = try_five(5)
    total = {p: [x+y for x, y in zip(four_labels[p], five_labels[p], strict=True)]
             for p in PLANS}
    print("all five-slot batches", total)
    assert total == {
        (): [93726264, 1100558140],
        SHORT: [16100608, 54922632],
        FAST: [17470616, 56154376],
        ORDER: [20981016, 70325240],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("enable assertions")
    controls()
    train(args.all)
    if args.all:
        holdout()
