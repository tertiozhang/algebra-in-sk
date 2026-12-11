"""Colex ranks, minimum shadows and the inverse face budget on labelled finite sets."""
from itertools import combinations
from math import comb

from analyze import fmt
from circle_order import LE
from clock_bit import abstract
from consecutive_runs import PAIR
from divisor_levels import SUB
from factorial_marks import vector
from forward_steps import AT, RIGHT
from natural_numbers import I, K, NEXT, PLUS, app, numeral
from number_choice import V6, choose
from number_steps import P, ZERO
from partitions import CONS, FOLD, NIL, convert, number, reduce_both
from pascal import PASCAL


# SK lists are in DECREASING order; host-facing sets below are increasing tuples.
BIN = abstract("xj", app(AT, "j", (PASCAL, "x")))
DIGIT = abstract("fxtj", app(PLUS, app("f", "x", "j"), ("t", (P, "j"))))
MEASURE = abstract("fjv", app(FOLD, (DIGIT, "f"), (K, ZERO), "v", "j"))
RANK = MEASURE, BIN
UP = abstract("dxj", app(BIN, "x", app(PLUS, "j", "d")))
lowered = app(BIN, "x", app(SUB, "j", "d"))
DOWN = abstract("dxj", app(LE, "j", "x", app(LE, "d", "j", lowered, ZERO), ZERO))
MEX_STEP = abstract("xt", choose(V6, "x", "t", "t", (NEXT, "t"), "t"))
MEX = app(FOLD, MEX_STEP, ZERO)
GAIN = abstract("dv", app(BIN, (MEX, "v"), "d"))

PUSH = abstract("p", ("p", abstract("xt", app(PAIR, (NEXT, "x"), app(CONS, "x", "t")))))
DECK = abstract("n", app("n", PUSH, app(PAIR, ZERO, NIL), RIGHT))
# The argument b is the size of the block that omits the current greatest label.
omit = app("f", "j", "r")
take = app(CONS, "x", app("f", (P, "j"), app(SUB, "r", "b")))
BRANCH = abstract("xfbjr", app(LE, "b", "r", take, omit))
CUT = abstract("xfjr", app(BRANCH, "x", "f", app(BIN, "x", "j"), "j", "r"))
END = K, (K, NIL)
DECODE = abstract("n", app(FOLD, CUT, END, (DECK, "n")))


def rank(xs):
    return sum(comb(x, i) for i, x in enumerate(xs, 1))


def unrank(k, r):
    if k < 1 or r < 0:
        raise ValueError("Expected positive arity and a nonnegative rank")
    upper = k
    while comb(upper, k) <= r:
        upper *= 2
    selected = []
    for j in range(k, 0, -1):
        lo, hi = j-1, upper
        while hi-lo > 1:
            middle = (lo+hi)//2
            if comb(middle, j) <= r:
                lo = middle
            else:
                hi = middle
        selected.append(lo)
        r -= comb(lo, j)
        upper = lo
    assert not r
    return tuple(reversed(selected))


def minimum(k, q, m):
    d = k-q
    return sum(comb(x, j-d) for j,x in enumerate(unrank(k,m), 1) if x >= j >= d)


def capacity(k, q, budget):
    return sum(comb(x, j+k-q) for j,x in enumerate(unrank(q,budget), 1))


def first_parent(face, k):
    result = set(face)
    x = 0
    while len(result) < k:
        result.add(x)
        x += 1
    return tuple(sorted(result))


def audit():
    prefixes = budgets = families = 0
    for n in range(1, 10):
        for k in range(1, n+1):
            sets = sorted(combinations(range(n), k), key=lambda xs: xs[::-1])
            for m,xs in enumerate(sets):
                assert rank(xs) == m and unrank(k,m) == xs
            for q in range(k):
                seen = set()
                reachable_maxima = 0
                for m,xs in enumerate(sets):
                    assert len(seen) == minimum(k,q,m)
                    start = next(i for i in range(k+1) if i not in xs)
                    new = set(combinations(xs,q))-seen
                    assert new == {face for face in combinations(xs,q) if first_parent(face,k)==xs}
                    assert len(new) == comb(start,k-q)
                    if q and new:
                        assert capacity(k,q,len(seen)) == m
                        assert capacity(k,q,len(seen)+len(new)-1) == m
                        reachable_maxima += 1
                    seen.update(new)
                    prefixes += 1
                assert len(seen) == minimum(k,q,len(sets))
                if q == 0:
                    continue
                assert reachable_maxima == comb(n-(k-q),q)
                for s in range(comb(n,q)+1):
                    m = capacity(k,q,s)
                    assert m == rank(first_parent(unrank(q,s),k))
                    assert minimum(k,q,m) <= s < minimum(k,q,m+1)
                    budgets += 1
    # Enumerate arbitrary families, without sorting them in colex order or using its theorem.
    for n in range(2,7):
        for k in range(2,n+1):
            sets = list(combinations(range(n),k))
            for q in range(1,k):
                labels = {b:i for i,b in enumerate(combinations(range(n),q))}
                masks = [sum(1<<labels[b] for b in combinations(a,q)) for a in sets]
                best = [len(labels)+1]*(len(sets)+1)
                def visit(pos, size, union):
                    if pos == len(sets):
                        best[size] = min(best[size], union.bit_count())
                        return
                    visit(pos+1, size, union)
                    visit(pos+1, size+1, union|masks[pos])
                visit(0,0,0)
                assert best == [minimum(k,q,m) for m in range(len(sets)+1)]
                families += 2**len(sets)
    print("Prefix insertions / inverse budgets / family and layer checks:", prefixes, budgets, families)


