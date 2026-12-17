# When do the edges determine the cheapest prime groups?

Fix the **vertices**, including their names. Put a positive integer on
each. Two different vertices share an edge exactly when their numbers
share a prime. A **support** is the set of vertices carrying a particular
prime. We compare unordered families of supports. A simultaneous renaming
of primes is free. Moving a support to different vertices may change the
answer, even if the graph has a symmetry. Repeated numbers and 1 are
allowed. Exponents are ignored, so squarefree representatives suffice.

The cost is the number of distinct primes. By the [edge cover argument](prime_edges.md),
a minimum representation is a smallest family of cliques covering every
edge. In particular it has no singleton, empty, or duplicate columns.
The word **maximal** below refers to one clique that cannot be enlarged.
The word **minimum** refers to the number of cliques in a cover.
For background on these conventions see Kong and Wu,
[On economical set representations of graphs](https://dmtcs.episciences.org/articles/451/download),
especially their distinction between family and multifamily representations.
Two vertices may carry the same set of primes.
No priority claim is intended.

## The extra condition that an optimizer can miss

Inside a chosen cover, an edge is **private** to a column if no other
chosen column covers it. A minimum cover gives every column at least one
private edge. Otherwise discarding that column would be cheaper.

**Criterion.** A graph has exactly one minimum support family if and only if

1. exactly one minimum family consists entirely of maximal cliques, and
2. in that family, every vertex of every column is on an edge private
   to that column.

The empty graph has the unique empty family. For the general proof, grow
every column of any optimum to a maximal clique. All the edges remain
covered. Two columns cannot become identical, since one could then be
discarded. This gives a minimum family of maximal cliques.

If a vertex of a column touches no private edge there, it can be deleted
from the column. All edges it used to cover there are covered elsewhere.
The cost stays the same. Conversely, take a smaller column inside an
expanded optimum. An edge private to the larger column cannot have been
covered by any other column before expansion either. Both its endpoints
must be in the smaller column. Under condition 2 this fixes every vertex.
Condition 1 therefore fixes the entire answer.

**Enumeration.** Start with all minimum families of maximal cliques.
Delete one dispensable vertex at a time, testing privacy in the current
family. Deduplicate the resulting unordered families. Every optimum
is reached by reversing an expansion to maximal cliques, removing just the
extra vertices. Every intermediate family still contains the target
cover. At each step its privacy test must therefore permit that deletion.

### Five vertices already suffice

Use a four-point path B—C—D—E. Join A to all four points. The path
has no triangles, so each of its three edges needs a different prime.
The two minimum covers are

```text
ABC   ACD   ADE
ABC    CD   ADE
```

Here the middle column starts as ACD. Only CD is private to it. Its
other edges AC and AD are covered by the two end columns. Thus A can
leave the middle column. A direct search restricted to maximal cliques
reports only the first line. A four-point **cycle** in place of the path
has [seven answers](prime_families.md) with just one maximal optimum.

The converse mistake is to check only condition 2. Take three disjoint
pairs of vertices and join every pair of vertices except the partners.
Pick one member of each pair to form a triangle. The four even-parity
picks cover all twelve edges exactly once. The four odd-parity picks
do too. Each edge is private, but the two families are different.

## A complete census through six vertices

Run `python3 -B research/prime_uniqueness.py`. Each row counts labeled
graphs, without identifying graphs that differ by a vertex permutation.

| Vertices | Graphs | Unique | Multiple, one maximal optimum | Multiple maximal optima | Most minimum families on one graph |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 2 | 0 | 0 | 1 |
| 3 | 8 | 8 | 0 | 0 | 1 |
| 4 | 64 | 64 | 0 | 0 | 1 |
| 5 | 1,024 | 949 | 75 | 0 | 7 |
| 6 | 32,768 | 24,836 | 7,737 | 195 | 47 |

At five vertices the 75 split into 60 graphs with two solutions and
15 with seven. At six vertices, 180 graphs have two maximal optima but
nine solutions in total. The remaining 15 with two maximal optima
have just those two solutions.

Two independent host algorithms agree on every graph.

* One dynamic program processes each possible column once. For every
  union of covered edges it stores the least cost and number of ways
  to attain it. A lower cost replaces the entry, an equal cost adds
  counts. In-place updates are safe because applying the same column to a
  newly written entry changes no edge and increases cost by one.
* The other search works with maximal cliques of the input graph. It
  branches on an uncovered edge with fewest options, caches subproblems,
  keeps every tie, then runs the deletion procedure. It checks that
  each reconstructed family has the right cost and union. Two paths
  may lead to the same family, so their counts cannot simply be added.

Both implementations are Python. The [SK recovery experiment](prime_recovery.md)
uses additional observations about triples to recover the actual family.
