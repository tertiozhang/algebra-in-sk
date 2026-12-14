"""A first-exit test for weird numbers 2^k p q. See weird_numbers.md."""
from math import isqrt

from analyze import fmt
from circle_order import LE
from clock_bit import abstract, leaves
from divisor_levels import SUB
from natural_numbers import B, K, NEXT, PLUS, TWO, app, numeral
from number_division import DIV
from number_remainder import REM
from number_steps import P
from partitions import reduce_both


def excess(m, p, q):
    return m*(p+1) - (p-m)*q


def first(m, p, r, a):
    """Least j >= 0 with (r - j*a) mod p <= m, for m < p < 2m, 0 < a < p."""
    if r <= m:
        return 0
    distance, step = (r-m, a) if 2*a <= p else (p-r, p-a)
    return (distance + step - 1)//step


def omit(m, p, q):
    """Coefficients of 1, p, q to omit, or None. Assumes p > m and excess > 0."""
    delta = excess(m, p, q)
    j = first(m, p, delta % p, q % p)
    if j*q > delta:
        return None
    b, c = divmod(delta-j*q, p)
    return c, b, j


def divisors(k, p, q):
    # Omit n itself from the fourth block.
    return [v << i for v in (1, p, q, p*q) for i in range(k+1) if v != p*q or i < k]


def unpack(coeff, p, q):
    return sorted(v << i for v, t in zip((1, p, q), coeff)
                  for i in range(t.bit_length()) if (t >> i) & 1)


def subset(k, p, q):
    """Independent control on the original target, using all proper divisors."""
    n = (1 << k)*p*q
    bits = 1
    for v in divisors(k, p, q):
        bits |= bits << v
    return bool((bits >> n) & 1)


def sieve(limit):
    prime = bytearray([1])*(limit+1)
    prime[:2] = b"\0\0"
    for i in range(2, isqrt(limit)+1):
        if prime[i]:
            prime[i*i::i] = bytes((limit-i*i)//i+1)
    return prime


def pairs(m, prime):
    for p in range(m+2, 2*m, 2):
        if prime[p]:
            cap = (m*(p+1)-1)//(p-m)
            for q in range(p+2, cap+1, 2):
                if prime[q]:
                    yield p, q


def audit(limit=10):
    # Counts from Iannucci, section 3. The inequality is checked, never a filter.
    counts = (1, 1, 5, 3, 10, 23, 29, 53, 115, 210, 373, 683, 1389, 3118)
    top = (2 << limit)-1
    prime = sieve(top*(top+3)//2)
    rows = misses = controls = 0
    for k in range(1, limit+1):
        m = (2 << k)-1
        tested = weird = 0
        for p, q in pairs(m, prime):
            tested += 1
            delta = excess(m, p, q)
            assert delta == m*(p+1)*(q+1) - (m+1)*p*q > 0
            coeff = omit(m, p, q)
            if coeff is None:
                weird += 1
                assert m < delta and 3*delta < (m+1)*(m+2)
            else:
                c, b, j = coeff
                assert 0 <= min(coeff) <= max(coeff) <= m and c+b*p+j*q == delta
            if k <= 8:
                linear = next((i for i in range(delta//q+1) if (delta-i*q) % p <= m), None)
                assert linear == (None if coeff is None else coeff[2])
                controls += 1
            if k <= 4:
                assert subset(k, p, q) == (coeff is not None)
        print("k", k, "eligible", tested, "weird", weird)
        assert weird == counts[k-1]
        rows += tested
        misses += weird
    print("Eligible", rows, "weird", misses, "linear controls", controls)


# J is the number of steps available. Use products and sums to avoid subtraction.
down = app(LE, "r", app(PLUS, "m", app(B, "j", "a")))
up = app(LE, app(PLUS, "p", app(B, "j", "a")), app(PLUS, "r", app(B, "j", "p")))
EXIT = abstract("mpraj", app(LE, "r", "m", K, app(LE, app(B, TWO, "a"), "p", down, up)))
TEST = abstract("mpqe", app(EXIT, "m", "p", app(REM, "e", "p"),
                            app(REM, "q", "p"), app(DIV, "e", "q", K)))


def decide(op, args):
    out, cost = reduce_both(app(op, *map(numeral, args), "y", "n"), 500000)
    assert out in ("y", "n")
    return out == "y", cost


# Limit this demonstration to the declared family. The caller checks primes,
# p > m and abundance. RUN takes the exponent, p and q without the excess.
DELTA = abstract("mpq", app(SUB, app(B, "m", (NEXT, "p")), app(B, app(SUB, "p", "m"), "q")))
FULL = abstract("mpq", app(TEST, "m", "p", "q", app(DELTA, "m", "p", "q")))
RUN = abstract("i", (FULL, (P, app(NEXT, "i", TWO))))
EXAMPLES = ((1, 5, 7), (2, 11, 13), (2, 11, 17), (2, 11, 19),
            (3, 19, 47), (3, 23, 37), (5, 79, 227), (6, 151, 761), (6, 241, 257))


def build():
    return dict(run=fmt(RUN).upper(), test=fmt(TEST).upper(), cases=EXAMPLES)


def audit_sk():
    peaks = [0, 0, 0]
    counts = [0, 0, 0]
    for k in range(1, 7):
        m = (2 << k)-1
        for p, q in pairs(m, sieve(m*(m+3)//2)):
            row = k, p, q
            if k > 4 and row not in EXAMPLES:
                continue
            delta = excess(m, p, q)
            coeff = omit(m, p, q)
            queries = [(EXIT, (m, p, delta % p, q % p, delta//q)), (TEST, (m, p, q, delta))]
            if k <= 2:
                queries.append((RUN, row))
            for i, (op, args) in enumerate(queries):
                yes, cost = decide(op, args)
                assert yes == (coeff is not None)
                peaks[i] = max(peaks[i], cost)
                counts[i] += 1
            if row in EXAMPLES:
                n = (1 << k)*p*q
                ds = set(divisors(k, p, q))
                assert sum(ds) == n + delta
                if coeff is not None:
                    chosen = unpack(coeff, p, q)
                    assert set(chosen) <= ds and sum(ds.difference(chosen)) == n
                print(n, "excess", delta, "omit", coeff)
    print("EXIT, TEST, RUN leaves", [leaves(op) for op in (EXIT, TEST, RUN)])
    print("SK counts", counts, "peak steps", peaks)


def edge_cases():
    # Checking just the two endpoints misses the interior witness for 7144.
    assert [(112-47*i) % 19 for i in range(3)] == [17, 8, 18]
    assert omit(15, 19, 47) == (8, 3, 1)
    # Distinguish crossing through zero from reaching m on the way down.
    assert first(7, 11, 10, 2) == 2
    assert first(63, 79, 65, 69) == 2
    # Nonprime moduli and noninvertible strides work for the exit lemma too.
    tests = 0
    for m in range(2, 21):
        for p in range(m+1, 2*m):
            for a in range(1, p):
                for r in range(p):
                    j = next(i for i in range(p) if (r-i*a) % p <= m)
                    assert first(m, p, r, a) == j
                    tests += 1
    print("First exits", tests)


if __name__ == "__main__":
    edge_cases()
    audit()
    audit_sk()
