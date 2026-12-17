# One added edge can save n−2 primes

Place a positive integer at every vertex of a finite simple graph. Two
distinct vertices must have gcd greater than 1 **exactly** when joined.
Labels may repeat. A vertex with no neighbors can receive 1. Write c(G)
for the least number of distinct primes across all labels. We do not
minimize the labels themselves.

In the [earlier paired-card experiment](prime_pairs.md) we used the
set-intersection representation of [Erdős, Goodman and Pósa (1966)](https://old.renyi.hu/~p_erdos/1966-21.pdf).
Each prime occurs on a clique, a group of mutually adjacent vertices.
Conversely, give each clique in an edge cover a fresh prime and multiply
the incident primes at each vertex. This proves that c(G) is the edge
clique cover number. Powers cannot improve it. An edge may be covered
several times. Here we study how one changed requirement affects that
minimum. No priority claim is made.

## A sharp local bound

Let u and v be nonadjacent, let G′ add just uv, and let C be their common
neighbors in G. Let k be the fewest cliques needed to cover the **vertices**
in C using only edges inside C, with singletons allowed. Use k = 0 for
the empty set. Then

```text
−1 ≤ c(G) − c(G′) ≤ k ≤ |C| ≤ n−2.
```

* Starting with G, a fresh prime on just u and v gives G′. This proves
  the left inequality. If C is empty, any clique covering uv in G′ can
  contain only u and v, so the cost increases by exactly one.
* Starting with an optimal cover of G′, remove v from every clique
  containing both u and v. This deletes uv. The only other edges that
  might disappear run from v to C. Add v to each of the k cliques
  covering C and use those groups to restore the edges. This costs at most
  k additional primes. No forbidden pair is introduced.

**Equality at the largest possible saving.** For n ≥ 3 write m = n−2. If
the saving is m, every other vertex must be a common neighbor and no two
of those neighbors may be adjacent. One edge among them would allow its
ends to share a clique, giving k ≤ m−1. This forces the complete bipartite
graph with parts of sizes 2 and m, with u,v the two hubs.

Conversely take this graph. Before joining the hubs there are 2m edges
and no triangle, so every prime covers at most one edge. Afterwards each
outer vertex and both hubs can share one prime. The outer vertices are
pairwise nonadjacent, so they need at least m different primes. For
positive m the triangles also cover uv. This gives costs 2m and m.

**How much of the representation must change?** Between any two optimal
assignments in this example, all m outer labels must change. Before the
edit each carries two distinct primes, one per edge. Afterwards each
carries just one, and both hubs contain all m primes. As the hubs were
previously coprime, at most one of them can keep its label. The lower
bound of n−1 changed labels is attained by retaining one hub's primes
and giving each outer vertex just its old prime from that hub. The other
hub takes their product.

| Graph on five vertices | A | B | C | D | E | Distinct primes |
|---|---:|---:|---:|---:|---:|---:|
| Before | 30 | 1001 | 14 | 33 | 65 | 6 |
| Add AB | 30 | 30 | 2 | 3 | 5 | 3 |

**If labels must be distinct.** For m ≥ 2, allowing powers keeps the
same optimum in this example. Multiply the second hub by another copy
of its first prime (30 becomes 60 in the table). If labels must also be
squarefree, the two hubs would be equal at cost m. Exactly m+1 primes
suffice after the edit by giving one hub a fresh private prime. The
interactive search uses the original convention allowing repeated labels.

[Toggle any of the ten edges](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-edges).

## The search and its SK interface

The host supplies graph structure. It lists the maximal cliques of the
**original** graph. Growing any clique to a maximal one never adds a
forbidden edge. Throughout the recursion the remaining edges describe
obligations, so already covered edges are allowed inside future cliques.

Pick a remaining edge with the fewest maximal clique choices. Every
solution must contain some choice covering it. For each candidate c
remove all edges covered by c and recurse. Each recursive call removes
at least the chosen edge. If two candidates leave the same obligations,
either can precede any completion of those obligations and both cost one.
Keep the first. This preserves the minimum and one witness. It would lose
information in a search for **all** optimal representations.

The host caches the resulting finite decision plan by remaining edges.
It does not supply the winning branch, lengths or integer labels.
The three constructors take handlers for inclusion, branching and completion.

```text
Empty := [amz] z
Take  := [xtamz] a x (t a m z)
Fork  := [xyamz] m (x a m z) (y a m z)

Race  := [gxylr] x ([au] y ([bt] g g u t l r) r) l
Best  := [xy] Race Race x y x y
Solve := [d] d Cons Best Nil
Count := [d] Fold (K N) 0 (Solve d)

Step  := [vcfw] w ([pt] c v (B p) I (f t)) 0
Label := [dwv] Fold (Step v) (K I) (Solve d) w
```

All binders expand by bracket abstraction. `Race` drops one head from each
Scott list until one ends. The last two arguments preserve the original
lists, so ties return the whole left list. This implements the exact
minimum by induction on the plan. The choice rule is hand-built.

Each selected clique is a predicate c. Applied to a vertex selector v it
returns K for membership and K I otherwise. The prime supply w is a Scott
list of distinct Church numerals. `Step` consumes a prime at every clique,
including those skipped at this vertex, keeping the names synchronized.
`B p` multiplies the remaining product by p and I leaves it unchanged.
The empty product is I, representing 1. If the supply runs out prematurely
the result is the invalid label 0. The interface requires enough primes.
The included six primes suffice for all five-vertex tests and the selected
six-vertex replays. The plan evaluator is independent of graph size.
The host compiler in this experiment accepts two to six vertices.

## Checks and a search pitfall

Run `python3 -B research/prime_edges.py`. An independent host calculation
starts with the empty graph and cost zero. From any graph add all edges
of any complete group at unit cost. In increasing edge-mask order each
strict union is visited later. The resulting minima use no pivot choice,
maximal-clique restriction or merging rule. Masks index finite sets in
the host. The returned SK numbers use iteration.

| Vertices | Labeled graphs | Single-edge additions | Largest saving | Attaining edits | Graphs branching before / after merging |
|---|---:|---:|---:|---:|---:|
| 5 | 1,024 | 5,120 | 3 | 10 | 0 / 0 |
| 6 | 32,768 | 245,760 | 4 | 15 | 195 / 15 |

Counting distinct cached states initially hid 180 branching cases. Several
alternatives can reach one cached state. Counting actual forks exposed the
difference and motivated merging before building SK terms. On six vertices
every remaining branching graph is complete except for three disjoint
missing edges, precisely the three-pair pattern studied earlier. Its eight
maximal triangles cover twelve edges. Four suffice, for example with labels
(6,35,10,21,14,15) when the consecutive pairs are the missing edges.

Two reducers check SK counts and labels on all five-vertex graphs and
all 15 remaining branching graphs on six vertices. Host gcd tests reconstruct
every edge and nonedge and check the number of distinct primes actually used.
For the other six-vertex graphs the host checks the length of the single
remaining path against the independent minimum. This is a finite audit.
The bounds above use a separate proof.

One more test joins a triangle to three outer vertices, one on each side
adjacent to just the ends of that side. Trying a central edge first gives
two choices. Picking edges with only one option avoids the redundant central
triangle. On this input the maximum contractions for any one output fall
from 10,680 to 2,818. This comparison excludes host preparation.
