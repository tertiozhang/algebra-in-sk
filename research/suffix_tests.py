"""Decimal multiples made of zeros and ones. See suffix_tests.md for proofs."""
from collections import deque
from functools import lru_cache
from itertools import combinations

from analyze import fmt
from clock_bit import abstract, leaves
from natural_numbers import B, I, K, S, app, numeral
from observable_states import selector
from paradox import T, F
from partitions import number
from sk_engine import reduce_both


EXAMPLES = (7, 64, 12, 28, 384)


def split(n):
    """n = 2^a 5^b m, h = max(a,b)."""
    if n < 1:
        raise ValueError("positive divisor required")
    h = 0
    for p in (2, 5):
        v = 0
        while n % p == 0:
            v += 1
            n //= p
        h = max(h, v)
    return n, h


def machine(m, h):
    # States 0..h record capped trailing zeros when the residue mod m is
    # zero. State h+r records a nonzero residue r, ignoring trailing zeros.
    def advance(i, d):
        if i <= h and not d:
            return min(i+1, h)
        r = (10*max(i-h, 0) + d) % m
        return h+r if r else 0
    return [(advance(i, 0), advance(i, 1)) for i in range(m+h)]


def prefixes(edges, first):
    """BFS with one parent per reachable state. Require the leading one."""
    parents = {first: (None, "1")}
    queue = deque([first])
    while queue:
        i = queue.popleft()
        for d, j in enumerate(edges[i]):
            if j not in parents:
                parents[j] = i, str(d)
                queue.append(j)
    return parents


def word(parents, i):
    digits = []
    while i is not None:
        i, d = parents[i]
        digits.append(d)
    return "".join(reversed(digits))


def least(n):
    m, h = split(n)
    edges = machine(m, 0)
    return word(prefixes(edges, edges[0][1]), 0) + "0"*h


def tests(edges, goal):
    """All distinct yes sets. Prepending a digit takes an inverse image."""
    answers = {1 << goal: ""}
    queue = deque(answers)
    while queue:
        mask = queue.popleft()
        for d in (0, 1):
            before = sum(1 << i for i, row in enumerate(edges) if (mask >> row[d]) & 1)
            if before not in answers:
                answers[before] = str(d) + answers[mask]
                queue.append(before)
    return answers


def depth(m, h):
    # ceil(log2(z + 2^(q-1))) for q=m-1 singletons and z=h+1 chain states.
    return (h + (1 << (m-2) if m > 1 else 0)).bit_length()


def optimal(masks):
    """Minimax from the actual yes sets, independent of the depth formula."""
    @lru_cache(None)
    def solve(pool):
        if pool.bit_count() <= 1:
            return 0, None
        return min((1 + max(solve(yes)[0], solve(pool ^ yes)[0]), mask)
                   for mask in masks if (yes := pool & mask) and yes != pool)
    return solve


def fixed(size, masks):
    def separates(subset):
        return len({tuple((mask >> i) & 1 for mask in subset) for i in range(size)}) == size
    return next(k for k in range(size) if any(map(separates, combinations(masks, k))))


def refine(edges, reachable):
    """Independent DFA minimization on reachable residues modulo the full n."""
    label = {i: int(i == 0) for i in reachable}
    while True:
        ids = {}
        after = {i: ids.setdefault((label[i], label[edges[i][0]], label[edges[i][1]]), len(ids))
                 for i in reachable}
        if after == label:
            return label
        label = after


def audit():
    small = 0
    for n in range(1, 513):
        m, h = split(n)
        edges = machine(m, h)
        size = len(edges)
        reps = prefixes(edges, edges[h][1])
        assert len(reps) == size
        raw = [(10*r % n, (10*r+1) % n) for r in range(n)]
        full = prefixes(raw, 1 % n)
        labels = refine(raw, full)
        assert len(set(labels.values())) == size
        # Check the entire quotient map, not just the number of classes.
        image = {}
        for r, (parent, d) in full.items():
            image[r] = edges[h if parent is None else image[parent]][int(d)]
        assert len(set(zip(labels.values(), image.values()))) == len(set(image.values())) == size
        assert all(edges[i] == tuple(image[x] for x in raw[r]) for r, i in image.items())
        ans = least(n)
        assert word(full, 0) == word(reps, h) == ans and len(ans) <= size
        if size <= 12:
            masks = tests(edges, h)
            assert set(masks) == (({0} if h else set()) | {1 << i for i in range(h+1, size)} |
                                  {((1 << (h+1))-1) ^ ((1 << j)-1) for j in range(h+1)})
            assert fixed(size, masks) == size-1
            assert optimal(masks)((1 << size)-1)[0] == depth(m, h)
            small += 1
    print("Full remainders and shortest words", 512, "exhaustive probe checks", small)


def terms(edges, h):
    """The current state selects its successor, or the answer to a test."""
    size = len(edges)
    states = [selector(size, i) for i in range(size)]

    def dispatch(values):
        return abstract("q", app("q", *values))

    steps = [dispatch(states[row[d]] for row in edges) for d in (0, 1)]
    hit = dispatch(T if i == h else F for i in range(size))
    return states, steps, hit


def action(digits, steps):
    w = I
    for d in digits:
        w = app(B, steps[int(d)], w)
    return w


def experiment(n):
    m, h = split(n)
    edges = machine(m, h)
    size = len(edges)
    reps = prefixes(edges, edges[h][1])
    words = [word(reps, i) for i in range(size)]
    masks = tests(edges, h)
    states, steps, hit = terms(edges, h)
    return h, edges, words, masks, states, steps, hit


def build():
    def sk(t):
        return fmt(t).upper()
    rows = {}
    for n in EXAMPLES:
        h, edges, words, masks, states, steps, hit = experiment(n)
        rows[str(n)] = dict(start=sk(states[h]), steps=list(map(sk, steps)), hit=sk(hit),
                            words=words, suffixes=list(masks.values()))
    return dict(identity=sk(I), compose=sk(B), examples=rows)


def audit_sk(n):
    h, edges, words, masks, states, steps, hit = experiment(n)
    size = len(states)
    count = peak = 0

    def run(t):
        nonlocal count, peak
        result, cost = reduce_both(t, 500000)
        count += 1
        peak = max(peak, cost)
        return result

    labels = [f"v{i}" for i in range(size)]
    for i, q in enumerate(states):
        for d in (0, 1):
            assert run(app(steps[d], q, *labels)) == labels[edges[i][d]]
    inputs = [(action(w, steps), states[h]) for w in words]
    probes = {mask: app(B, hit, action(w, steps)) for mask, w in masks.items()}
    for i, q in enumerate(inputs):
        assert run(app(q, *labels)) == labels[i]
        for mask, p in probes.items():
            assert run(app(p, q, "y", "n")) == ("y" if (mask >> i) & 1 else "n")

    # Compile a minimax tree to SK. Only the suffix predicates inspect q.
    solve = optimal(masks)

    def tree(pool):
        _, mask = solve(pool)
        if mask is None:
            return K, numeral(pool.bit_length()-1)
        yes = pool & mask
        return app(S, app(S, probes[mask], tree(yes)), tree(pool ^ yes))

    all_states = (1 << size)-1
    identify = tree(all_states)
    for i, q in enumerate(inputs):
        assert number(run(app(identify, q, "f", "x"))) == i
    print(n, "least", words[h], "states", size, "depth", solve(all_states)[0],
          "leaves", [leaves(t) for t in (*steps, hit, identify)], "checks", count, "peak", peak)


if __name__ == "__main__":
    audit()
    for n in EXAMPLES:
        audit_sk(n)
