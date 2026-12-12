"""Multiply ordered representations by two triangular numbers and lift a factorization."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd, isqrt, prod

from analyze import fmt
from clock_bit import abstract
from consecutive_runs import PAIR
from natural_numbers import B, I, K, NEXT, PLUS, app, numeral
from sum_boxes import run_number

# Cancel two stacks. On a negative result r, return -r-1 to the second branch.
ZERO = K, I
PUSH = abstract("pzc", ("c", "p"))
COUNT = abstract("gp", app("p", ZERO, app(B, NEXT, ("g", "g"))))
READ = COUNT, COUNT
pop_both = abstract("q", app("x", ("l", (READ, "q")),
                            abstract("p", app("g", "g", "p", "q", "h", "l"))))
CANCEL = abstract("gxyhl", app("y", ("h", (READ, "x")), pop_both))
GAP = abstract("mn", app(CANCEL, CANCEL, app("m", PUSH, K), app("n", PUSH, K)))
right = abstract("i", app(GAP, "t", "v", (PAIR, "i"), abstract("j", app(PAIR, "j", "i"))))
left = abstract("j", app(GAP, "t", "v", abstract("i", app(PAIR, "i", "j")), I))
FIT = abstract("rtuv", app(GAP, "r", "u", right, left))


def plus(*terms):
    result = terms[0]
    for t in terms[1:]:
        result = app(PLUS, result, t)
    return result


PLACE = abstract("abcdwef", app(FIT, plus("a", "c", "e", "w"),
                                plus("b", "d", "f", "w"), "f", "e"))
JOIN = abstract("abcd", app(PLACE, "a", "b", "c", "d",
                            plus(app(B, "a", "d"), app(B, "b", "c")),
                            app(B, "a", "c"), app(B, "b", "d")))
TIMES = abstract("pq", ("p", abstract("ab", ("q", app(JOIN, "a", "b")))))
SORT = abstract("p", ("p", abstract("ab", app(GAP, "a", "b", (K, app(PAIR, "a", "b")),
                                             (K, app(PAIR, "b", "a"))))))
BY_SIZE = abstract("pq", (SORT, app(TIMES, "p", "q")))
SWAP = abstract("p", ("p", abstract("ab", app(PAIR, "b", "a"))))
# A balanced pair of exponents passes control to the next orientation operator.
DECIDE = abstract("jlv", app(GAP, "j", "l", abstract("u", app("u", (K, I), "v")), (K, SWAP)))
STEP = abstract("p", ("p", abstract("ab", app(PAIR, (NEXT, "a"), plus("a", I, "b")))))
TRI = abstract("n", app("n", STEP, app(PAIR, ZERO, ZERO), ZERO))
TOTAL = abstract("p", ("p", abstract("ab", plus((TRI, "a"), (TRI, "b")))))


def encode(pair):
    return app(PAIR, *(numeral(i) for i in pair))


UNIT = (0, 0)
PICK = abstract("pjl", app("j", (TIMES, "p"),
                            app("l", (TIMES, (SWAP, "p")), encode(UNIT))))


def build():
    terms = dict(times=TIMES, swap=SWAP, pair=PAIR, total=TOTAL, tri=TRI)
    return {name: fmt(t).upper() for name, t in terms.items()}


def tri(i):
    return i*(i+1)//2


def total(pair):
    return sum(map(tri, pair))


def multiply(p, q):
    a, b = p
    c, d = q
    w = a*d+b*c
    r = a+c+a*c+w-b*d
    s = b+d+b*d+w-a*c
    if r < 0:
        return s, -r-1
    if s < 0:
        return -s-1, r
    return r, s


def canonical(x, y):
    assert (x+y) % 2
    while x <= abs(y):
        x, y = -y, x
    return (x+y-1)//2, (x-y-1)//2


def gaussian(p, q):
    a, b = p
    c, d = q
    x, y = a+b+1, a-b
    u, v = c+d+1, c-d
    return canonical(x*u-y*v, x*v+y*u)


def factor(n):
    assert n > 0 and n % 2
    fs = Counter()
    d = 3
    while d*d <= n:
        while n % d == 0:
            fs[d] += 1
            n //= d
        d += 2
    if n > 1:
        fs[n] += 1
    return fs


def split_prime(p):
    """A representative of one conjugate class above a prime p = 1 mod 4."""
    for z in range(2, p):
        r = pow(z, (p-1)//4, p)
        if r*r % p == p-1:
            break
    else:
        raise AssertionError(p)
    x, y, u, v = p, 0, r, 1
    while u or v:
        norm = u*u+v*v
        # Round both coordinates of (x+iy)/(u+iv) to the nearest integers.
        a = (x*u+y*v+norm//2)//norm
        b = (y*u-x*v+norm//2)//norm
        x, y, u, v = u, v, x-a*u+b*v, y-a*v-b*u
        assert u*u+v*v < norm
    assert x*x+y*y == p
    i, j = canonical(x, y)
    return max(i, j), min(i, j)


def words(fs):
    """One word per ordered witness. Reject an odd inert exponent before splitting."""
    if any(p % 4 == 3 and e % 2 for p, e in fs.items()):
        return
    choices = []
    for p, e in fs.items():
        if p % 4 == 3:
            choices.append([(((p-1)//2,)*2,)*(e//2)])
        else:
            a = split_prime(p)
            choices.append([((a,)*j + (a[::-1],)*(e-j)) for j in range(e+1)])
    for parts in product(*choices):
        yield sum(parts, ())


def fold(word):
    v = UNIT
    for t in word:
        v = multiply(v, t)
    return v


def realize(word):
    if not word:
        return encode(UNIT)
    t = encode(word[0])
    for pair in word[1:]:
        t = app(TIMES, t, encode(pair))
    return t


def decision(word, largest=False):
    """The host groups the word by split prime. SK chooses I or Swap."""
    counts = {}
    for a, b in word:
        if a != b:
            p = 4*total((a, b))+1
            counts.setdefault(p, [0, 0])[int(a < b)] += 1
    action = I
    for p in sorted(counts, reverse=not largest):
        j, l = counts[p]
        action = app(DECIDE, numeral(j), numeral(l), action)
    return action


def single(n):
    a = (isqrt(8*n+1)-1)//2
    return a if tri(a) == n else None


def shortest(n):
    """Return the positive indices, with the empty sum for zero."""
    if n == 0:
        return ()
    a = single(n)
    if a is not None:
        return (a,)
    # Try two terms first. For three, try a term with T(k) >= n/3.
    pair = next(words(factor(4*n+1)), None)
    if pair is not None:
        return fold(pair)
    k = (isqrt(8*n+1)-1)//2
    while 3*tri(k) >= n:
        pair = next(words(factor(4*(n-tri(k))+1)), None)
        if pair is not None:
            return (k, *fold(pair))
        k -= 1
    raise AssertionError(n)


def audit_numbers(limit):
    # Independent reference table, including both orders and zero padding.
    indices = range((isqrt(8*limit+1)+1)//2)
    table = [set() for _ in range(limit+1)]
    for pair in product(indices, repeat=2):
        n = total(pair)
        if n <= limit:
            table[n].add(pair)
    counts = Counter()
    for n, pairs in enumerate(table):
        fs = factor(4*n+1)
        found = [fold(w) for w in words(fs)]
        count = prod(e+1 if p % 4 == 1 else 1-e % 2 for p, e in fs.items())
        assert set(found) == pairs and len(found) == len(pairs) == count
        answer = shortest(n)
        assert all(i > 0 for i in answer) and sum(map(tri, answer)) == n
        length = 0 if not n else 1 if any(0 in pair for pair in pairs) else 2 if pairs else 3
        assert len(answer) == length
        counts[length] += 1
    print("Minimum lengths through", limit, sorted(counts.items()), "ordered pairs", sum(map(len, table)))


def audit_product():
    points = list(product(range(5), repeat=2))
    for p, q in product(points, repeat=2):
        r = multiply(p, q)
        assert r == gaussian(p, q) == multiply(q, p)
        assert 4*total(r)+1 == (4*total(p)+1)*(4*total(q)+1)
        choices = {tuple(sorted(multiply(p, t))) for t in (q, q[::-1])}
        assert len(choices) == 1 + int(p[0] != p[1] and q[0] != q[1])
        for t in points:
            assert multiply(r, t) == multiply(p, multiply(q, t))
    print("Products and triples", len(points)**2, len(points)**3)


@cache
def orient(pair, largest=False):
    """Choose an order from the first unbalanced split prime, without listing the fiber."""
    a, b = pair
    x, y = a+b+1, a-b
    h = gcd(x, y)
    x, y = x//h, y//h
    if not y:
        return pair
    fs = factor(x*x+y*y)
    assert all(p % 4 == 1 for p in fs)
    p = max(fs) if largest else min(fs)
    c, d = split_prime(p)
    u, v = c+d+1, c-d
    # Divide x+iy by u+iv, whose norm is p.
    keep = (x*u+y*v) % p == (y*u-x*v) % p == 0
    return pair if keep else pair[::-1]


def ordered_by_size(p, q):
    return tuple(sorted(multiply(p, q), reverse=True))


def audit_orientations():
    a, d = (1, 0), (2, 0)
    sorted_pairs = sorted(((i, j) for i in range(5) for j in range(i+1)), key=total)
    op = ordered_by_size
    bad = next((p, q, r) for p, q, r in product(sorted_pairs, repeat=3)
               if op(op(p, q), r) != op(p, op(q, r)))
    assert bad == (a, a, d)
    assert ordered_by_size(ordered_by_size(a, a), d) == (11, 5)
    assert ordered_by_size(a, ordered_by_size(a, d)) == (12, 2)
    assert multiply(multiply(a, a), d) == multiply(a, multiply(a, d)) == (8, 9)

    points = list(product(range(5), repeat=2))
    for largest in (False, True):
        def pick(p):
            return orient(p, largest)

        def selected(p, q):
            return multiply(pick(p), pick(q))

        assert selected(a, (3, 4)) == ((12, 2) if largest else (11, 5))
        for p, q in product(points, repeat=2):
            u = selected(p, q)
            assert u == pick(u) == selected(p[::-1], q) == selected(p, q[::-1])
            for t in points:
                assert selected(u, t) == selected(p, selected(q, t))
    # X times b flipped Y factors. Every nontrivial split would need a
    # nonempty pure flipped Y factor, excluded by the smaller-prime rule.
    for b in range(9):
        word = (a,) + (d[::-1],)*b
        assert orient(fold(word)) == fold(word)
        for i in range(1, len(word)):
            assert orient(fold(word[i:])) != fold(word[i:])
    print("Two prime priorities, associative triples checked", 2*len(points)**3)


def audit_sk():
    count = peak = 0

    def check(t, v):
        nonlocal count, peak
        x, steps = run_number(t)
        assert x == v, (x, v)
        count += 1
        peak = max(peak, steps)

    def read(t, pair):
        for selector, v in zip((K, ZERO), pair):
            check((t, selector), v)

    a, d = encode((1, 0)), encode((2, 0))
    for op, left, right in [(TIMES, (8, 9), (8, 9)), (BY_SIZE, (11, 5), (12, 2))]:
        read(app(op, app(op, a, a), d), left)
        read(app(op, a, app(op, a, d)), right)

    for n in range(16):
        check((TRI, numeral(n)), tri(n))
    for i, j in product(range(6), repeat=2):
        # Even codes for nonnegative differences, odd codes for negative.
        double = B, numeral(2)
        flag = app(B, NEXT, double)
        check(app(GAP, numeral(i), numeral(j), double, flag),
              2*(i-j) if i >= j else 2*(j-i)-1)

    points = list(product(range(3), repeat=2))
    for p, q in product(points, repeat=2):
        t = app(TIMES, encode(p), encode(q))
        read(t, gaussian(p, q))
        check((TOTAL, t), total(gaussian(p, q)))
    for n in range(42):
        for w in words(factor(4*n+1)):
            pair = fold(w)
            read(realize(w), pair)
            for largest in (False, True):
                # Compare with direct Gaussian division of the output.
                action = decision(w, largest)
                read((action, encode(pair)), orient(pair, largest))
    for largest in (False, True):
        w = ((1, 0), (0, 2))
        op = decision(w, largest)
        read(app(TIMES, a, (op, realize(w))), (12, 2) if largest else (11, 5))
    for j, l, u, v in product(range(3), repeat=4):
        action = app(DECIDE, numeral(j), numeral(l), app(DECIDE, numeral(u), numeral(v), I))
        read((action, a), (1, 0) if (j, u) >= (l, v) else (0, 1))
    for d in range(5):
        seen = set()
        for j in range(d+1):
            p = fold(((1, 0),)*j + ((0, 1),)*(d-j))
            t = app(PICK, encode((1, 0)), numeral(j), numeral(d-j))
            read(t, p)
            seen.add(p)
        assert len(seen) == d+1 and all(4*total(p)+1 == 5**d for p in seen)
    print("SK readings and peak contractions", count, peak)


if __name__ == "__main__":
    audit_product()
    audit_numbers(10000)
    audit_orientations()
    audit_sk()
