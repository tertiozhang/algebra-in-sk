"""Least multiplicative memory for a specified two-prime successor period."""
from itertools import combinations_with_replacement, product
from math import comb

from clock_bit import abstract, leaves
from natural_numbers import I, K, app
from number_remainder import wrap
from prime_successor import images, period
from sk_engine import reduce_both


def staircase(a, b):
    """Return row widths, oriented with the larger cutoff on the horizontal axis."""
    if not a >= b >= 1:
        raise ValueError("expected a >= b >= 1")
    d = (a + b - 1) // b
    if (b - 1) * d < a:
        return tuple(a - j*d for j in range(b))
    return (a,) + (1,) * (b-1)


def boundary(h):
    """The width of each row equals the number of X's to the right of its Y."""
    return "".join("Y" + "X" * (u-v) for u, v in zip(h, h[1:] + (0,)))


def factors(w):
    return {w[i:j+1] for i, start in enumerate(w) if start == "Y"
            for j in range(i+1, len(w)) if w[j] == "X"}


def machine(h):
    """Empty diagram is absorbing. Name other states by future row widths."""
    terms = [h]
    codes = {h: 0}
    rows = {2: [], 3: []}
    for q in terms:
        for p, r in ((2, tuple(x-1 for x in q if x > 1)), (3, q[1:])):
            if r not in codes:
                codes[r] = len(terms)
                terms.append(r)
            rows[p].append(codes[r])
    return terms, rows


def audit_words(limit):
    count = 0
    for n in range(2, limit+1):
        for b in range(1, n//2+1):
            a = n-b
            lengths = []
            for rest in combinations_with_replacement(range(1, a+1), b-1):
                h = (a,) + rest[::-1]
                w = boundary(h)
                assert len(w) == n and w.count("X") == a
                size = 1 + len(factors(w))
                assert size == len(machine(h)[0])
                lengths.append(size)
            assert len(lengths) == comb(n-2, b-1)
            count += len(lengths)
            d = (a+b-1)//b
            target = a+1 if (b-1)*d < a else a+b-1
            assert min(lengths) == len(machine(staircase(a, b))[0]) == target
    return count


def compile_row(outputs):
    """q = K^i I takes slot i and ignores all other arguments."""
    slots = [wrap(len(outputs)-1-i, out) for i, out in enumerate(outputs)]
    return abstract("q", app("q", *slots))


def replay(terms, rows):
    size = len(terms)
    codes = [wrap(i, I) for i in range(size)]
    labels = [I if q else K for q in terms]
    programs = [compile_row([codes[i] for i in row]) for row in rows.values()]
    programs.append(compile_row(labels))
    for i, q in enumerate(codes):
        for op, row in zip(programs, rows.values()):
            assert reduce_both((op, q))[0] == codes[row[i]]
        assert reduce_both((programs[-1], q))[0] == labels[i]
    return tuple(map(leaves, programs))


def audit_sk():
    edges = 0
    for a in range(1, 11):
        for b in range(1, a+1):
            terms, rows = machine(staircase(a, b))
            reached, chain = images(rows)
            assert len(terms) == len(reached)
            assert period(rows, chain, [not q for q in terms]) == 2**a * 3**b
            sizes = replay(terms, rows)
            edges += len(terms)*3
            if (a, b) in ((4, 3), (6, 5), (9, 5)):
                print((a, b), "states", len(terms), "SK leaves", sizes)
    return edges


def boolean_min(a, b):
    """All binary outputs on the capped rectangle, without assuming monotonicity."""
    cells = list(product(range(a+1), range(b+1)))
    offsets = [[min(a, i+x)*(b+1) + min(b, j+y) for x, y in cells]
               for i, j in cells]
    best = len(cells)
    for bits in product((0, 1), repeat=len(cells)):
        # Both last pairs of parallel faces must differ somewhere.
        if bits[-b-1:] == bits[-2*(b+1):-b-1] or bits[b::b+1] == bits[b-1::b+1]:
            continue
        residuals = set()
        for row in offsets:
            residuals.add(bytes(bits[k] for k in row))
            if len(residuals) >= best:
                break
        best = min(best, len(residuals))
    return best


if __name__ == "__main__":
    print("Boundary words", audit_words(14))
    print("SK transitions and labels", audit_sk())
    tests = 0
    for a in range(1, 8):
        for b in range(1, a+1):
            cells = (a+1)*(b+1)
            if cells <= 16:
                assert boolean_min(a, b) == len(machine(staircase(a, b))[0])
                tests += 2**cells
    print("Boolean tables", tests)
