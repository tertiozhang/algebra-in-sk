"""Minimum extra picks. Infinite bounds are certified by translating a cost vector."""
from collections import Counter
from itertools import product
from math import inf

from sk_choices import apply_rule, terms


def initial(rule):
    return (0,)+(inf,)*(len(rule)-1)


def advance(rule, costs, digit, cap=inf):
    result = [inf]*len(rule)
    for cost, row in zip(costs, rule):
        if cost == inf:
            continue
        for action in range(int(digit), 2):
            j = row[action]
            if j >= 0:
                result[j] = min(result[j], cost+action-int(digit), cap)
    return tuple(result)


def trace(rule, word):
    path = [initial(rule)]
    for digit in word:
        path.append(advance(rule, path[-1], digit))
    return path


def threshold(rule, cap):
    """Shortest word reaching a finite minimum >= cap, or an exhaustive bound."""
    queue = [initial(rule)]
    words = {queue[0]: ""}
    record = (0, "")
    for costs in queue:
        if min(costs) > record[0]:
            record = min(costs), words[costs]
            if record[0] == cap:
                break
        for digit in "01":
            nxt = advance(rule, costs, digit, cap)
            if min(nxt) < inf and nxt not in words:
                words[nxt] = words[costs]+digit
                queue.append(nxt)
    return record


def certify(rule):
    # The cap is a search aid only. Every claimed translation uses uncapped costs.
    for cap in range(2, 5):
        best, word = threshold(rule, cap)
        if best < cap:
            return dict(bound=best, prefix=word, block="")
        seen = {}
        for j, v in enumerate(trace(rule, word)):
            shift = min(v)
            key = tuple(x-shift for x in v)
            if key in seen:
                i, old = seen[key]
                if shift > old:
                    return dict(bound=None, prefix=word[:i], block=word[i:j],
                                base=old, delta=shift-old)
            else:
                seen[key] = j, shift
    raise RuntimeError("unclassified, no translating block found")


def brute(rule, word):
    holes = word.count("0")
    best = inf
    for extra in product((0, 1), repeat=holes):
        if sum(extra) < best:
            it = iter(extra)
            if apply_rule(rule, [1 if x == "1" else next(it) for x in word]):
                best = sum(extra)
    return best


def certificates(cases):
    return [certify(c["table"]) for c in cases]


def main():
    cases = terms()["cases"]
    certs = certificates(cases)
    counts = Counter(c["bound"] for c in certs)
    assert counts == {0: 24, 1: 10, None: 56}
    print(counts)
    for i, (case, proof) in enumerate(zip(cases, certs), 1):
        m = case["table"]
        for length in range(7):
            for word in product("01", repeat=length):
                assert min(trace(m, word)[-1]) == brute(m, word)
        p, w = proof["prefix"], proof["block"]
        if w:
            start = trace(m, p)[-1]
            assert min(start) == proof["base"]
            for r in (1, 2, 5, 20):
                assert trace(m, p+w*r)[-1] == tuple(x+r*proof["delta"] for x in start)
        else:
            assert min(trace(m, p)[-1]) == proof["bound"]
        if i <= 5:
            print(i, proof)
    for r in range(1, 30):
        assert [min(trace(c["table"], "0011"*r)[-1]) for c in cases[:5]] == [
            inf, 1, 1, 1, r]


if __name__ == "__main__":
    main()
