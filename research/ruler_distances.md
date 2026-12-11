# When do the distances determine a ruler?

A ruler is a finite nonempty set of distinct integer marks. Translate it so its smallest mark is 0 and let its largest mark be L. Its distance bag records one positive distance per unordered pair, including multiplicity. Two rulers count as the same if they agree after translation or reversal. The number of entries is n(n−1)/2, which determines the positive number n of marks.

## Why ambiguity starts at six marks

Here is a geometric reconstruction which also works for real marks. For one or two marks the width suffices. For three, the two shorter distances locate the middle mark up to reversal. For four or five marks, call the leftmost and rightmost interior marks a and c. The second-largest distance is max(c,L−a). Turn the ruler so that c equals this known value. Summing all distances gives

| Number of marks | Sum of the distance bag |
| --- | --- |
| 4 | 3L + (c−a) |
| 5 | 4L + 2(c−a) |

Indeed the coefficient of the i-th mark in increasing order, numbered starting at one, is (i−1)−(n−i). Thus a is determined as well. For four marks this finishes the reconstruction. For five, remove the six distances among the anchors 0,a,c,L, with their multiplicities. The four remaining distances come from the missing mark b. Their maximum is max(b,L−b), so only b and its mirror are possible. The difference between their sums of squared distances to those four anchors is

```text
Σ [(b−x)²−(L−b−x)²] = 2(2b−L)(L−a−c).
```

The squares distinguish the candidates unless b is its own mirror or the anchors themselves are symmetric. In both exceptions there is just one class up to reversal. This recovers the known threshold at five marks. Masai and McShane give a reconstruction by distances in §4.2. [Masai and McShane, *Isospectral Configurations in Euclidean and Hyperbolic Geometry*](https://macbuse.github.io/MC0726.pdf#page=5)

For six marks the first ambiguous integer width is 11. The complete distance bag shared by {0,1,2,6,8,11} and {0,1,6,7,9,11} is 1,1,2,2,3,4,5,5,6,6,7,8,9,10,11. Only the first ruler has three consecutive marks. Imposing that every pair distance occur just once also allows ambiguity. The first such six-mark integer width is 17. The pair {0,1,4,10,12,17} and {0,1,8,11,13,17} gives the fifteen distances 1 through 13, 16 and 17. This is Bloom’s example. Here even counting equally spaced triples cannot help, since a triple would repeat a distance. [Bloom, *A Counterexample to a Theorem of S. Piccard*](https://doi.org/10.1016/0097-3165(77)90013-9)

## A complete search with two choices per placement

The largest distance fixes both endpoints. Remove that occurrence. Keep a multiset of remaining distances, subtracting each placed point’s distances to all previously placed points. Given a completion, the largest remaining distance d must reach an endpoint. Any remaining pair involves an unplaced point u, and its distance to the other point is at most max(u,L−u). Both endpoint distances for u are still present. Thus some unplaced coordinate is d or L−d. Try just those two coordinates, coalescing the middle case. Reject a branch immediately if even one required distance lacks enough copies. With an empty remainder the placed points realize the input. This proves the search complete by induction. [Lemke, Skiena and Smith on the turnpike problem](https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/2002/2002-37.html)

To certify the width bounds, the host independently generates every normalized ruler at widths 1 through 11, then every six-mark ruler through width 17. Reflection is removed before grouping. At widths below 11 every bag has one class. At 11 there are 526 bags and two ambiguous ones, one with six marks and one with nine. Across the 3,999 distinct bags in these ranges, the two-choice inverse returns exactly the classes obtained by forward enumeration. This is a finite certificate for the span minima. The five-mark proof has no span limit.

## Restoring uniqueness with readings from the two ends

Suppose each mirrored pair of positions can also report its **total** number of marks, with a central position contributing twice. These readings are unchanged by reversal. Together with the distance bag they determine every finite integer ruler up to reversal.

To see why, encode a mark at i by the monomial z^i. Write P for the sum and Q(z)=z^L P(1/z) for the reversed ruler. The distance bag gives D=PQ. At degrees L±d its coefficient is the multiplicity of distance d, and at degree L it is n. The end readings give S=P+Q, since the coefficient at i counts the marks at i and L−i. Therefore the data determine

```text
(P−Q)² = S²−4D.
```

Over the integer polynomials a square has at most two square roots, differing by sign. This follows by factoring U²−V²=(U−V)(U+V) and using the absence of zero divisors. Hence (S±(P−Q))/2 recovers precisely the two orientations, possibly identical. An explicit decoder takes the first nonzero coefficient of the square. Its degree is 2m and its value is 1. Set the degree-m coefficient of P−Q to +1. At each higher degree k read the square at m+k, subtract the products of known intermediate coefficients, and divide by two. The opposite initial sign reverses the result. An all-zero square gives P=Q=S/2.

Consequently any specified pair of noncongruent rulers with the same distance bag differs in at least one paired-end reading. For the width-11 pair, positions 3 and 8 have total 1 versus 0. For the width-17 pair, positions 5 and 12 have total 1 versus 0. Selecting one offset for a specified pair and reconstructing an unknown ruler from all offsets are distinct tasks.

## What runs in SK

A ruler is a stream of Boolean selectors padded with blank positions. A Church numeral d advances a reader d times. Overlap d R returns the pointwise conjunction of R and the shifted R. Counting the first L+1 entries yields the distance multiplicity for positive d. At d=0 it counts all marks. Applying Overlap d twice and counting counts three-term arithmetic progressions with step d. Ends reads two positions and adds the mark indicators. The host runs the inverse search and polynomial decoder. The elementary proofs use ordinary mathematics.

Run `python3 -B research/ruler_distances.py`. Two reducers check 94 readings on the four exhibited rulers, with a maximum of 28,289 steps under a 500,000-step budget. The code checks the unrestricted polynomial decoder on the entire finite catalogue and the geometric decoder on the catalogued inputs of size at most five. It also checks the coefficients in an alternative centered-moment derivation: writing eⱼ for the elementary symmetric functions of the centered marks, the respective new monomials in the second, fourth, sixth, eighth and tenth distance power sums are e₂, e₄, e₃², e₃e₅ and e₅² (the last when e₃=0). Their coefficients for n≤5, where the variables exist, are −2n, −4n, 3n−90, 8n−840 and 5n−3150. The geometric proof above only needs the distance sum and one sum of squares.

[Introductory examples](../book/en/natural-numbers.md#can-the-distances-identify-the-ruler) · [Compare the rulers](https://tertiozhang.github.io/algebra-in-sk/#numbers/rulers) · [Implementation](ruler_distances.py)
