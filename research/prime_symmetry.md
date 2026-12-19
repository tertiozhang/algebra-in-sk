# How far can a symmetry of the middle survive?

[Previous example](middle_pairs.md) · [Lesson 69](../book/en/primes.md#prime-symmetry) · [Experiment](prime_symmetry.py) · [Turn a selector](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-symmetry)

The [classical divisor problem](https://pure.tue.nl/ws/files/4373475/597494.pdf)
asks for a partition into symmetric chains. A related line of work studies
[chains in quotients by permutations](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v22i2p35).
Here every divisor remains a separate point. We ask which sets of edges
in the original grid can survive the simultaneous renaming of several primes.

Use the [candidate exponent family](mirror_chains.md)
$E=(d-1,b,\ldots,b)$ with $d$ copies of $b$, $d=2^a\ge4$, $b$ positive
and even. A divisor has rank equal to its exponent sum. We require a
partition into chains multiplying by one prime per step, with endpoint
ranks summing to $H=d(b+1)-1$. Our construction also preserves the
partition under reversing each chain and complementing its divisors.

Set $k=(H-1)/2$. At each rank $k-j$, $0\le j\le k$, every divisor
must go up one step, and all images must be distinct. A relabelling
preserves the edges of that step exactly when the upward map commutes
with it. The long chain through 1 uses every prime, so it cannot itself
survive any nonidentity relabelling throughout. How early is failure forced?

## A sharp example with nine primes

For $E=(7,2,2,2,2,2,2,2,2)$, keep the first two primes fixed and turn
the remaining seven in a cycle. **There is a complete partition in
which the steps from ranks 11 and 10 both respect this rotation. No
partition can respect it at rank 9.**

The lower bound is a finite construction below. The upper bound takes
one point. The rank-9 divisor $(7,2,0,0,0,0,0,0,0)$ is fixed. Its only
possible successors increment one rotating coordinate, so none is fixed.
With primes in increasing order, this single obstruction is $2^7 3^2=1152$.

## General fixed-point obstruction

Suppose a permutation has prime order $p$ with $t$ disjoint cycles of
length $p$ among the equal coordinates, leaving $r=d-pt$ of them still.
The first coordinate is also still. Define

$$
g=\begin{cases}
(p-r(b+1))/2 & t\text{ odd and }p>r(b+1),\\
0 & \text{otherwise}.
\end{cases}
$$

**Theorem.** At step $j=g$ there is no equivariant upward injection.
For $0\le j<g$ the fixed vertices alone admit such an injection.
This identifies the first obstruction from fixed vertices. Moving
orbits may impose additional conditions. The upper bound needs only
symmetric chains, even without closure under complementation.

A fixed vertex has constant entries along each cycle. A fixed-to-fixed
edge must leave those entries untouched. Fix the common value on each
cycle and let $n$ be the sum of the $t$ chosen values. Every integer
from 0 to $tb$ occurs. The unmoved coordinates have total capacity
$L=d-1+rb$. Their deficit from capacity at the lower end of a step is

$$
D=L-k+pn+j,\qquad D_0=L-k=\frac{pt(1-b)+r(b+1)}2 .
$$

Write $w(D)$ for the number of ways to distribute the deficit in these
coordinates, zero outside $[0,L]$. We need $w(D)\le w(D-1)$ for each
choice of the cycle values. A violation in any single choice suffices.

### A width fact

For a box of integer intervals starting at zero, let $M$ be its largest
ceiling and $T$ the sum of the remaining ceilings. Its widths strictly
increase from deficit $-1$ through $\min(T,\lfloor(M+T)/2\rfloor)$,
are symmetric, and are constant on $[T,M]$ when $T\le M$.

For a proof, remove the largest coordinate. The remaining widths $v$
give consecutive differences $v(q)-v(q-M-1)$ by telescoping. For
$0\le q\le\min(T,\lfloor(M+T)/2\rfloor)$ the first term is positive.
If the second index is nonnegative, it is strictly smaller than both
$q$ and $T-q$, and smaller than $T-M'$ for the next largest ceiling
$M'\le M$. Induction and symmetry therefore give strict inequality.
In the plateau range each assignment to the remaining coordinates
has exactly one completion. One interval is the base case.

### Immediate failure

If $D_0\ge0$, take $n=j=0$. Then $D_0\le\lfloor L/2\rfloor$ since
$L\le H$, and $D_0=L-k\le L-M$ since $k\ge\max(b,d-1)\ge M$.
Thus the width fact gives a strict violation.

If $D_0<0$, let $D$ be the least nonnegative residue of $D_0$ modulo
$p$. It occurs for some $n\le tb$ since $D_0+ptb=k+1\ge p-1$.
We have $D\le p-1\le d-1$. If also $D\le rb$, the width fact gives
a violation again. Indeed $D\le L/2$ and the sum excluding any one
ceiling is at least $\min(d-1,rb)$.

* For $p=2$ the residue is zero, since $d$ is divisible by four and
  $b$ is even.
* For odd $p$ and even $t$, the residue is at most $r(b+1)/2\le rb$.
* For odd $p$, odd $t$ and $p\le r(b+1)$, it is at most
  $(r(b+1)-p)/2\le rb$.

These are exactly the cases $g=0$.

### Delayed failure

In the remaining case $p$ is odd, $r\ge1$, and $D_0<0$.
At $j=0$ the deficits are congruent to $-g$ modulo $p$.
For $0\le j<g$ all deficits in the box lie between $p-g+j$
and $tp-g+j$. These bounds are respectively greater than $rb$
and at most $d-1$. Incrementing the first coordinate therefore works
simultaneously for every fixed point. At $j=g$ choose
$n=(t(b-1)-1)/2$. This is an integer in $[0,tb]$ and gives $D=0$.
All unmoved coordinates are full. There is no fixed successor.

For $d=8,b=2$ the only prime order that can preserve the middle is 7.
Its gap is 2. For $d=8,b=4$ the bound drops to 1, and for $d=8,b\ge6$
every nonidentity permutation is excluded already at the middle,
since any such permutation has a power of prime order. For the constructed
$b=2$ example the group of permutations preserving the middle has order
exactly 7. Any prime divisor of its order occurs as an element order
by Cauchy's theorem, and $8!$ has just one factor of 7.

## Constructing the example

The program uses five ingredients.

1. On rank 11 remove the forced central point $(3,1,\ldots,1)$. Join
   $x$ to $y$ if $x$ can step to $E-y$. Pair orbits of equal size
   under the seven-cycle. An edge within a seven-element orbit cannot
   give an equivariant involution without fixed points. Save one edge
   between each matched pair of orbits and rotate it to recover all edges.
2. Restore the fixed point. Match rank 11 to rank 10, allowing a pair
   of partner chains to stop together via an edge between their two
   upper ends. Again match equal-sized orbits and lift the chosen edges.
3. For the remaining ranks drop the rotation requirement. Continue both
   arms of each pair or stop both, as in the [previous experiment](middle_pairs.md).
4. Append the reversed complement of the partner arm. Check all 52,488
   vertices, all steps, symmetric endpoint ranks and closure of all
   5,981 chains under complementation. Check the rotation condition
   edge by edge at ranks 10, 11 and 12, and its failure at 1152.
5. The matching routine searches for alternating paths. It may miss
   solutions. Failure would be unknown. The successful partition is
   independently checked by [audit](mirror_chains.py).

## SK interpretation and limits

[Lesson 69](../book/en/primes.md#prime-symmetry) represents a choice by
a nine-argument projection. `SpinSeven` is a closed SK term taking
a selector to another selector. For all nine choices and zero through
seven turns, two reducers compare the selected free name with the
rotated coordinate. Two choices stay fixed under one turn. Neither
is legal at 1152. This checks the local impossibility on the supplied
choice set. The host constructs the partition and the general proof
above is external to SK.

Run `python3 -B research/prime_symmetry.py`. An independent coefficient
count checks the formula in 1,068 cases for powers of two from 4 to 64,
even $b$ from 2 to 12 and every eligible prime order and cycle count.
We do not assert general existence of the partitions or claim priority.
