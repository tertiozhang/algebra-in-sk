"""All smooth neighbors over a finite prime alphabet and questions about parity."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod

from clock_bit import abstract, leaves
from natural_numbers import K, app
from number_steps import ZERO
from observable_states import selector
from prime_colors import prime
from prime_decode import unit
from sk_engine import reduce_both

PRIMES = tuple(p for p in range(2, 62) if prime(p))


def smooth(y, alphabet):
    assert y > 0
    for p in alphabet:
        while y % p == 0:
            y //= p
    return y == 1


def seed(d, alphabet, cap=6):
    """For squarefree d>1, keep the fundamental unit only if y is smooth."""
    if d <= 1 or not alphabet:
        raise ValueError('use d > 1 and a nonempty prime alphabet')
    if cap < 1:
        raise ValueError("positive exponent cap required")
    D = 4*d
    a0 = isqrt(D)
    if a0*a0 == D:
        raise ValueError("square discriminant")
    radical = prod(alphabet)
    while True:
        modulus = radical**cap
        m, q, a, v, y = 0, 1, a0, 1, 0
        while True:
            # Exact below M, otherwise M plus the residue mod M.
            v, y = y, a*y + v
            if y >= 2*modulus:
                y = modulus + y % modulus
            m = q*a - m
            q = (D-m*m)//q
            if q == 1:
                break
            a = (a0+m)//q
        if y < modulus:
            if not smooth(y, alphabet):
                return None
            x = isqrt(1+D*y*y)
            assert x*x == 1+D*y*y
            return x, y
        # Any smooth y >= M must contain a full p**cap for at least one p.
        if (modulus // gcd(y, modulus)) % radical == 0:
            return None
        cap *= 2


def power(d, pair, k):
    a, b = pair
    x, y = 1, 0
    while k:
        if k & 1:
            x, y = x*a + 4*d*y*b, x*b + y*a
        a, b = a*a + 4*d*b*b, 2*a*b
        k //= 2
    return x, y


def rank(x, p):
    """First positive zero of U_i mod p for a prime outside 2*d*y."""
    a, b = 0, 1
    for r in range(1, p+2):
        if b == 0:
            return r
        a, b = b, (2*x*b-a) % p
    raise AssertionError("rank exceeded the finite bound")


def family(d, alphabet, pair):
    x, y = pair
    ranks = {rank(x, p) for p in alphabet if (2*d*y) % p}
    def walk(k, current, lo):
        yield k, current
        candidates = {r//gcd(r,k) for r in ranks}
        for ell in sorted(candidates):
            if ell < lo or not prime(ell):
                continue
            nxt = power(d, current, ell)
            if smooth(nxt[1], alphabet):
                yield from walk(k*ell, nxt, ell)
    yield from walk(1, pair, 2)


def neighbors(alphabet, start=1, stop=None):
    alphabet = tuple(sorted(alphabet))
    if len(set(alphabet)) != len(alphabet) or not all(map(prime, alphabet)):
        raise ValueError("use distinct primes")
    if 2 not in alphabet:
        return
    end = 1 << len(alphabet)
    for mask in range(max(1, start), min(stop, end) if stop is not None else end):
        d = prod(p for i,p in enumerate(alphabet) if mask >> i & 1)
        root = seed(d, alphabet)
        if root is None:
            continue
        for k, (x, y) in family(d, alphabet, root):
            n = (x-1)//2
            assert n*(n+1) == d*y*y
            yield n, d, k, tuple(p for p in alphabet if d*y % p == 0)


def classify(rows):
    """Every row is (n, squarefree part, Pell index, full support)."""
    groups = defaultdict(list)
    for n, d, k, support in rows:
        groups[support].append((n, d))
    return {s: sorted(data) for s, data in groups.items()}


def queries(support, data, primality=False):
    """Optimize parity questions, with support already known."""
    if not data:
        raise ValueError("an attainable support is required")
    stop = (lambda n: n == support[-1] or n == 2) if primality else (lambda n: n)
    # One bit records whether the prime has odd multiplicity.
    codes = [sum(1 << i for i,p in enumerate(support) if d % p == 0) for n,d in data]
    labels = [stop(n) for n,d in data]
    assert len(set(codes)) == len(codes)

    @cache
    def plan(remaining):
        values = {labels[i] for i in remaining}
        if len(values) == 1:
            return 0, values.pop()
        choices = []
        for j,p in enumerate(support):
            left = tuple(i for i in remaining if codes[i] >> j & 1)
            right = tuple(i for i in remaining if not codes[i] >> j & 1)
            if left and right:
                a, yes = plan(left)
                b, no = plan(right)
                choices.append((1+max(a,b), (p,yes,no)))
        return min(choices, key=lambda c: c[0])

    need = {codes[i]^codes[j] for i,j in combinations(range(len(data)),2)
            if labels[i] != labels[j]}
    for size in range(len(support)+1):
        for indices in combinations(range(len(support)), size):
            mask = sum(1 << j for j in indices)
            if all(mask & diff for diff in need):
                fixed = tuple(support[j] for j in indices)
                depth, tree = plan(tuple(range(len(data))))
                return fixed, depth, tree
    raise AssertionError("unseparated records")

def compile_tree(support, labels, tree):
    names = [f"bit{p}" for p in support]

    def compile_node(t):
        if not isinstance(t, tuple):
            return selector(len(labels), labels.index(t))
        p, yes, no = t
        return app(f"bit{p}", compile_node(yes), compile_node(no))

    return abstract(names, compile_node(tree))


def build():
    from analyze import fmt
    groups = classify(neighbors(PRIMES[:5]))
    examples = []
    for support in (PRIMES[:4], PRIMES[:3], (2,3,11), PRIMES[:2]):
        data = groups[support]
        cases = [n for n,d in data]
        modes = []
        for b in (False, True):
            fixed, depth, tree = queries(support, data, b)
            program = compile_tree(support, [True, False] if b else cases, tree)
            modes.append(dict(fixed=fixed, depth=depth, term=fmt(program).upper()))
        examples.append(dict(support=support, cases=cases, modes=modes))
    return examples


def replay(support, data, primality, tree):
    """Unasked inputs stay free during reduction."""
    names = [f"bit{p}" for p in support]
    labels = [True, False] if primality else [n for n,d in data]
    results = [f"out{i}" for i in range(len(labels))]
    program = compile_tree(support, labels, tree)
    costs = []
    for n, d in data:
        t = tree
        args = dict(zip(support, names))
        while isinstance(t, tuple):
            p, yes, no = t
            args[p] = K if d % p == 0 else ZERO
            t = yes if d % p == 0 else no
        label = prime(n) if primality else n
        assert t == label
        out, steps = reduce_both(app(program, *args.values(), *results))
        assert out == results[labels.index(label)]
        costs.append(steps)
    return leaves(program), costs


def analyze(rows):
    groups = classify(rows)
    counts = [Counter(), Counter()]
    for s, data in groups.items():
        assert len(set(n for n,d in data)) == len(data)
        for b in (False, True):
            fixed, depth, tree = queries(s, data, b)
            assert depth <= len(fixed)
            if b:
                assert depth == len(fixed)
            counts[b][len(fixed), depth] += 1
            if len(data) > 1:
                replay(s, data, b, tree)
    return counts


def demo():
    for s in (PRIMES[:2], PRIMES[:3], PRIMES[:4]):
        data = classify(neighbors(s))[s]
        for b in (False, True):
            f, h, tree = queries(s, data, b)
            print(s, "prime" if b else "recover", f, h, tree, replay(s, data, b, tree))

# Reference counts of smooth pairs by largest allowed prime (OEIS A002071).
TOTALS = (1, 4, 10, 23, 40, 68, 108, 167, 241, 345, 482, 653, 869, 1153,
          1502, 1930, 2454, 3106)


def mandatory(groups, primality):
    """Singleton differences are compulsory. Are they also sufficient?"""
    pairs = {}
    for s, data in groups.items():
        for (n,d),(m,e) in combinations(data, 2):
            if primality and prime(n) == prime(m):
                continue
            diff = frozenset(p for p in s if (d%p == 0) != (e%p == 0))
            assert diff
            if diff not in pairs or m < pairs[diff][1]:
                pairs[diff] = n, m
    forced = {next(iter(a)): pair for a,pair in pairs.items() if len(a)==1}
    uncovered = [a for a in pairs if a.isdisjoint(forced)]
    return dict(sorted(forced.items())), uncovered


def by_odd(alphabet, bound):
    """Independent finite audit through bound. Enumerate the odd neighbor."""
    if 2 not in alphabet:
        return set(), 0
    odd = sorted(p for p in alphabet if p!=2)
    radical = prod(alphabet)

    def allowed(x):
        while x>1:
            h = gcd(x, radical)
            if h == 1:
                return False
            x //= h
        return True

    def generate(x=1, i=0):
        yield x
        for j in range(i,len(odd)):
            y = x*odd[j]
            if y > bound+1:
                break
            yield from generate(y, j)

    answers = set()
    count = 0
    for count,y in enumerate(generate(), 1):
        if y>1 and allowed(y-1):
            answers.add(y-1)
        if y<=bound and allowed(y+1):
            answers.add(y)
    return answers, count


def check(rows, alphabet):
    assert len({n for n, *_ in rows}) == len(rows)
    for p, expected in zip(alphabet, TOTALS):
        assert sum(s[-1] <= p for *_,s in rows) == expected
    for n,d,k,s in rows:
        left = n*(n+1)
        for p in s:
            assert left % p == 0
            odd = 0
            while left % p == 0:
                left //= p
                odd ^= 1
            assert odd == (d % p == 0)
        assert left == 1 and prod(p for p in s if d % p == 0) == d
    counts = analyze(rows)
    print(len(rows), "neighbors /", sum(counts[0].values()), "supports")
    print("largest n", max(n for n,*_ in rows))
    print("recover and prime, by (fixed, adaptive)", *counts)
    groups = classify(rows)
    for b in False, True:
        forced, uncovered = mandatory(groups, b)
        assert not uncovered
        print("prime" if b else "recover", "forced questions and witnesses", forced)
        if alphabet == PRIMES:
            assert tuple(forced) == ((2,3,5,17) if b else
                                      (2,3,5,7,11,13,17,19,23,29,41,43,59))
    return counts


def audit():
    for d in range(2, 1500):
        if isqrt(d)**2 == d:
            continue
        x,y = unit(4*d)
        a = PRIMES[:5]
        assert seed(d, a, 1) == ((x,y) if smooth(y,a) else None)
    a = PRIMES[:13]
    rows = list(neighbors(a))
    assert {n for n,*_ in rows if n <= 10000} == {
        n for n in range(1,10001) if smooth(n*(n+1), a)}
    assert by_odd(a,10000)[0] == {n for n,*_ in rows if n <= 10000}
    g = classify(rows)
    assert g[PRIMES[:4]] == [(14,210), (20,105), (35,35), (125,70),
                              (224,14), (2400,6), (4374,42)]
    assert queries(a[:4], g[a[:4]])[:2] == (a[:4], 3)
    assert queries(a[:3], g[a[:3]], True)[:2] == (a[:3], 3)
    recover, decide = check(rows, a)
    assert sum(v for (i,j),v in recover.items() if j<i) == 7
    assert decide == {(0,0):626, (1,1):5, (3,3):1}
    demo()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, choices=PRIMES,
                        help="full enumeration through this prime (61 is slow)")
    parser.add_argument("--odd-check", action="store_true",
                        help="also enumerate all smooth odd neighbors through the maximum")
    args = parser.parse_args()
    if args.through or args.odd_check:
        a = PRIMES[:PRIMES.index(args.through or 41)+1]
        rows = list(neighbors(a))
        check(rows, a)
        if args.odd_check:
            direct, count = by_odd(a, max(n for n,*_ in rows))
            assert direct == {n for n,*_ in rows}
            print("independent match from", count, "odd inputs")
    else:
        audit()
