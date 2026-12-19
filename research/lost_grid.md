# A missing vertex in a three-prime divisor grid

[Lesson 71](../book/en/primes.md#lost-grid) · [Try the two repairs](https://tertiozhang.github.io/algebra-in-sk/#numbers/lost-grid) · [Code](lost_grid.py)

Start with the positive divisors of a number with **exactly three distinct
prime factors**. Two cards are neighbours when one is a prime times the
other. Remove one card and all its incident edges. Do not add any new
edges. Erase the labels and keep only the numbers of surviving cards of
each degree. We want the multiset of the three exponents, up to relabelling.
The input consists entirely of anonymous counts.

**Theorem.** At most two multisets fit. Whenever two fit, the deleted
vertex had degree five in one grid and six in the other. Thus knowing
whether it originally had six neighbours always suffices. Infinitely many
histograms are ambiguous, so even in the worst case exactly one extra
yes-or-no answer is needed. The smallest ambiguous grids have 1,260
vertices each. The result does not identify the prime names or the exact
location of the missing card.

Compare the earlier [coprimality experiment](divisor_degrees.md), which
uses a different neighbour relation. For background on the encoding see
George, [On the Degree Polynomial of Graphs, Section 2.1](https://dalspaceb.library.dal.ca/server/api/core/bitstreams/b38bd694-b1b7-4993-a49f-b0d2dc04cc0b/content#page=36).
No priority claim is made.

## The intact grid

Write $m_i=e_i+1$ for the side lengths. Each coordinate ranges from 0
to $m_i-1$. It contributes one neighbour at either endpoint and two
at each of the $m_i-2$ interior positions. Thus the polynomial whose
coefficient of $X^j$ counts degree-$j$ vertices is

$$
P(X)=X^3\prod_{i=1}^3(2+(m_i-2)X).
$$

The same product with the corresponding leading power works in every
dimension. Each nonconstant factor determines one side, and any remaining
sides have length two. Losing the labels and the edges after counting
therefore loses none of the side lengths.

## The local possibilities

Use a signature $(t,a,c)$ for the missing vertex. Its original degree
was $t$, with $a$ neighbours of degree $t-1$, $c$ of degree $t+1$,
and $t-a-c$ of degree $t$. Each neighbour loses one edge. The change is

$$
D=-X^t+(1-X)\big(aX^{t-2}+(t-a-c)X^{t-1}+cX^t\big).
$$

Start at $(3,0,0)$. Add one row for each coordinate.

| Coordinate position | Allowed side length | Increment to $(t,a,c)$ |
|---|---|---|
| endpoint | 2 | $(0,0,0)$ |
| endpoint | at least 3 | $(0,0,1)$ |
| only interior point | 3 | $(1,2,0)$ |
| interior next to one endpoint | at least 4 | $(1,1,0)$ |
| interior away from both endpoints | at least 5 | $(1,0,0)$ |

These five choices give exactly 30 distinct signatures after three
coordinates. In two grids A and B with the same damaged histogram,
$P_B-P_A=D_A-D_B$. Identical signatures force identical sides.
The difference must vanish through degree three. Its degree-four
coefficient must be divisible by four and its degree-five coefficient
by two. The following small sieve is exhaustive for arbitrary side lengths.

```text
S = {(3,0,0)}
repeat three times:
    S = {s + row for s in S for row in the five increments}
for each unordered pair of distinct signatures from S:
    subtract the two changes D
    retain the pair exactly when all three coefficient tests pass
```

Define $F(z)=\prod_i(z+m_i)$. The equal observed totals give
$F_A(0)=F_B(0)$. If the last three coefficients of $P_B-P_A$ are
$(u,v,w)$, expanding the product gives
$F_B-F_A=(u/4)z^2+(v/2+u)z$. All eight surviving pairs are below.

| A | B | $(u,v,w)$ | $F_B-F_A$ |
|---|---|---|---|
| (3,0,3) | (5,2,0) | (−4,4,0) | $-z(z+2)$ |
| (5,0,0) | (6,1,0) | (4,−10,6) | $z(z-1)$ |
| (5,0,0) | (6,5,0) | (0,−2,2) | $-z$ |
| **(5,0,1)** | **(6,0,0)** | **(4,−10,6)** | **$z(z-1)$** |
| (5,0,1) | (6,4,0) | (0,−2,2) | $-z$ |
| $(6,j,0)$ | $(6,j+4,0)$ for $j=0,1,2$ | (−4,8,−4) | $-z^2$ |

## Eliminating seven pairs

1. In the first row only B has a side of length two, but the polynomials
   agree at $-2$.
2. In the second row A has a side of length two, so $F_B(-2)=6$.
   Each side of B is at least four since an interior point on a side of
   length three already contributes two to $a$. Hence $F_B(-2)\ge8$.
3. In the third row $F_B(-2)=2$, forcing B to have sides $(3,3,4)$.
   This gives 36 vertices. A has sides at least $(2,5,5)$, giving at least 50.
4. Keep the bold row.
5. In the fifth row B needs a side of length three to reach $a=4$.
   But $F_B(-3)=F_A(-3)+3>0$ since every side of A is at least three.
6. In the last three pairs B also needs a side of length three. Now
   $F_A(-3)=9$, so all A sides are at least four and at least one
   is four (three factors at least two cannot multiply to nine).
   Thus $j\ge1$ and B needs at least two sides of length three to
   reach $j+4\ge5$. This would give $F'_B(-3)=0$, contradicting
   $F'_B(-3)=F'_A(-3)+6>0$.

Consequently the bold row gives the full criterion. Two distinct grids
are confusable exactly when, after ordering them appropriately, A admits
$(5,0,1)$, B admits $(6,0,0)$ and $F_B-F_A=z(z-1)$. Sufficiency follows
by expanding the products back into degree counts. Each signature fixes
the intact polynomial, so there cannot be a third grid. Even the parity
of the missing degree would distinguish the two possibilities.

## An infinite family

Take any $u\ge5$ congruent to 1 or 2 modulo 4, and set
$a=(u(u+1)-6)/4$. Choose side lengths

$$
A=(a,2a+2,2a+3),\qquad
B=(a+1,2a+2-u,2a+3+u).
$$

All lengths are at least five. Delete $(0,2,2)$ in A and $(2,2,2)$
in B, with coordinates starting at zero. The signatures are the two
required ones. The last two lengths in B have the same sum as in A.
Their product decreases by $u(u+1)=4a+6$, exactly the amount needed
for the full products to agree. The sum of the sides increases by one
and the sum of pair products changes by $(4a+5)-(4a+6)=-1$.
This proves the polynomial identity for infinitely many distinct sizes.

At $u=5$ the sides are $(6,14,15)$ and $(7,9,20)$.
Subtract one from each side to get the prime exponents. For degrees
3 through 6 the common damaged row is $(8,120,508,623)$.
To certify minimality the program enumerates sorted side triples
$2\le a\le b\le c$, $abc\le1260$, and all feasible signatures.
The first side is at most 10 since $11^3>1260$. The other bounds are
$ab^2\le1260$ and $c\le1260/(ab)$. Among 22,423 distinct observations
the sole collision is the pair above. This last minimality check is finite.

## What runs in SK

Let $x,y,z$ be the damaged counts at degrees 4, 5, 6. When there are
two solutions, `FixGrid` applies one of two inverse changes:

* for the face deletion return $(x-4,y+4,z+1)$,
* for the interior deletion return $(x,y-6,z+7)$.

The degree-three count stays at eight. The closed selector and reader
are defined in [Lesson 71](../book/en/primes.md#lost-grid). They use
saturating subtraction, which agrees with ordinary subtraction here.
These two changes apply to the ambiguous case. For an arbitrary histogram
`recover` on the host checks feasible signatures, restores a candidate
polynomial, divides out its linear factors and verifies that the sides
admit that signature. The bound for a candidate side is $2+[X^4]P/4$.
The proof and the general decoder are outside SK.

Run `python3 -B research/lost_grid.py`. Direct graph deletion checks 11,130
vertices over all sorted side triples from 2 to 8. The inverse is checked
on the generated observations through 150 original vertices. The program
tests 200 instances of the infinite family, with both SK branches replayed
by two reducers at $u=5,6$.
