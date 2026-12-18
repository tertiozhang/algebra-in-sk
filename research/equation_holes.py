"""Joint refinement of finite SK domains. Holes represent closed subtrees."""
from collections import Counter, defaultdict
from functools import lru_cache
from heapq import heappop, heappush
from math import prod

from equation_terms import Free, Hole, show
from paradox import S, K


class Domain:
    """Bit i always refers to the same *whole* operator, including its siblings."""

    def __init__(self, name, terms):
        self.root = Hole(name)
        self.terms = terms
        self.full = (1 << len(terms)) - 1
        self.tags = defaultdict(lambda: [0, 0])

        def index(t, path, bit):
            if isinstance(t, tuple):
                index(t[0], path.left(), bit)
                index(t[1], path.right(), bit)
            else:
                self.tags[path][t == K] |= bit
        for i,t in enumerate(terms):
            index(t, self.root, 1 << i)

    def pattern(self, mask):
        """Keep exactly the application nodes and atoms common to this group."""
        if mask.bit_count() == 1:
            return self.terms[mask.bit_length()-1]

        def visit(h):
            s,k = self.tags[h]
            if s & mask == mask:
                return S
            if k & mask == mask:
                return K
            if (s | k) & mask:
                return h
            return visit(h.left()), visit(h.right())
        return visit(self.root)

    def split(self, mask, h):
        s,k = self.tags[h]
        return (part for part in (mask & s, mask & k, mask & ~(s | k)) if part)


def spine(t):
    args = []
    while isinstance(t, tuple):
        t, arg = t
        args.append(arg)
    return t, args


def rigid(head, args):
    # A redex left over after a budget stop is as opaque as an unfilled head.
    return (isinstance(head, Free) or head == K and len(args) < 2
            or head == S and len(args) < 3)


def contains(t, name):
    if not isinstance(t, tuple):
        return t == name
    return contains(t[0], name) or contains(t[1], name)


def constraints(pairs):
    """Decompose rigid spines. Equate identical residuals across all equations."""
    links = {}
    compared = set()
    requests = Counter()

    def find(t):
        while t in links:
            t = links[t]
        return t

    for pair in pairs:
        todo = [pair]
        while todo:
            a,b = todo.pop()
            if a == b:
                continue
            x,y = find(a),find(b)
            if x == y:
                continue
            h,xs = spine(x)
            k,ys = spine(y)
            left,right = rigid(h,xs),rigid(k,ys)
            if left and right:
                if h != k or len(xs) != len(ys):
                    return ("shared" if a != x or b != y else "rigid"), requests
                if (x,y) not in compared:
                    compared.add((x,y))
                    todo.extend(zip(xs,ys))
                continue
            # A closed filling cannot supply a missing free atom. A free head
            # survives every future reduction, even when its arguments change.
            if ((isinstance(h, Free) and not contains(y, h)) or
                    (isinstance(k, Free) and not contains(x, k))):
                return "erased", requests
            # An unknown head can ignore its arguments. Never decompose it.
            for name in (h,k):
                if isinstance(name, Hole):
                    requests[name] += 1
            if left:
                x,y = y,x
            links[x] = y
    return None, requests


def lost_input(a, b, left, right):
    """A free label below only rigid heads survives every reduction."""
    def visible(t):
        h, args = spine(t)
        if rigid(h, args):
            if isinstance(h, Free):
                yield h
            for child in args:
                yield from visible(child)

    return (any(x not in right for x in visible(a)) or
            any(x not in left for x in visible(b)))


def self_application(t):
    """Recognize an inescapable Delta Delta on the function spine only."""
    identity = (S, K), K
    delta = (S, identity), identity

    def wrapped(x):
        # C = Delta | I C | K C arbitrary. Each reduct stays in C.
        while x != delta:
            if not isinstance(x, tuple):
                return False
            f, a = x
            if f == identity:
                x = a
            elif isinstance(f, tuple) and f[0] == K:
                x = f[1]
            else:
                return False
        return True

    while isinstance(t, tuple):
        if wrapped(t[0]) and wrapped(t[1]):
            return True
        t = t[0]
    return False


def separation(a, b, left, right):
    """Sufficient disproofs for inconclusive, fully instantiated equations."""
    if lost_input(a, b, left, right):
        return "lost_input"
    if constraints(((a, b),))[0]:
        return "incompatible"
    if ((rigid(*spine(a)) and self_application(b)) or
            (rigid(*spine(b)) and self_application(a))):
        return "divergent_head"
    return None


class Lookahead:
    """Try the two most demanded holes. Back off after unhelpful comparisons."""

    def __init__(self, stats):
        self.stats = stats
        self.wait = 0
        self.interval = 1
        stats.update(probes=0, switches=0, skipped=0, probe_steps=0)

    def choose(self, choices, trial):
        first = choices[0]
        if len(choices) < 2:
            return first
        if self.wait:
            self.wait -= 1
            self.stats["skipped"] += 1
            return first

        self.stats["probes"] += 1
        before = self.stats["symbolic_steps"]
        gain, cost = trial(first)
        other_gain, other_cost = trial(choices[1])
        self.stats["probe_steps"] += self.stats["symbolic_steps"] - before
        if other_gain * cost > gain * other_cost:
            self.interval = 1
            self.stats["switches"] += 1
            if self.stats["switches"] == 1:
                self.stats["first_switch"] = ((show(first), gain, cost),
                                              (show(choices[1]), other_gain, other_cost))
            return choices[1]
        self.interval = min(16, 2*self.interval)
        self.wait = self.interval-1
        return first


