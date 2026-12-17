# Finding 1 after erasing every arrow and number

Keep one vertex per card. Join two distinct cards when the larger divided by the smaller is prime. Forget which end was larger and what the prime was. This is a cover graph, with fewer edges than the [undirected comparability experiment](divisor_arrows.md). An edge now says more. For example, 4 and 8 can trade places in the comparability graph through 8, but their degrees in the step graph differ.

We assume positive integers, no repeated labels, and closure under taking **all** divisors. The proofs below use ordinary mathematics. [The decoder](step_origins.py) runs on the host. The [SK experiment](step_balance.md) asks how much of multiplication can be used without running that decoder.

## An exact decoder for a proposed unit

Write coordinates as exponents of the active primes. A step changes a single coordinate by one. Distances are sums of absolute differences. Each edge changes that sum toward a target by at most one, and a shortest path is obtained by going down to the gcd and back up. Both halves stay in the deck.

Given only a finite nonempty simple graph and a proposed root o, do the following.

1. Measure distances from o. Reject unreachable vertices and edges within a level. Assign o the zero vector. Its neighbors are distinct coordinate units, in arbitrary order.
2. For each later vertex, look at its neighbors one level nearer o. With one parent, that parent must be on a pure axis. Increase its unique positive coordinate by one. With two or more parents, use their coordinatewise maximum.
3. Reject duplicate vectors. For each vertex above o, require the vectors of its parents to be **exactly** the vectors obtained by a single positive-coordinate decrement.

Necessity follows because there is one parent for each distinct prime factor. With at least two parents, each coordinate survives unchanged in some parent. Conversely the checks give an injective downward closed set, and exactly the edges of its cover graph. Assign distinct primes to the axes to realize it. This proves uniqueness for a fixed root up to naming the primes. It recovers divisibility, coprimality, gcd, the product when present and a definite absence when it is outside. It does not determine ordinary addition.

One cannot in general walk between all possible units by moving one edge at a time. For the deck `1,2,3,4,6,9` the only possible roots are 1 and 6, at distance two. They have the same neighbors 2 and 3. The leaves must be pure powers, which excludes roots 2 and 3 since the respective other branch would force a second continuation of a power or a mixed leaf. The decoder checks all six choices directly.

## Same graph, different promises

**All divisors of one number.** The graph is a product of r paths of lengths hᵢ ≥ 1. The degree of a vertex equals r plus the number of strictly interior coordinates. In any such representation the unit must have minimum degree. Every minimum-degree vertex works, by reflecting any selection of axes. Thus there are precisely 2ʳ possible units, even when axis lengths repeat. This counts choices on fixed cards. The one-card case has r = 0. Distinct units give distinct partial multiplications since an identity is unique.

**Only divisor closure promised.** In that very same box every vertex can be 1. To put the unit at position j on one axis, replace exponent e by

```text
(max(e−j, 0), max(j−e, 0)).
```

Give the two arms different primes and omit empty arms. Each arm contains all its predecessors and no edge shortcuts across the split. Taking products over axes gives the required realization. The decoder proves these exhaust the possibilities up to prime names. The three-vertex path already has readings `1,2,4` and `2,1,3`. In the squarefree case these downsets are related to [Taranenko’s daisy cube recognition problem](https://arxiv.org/abs/1905.07243). Here repeated prime powers are allowed.

## What if the cards happened to be 1 through N?

**Even a reader promised only divisor closure can identify 1 for every N ≥ 7.** This does not depend on knowing the list of allowed primes.

A non-path cannot have a leaf as unit, since that would allow only one prime. Every other leaf must be a maximal pure prime power. For N ≥ 5 the graph is a non-path. By [Bertrand’s postulate](https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf) the old 1 has a leaf neighbor s, a prime greater than N/2. In any alternative reading with old 1 nonunit, old 1 must then be a pure power too, immediately preceding s. A nonunit can have at most one such leaf neighbor. This settles N = 5, 7, 8 by inspection of the primes in the upper half.

Suppose N ≥ 9 and the new unit is the old number a > 1. There is a unique shortest path from a to old 1 because old 1 is a pure power in the new reading. Thus a itself is a prime power in the old reading (two distinct prime divisors give two different first steps toward 1).

Choose a composite m > N/2 relatively prime to a. For odd a take the largest power of two at most N. For even a take the largest odd multiple of three at most N. It is at least nine and N < m + 6 ≤ 2m.

Old 1 lies on a shortest path from a to m. In the new reading the entire interval of vertices on such paths is a divisor box from the new unit to m. Old 1 occupies a pure axis and its exponent on that axis is already maximal in this box. Otherwise s, its unique continuation, would also be in the interval, impossible for a leaf distinct from its endpoints. Thus old 1 is a corner. Its opposite corner c has distance d(a,m) from old 1.

In the old coordinates every vertex of this interval divides am. Yet c has as many prime factors with multiplicity as am, since its distance from 1 is d(1,a) + d(1,m). Therefore c = am > N, a contradiction.

| N | Possible old labels of the unit given only divisor closure | Given the initial segment promise |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 1, 2 | 1, 2 |
| 3 | all three | 1 |
| 4 | all four | 1, 2 |
| 5 | 1 | 1 |
| 6 | 1, 2 | 1, 2 |
| ≥ 7 | 1 | 1 |

The paths through N = 4 give the first exceptions. At N = 6 the graph is a four-cycle with a leaf at each of 1 and 2. Only 1 and 2 can be units (a unit opposite a leaf’s parent in the square would make that parent mixed). Simultaneously swap 1 with 2, 3 with 6 and 4 with 5.

A faster test under the stronger promise keeps vertices with the most leaf neighbors and eccentricity ⌊log₂ N⌋. The true unit passes, by powers of two. For N ≥ 9 any competing nonunit adjacent to a leaf is a pure power. An odd one is too far from the largest power of two. A power of two must immediately precede that largest power and is therefore too far from 9. The smaller cases follow directly.

## All positive integers

At x, two distinct neighbors lie in opposite directions of one axis exactly when their only common neighbor is x. Different axes always give a commuting square. The number of opposite pairs at x is the number of its distinct prime factors. Thus 1 is intrinsically recognizable within radius two. This statement quantifies over an infinite neighborhood. It gives no finite-query test for an unspecified black box.

For the edge u pᵃ — u pᵃ⁺¹ with p absent from u, direction can require looking arbitrarily far. In the induced union of the two radius-a balls, reflecting the p-coordinate e ↦ 2a+1−e exchanges the endpoints. At radius a+1 follow the unique opposite edges straight toward each end. Only one side runs into the boundary after a further a steps. To test for a continuation there, the candidate neighbors and the other corners of the relevant squares all lie in the observed union. So this radius suffices and is sharp, including a = 0.

From 1 the distance levels orient every edge. The same parent argument gives the exponent vectors and hence multiplication, up to a permutation of prime names. Compare [what the full divisibility relation determines](divisibility_product.md).

## Replay

Run `python3 -B research/step_origins.py`. An independent generator grows downward closed sets in lexicographic order and permutes the nonroot cards. For every simple labeled graph through six vertices with designated root 0, its predictions match the decoder, including the exact vectors in neighbor order. Accepted counts are 1, 1, 3, 16, 109 and 1,071. Further checks cover shuffled initial segments through 100, extra boundary sizes through 1,000 and all 1,098 choices of unit on the divisor decks through 200. The infinite and all-N conclusions use the arguments above.
