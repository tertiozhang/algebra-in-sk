# Recovering anonymous factors from overlapping products

[Worked example](../book/en/primes.md#window-repair) · [Path compiler](window_products.py) · [SK repair](window_repair.py)

A row contains n positive integers. A reading P(i,j) multiplies positions
i+1 through j, where 0 ≤ i < j ≤ n. The positions and widths are known.
Each prime can have an arbitrary name, provided the name stays the same
across readings. A reading reports the count of each name, with zero for
an absent name. Recovery means obtaining the count of each name in each
position, up to a single global renaming. If actual products are supplied,
the same paths work directly by multiplication and division.

## Where consecutive integers help

For three consecutive positive integers, two neighboring pair products
suffice. For a single name let the readings be u and v. If u=v>0,
the counts are (0,u,0). Otherwise they are (u,0,v). Indeed a divisor
of the middle number cannot divide either neighbor. A prime in both
outer numbers must divide 2, and of two even numbers differing by 2
exactly one is divisible by 4. So positive equal counts cannot come
from the two ends. This also recovers every longer consecutive row by
overlapping triples. One isolated pair need not suffice. The pairs
(5,6) and (6,7) both show three distinct names once, but the first
position uses one name versus two.

For arbitrary rows, (2,3,2) and (1,6,1) both give (6,6). We now drop
all assumptions about consecutive values.

## Products as differences of prefix counts

For any chosen prime, put a vertex at every boundary 0 through n and let
H(i) count its occurrences in the first i entries. The reading P(i,j)
reports H(j)−H(i). Draw an undirected edge for each reading. To recover
position i+1, walk from i to i+1. Add forward readings and subtract
backward readings. Every intermediate value cancels. For example,
with five entries the following three expressions all recover the first:

    P(0,3) / P(1,3)
    P(0,4) / P(1,4)
    P(0,2) P(2,5) / P(1,5)

Conversely if two boundaries are disconnected, start with count one
at every position and add the indicator of one component to H (subtract
its value at 0 to keep H(0)=0). Counts become 0, 1 or 2. All observed
differences agree but the difference across those two boundaries changes.
Thus the shortest path is the optimal worst-case number of readings for
one entry, even for adaptive queries. Apply the argument to the transcript
on the all-ones count row. To recover all entries at once it suffices to
read a spanning tree, and fewer than n readings cannot connect n+1 vertices.

## Exactly two allowed widths

Let 2 ≤ a < b and m=a+b. The full row is always recoverable exactly when

    gcd(a,b) = 1    and    n ≥ m−2.

This connectivity threshold is the two-period [Fine–Wilf theorem](https://doi.org/10.1090/S0002-9939-1965-0174934-9)
on n+1 boundaries. See also [Rankin's graph formulation](https://arxiv.org/pdf/0906.1780).
Here is a direct proof that also counts the shortest readings.

A common divisor larger than one separates residue classes. Otherwise
on boundaries 0 through m−1, adding a modulo m forms one cycle. Every
edge has length a or b, and these are all the edges. Removing the last
vertex leaves a path. Fewer than m−1 vertices cannot connect: with n<b
there are only edges of length a, and for b≤n<m−2 the number of edges
is 2n−m+2<n. Longer rows contain overlapping copies of the cycle.
At n=m−2 any single erasure breaks recovery. At n≥m−1 every edge is
in such a cycle so any one erasure is harmless. Erasing the two edges
at boundary 0 always defeats recovery.

Let d be the smaller of the two positive residues of ±a⁻¹ modulo m.
For n≥m−1 every single entry needs exactly d readings in the worst
case. Each step is ±a modulo m, so reaching a net increase of one
requires at least d. A full cycle containing the target realizes d.
At the threshold n=m−2 exactly d−1 entries need m−d readings instead.
Indeed on the circle the m short paths from i to i+1 modulo m are
translates, each with d−1 internal vertices. Each vertex therefore lies
inside d−1 short paths. Removing vertex m−1 leaves precisely those
affected targets with the longer route. Paths ending there are no
longer targets. For widths 3 and 5 the costs at length six are
3,5,3,3,5,3. At length seven all seven costs are 3.

## An exact guarantee against wrong products

Allow r widths 2,3,…,r+1 with r≥2. From length r+2 onward, two
different rows disagree on at least r products, and this bound is
attained. In particular e arbitrary incorrect readings and s known
erasures can always be repaired exactly when

    2e + s < r.

To see why, take any r+2 consecutive entries. Their r+3 boundaries
form a circle. Every pair except neighbors on this circle is an allowed
edge. Rotate the target to boundaries 0 and 1, and write M=r+3.
Use the following paths:

* 0 → j → 1 for each j from 3 through M−2,
* 0 → 2 → M−1 → 1.

These r paths share no edges. After rotating back, signs follow the
actual boundary order. Any two rows differing at that entry must differ
in at least one reading per path. Conversely changing only the very
first entry changes exactly r products. After discarding paths with
erasures, a strict majority is correct if 2e+s<r. For the converse,
erase up to s of the r differences between those two rows and divide
the remaining differences between them, changing at most e readings
on each side to obtain identical reports. At shorter lengths boundary 1 has fewer than r incident edges,
so changing its prefix count alone defeats distance r.

For r=3 this uses nine products of five entries. One wrong product
can be repaired, even if it introduces a previously absent prime.
This counts errors in whole readings with fixed endpoints. Independent
renaming in every reading or corruption of the endpoints is outside
the model. No priority claim is made.

## Reproduction and scope

Run `python3 -B research/window_products.py` and
`python3 -B research/window_repair.py`.

* The host checks 67,906 prime columns for triples starting at 1 through
  10,000. It checks 3,780 graphs for widths 2≤a<b≤16 and lengths 1
  through 2(a+b), including explicit disconnected witnesses and shortest
  lengths. It checks 4,828 individual erasures near the threshold.
* The host selects paths by breadth-first search or the displayed
  construction. It compiles each path to a closed SK term on Church
  counts. The term adds positive and negative contributions separately,
  then iterates predecessor. This prevents premature truncation. On a
  corrupted path an impossible negative output becomes zero, harmless
  because that path may give an arbitrary answer.
* For widths 2,3 at lengths 3,4 the counts range independently over
  0,1,2. For widths 3,5 at lengths 6,7 they range over 0,1. Two reducers
  checked 1,685 individual outputs with a peak of 1,392 contractions.
* The second script checks edge disjointness for r=2 through 50. For
  r=3 it takes every binary count row of length five, replaces one of
  nine reports by 0 or 5 whenever different, and tests all five outputs.
  The three decoders feed a closed SK vote without intermediate readout.
  All 2,640 outputs agreed, peak 984. Both runs used a budget of 500,000
  per output with no unknowns. The general guarantees are external proofs.
