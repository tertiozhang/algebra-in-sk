"""Read gcds of Pascal prefixes and find mandatory columns across many rows."""
from functools import reduce
from itertools import combinations
from math import comb, gcd

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, app, numeral
from number_choice import V6, choose
from number_steps import ZERO
from partitions import number, reduce_both
from prime_readings import factors, record


# At scale t = p^i, keep a copy of p exactly when this column is still ahead.
gate = choose(V6, "t", "j", I, I, "p")
walk = abstract("ft", app(B, gate, ("f", app(B, "p", "t"))))
PART = abstract("jpe", app("e", walk, (K, I), "p"))
PREFIX = abstract("cj", ("c", (PART, "j")))

# With one block we see its prime. A second block replaces any positive result by 1.
MARK = abstract("pea", app("a", (K, I), "p"))
WHOLE = abstract("c", app("c", MARK, ZERO))


def card(n):
    return record(list(factors(n)))


def read(term, *args):
    out, steps = reduce_both(app(term, *args, "f", "x"))
    return number(out), steps


def drops(n):
    return {p**i: p for p,e in factors(n) for i in range(1,e+1) if p**i < n}


def mask(bound):
    """Fixed absolute column indices, skipping those at or beyond a row's edge."""
    return [1] + [j for j in range(2,bound//2+1) if len(list(factors(j))) == 1]


def direct(n):
    g = n
    for j in range(1,n):
        g = gcd(g,comb(n,j))
        yield g


def shortest(n):
    """Require column 1. Identical running gcds have identical possible futures."""
    best = {n: (1,)}
    for j in range(2,n//2+1):
        entry = comb(n,j)
        for g,cols in list(best.items()):
            d = gcd(g,entry)
            if d not in best or len(cols)+1 < len(best[d]):
                best[d] = cols+(j,)
    return best[min(best)]


def check_mask():
    # Independent finite baseline. No symmetry pruning, all absolute column sets.
    bound = 12
    rows = [[comb(n,j) for j in range(1,n)] for n in range(2,bound+1)]
    forced = set(mask(bound))
    for bits in range(1 << (bound-1)):
        cols = {j for j in range(1,bound) if bits & (1 << (j-1))}
        works = all(gcd(*(v for j,v in enumerate(row,1) if j in cols)) == gcd(*row)
                    for row in rows)
        assert works == (forced <= cols)
    for j in mask(512)[1:]:
        row = [comb(2*j,k) for k in range(1,2*j)]
        assert gcd(*row) < gcd(*row[:j-1],*row[j:])
    print("All 2048 fixed masks through row 12 and forced middle columns through row 512")


def check_shortest():
    hits = []
    for n in range(2,513):
        cols = shortest(n)
        end = reduce(gcd,(comb(n,j) for j in range(1,n//2+1)))
        assert gcd(*(comb(n,j) for j in cols)) == end
        powers = [1]+[p**e if p**e < n else p**(e-1)
                      for p,e in factors(n) if p < n]
        assert gcd(*(comb(n,j) for j in powers)) == end
        assert len(cols) <= len(powers)
        if len(cols) < len(powers):
            hits.append(n)
        if n <= 32:
            for k in range(len(cols)-1):
                assert all(gcd(n,*(comb(n,j) for j in js)) != end
                           for js in combinations(range(2,n//2+1),k))
    assert hits[0] == 60 and shortest(60) == (1,4,30)
    assert gcd(60,comb(60,4)) == 15 and gcd(60,comb(60,30)) == 4
    assert all(comb(60,j) % 59 == 0 for j in range(2,59))
    assert all(gcd(60,comb(60,j)) > 1 for j in range(2,60))
    print("Rows saving columns with a mixed index through 512:", len(hits), hits[:8])


EXAMPLES = (4,6,8,9,12,16,30,36,60,64)


def build():
    return dict(prefix=fmt(PREFIX).upper(), whole=fmt(WHOLE).upper(),
                examples=[dict(n=n, card=fmt(card(n)).upper(), blocks=list(factors(n)),
                               shortest=shortest(n)) for n in EXAMPLES])


def audit():
    assert (leaves(PREFIX),leaves(WHOLE)) == (164,27)
    check_mask()
    check_shortest()
    fixed = set(mask(512))
    observations = checks = peak = 0
    for n in range(2,513):
        events = drops(n)
        g = sampled = n
        for j,want in enumerate(direct(n),1):
            g //= events.get(j,1)
            if j in fixed:
                sampled = gcd(sampled,comb(n,j))
            assert g == want == sampled
            checks += 1
            if n <= 24 or n in EXAMPLES:
                got, steps = read(PREFIX,card(n),numeral(j))
                assert got == g
                observations += 1
                peak = max(peak,steps)
        if n <= 64:
            assert read(WHOLE,card(n))[0] == g
            assert (g > 1) == (n in fixed)
    # A record must use one block per prime. Splitting 2^2 changes the answer.
    assert read(WHOLE,record([(2,1),(2,1)]))[0] == 1
    assert read(WHOLE,card(4))[0] == 2
    print("Integer prefixes, SK prefixes, peak steps and SK endpoints:",
          checks, observations, peak, 63)


if __name__ == "__main__":
    audit()
