"""Count optimal anonymous covers twice and test uniqueness on labeled graphs."""

from collections import Counter
from functools import cache

from prime_edges import universe


def union_counts(n):
    """Use or skip each clique once, retaining counts on ties."""
    edges, blocks = universe(n)
    costs = [len(edges)+1] * (1 << len(edges))
    ways = [0] * len(costs)
    costs[0], ways[0] = 0, 1
    for _, mask in blocks:
        for g, cost in enumerate(costs):
            target = g | mask
            # A newly updated target already contains mask, so reusing it cannot tie.
            if cost + 1 < costs[target]:
                costs[target], ways[target] = cost + 1, ways[g]
            elif cost + 1 == costs[target]:
                ways[target] += ways[g]
    return costs, ways


def maximal_optima(n, graph):
    """Choose a constrained edge. Keep all witnesses, with unordered columns."""
    edges, blocks = universe(n)
    legal = [(c, m) for c, m in blocks if m & graph == m]
    table = {c: m for c, m in legal if not any(c != d and c & d == c for d, _ in legal)}
    choices = [[c for c, m in table.items() if m >> i & 1] for i in range(len(edges))]

    @cache
    def walk(todo):
        if not todo:
            return ((),)
        options = min((cs for i, cs in enumerate(choices) if todo >> i & 1), key=len)
        candidates = {tuple(sorted((*rest, c))) for c in options
                      for rest in walk(todo & ~table[c])}
        best = min(map(len, candidates))
        return tuple(sorted(sol for sol in candidates if len(sol) == best))

    return walk(graph)


@cache
def edge_table(n):
    return dict(universe(n)[1])


def deletions(n, cover):
    """A vertex can leave a column iff it meets no private edge of that column."""
    table = edge_table(n)
    edges, _ = universe(n)
    for i, c in enumerate(cover):
        private = table[c]
        for d in cover:
            if c != d:
                private &= ~table[d]
        assert private  # Every column is necessary in a minimum cover.
        loose = c
        while private:
            bit = private & -private
            a, b = edges[bit.bit_length()-1]
            loose &= ~((1 << a) | (1 << b))
            private ^= bit
        while loose:
            bit = loose & -loose
            yield tuple(sorted((*cover[:i], c ^ bit, *cover[i+1:])))
            loose ^= bit


def expand(n, roots):
    """Enumerate all distinct minima, even when two deletion paths meet."""
    found = set(roots)
    todo = list(roots)
    while todo:
        for shorter in deletions(n, todo.pop()):
            if shorter not in found:
                found.add(shorter)
                todo.append(shorter)
    return found


def audit():
    for n in range(2, 7):
        costs, ways = union_counts(n)
        hist = Counter()
        for g, count in enumerate(ways):
            roots = maximal_optima(n, g)
            assert len(roots[0]) == costs[g]
            unique = len(roots) == 1 and not any(deletions(n, roots[0]))
            assert unique == (count == 1)
            families = expand(n, roots)
            assert len(families) == count
            for solution in families:
                union = 0
                for c in solution:
                    union |= edge_table(n)[c]
                assert union == g and len(set(solution)) == costs[g]
            hist[len(roots), count] += 1
        print(n, "vertices, (maximal optima, all optima):", dict(sorted(hist.items())))
        if n <= 4:
            assert set(hist) == {(1, 1)}
        elif n == 5:
            assert hist == {(1, 1): 949, (1, 2): 60, (1, 7): 15}
        else:
            assert hist[1, 1] == 24836 and hist[1, 47] == 45 and max(ways) == 47
            assert hist[2, 2] == 15 and hist[2, 9] == 180


if __name__ == "__main__":
    audit()
