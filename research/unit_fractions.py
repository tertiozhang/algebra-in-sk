"""Two unit fractions. Construct both denominators and invert the exact count."""
from math import gcd, prod

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, NEXT, PLUS, app, numeral
from number_steps import ZERO
from partitions import FOLD, encode, number, reduce_both
from prime_readings import factors

SIDE = abstract("cab", app(B, app(B, "c", "a"), app(PLUS, "a", "b")))
# Keep the number of off-diagonal pairs. Add the diagonal just once.
STEP = abstract("et", app(PLUS, "t", app(B, "e", (NEXT, app(PLUS, "t", "t")))))
COUNT = abstract("l", (NEXT, app(FOLD, STEP, ZERO, "l")))


def ratios(n):
    """Each prime can contribute to a or b, with the rest left in k."""
    def extend(i, k, a, b):
        if i == len(blocks):
            if a <= b:
                yield k, a, b
            return
        p, e = blocks[i]
        yield from extend(i+1, k, a, b)
        for j in range(1, e+1):
            d = p**j
            yield from extend(i+1, k//d, a*d, b)
            yield from extend(i+1, k//d, a, b*d)
    blocks = tuple(factors(n))
    yield from extend(0, n, 1, 1)


def exponents(n):
    return tuple(e for _, e in factors(n))


def pairs(es):
    return (1 + prod(2*e+1 for e in es))//2


def first_primes(length):
    out, p = [], 2
    while len(out) < length:
        if all(p % q for q in out):
            out.append(p)
        p += 1
    return out


def divisors(m):
    ds = [1]
    for p, e in factors(m):
        ds += [d*p**j for d in ds for j in range(1, e+1)]
    return sorted(ds)[1:]


def candidates(h, prune=True):
    """Sorted multiplicative partitions of 2h-1. See unit_fractions.md."""
    assert h >= 1
    m = 2*h-1
    ps = first_primes(sum(exponents(m)))
    ds = divisors(m)

    def extend(rest, ceiling, es):
        if rest == 1:
            yield prod(p**e for p, e in zip(ps, es)), es
            return
        p = ps[len(es)]
        for q in ds:
            if q > ceiling or q > rest:
                break
            if rest % q:
                continue
            # A composite q can be split using at most the last prime in ps.
            if prune:
                r = q // next(factors(q))[0]
                if r > 1 and (r >= ps[-1].bit_length() or p**r > ps[-1]):
                    continue
            yield from extend(rest//q, q, es + ((q-1)//2,))
    yield from extend(m, m, ())


def build():
    targets = {}
    for h in (1, 2, 3, 4, 5, 6, 8, 14, 41, 120, 121, 122, 123):
        n, es = min(candidates(h))
        targets[h] = dict(n=str(n), es=es)
    samples = {n:dict(es=exponents(n), ratios=sorted(ratios(n), key=lambda z:z[0]*z[1]*(z[1]+z[2])))
               for n in (1, 2, 4, 6, 12, 15)}
    return dict(side=fmt(SIDE).upper(), count=fmt(COUNT).upper(),
                samples=samples, targets=targets)


def read(t):
    return number(reduce_both(app(t, "f", "x"))[0])


def audit():
    observations = total = 0
    first = {}
    for n in range(1, 1001):
        direct = [(x, n*x//(x-n)) for x in range(n+1, 2*n+1) if n*x % (x-n) == 0]
        generated = []
        for k, a, b in ratios(n):
            assert k*a*b == n and 1 <= a <= b and gcd(a, b) == 1
            x, y = k*a*(a+b), k*b*(a+b)
            generated.append((x, y))
            if n <= 16:
                for u, v, want in ((a,b,x), (b,a,y)):
                    assert read(app(SIDE, numeral(k), numeral(u), numeral(v))) == want
                    observations += 1
        assert sorted(generated) == direct and len(direct) == pairs(exponents(n))
        first.setdefault(len(direct), n)
        total += len(direct)
    print("Direct pairs through 1000, SK denominators through 16:", total, observations)
    checked = {exponents(n) for n in range(1, 1001)}
    checked.update(row["es"] for row in build()["targets"].values())
    for es in sorted(checked):
        assert read((COUNT, encode(es))) == pairs(es)
    print("SK count inputs, leaves of Side and Count:", len(checked), leaves(SIDE), leaves(COUNT))
    before = after = 0
    exceptions = []
    for h in range(1, 5001):
        raw = list(candidates(h, False))
        kept = list(candidates(h))
        before += len(raw)
        after += len(kept)
        n, es = min(raw)
        assert min(kept) == (n, es) and pairs(es) == h
        if n <= 1000 or h in first:
            assert first[h] == n
        if len(es) < sum(exponents(2*h-1)):
            exceptions.append(h)
    assert exceptions[0] == 122
    assert min(candidates(121)) == (2**120, (120,))
    assert sorted(candidates(122)) == [(1680, (4,1,1,1)), (2310, (1,1,1,1,1))]
    print("Through 5000 targets, complete candidates before/after:", before, after)
    print("Optima requiring a merge:", len(exceptions), exceptions[:10])


if __name__ == "__main__":
    audit()
