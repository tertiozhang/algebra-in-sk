"""Recover numerical semigroups and their reflection defects from one carry row."""
from heapq import heappop, heappush
from itertools import combinations, product
from math import gcd

from analyze import fmt
from clock_bit import abstract
from divisor_levels import SUB
from forward_steps import TAIL
from natural_numbers import B, I, K, PLUS, app, numeral
from number_choice import V6, choose
from number_remainder import REM
from number_steps import ZERO
from partitions import number, reduce_both
from rational_paths import PAIR
from strong_divisibility import EQUAL

# A finite constructor f wraps one word around a tail. Tie that tail back to f.
loop = abstract("xg", ("g", app("x", "x", "g")))
CYCLE = loop, loop
step = abstract("gr", app(PLUS, ("r", K), ("g", (TAIL, "r"))))
PREFIX = abstract("nr", app("n", step, (K, ZERO), "r"))
WINDOW = abstract("ijr", app(PREFIX, "i", app("j", TAIL, "r")))
CARRY = abstract("ijr", app(SUB, app(WINDOW, "i", "j", "r"), app(PREFIX, "i", "r")))

# w_i = i * total - m * prefix_i. Compare without forcing a large subtraction.
high = app(B, "i", app(PREFIX, "m", "r"))
low = app(B, "m", app(PREFIX, "i", "r"))
BASE = abstract("mir", app(SUB, high, low))
fits = choose(V6, high, app(PLUS, "n", low), K, K, ZERO)
query = abstract("mnri", fits)
MEMBER = abstract("mnr", app(query, "m", "n", "r", app(REM, "n", "m")))

# A point (i,q) denotes w_i + mq. The result is again a point of the same kind.
residue = app(REM, app(PLUS, "i", "j"), "m")
level = app(PLUS, "q", app(PLUS, "t", app(CARRY, "i", "j", "r")))
combine = abstract("iq", ("y", abstract("jt", app("h", residue, level))))
JOIN = abstract("mrxyh", ("x", combine))
decode_point = abstract("iq", app(PLUS, app(BASE, "m", "i", "r"), app(B, "m", "q")))
VALUE = abstract("mrx", ("x", decode_point))

# Reverse one period, then test for an equal window starting at any rotation.
back_step = abstract("gua", app("g", (TAIL, "u"), app(PAIR, ("u", K), "a")))
BACK = abstract("mu", app("m", back_step, ZERO, "u", I))
same_step = abstract("gxy", app(EQUAL, ("x", K), ("y", K),
                                app("g", (TAIL, "x"), (TAIL, "y")), ZERO))
MATCH = abstract("m", app("m", same_step, (K, (K, K))))
scan_step = abstract("fgu", app("f", "u", K, ("g", (TAIL, "u"))))
SCAN = abstract("mfu", app("m", (scan_step, "f"), (K, ZERO), "u"))
SYMMETRIC = abstract("mr", app(SCAN, "m", app(MATCH, "m", app(BACK, "m", "r")), "r"))

EXAMPLES = ((4, 9, 10, 15), (4, 6, 9), (3, 4, 5))


def cycle(word):
    tail = "t"
    for digit in reversed(word):
        tail = app(PAIR, numeral(digit), tail)
    return CYCLE, abstract("t", tail)


def read(term):
    out, cost = reduce_both(app(term, "f", "x"))
    return number(out), cost


def apery(coins):
    """Shortest path from residue zero to every residue, with positive edge weights."""
    m = min(coins)
    assert m > 0 and gcd(*coins) == 1
    dist = [None]*m
    dist[0] = 0
    queue = [(0, 0)]
    while queue:
        weight, i = heappop(queue)
        if weight != dist[i]:
            continue
        for a in coins:
            v, j = weight+a, (i+a)%m
            if dist[j] is None or v < dist[j]:
                dist[j] = v
                heappush(queue, (v,j))
    return tuple(dist)


