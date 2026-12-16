"""Generate divisor lattices with gcd and lcm. No free constants."""
from itertools import combinations, product
from math import comb, factorial, gcd, lcm, prod

from analyze import fmt
from clock_bit import abstract
from natural_numbers import I, K, app
from prime_readings import factors
from sk_engine import reduce_both


def divisors(n):
    return sorted(prod(row) for row in product(*(
        [p**i for i in range(e+1)] for p, e in factors(n))))


def closure(cards):
    # Independent arithmetic oracle. Each new card meets all earlier ones.
    seen = set(cards)
    queue = list(seen)
    for i, x in enumerate(queue):
        for y in queue[:i]:
            for d in (gcd(x, y), lcm(x, y)):
                if d not in seen:
                    seen.add(d)
                    queue.append(d)
    return seen


def covers(n, cards):
    columns = []
    for p, e in factors(n):
        levels = [frozenset(d for d in cards if d % p**j == 0)
                  for j in range(1, e+1)]
        if not levels[-1] or len(levels[0]) == len(cards) or len(set(levels)) < e:
            return False
        columns.append(levels)
    return bool(cards) and all(not a[-1] <= b[0]
                               for a in columns for b in columns if a is not b)


def profiles(k, exponent):
    for row in product(range(exponent+1), repeat=k):
        if len(set(row)) == exponent+1:
            yield row


def search(a, c):
    """Exponents a, a-1, c. Sorted first exponent removes row permutations."""
    b = a-1
    limit = (a+1)*a*(c+1)-(c+1)
    winners = set()
    tried = 0
    for q, r in product(profiles(a+1, b), profiles(a+1, c)):
        tried += 1
        # A failed separation costing more than c+1 cards cannot tie.
        rows = list(zip(range(a+1), q, r))
        if not all(any(x[i] == top and x[j] == 0 for x in rows)
                   for i, j, top in ((0,2,a),(1,2,b),(2,0,c),(2,1,c))):
            continue
        deck = tuple(sorted(2**i * 3**j * 5**h for i,j,h in rows))
        size = len(closure(deck))
        assert size <= limit
        if size == limit:
            winners.add(deck)
    return tried, winners


def predicted(a, c):
    # The two orientations are exchanged by d -> N/d.
    choices = sum((-1)**j * comb(c-1, j) * (c+1-j)**(a-3) for j in range(c))
    return 2*factorial(a-2)*choices


def audit():
    for a, c in ((3,1), (4,1), (4,2)):
        tried, best = search(a, c)
        print("exponents", (a,a-1,c), "profiles", tried, "maximizers", len(best))
        assert len(best) == predicted(a, c)
        n = 2**a * 3**(a-1) * 5**c
        ds = set(divisors(n))
        for deck in best:
            missing = ds-closure(deck)
            assert missing in ({3**(a-1)*5**i for i in range(c+1)},
                               {2**a*5**i for i in range(c+1)})
            for d in missing:
                assert closure((*deck,d)) == ds
        if a == 3:
            assert best == {(8,15,18,20), (18,20,24,45)}
            # No profile restrictions here.
            sizes = {xs: len(closure(xs)) for xs in combinations(sorted(ds),4)}
            assert max(sizes.values()) == 22
            assert {xs for xs, size in sizes.items() if size == 22} == best
            print("all decks", len(sizes), sorted(best))
    tests = 0
    for n in (1, 8, 12, 30, 60, 120, 210, 360):
        ds = divisors(n)
        for k in range(1, min(len(ds), 4)+1):
            for cards in combinations(ds,k):
                assert covers(n, cards) == (len(closure(cards)) == len(ds))
                tests += 1
    print("coverage tests", tests)


YES, NO = K, (K, I)
CONS = abstract("xtfz", app("f", "x", app("t", "f", "z")))
MEET = abstract("xyi", app("x", "i", ("y", "i"), NO))
JOIN = abstract("xyi", app("x", "i", YES, ("y", "i")))
test = abstract("db", app("d", "i", app("d", "j", "b", NO), "b"))
FORCE = abstract("gij", app("g", test, YES))
grow = abstract("ia", app("x", "i", app(FORCE, "g", "i", "j", YES, "a"), "a"))
CLOSE = abstract("gtxj", app("t", grow, NO))
DECK = (8, 15, 18, 20)


def fold(items):
    result = NO
    for item in reversed(items):
        result = app(CONS, item, result)
    return result


def selector(size, index):
    # Skip earlier arguments, then keep this one through the remaining calls.
    t = "x"
    for _ in range(size-index-1):
        t = K, t
    t = abstract("x", t)
    for _ in range(index):
        t = K, t
    return t


def encode(n):
    probes = [p**i for p, e in factors(n) for i in range(1, e+1)]
    tests = {v: selector(len(probes), i) for i,v in enumerate(probes)}
    cards = {d: abstract("h", app("h", *(YES if d % v == 0 else NO for v in probes)))
             for d in divisors(n)}
    return tests, cards


def build():
    tests, cards = encode(360)
    def code(t):
        return fmt(t).upper()

    return dict(deck=DECK, probes=list(tests), selectors=list(map(code, tests.values())),
                cards={d: code(t) for d,t in cards.items()},
                terms={k: code(t) for k,t in dict(cons=CONS, nil=NO, close=CLOSE,
                                                   force=FORCE).items()})


def replay():
    costs = []

    def observe(term, expected):
        out, steps = reduce_both(app(term, "yes", "no"), 500000)
        assert out == ("yes" if expected else "no")
        costs.append(steps)

    for n, base in ((120, (6,8,15,20)), (360, DECK), (360, (18,20,24,45))):
        tests, cards = encode(n)
        probes = fold(list(tests.values()))

        def check(term, expected):
            for v, question in tests.items():
                observe((term, question), expected % v == 0)

        for x,y in combinations(base,2):
            check(app(MEET, cards[x], cards[y]), gcd(x,y))
            check(app(JOIN, cards[x], cards[y]), lcm(x,y))
        for extra in [None, *sorted(set(cards)-closure(base))]:
            deck = base if extra is None else (*base,extra)
            assert gcd(*deck) == 1 and lcm(*deck) == n
            reached = closure(deck)
            group = fold([cards[d] for d in deck])
            for i, q in tests.items():
                check(app(FORCE, group, q), gcd(*(d for d in deck if d % i == 0)))
            for x, card in cards.items():
                expected = gcd(*(d for d in reached if d % x == 0))
                assert (expected == x) == (x in reached)
                check(app(CLOSE, group, probes, card), expected)
    print("SK observations", len(costs), "max steps", max(costs))


if __name__ == "__main__":
    audit()
    replay()
