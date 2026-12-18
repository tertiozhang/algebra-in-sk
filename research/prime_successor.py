"""What information in a finite prime-action table survives a finite successor?"""
from collections import Counter
from itertools import product
from math import prod

from natural_numbers import I, K, NEXT, PLUS, TIMES, app, layers, numeral
from number_remainder import REM, wrap
from prime_colors import prime
from prime_memory import ACTIONS, BEST, RIGHT, STATES, pack
from sk_engine import reduce_both


def table_from_sk():
    """Recover the action graph from open normal forms, without reading the flags."""
    labels = {app("tag", *(RIGHT if b else K for b in bits)): i
              for i, bits in enumerate(STATES)}
    return {p: tuple(labels[reduce_both(app(ACTIONS[p], pack(s), "tag"))[0]]
                     for s in STATES) for p in BEST}


def images(moves, start=0):
    """Rows are total commuting actions indexed by distinct prime names."""
    domain = set(range(len(next(iter(moves.values()))))) if moves else {0}
    if start not in domain:
        raise ValueError("invalid initial state")
    for p, row in moves.items():
        if not prime(p) or len(row) != len(domain) or not set(row) <= domain:
            raise ValueError("expected a total transition for each prime")
    reached = {start}
    todo = [start]
    while todo:
        s = todo.pop()
        for row in moves.values():
            if row[s] not in reached:
                reached.add(row[s])
                todo.append(row[s])
    if any(a[b[s]] != b[a[s]] for s in reached for a in moves.values()
           for b in moves.values()):
        raise ValueError("multiplication must commute on all reachable states")
    chain = {}
    for p, row in moves.items():
        sets = [frozenset(reached)]
        while True:
            nxt = frozenset(row[s] for s in sets[-1])
            if nxt == sets[-1]:
                break
            sets.append(nxt)
        chain[p] = sets
    return reached, chain


def components(moves, reached, chain):
    """Collapse only edges in the stable image of their own prime."""
    adj = {s:{s} for s in reached}
    for p, row in moves.items():
        for s in chain[p][-1]:
            adj[s].add(row[s])
            adj[row[s]].add(s)
    out = []
    unseen = set(reached)
    while unseen:
        part = set()
        todo = [min(unseen)]
        while todo:
            s = todo.pop()
            if s in part:
                continue
            part.add(s)
            todo.extend(adj[s] - part)
        unseen -= part
        out.append(frozenset(part))
    return tuple(out)


def period(moves, chain, labels):
    """Return exact least eventual period, or None for no eventual period."""
    caps = {}
    for p, sets in chain.items():
        for j, states in enumerate(sets):
            if all(labels[s] == labels[moves[p][s]] for s in states):
                caps[p] = j
                break
        else:
            return None
    return prod(p**c for p, c in caps.items())


def mixed():
    # One reversible count, one saturating count.
    return {2: tuple((s + 3) % 6 for s in range(6)),
            3: tuple(s + int(s % 3 < 2) for s in range(6))}


def direct(moves, n):
    if n < 1:
        raise ValueError("expected a positive integer")
    state = 0
    for p, row in sorted(moves.items()):
        while n % p == 0:
            n //= p
            state = row[state]
    return state


def compare(moves, bound):
    """Independent finite diagnostic. Try every shift on a numerical prefix."""
    states, chain = images(moves)
    parts = components(moves, states, chain)
    rows = [direct(moves, n) for n in range(1, 1001 + bound)]
    counts = Counter()
    for bits in product((0, 1), repeat=len(states)):
        labels = dict(zip(sorted(states), bits))
        predicted = period(moves, chain, labels)
        assert (predicted is not None) == all(
            len({labels[s] for s in part}) == 1 for part in parts)
        word = bytes(labels[s] for s in rows)
        shift = next((d for d in range(1, bound+1)
                      if word[:1000] == word[d:d+1000]), None)
        assert shift == predicted, (moves, labels, predicted, shift)
        counts[shift] += 1
    assert sum(counts.values()) - counts[None] == 2**len(parts)
    return counts


def audit_small():
    assert compare({}, 1) == {1: 2}
    assert compare({2: (0, 2, 1)}, 1) == {1: 2}  # unreachable cycle
    for wrong in ({2: (0, 0), 3: (1, 1)}, {4: (0,)}, {2: (1,)}):
        try:
            images(wrong)
        except ValueError:
            continue
        raise AssertionError(wrong)
    assert compare(mixed(), 9) == {None: 56, 1: 2, 3: 2, 9: 4}
    maps = list(product(range(3), repeat=3))
    count = 0
    totals = Counter()
    for a, b in product(maps, repeat=2):
        if all(a[b[s]] == b[a[s]] for s in range(3)):
            count += 1
            totals.update(compare({2: a, 3: b}, 36))
    assert count == 141 and sum(totals.values()) == 626 and totals[36] == 8
    print("Commuting pairs on three states:", count, "label counts:", totals)