def carry_table(w):
    m = len(w)
    return tuple(tuple((a+b-w[(i+j)%m])//m for j,b in enumerate(w))
                 for i,a in enumerate(w))


def decode(word):
    """The period is m. Rotation preserves the distinguished origin only if specified."""
    m, total = len(word), sum(word)
    w, prefix = [], 0
    for i, digit in enumerate(word):
        w.append(i*total-m*prefix)
        prefix += digit
    return tuple(w)


def word_table(word):
    """Apply the cyclic-window formula directly, including signed results."""
    m = len(word)
    twice = word + word
    return tuple(tuple(sum(twice[j:j+i])-sum(word[:i]) for j in range(m)) for i in range(m))


def search_words(m, cap):
    answers = set()
    for tail in product(range(cap+1), repeat=m-1):
        word = (0, *tail)
        table = word_table(word)
        if all(0 <= c <= cap for row in table for c in row):
            assert tuple(map(sum, table)) == decode(word)
            answers.add(word)
    return answers


def audit_search():
    # Independent enumeration of all normalized 4-by-4 tables with carries 0,1,2.
    m = 4
    triples = list(product(range(1,m), repeat=3))
    found = set()
    for entries in product(range(3), repeat=9):
        c = [(0,)*m] + [(0, *entries[k:k+3]) for k in (0,3,6)]
        if all(c[i][j]+c[(i+j)%m][k] == c[j][k]+c[i][(j+k)%m] for i,j,k in triples):
            found.add(tuple(c))
    words = search_words(4,2)
    assert {word_table(b) for b in words} == found
    assert len(words) == 11
    fixed = sorted(b for b in words if sum(b)%4 == 1)
    assert fixed == [(0,0,0,1), (0,2,1,2)]
    print("4 rows: tables", 3**9, "words", 3**3, "associative", len(found),
          "fixed residue labels", [(b,decode(b)) for b in fixed])
    words = search_words(8,3)
    fixed = [b for b in words if sum(b)%8 == 1]
    assert len(words) == 304 and len(fixed) == 42
    print("8 rows: words", 4**7, "associative", len(words), "fixed residue labels", len(fixed))


def audit_coins():
    sets = positions = 0
    for size in range(2,12):
        for coins in combinations(range(2,13), size):
            if gcd(*coins) != 1:
                continue
            w = apery(coins)
            m = len(w)
            c = carry_table(w)
            assert decode(c[1]) == w and word_table(c[1]) == c
            peak = max(w)
            p = w.index(peak)
            last = peak-m
            limit = peak + 2*m
            # Independent unbounded coin recurrence, with no residue thresholds.
            representable = [True]
            for n in range(1, limit+1):
                representable.append(any(n>=a and representable[n-a] for a in coins))
            assert all(ok == (n>=w[n%m]) for n,ok in enumerate(representable))
            gaps = [n for n,ok in enumerate(representable) if not ok]
            assert max(gaps)==last and len(gaps)==sum(a//m for a in w)
            pairs = {n for n in gaps if not representable[last-n]}
            excess = set()
            for i, a in enumerate(w):
                delta = c[i][(p-i)%m]
                excess.update(a-m*t for t in range(1,delta+1))
            assert pairs==excess
            assert len(excess)==2*len(gaps)-last-1
            b = c[1]
            matches = [s for s in range(m) if all(b[i]==b[(s-i)%m] for i in range(m))]
            assert matches == ([] if excess else [(p-1)%m])
            positions += limit+1
            sets += 1
    print("generator sets:", sets, "direct membership checks:", positions)


def audit_sk():
    steps = []
    for coins in EXAMPLES:
        w = apery(coins)
        m = len(w)
        c = carry_table(w)
        r = cycle(c[1])
        for i in range(m):
            value, cost = read(app(BASE, numeral(m), numeral(i), r))
            assert value == w[i]
            steps.append(cost)
            for j in range(m):
                value, cost = read(app(CARRY, numeral(i), numeral(j), r))
                assert value == c[i][j]
                steps.append(cost)
        for n in range(max(w)+m+1):
            value, cost = read(app(MEMBER, numeral(m), numeral(n), r, I, ZERO))
            assert value == (n >= w[n%m])
            steps.append(cost)
        value, cost = read(app(SYMMETRIC, numeral(m), r, I, ZERO))
        assert value == all(c[i][(w.index(max(w))-i)%m] == 0 for i in range(m))
        steps.append(cost)
        x = app(PAIR, I, I)
        y = app(PAIR, numeral(2), ZERO)
        joined = app(JOIN, numeral(m), r, x, y)
        for term, expected in ((app(x, K),1), (app(joined, K),3%m),
                               (app(joined, ZERO),1+c[1][2]),
                               (app(VALUE, numeral(m), r, joined),w[1]+m+w[2])):
            value, cost = read(term)
            assert value == expected
            steps.append(cost)
    print("two-reducer observations:", len(steps), "maximum steps:", max(steps))


def build():
    terms = dict(cycle=CYCLE, prefix=PREFIX, window=WINDOW, carry=CARRY,
                 base=BASE, member=MEMBER, join=JOIN, value=VALUE, symmetric=SYMMETRIC, pair=PAIR)
    return dict(terms={k: fmt(t).upper() for k,t in terms.items()},
                cases=[dict(coins=coins, word=carry_table(apery(coins))[1]) for coins in EXAMPLES])


if __name__ == "__main__":
    audit_search()
    audit_coins()
    audit_sk()
