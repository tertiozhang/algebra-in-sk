"""Invert a consecutive triple locally with a productive SK stream of ternary trees."""
from math import comb
import sys

from analyze import fmt
from clock_bit import abstract, leaves
from forward_steps import AT, PAD, RIGHT, UNIT, ZIP
from natural_numbers import B, K, PLUS, app, numeral
from number_steps import ZERO
from sum_boxes import run_number


# Tree f = f + X Tree(Tree(Tree f)). Each recursive step costs one degree.
ADD = ZIP, ZIP
GROW = abstract("gf", app(ADD, "f", (PAD, app(numeral(3), ("g", "g"), "f"))))
TREE = GROW, GROW
COEFF = abstract("dn", app(AT, "n", app("d", TREE, UNIT)))

# Read r terms by Horner's rule at m. Multiply by iterating the cheaper input.
HORNER = abstract("mht", app(PLUS, ("t", K), app(B, ("h", ("t", RIGHT)), "m")))
EVAL = abstract("mr", app("r", (HORNER, "m"), (K, ZERO)))
WIT = abstract("nr", app(B, app(EVAL, app(B, "n", "n"), "r", (TREE, UNIT)), "n"))


def build():
    terms = dict(coeff=COEFF, witness=WIT)
    return {name: fmt(t).upper() for name, t in terms.items()}


def forest(d, j):
    return d * comb(3*j+d, j) // (3*j+d) if d else int(j == 0)


def witness(n, r):
    return sum(forest(1, j) * n**(2*j+1) for j in range(r))


def triple(center):
    return center**3 - center


def natural_products(n):
    """Find every length >= 2. Stop after the first failed factorial divisor."""
    if n < 1:
        raise ValueError("positive target required")
    k, scale = 2, 2
    while n % scale == 0:
        q = n//scale
        # Endpoints below k have binomial coefficient zero. Bracket q by doubling.
        lo, hi = k-1, k
        while comb(hi, k) < q:
            lo, hi = hi, 2*hi
        while hi-lo > 1:
            mid = (lo+hi)//2
            if comb(mid, k) < q:
                lo = mid
            else:
                hi = mid
        if comb(hi, k) == q:
            yield hi-k+1, k
        k += 1
        scale *= k


def valuation(n, p):
    assert n > 0
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def branch(k, p, j):
    """Endpoint j + step*t. The normalized product starts with a fixed p-power."""
    assert 0 <= j < k
    step = 1
    while step <= max(j, k-1-j):
        step *= p
    power = valuation(step, p) - valuation(k*comb(k-1, j), p)
    assert power >= 0
    return step, p**power


def lift(k, p, j, q, precision):
    """Match C(endpoint,k) to q modulo scale*p**precision on one branch."""
    step, scale = branch(k, p, j)
    if q % scale:
        return None
    t, place = 0, 1
    unit = comb(j+step, k)//scale
    for _ in range(precision):
        # On this branch the normalized function is a unit times t mod p.
        current = comb(j+step*t, k)//scale
        digit = ((q//scale-current)//place * pow(unit, -1, p)) % p
        t += digit*place
        place *= p
    return j+step*t



def audit_host():
    # Independent oracle grows each interval to its right.
    limit = 20000
    expected = [[] for _ in range(limit+1)]
    for first in range(1, limit+1):
        val, k = first, 1
        while val*(first+k) <= limit:
            val *= first+k
            k += 1
            expected[val].append((first, k))
    for n in range(1, limit+1):
        assert list(natural_products(n)) == expected[n][::-1]
    print("targets and representations", limit, sum(map(len, expected)))

    checks = 0
    for k in range(2, 25):
        binary = [branch(k, 2, j) for j in range(k)]
        period = max(step for step, _ in binary)
        for x in range(period):
            assert sum((x-j) % step == 0 for j, (step, _) in enumerate(binary)) == 1
        for p in (2, 3, 5, 7, 11):
            top = 1
            while top*p <= k:
                top *= p
            assert branch(k, p, top-1)[1] == (1 if k < 2*top else p)
            for j in range(k):
                step, scale = branch(k, p, j)
                assert {comb(j+step*t, k) % (scale*p*p) for t in range(p*p)} == {
                    scale*t for t in range(p*p)}
                for q in range(32):
                    x = lift(k, p, j, q, 4)
                    assert (x is None) == (q % scale != 0)
                    if x is not None:
                        assert (comb(x, k)-q) % (scale*p**4) == 0
                    checks += 1
    print("branch queries", checks)

    for j in range(16):
        for d in range(1, 9):
            assert forest(d, j) == forest(d-1, j) + (forest(d+2, j-1) if j else 0)
    for n in range(2, 101):
        w = 0
        for r in range(1, 11):
            w = n + w**3
            m = n**(2*r+1)
            # Keep just enough precision for the next update.
            w %= m
            assert w == witness(n, r) % m
            assert triple(-w) % m == n
    assert {triple(x) % 5 for x in range(5)} == {0, 1, 4}
    print("series vs iteration", 99*10, "sample", [witness(12, r) for r in range(1, 4)])


def audit_sk():
    peak = count = 0
    for d, end in ((0, 2), (1, 5), (2, 3), (3, 3)):
        for j in range(end+1):
            actual, cost = run_number(app(COEFF, numeral(d), numeral(j)))
            assert actual == forest(d, j)
            peak = max(peak, cost)
            count += 1
    print("forest observations and peak steps", count, peak)
    print("leaves for Tree, Coeff, Wit", *(leaves(t) for t in (TREE, COEFF, WIT)))
    # Reading 1740 literally puts 1740 inert applications on the Python stack.
    old_limit = sys.getrecursionlimit()
    try:
        sys.setrecursionlimit(max(6000, old_limit))
        for n, r in ((2, 3), (6, 1), (6, 2), (12, 1), (12, 2)):
            actual, cost = run_number(app(WIT, numeral(n), numeral(r)))
            assert actual == witness(n, r)
            print("Wit", n, r, actual, cost)
    finally:
        sys.setrecursionlimit(old_limit)


if __name__ == "__main__":
    audit_host()
    audit_sk()