def readout(q, outputs):
    """H_j selects slot j. Delay the result to discard all later arguments."""
    slots = [wrap(len(outputs)-1-j, value) for j, value in enumerate(outputs)]
    return reduce_both(app(q, *slots))[0]


def audit_gap():
    # The full-depth 2-action fixes the names of the five states.
    a = (1, 2, 3, 4, 4)
    periods = []
    for b in product(range(5), repeat=5):
        if all(a[b[i]] == b[a[i]] for i in range(5)):
            moves = {2: a, 3: b}
            periods.append(period(moves, images(moves)[1], (0, 0, 0, 0, 1)))
    assert sorted(periods) == [16, 48, 144, 144, 1296]

    # Add one state outside the 2-chain. Compile each row as six SK arguments.
    terms = [wrap(i, I) for i in range(6)]
    moves = {}
    for p, row in [(2, (1, 2, 3, 4, 4, 3)), (3, (5, 3, 4, 4, 4, 3))]:
        outputs = [terms[i] for i in row]
        moves[p] = tuple(terms.index(readout(q, outputs)) for q in terms)
        assert moves[p] == row
    reached, chain = images(moves)
    assert len(reached) == 6
    assert period(moves, chain, (0, 0, 0, 0, 1, 0)) == 432
    assert compare(moves, 432)[432] == 32
    print("Five-state periods at full 2-depth:", sorted(periods), "six states reach 432")


def audit_maximum():
    """One step on a factor, one step on a successor, different right arguments."""
    counter = [wrap(2-i, I) for i in range(3)]
    wheel = [wrap(35-i, I) for i in range(36)]
    row = tuple(counter.index(reduce_both((q, I))[0]) for q in counter)
    assert row == (1, 2, 2)
    moves = {2: row, 3: row}
    assert period(moves, images(moves)[1], (0, 0, 1)) == 36
    answers = []
    state = wheel[0]  # Start at residue 0. Read only positive inputs below.
    for n in range(1, 37):
        state = reduce_both((state, wheel[0]))[0]
        assert state == wheel[n % 36]
        t, m = counter[0], n
        for p in (2, 3):
            while m % p == 0:
                m //= p
                t = (t, I)
        flag = reduce_both(app(t, K, I))[0]
        ans = any(n % d == 0 for d in (4, 6, 9))
        assert flag == ((K, I) if ans else I)
        answers.append(flag)
    labels = [answers[(r-1) % 36] for r in range(36)]
    for r, q in enumerate(wheel):
        assert readout(q, labels[::-1]) == labels[r]
    words = [tuple(answers[i:] + answers[:i]) for i in range(36)]
    assert len(set(words)) == 36
    print("SK saturated count: three states, 36 distinct answer rotations")


def audit_sk():
    moves = table_from_sk()
    states, chain = images(moves)
    assert states == set(range(32))
    parts = components(moves, states, chain)
    assert parts == (frozenset(range(16)), frozenset(range(16, 32)))
    assert period(moves, chain, [all(s) for s in STATES]) is None
    for a, b in product((0, 1), repeat=2):
        assert period(moves, chain, [a]*16 + [b]*16) == (1 if a == b else 2)
    print(len(states)*len(moves), "SK edges,", 2**len(parts), "finite questions")

    # Multiples of 9. Compare literal normal forms for the wheel and test
    # Church results by observing the full term on two fresh symbols.
    threes = {3: (1, 2, 2)}
    assert period(threes, images(threes)[1], (0, 0, 1)) == 9

    def check(t, expected):
        call = app(REM, t, numeral(9), "f", "x")
        assert reduce_both(call)[0] == layers(expected % 9)

    wheel = [wrap(8-r, I) for r in range(9)]
    for r in range(9):
        assert reduce_both((wheel[r], wheel[0]))[0] == wheel[(r+1) % 9]
        n = numeral(r)
        check((NEXT, n), r+1)
        for s in range(9):
            check(app(PLUS, n, numeral(s)), r+s)
            check(app(TIMES, n, numeral(s)), r*s)
    print("SK modulo 9: 9 wheel edges, 9 successors, 81 sums, 81 products")


if __name__ == "__main__":
    audit_sk()
    audit_maximum()
    audit_gap()
    audit_small()