def search(domains, order, dependencies, residual, check, stats, limit, on_prune, adaptive, refine_unknown=False):
    """Refine shared patterns, preserving the legacy order of certified answers."""
    tables = [Domain(n, domains[n]) for n in order]
    indices = {n:i for i,n in enumerate(order)}
    stats.update(partial=0, shared=0, rigid=0, erased=0, pruned=0,
                 symbolic=0, symbolic_steps=0, reorders=0, early_stops=0)
    solutions = []

    @lru_cache(maxsize=8192)
    def pattern(i, mask):
        return tables[i].pattern(mask)

    @lru_cache(maxsize=16384)
    def simplify(i, terms):
        stats["symbolic"] += 1
        return residual(i, dict(zip(dependencies[i], terms)))

    def owner(h):
        return indices[h.owner]

    rejections = [0]*len(dependencies)
    costs = [1]*len(dependencies)

    def inspect(active, env, pairs):
        # Try productive, cheap equations first. Consume only as many as
        # necessary. The order affects the cost, never the rejection rule.
        ranked = sorted(active, key=lambda j: rejections[j]/costs[j], reverse=True) if adaptive else active
        stats["reorders"] += ranked != active

        def feed():
            for j in ranked:
                before = stats["symbolic_steps"]
                pair = simplify(j, tuple(env[n] for n in dependencies[j]))
                costs[j] += 1 + stats["symbolic_steps"] - before
                pairs.append(pair)
                yield pair

        reason, requests = constraints(feed())
        if reason:
            rejections[ranked[len(pairs)-1]] += 1
            stats["early_stops"] += len(ranked)-len(pairs)
        return reason, requests

    def trial(h, env, active, masks, volume):
        # This is a forecast only. Even a time-out or an apparent win cannot
        # delete a single branch. Normal search rechecks the chosen partition.
        i = owner(h)
        cut = cost = 0
        before = stats["symbolic_steps"]
        child = env.copy()
        for m in tables[i].split(masks[i], h):
            child[order[i]] = pattern(i, m)
            pairs = (simplify(j, tuple(child[n] for n in dependencies[j])) for j in active)
            reason, _ = constraints(pairs)
            if reason:
                cut += m.bit_count() * (volume // masks[i].bit_count())
            cost += 1
        return cut, cost + stats["symbolic_steps"] - before

    policy = Lookahead(stats) if adaptive else None
    heap = []

    def push(masks):
        # Lower bound on the lexicographic candidate ranks in this box.
        heappush(heap, (tuple(m & -m for m in masks), masks))

    push(tuple(t.full for t in tables))
    while heap and (limit is None or len(solutions) < limit):
        _, masks = heappop(heap)
        env = {n:pattern(i,m) for i,(n,m) in enumerate(zip(order,masks))}
        opened = {n for n,m in zip(order,masks) if m.bit_count() > 1}
        volume = prod(m.bit_count() for m in masks)
        active = []
        status = "proved"
        for i, names in enumerate(dependencies):
            if opened.isdisjoint(names):
                verdict = check(i, env)
                if verdict != "proved":
                    status = verdict
                    if verdict == "refuted" or not refine_unknown:
                        break
            else:
                active.append(i)
        # An unknown law cannot admit any answer. Other laws may still
        # rule out some or all of its completions.
        if status == "refuted" or (status == "unknown" and not (refine_unknown and active)):
            stats["excluded" if status == "refuted" else "unresolved"] += volume
            continue
        if not opened:
            solutions.append(env)
            continue
        stats["partial"] += 1
        pairs = []
        reason, requests = inspect(active, env, pairs)
        if reason:
            if on_prune is not None:
                on_prune(reason, env, pairs, volume)
            stats[reason] += 1
            stats["pruned"] += volume
            stats["excluded"] += volume
            continue

        if requests:
            # Prefer repeated demands, then the fewest remaining completions.
            choices = sorted(requests, key=lambda v: (-requests[v], masks[owner(v)].bit_count()))
            if policy:
                h = policy.choose(choices, lambda v: trial(v, env, active, masks, volume))
            else:
                h = choices[0]
            i = owner(h)
        else:
            # Erased or blocked at a budget boundary. Still check every filling.
            i = next(i for i,n in enumerate(order) if n in opened)
            h = first_hole(env[order[i]])
        for m in tables[i].split(masks[i], h):
            push(masks[:i]+(m,)+masks[i+1:])
    return solutions


def first_hole(t):
    if not isinstance(t, tuple):
        return t if isinstance(t, Hole) else None
    return first_hole(t[0]) or first_hole(t[1])
