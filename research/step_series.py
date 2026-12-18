"""Labeled pairs and uniquely recoverable moves by exponential generating functions."""
from fractions import Fraction
from math import comb, factorial
from step_shapes import audit


def product_at(a, b, n):
    return sum(comb(n, i)*a[i]*b[n-i] for i in range(n+1))


def mul(a, b):
    return [product_at(a, b, n) for n in range(len(a))]


def xmul(a):
    return [0]+[i*a[i-1] for i in range(1,len(a))]


def all_lists(limit):
    """H = sum_j L^j/j! sum_{m>=j} x^m/m!, L = x(exp(x)-1)."""
    n = limit
    h = [1]*(n+1)
    stirling = [1]+[0]*n
    facts = [factorial(k) for k in range(n+1)]
    for j in range(1,n//3+1):
        col = [0]*(n+1)
        for i in range(j,n-2*j+1):
            col[i] = j*col[i-1]+stirling[i-1]
            # i other labels on j nonempty sets, plus j marked roots and m slots.
            for k in range(i+2*j,n+1):
                h[k] += facts[k]//(facts[i]*facts[k-i-j])*col[i]
        stirling = col
    return h


def expand(dress, offset, extra):
    """W = x*dress*exp(W-offset). Return extra/(1-W) in EGF coefficients."""
    w, forest, out = [0], [1], [1]
    for n in range(1,len(dress)):
        w.append(n*product_at(dress,forest,n-1))
        forest.append(sum(comb(n-1,i-1)*(w[i]-offset[i])*forest[n-i]
                          for i in range(1,n+1)))
        out.append(extra[n]+sum(comb(n,i)*w[i]*out[n-i] for i in range(1,n+1)))
    return out


def series(n):
    one = [1]+[0]*n
    l = xmul([0]+[1]*n)
    block = [1]+l[1:]
    second = [1]+xmul(l)[1:]
    special = [factorial(i)//factorial(i//2) if i%2==0 else 0 for i in range(n+1)]
    pairs = expand(all_lists(n), xmul([1]*(n+1)), one)
    unique = expand(mul(block,second), xmul(block), special)
    return pairs, unique


def small_exp(t, k):
    assert 0 <= t <= 1
    term = total = Fraction(1)
    for i in range(1,k+1):
        term *= t/i
        total += term
    return total, total + 2*term*t/(k+1)


def certified(x, unique, k=15):
    """Enclose e times the corresponding fixed-point factor at rational x."""
    lo, hi = small_exp(x,k)
    a, b = x*(lo-1), x*(hi-1)
    if unique:
        u, v = x*(1+a), x*(1+b)
        return (u*(1+x*a)*small_exp(1-v,k)[0], v*(1+x*b)*small_exp(1-u,k)[1])
    lower = sum(x**m/factorial(m)*small_exp(a,m)[0] for m in range(k+1))
    upper = sum(x**m/factorial(m)*small_exp(b,m)[0] for m in range(k+1))
    upper += 3*(hi-lo)
    return (x*lower*small_exp(1-x*hi,k)[0], x*upper*small_exp(1-x*lo,k)[1])


def check_radii():
    for unique, lower in enumerate((4273946546,4626653930)):
        a = Fraction(lower,10**10)
        b = Fraction(lower+1,10**10)
        assert certified(a, unique)[1] < 1 < certified(b, unique)[0]
        print("Radius between", float(a), "and", float(b))


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--shapes", type=int, default=10)
    args = parser.parse_args()
    if not 1 <= args.shapes <= args.limit:
        parser.error("require 1 <= shapes <= limit")
    p, u = series(args.limit)
    for i, row in audit(args.shapes).items():
        assert (p[i],u[i]) == row[:2]
    check_radii()
    for n in sorted({5, 10, 17, 20, 50, 100, args.limit}):
        if n <= args.limit:
            print("n, unique/pairs, unique/moves:", n, u[n]/p[n], u[n]/n**n)
