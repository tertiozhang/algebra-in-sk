"""Reconstruct finite integer rulers from their unordered distances and end readings."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb

from analyze import fmt
from clock_bit import abstract
from forward_steps import AT, TAIL, ZEROS
from natural_numbers import I, K, NEXT, PLUS, app, numeral
from number_steps import ZERO
from partitions import number, reduce_both
from rational_paths import PAIR


# A ruler supplies a Boolean at each position, then zeros beyond its last mark.
zip_step = abstract("gruh", app("h", app("r", K, ("u", K), ZERO),
                                app("g", "g", (TAIL, "r"), (TAIL, "u"))))
MEET = zip_step, zip_step
OVERLAP = abstract("dr", app(MEET, "r", app("d", TAIL, "r")))
count_step = abstract("fr", app("r", K, NEXT, I, ("f", (TAIL, "r"))))
COUNT = abstract("n", app("n", count_step, (K, ZERO)))
bit = abstract("nr", app(AT, "n", "r", I, ZERO))
ENDS = abstract("ijr", app(PLUS, app(bit, "i", "r"), app(bit, "j", "r")))


def encode(marks):
    ruler = ZEROS, ZEROS
    for i in reversed(range(max(marks)+1)):
        ruler = app(PAIR, K if i in marks else ZERO, ruler)
    return ruler


def read(term):
    out, steps = reduce_both(app(term, "f", "x"))
    return number(out), steps


# Published examples are checked against the independent width-ordered catalogue.
EXAMPLES = [
    [(0, 1, 2, 6, 8, 11), (0, 1, 6, 7, 9, 11)],
    [(0, 1, 4, 10, 12, 17), (0, 1, 8, 11, 13, 17)],
]


def build():
    terms = dict(meet=MEET, overlap=OVERLAP, count=COUNT, ends=ENDS,
                 pair=PAIR, blank=(ZEROS, ZEROS))
    return dict(terms={name: fmt(term).upper() for name, term in terms.items()}, examples=EXAMPLES)


def distances(marks):
    return tuple(sorted(b-a for a, b in combinations(marks, 2)))


def canonical(marks):
    ordered = tuple(sorted(marks))
    return min(ordered, tuple(ordered[-1]-x for x in reversed(ordered)))


def reconstruct(bag):
    """Input is a sorted positive distance multiset of a nonempty set."""
    if not bag:
        return {(0,)}
    span = bag[-1]
    remaining = Counter(bag[:-1])
    answers = set()

    def place(marks, left):
        if not left:
            answers.add(canonical(marks))
            return
        largest = max(left)
        for point in sorted({largest, span-largest} - marks):
            required = Counter(abs(point-x) for x in marks)
            if all(left[d] >= qty for d, qty in required.items()):
                place(marks | {point}, left-required)

    place({0, span}, remaining)
    return answers


def small_ruler(bag, n):
    """At most five distinct marks, with a promised realizable distance bag."""
    if n == 1:
        return (0,)
    width = bag[-1]
    if n == 2:
        return (0, width)
    right = bag[-2]
    if n == 3:
        return canonical([0, right, width])

    # Choose the reflection in which the second-largest distance is the
    # coordinate of the rightmost interior mark. The distance sum gives its mate.
    inner_width, remainder = divmod(sum(bag)-(n-1)*width, n-3)
    assert remainder == 0
    left = right-inner_width
    anchors = [0, left, right, width]
    if n == 4:
        return canonical(anchors)

    extra = Counter(bag)-Counter(distances(anchors))
    far = max(extra)
    observed = sum(q*d*d for d,q in extra.items())
    for middle in (far, width-far):
        if left < middle < right and sum((middle-x)**2 for x in anchors) == observed:
            return canonical([*anchors, middle])
    raise AssertionError("No matching middle on a promised five-mark ruler")


def end_readings(marks):
    span = marks[-1]
    return tuple(int(i in marks) + int(span-i in marks) for i in range(1, span//2+1))


def recover(bag, ends, n):
    """Invert a promised pair histogram and the unlabelled mirror-pair counts."""
    if not bag:
        assert n == 1 and not ends
        return (0,)
    width = bag[-1]
    sums = [2] + [0]*(width-1) + [2]
    for i, value in enumerate(ends, 1):
        sums[i] = sums[width-i] = value
    # (P-P*)² = (P+P*)² - 4PP*. Keep every coefficient, including zeros.
    square = [0]*(2*width+1)
    for i, a in enumerate(sums):
        for j, b in enumerate(sums):
            square[i+j] += a*b
    square[width] -= 4*n
    for d in bag:
        square[width-d] -= 4
        square[width+d] -= 4
    diff = [0]*(width+1)
    if any(square):
        first = next(i for i, x in enumerate(square) if x)
        assert first % 2 == 0 and square[first] == 1
        m = first//2
        diff[m] = 1
        for k in range(m+1, width+1):
            known = sum(diff[i]*diff[m+k-i] for i in range(m+1, k))
            diff[k], rem = divmod(square[m+k]-known, 2)
            assert rem == 0 and abs(diff[k]) <= 1
    twice_marks = [a+b for a, b in zip(sums, diff)]
    assert all(x in (0, 2) for x in twice_marks)
    return canonical([i for i, x in enumerate(twice_marks) if x])


def check_moments():
    """Newton sums as sparse polynomials in the centered e2, e3, e4 and e5."""
    for n in range(2, 6):
        powers = [{(): n}]
        for k in range(1, 11):
            p = Counter()
            for j in range(2, min(k, n)+1):
                previous = powers[k-j] if j < k else {(): k}
                for monomial, c in previous.items():
                    p[tuple(sorted((*monomial, j)))] += (-1)**(j-1)*c
            powers.append(p)
        coefficients = {}
        for k in (2, 4, 6, 8, 10):
            twice = Counter()
            for j in range(k+1):
                factor = (-1)**j * comb(k,j)
                for a, ca in powers[j].items():
                    for b, cb in powers[k-j].items():
                        twice[tuple(sorted(a+b))] += factor*ca*cb
            assert all(c % 2 == 0 for c in twice.values())
            coefficients[k] = {key: c//2 for key, c in twice.items() if c}
        entries = [(2,(2,),-2*n), (4,(4,),-4*n), (6,(3,3),3*n-90),
                   (8,(3,5),8*n-840), (10,(5,5),5*n-3150)]
        for k, monomial, expected in entries:
            assert coefficients[k].get(monomial, 0) == (expected if max(monomial)<=n else 0)


def finite_catalog():
    """All cardinalities through span 11, plus six-mark rulers through span 17."""
    first_ambiguous = first_distinct = None
    reports = []
    for span in range(1, 18):
        groups = defaultdict(set)
        counts = range(2, span+2) if span <= 11 else (6,)
        for n in counts:
            for inside in combinations(range(1, span), n-2):
                marks = (0, *inside, span)
                if canonical(marks) == marks:
                    groups[distances(marks)].add(marks)
        for bag, rulers in groups.items():
            for ruler in rulers:
                assert recover(bag, end_readings(ruler), len(ruler)) == ruler
                if len(ruler) <= 5:
                    assert small_ruler(bag, len(ruler)) == ruler
            assert reconstruct(bag) == rulers
            if len(rulers) < 2:
                continue
            if len(bag) == 15:
                if first_ambiguous is None:
                    first_ambiguous = (span, bag, sorted(rulers))
                if first_distinct is None and len(set(bag)) == 15:
                    first_distinct = (span, bag, sorted(rulers))
        reports.append((span, len(groups), sum(len(rulers)>1 for rulers in groups.values())))
    assert all(count == 0 for _, _, count in reports[:10])
    assert first_ambiguous[0] == 11 and first_distinct[0] == 17
    print("distance tables and ambiguous tables by span:", reports)
    return first_ambiguous, first_distinct


def audit_sk(examples):
    costs = []
    for width, bag, rulers in examples:
        counts = Counter(bag)
        for ruler in rulers:
            r = encode(ruler)
            count = COUNT, numeral(width+1)
            for d in range(width+2):
                mask = app(OVERLAP, numeral(d), r)
                expected = counts[d] if d else len(ruler)
                value, steps = read((count, mask))
                assert value == expected
                costs.append(steps)
            for i, expected in enumerate(end_readings(ruler), 1):
                value, steps = read(app(ENDS, numeral(i), numeral(width-i), r))
                assert value == expected
                costs.append(steps)
            mask = app(OVERLAP, I, r)
            value, steps = read((count, app(OVERLAP, I, mask)))
            assert value == sum(x+1 in ruler and x+2 in ruler for x in ruler)
            costs.append(steps)
    print("two-reducer observations:", len(costs), "maximum steps:", max(costs))


if __name__ == "__main__":
    check_moments()
    assert recover((), (), 1) == (0,)
    found = finite_catalog()
    assert [rulers for _, _, rulers in found] == EXAMPLES
    audit_sk(found)