def list_term(xs):
    return vector([numeral(x) for x in reversed(xs)])


def audit_compressions():
    moves = 0
    exceptions = []
    for n in range(3, 6):
        for k in range(2,n):
            ordered = sorted(combinations(range(n),k), key=lambda xs: xs[::-1])
            sections = [[tuple(i for i,xs in enumerate(ordered) if (v in xs)==b)
                         for b in (False,True)] for v in range(n)]
            layers = []
            for q in range(1,k):
                labels = {b:i for i,b in enumerate(combinations(range(n),q))}
                layers.append([sum(1<<labels[b] for b in combinations(a,q)) for a in ordered])
            scores = []
            for mask in range(1<<len(ordered)):
                scores.append(tuple(shadow_bits(mask, layer).bit_count() for layer in layers))
            for mask, original in enumerate(scores):
                fixed = True
                for halves in sections:
                    compressed = 0
                    for half in halves:
                        size = sum((mask>>i)&1 for i in half)
                        compressed |= sum(1<<i for i in half[:size])
                    assert all(a<=b for a,b in zip(scores[compressed],original))
                    if compressed != mask:
                        assert compressed < mask
                        fixed = False
                    moves += 1
                if fixed and mask != (1<<mask.bit_count())-1:
                    exceptions.append((n,k,tuple(xs for i,xs in enumerate(ordered) if mask>>i&1)))
    assert exceptions == [(4,2,((0,1),(0,2),(0,3)))]
    print("Coordinate compressions / fixed non-prefix families through five labels:",moves,exceptions)


def shadow_bits(mask, layer):
    union = 0
    while mask:
        bit = mask & -mask
        union |= layer[bit.bit_length()-1]
        mask ^= bit
    return union


def audit_sk():
    costs = []
    def read(term, expected):
        got, steps = reduce_both(app(term,"f","x"))
        assert number(got) == expected
        costs.append(steps)
    for k in range(1,5):
        for xs in combinations(range(5),k):
            v = list_term(xs)
            read(app(RANK,numeral(k),v), rank(xs))
            for d in range(1,k+1):
                read(app(MEASURE,(DOWN,numeral(d)),numeral(k),v),minimum(k,k-d,rank(xs)))
                h = next(i for i in range(k+1) if i not in xs)
                read(app(GAIN,numeral(d),v),comb(h,d))
            read(app(MEASURE,(UP,I),numeral(k),v),capacity(k+1,k,rank(xs)))
    for n in range(1,5):
        for k in range(1,n+1):
            for r in range(comb(n,k)):
                call = app(DECODE,numeral(n),numeral(k),numeral(r))
                xs, steps = convert(call)
                assert xs == unrank(k,r)[::-1]
                costs.append(steps)
    # Apply the reader to an unevaluated decoder; no list crosses into the host here.
    for n,k,r,d,want,gap in [(4,3,3,1,6,0), (5,3,4,1,6,2), (5,3,4,2,4,1)]:
        call = app(DECODE,numeral(n),numeral(k),numeral(r))
        read(app(MEASURE,(DOWN,numeral(d)),numeral(k),call),want)
        read(app(GAIN,numeral(d),call),gap)
    call = app(DECODE,numeral(5),numeral(2),numeral(7))
    read(app(MEASURE,(UP,I),numeral(2),call),4)
    print("Two-reducer readings / peak steps:",len(costs),max(costs))


def build():
    terms = dict(rank=RANK, measure=MEASURE, down=DOWN, up=UP, gain=GAIN, decode=DECODE)
    return {key:fmt(term).upper() for key,term in terms.items()}


if __name__ == "__main__":
    audit()
    audit_compressions()
    audit_sk()
