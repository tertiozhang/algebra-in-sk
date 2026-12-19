"""Which pairs of independently chosen tree directions can survive a graft?"""
from collections import Counter
from functools import lru_cache
from itertools import product

from analyze import fmt
from clock_bit import abstract
from natural_numbers import app
from sk_engine import reduce_both
from tree_states import GRAFT, TAGS, TABLE

# Bit 3*i+j stands for row i, column j. The fourth direction is implicit zero.
ALL = 511
ROWS = (7, 56, 448)
COLS = (73, 146, 292)
DIAGS = tuple(sum(1 << (3*i+(k-i) % 3) for i in range(3)) for k in range(3))
SEEDS = [((ALL, 0, 0), 0, "."), (ROWS, 1, "x"), (COLS, 2, "y")]


def classify(mask):
    if any(mask & line == 0 for line in ROWS+COLS):
        return "missing"
    if not any((d & mask).bit_count() <= 1 for d in DIAGS):
        return "collision"
    if (any(mask & r == r for r in ROWS) and any(mask & c == c for c in COLS)
            and mask.bit_count() != 7):
        return "cross"
    return "allowed"


def graft(u, v):
    a, b, c = u
    e, f, d = v  # R sends A to B, B to C, C to A.
    return a & d, (a & e) | (b & (d | e)), (a & f) | (c & (d | f))


@lru_cache(None)
def synthesize(mask, *, keep_left=False):
    """Filter by required nonzero entries. No imposed depth or leaf limit."""
    levels = [[], SEEDS]
    seen = {(v, t) for v, t, _ in SEEDS}
    # Once every pair of known levels has been joined, nothing can be added.
    largest = 1
    n = 2
    while n <= 2*largest:
        new = []
        for i in range(1, n):
            for (a, s, x), (b, t, y) in product(levels[i], levels[n-i]):
                v = graft(a, b)
                hits = sum(v)
                if hits & mask != mask or (v, s | t) in seen:
                    continue
                if (hits == mask and s | t == 3
                        and (not keep_left or v == tuple(mask & r for r in ROWS))):
                    return "*"+x+y
                seen.add((v, s | t))
                new.append((v, s | t, "*"+x+y))
        levels.append(new)
        if new:
            largest = n
        n += 1
    return None


FORK = abstract("uvxy", app(GRAFT, app("u", "x", "y"), app("v", "x", "y")))
LEAVES = {"x": "k", "y": ("k", (("s", "k"), "k")), ".": ("k", ("k", TAGS[0]))}
TEST = abstract("tuv", app("t", *(["u"]*6), "v"))


def compile_sk(code):
    stack = []
    for ch in reversed(code):
        if ch == "*":
            stack.append(app(FORK, stack.pop(), stack.pop()))
        else:
            stack.append(LEAVES[ch])
    assert len(stack) == 1
    return stack[0]


def terms():
    return dict(fork=fmt(FORK).upper(), test=fmt(TEST).upper(),
                programs=[synthesize(mask) for mask in range(512)])


def verify():
    for i, j in product(range(7), repeat=2):
        a, b = (tuple(int(v % 3 == k and v != 6) for k in range(3)) for v in (i, j))
        v = TABLE[i][j]
        assert graft(a, b) == tuple(int(v % 3 == k and v != 6) for k in range(3))

    counts, costs = Counter(), Counter()
    peak = calls = 0
    for mask in range(512):
        code = synthesize(mask)
        kind = classify(mask)
        assert (code is None) == (kind in ("collision", "cross"))
        counts[kind] += 1
        if code is None:
            continue
        assert "x" in code and "y" in code
        costs[(len(code)+1)//2] += 1
        program = compile_sk(code)
        for i, j in product(range(7), repeat=2):
            term = app(TEST, app(program, TAGS[i], TAGS[j]), "hit", "miss")
            expected = i < 6 and j < 6 and mask >> (3*(i % 3)+j % 3) & 1
            result, steps = reduce_both(term, 50000)
            assert result == ("hit" if expected else "miss")
            calls += 1
            peak = max(peak, steps)
    assert sum(costs.values()) == 427 and max(costs) == 12
    print("relations", counts)
    print("minimum leaves", sorted(costs.items()))
    print("SK replays", calls, "peak steps", peak)


if __name__ == "__main__":
    verify()
