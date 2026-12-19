# Deleting a vertex of known degree leaves just one exceptional dimension

[Previous problem](lost_grid.md) · [Lesson 72](../book/en/primes.md#known-degree) · [Proof experiment](known_degree.py) · [Try five checks](https://tertiozhang.github.io/algebra-in-sk/#numbers/known-degree)

Take a box of integer points with side lengths $m_i\ge2$. Edges are
single unit steps along the axes. In the divisor model the sides are
one more than the prime multiplicities. Delete one vertex and its
incident edges. Keep only the histogram of the remaining degrees and
the **original degree $t$ of the deleted vertex**. The dimension can
also be unknown.

**Theorem.** These data determine the multiset of side lengths, with
one possible exception. In dimension four, at $t=8$, there can be two
answers. In every such ambiguity either all eight former neighbours
originally had degree eight, or exactly four had degree seven and the
rest eight. Both answers occur together for infinitely many histograms.
This recovers no prime names and makes no claim to locate the missing
point. No priority claim is made.

## Recovering the dimension

The empty observation comes from the singleton box. Otherwise let $j$
be the smallest surviving degree. If $t=1$ or $j=0$ the dimension is
one. In all other cases, if there are at most $j+1$ cards of degree
$j$, the dimension is $j+1$. Otherwise it is $j$.

Indeed in dimension $r\ge2$ the old minimum is $r$ at the $2^r$ corners.
A new degree $r-1$ can come only from a corner adjacent to the deletion.
A deleted corner touches at most $r$ corners. A noncorner touches at most
two, since it must be interior on just one axis to touch any corner.
If no corner falls in degree, at least $2^r$ vertices have degree $r$:
even a deleted corner then has $r$ neighbours falling to degree $r$.
Since $2^r>r+1$, the rule follows. On a path with $t=2$ and no isolated
survivor there are four surviving leaves.

## Reducing two explanations to one polynomial identity

Use the [one-card change formula](lost_grid.md). Write $s=t-r$ for
the number of interior coordinates and $u=r-s$ for the endpoints.
Let $a$ and $c$ count neighbours originally of degree $t-1$ and $t+1$.
If $k$ sides have length two, then $c=u-k$. Write $P(X)$ for the
intact degree polynomial. It equals $X^r\prod_i(2+(m_i-2)X)$ and
has degree $t+c$. The observed polynomial is

$$
Q=P-X^t+(1-X)(aX^{t-2}+(t-a-c)X^{t-1}+cX^t).
$$

We can assume $r\ge2$. Suppose two explanations give the same $Q$.
They have the same $c$. Otherwise the larger $c$ must be one, since
the correction has degree at most $t+1$. The leading coefficient of
the corresponding $P$ must then be one, so all sides have length
three. The other box has another side of length two and hence an even
vertex count, impossible.

If $a$ agrees too, $P$ agrees and its linear factors give all the
lengths. Order two distinct explanations so $a_B>a_A$. Then

$$
P_A-P_B=(a_B-a_A)X^{t-2}(1-X)^2.
$$

Put $F(z)=\prod_i(z+m_i)$. Divide by $X^{2r}$ and set $z=2/X-2$.
We get

$$
F_A-F_B=\lambda z^2(z+2)^u,\qquad
\lambda=(a_B-a_A)/2^{u+2}.
$$

The leading coefficient on the right is a positive integer. Equal
monic leading terms on the left force $s\ge3$. Cancel the common
$k$ factors $z+2$, writing the remaining products as $G_A,G_B$.
Now $G_A-G_B=\lambda z^2(z+2)^c$ and all remaining sides are at least
three.

**A bound on the coefficient.** Box B has at most one side of length
three. If it has any, evaluating at $-3$ forces $c$ even since
$G_A(-3)\ge0$. The derivative of $\lambda z^2(z+2)^c$ there is
$-\lambda(6+9c)$. As $G'_A(-3)\ge0$, $G'_B(-3)>0$, ruling out a double
root. Only an interior coordinate on a length-three side can contribute
two to $a_B$. All other interior coordinates contribute at most one.
Consequently

$$
1\le\lambda\le(s+1)/2^{u+2}.
$$

## A short prime interval rules out every large dimension

Write $h=s-2$. The first unequal coefficient of the monic products
$F_A,F_B$ is the elementary symmetric sum of index $h$. Its difference
is $\lambda$. By Newton's identities the power sums agree up to index
$h-1$ and differ at $h$ by $\pm h\lambda$. One can see this by taking
the logarithmic derivative of $\prod_i(1+m_i T)$ as a formal series.
The coefficient of $T^{h-1}$ in the difference of logarithmic
derivatives is $h\lambda$. This is the equal-sums-of-powers device
discussed in [Borwein's Prouhet–Tarry–Escott chapter](https://www.math.ucla.edu/~pak/hidden/Courses/Borwein-TEP.pdf).

If $h\ge3$ choose a prime $h/2<p<h$. For $h=3$ take 2, otherwise
apply [Bertrand's postulate, proved here by Erdős](https://www.renyi.hu/~p_erdos/1932-01.pdf)
to $\lfloor h/2\rfloor$. For every integer $x$,
$x^h\equiv x^{h-p+1}\pmod p$ by Fermat's little theorem.
The lower sums already agree. Hence $p$ divides $h\lambda$.
It cannot divide $h$, and
$\lambda\le(h+3)/4\le h/2<p$. Contradiction.

This leaves $s=3,4$. The coefficient bound forces $u=0$ and
$\lambda=1$ in both cases, so $r=s$ and $a_B-a_A=4$.
In fact B cannot have a side of length three. If it did,
$\prod_{m\in A}(m-3)=9$, with three or four positive factors.
For three factors A has at least one side of length four, and for four
it has at least two. Each such interior coordinate contributes one
to $a_A$. Thus $a_A\ge s-2$, contradicting $a_B\le s+1$.
Without a three, $a_B\le s$, leaving precisely $s=4,a_A=0,a_B=4$.

Conversely, two four-dimensional boxes with $F_A-F_B=z^2$ and these
feasible signatures produce identical observations. There can be at
most two answers since each signature determines its own $P$.

## Constructing infinitely many exceptions

Look for three pairs of lengths, with a common product $P$ and
consecutive sums $S-1,S,S+1$. For $Q(z)=z^2+Sz+P$ the middle pair
twice gives $Q^2$, while joining the outer pairs gives
$(Q-z)(Q+z)=Q^2-z^2$. Grouping pairs by product and sum in the range
5 to 18 finds $(12,12),(9,16),(8,18)$.

For an infinite family start with $(x,w)=(7,5)$ and repeat
$(x,w)\mapsto(3x+4w,2x+3w)$. This preserves $x^2-2w^2=-1$
by expansion and strictly increases both entries. Set $u=(x-1)/2$
and $v=u(u+1)$. Then $w^2=2v+1$. The pairs are

$$
(v,v),\quad (u^2,(u+1)^2),\quad (v+1-w,v+1+w).
$$

All have product $v^2$ and their sums increase by one. The smallest
entry is at least eight since $v\ge12$ and $v+1-\sqrt{2v+1}$
increases there. Delete $(2,2,2,2)$ from the doubled middle pair and
$(1,1,1,1)$ from the combined outer pairs, numbering from zero.
These realize the two signatures.

In the first example both boxes have 20,736 vertices. For degrees
4 through 8 the original histograms are $(16,336,2548,8232,9604)$
and $(16,336,2544,8240,9600)$. After deletion both read
$(16,336,2548,8240,9595)$.

## A sharp five-query SK test

Given an ambiguous observation, allow one query to reveal one former
neighbour's original degree. The eight cards have no further labels.
Any five must contain a seven in the four-sevens case. Four eights are
possible in either case, even for adaptive queries, since the responding
positions can always be filled with eights first. Thus five individual
queries are necessary and sufficient in the worst case. A single global
yes-or-no question about whether any seven exists also suffices if that
different observation is available.

[Lesson 72](../book/en/primes.md#known-degree) gives `CheckFive` as
a closed SK expression. The first seven selects `four` even when later
inputs remain open. Five eights select `none`. The host generates the
test by composing selectors. The classification and number-theoretic
argument above are external proofs.

Run `python3 -B research/known_degree.py`. A direct vertex count checks
both grids in the example. Polynomial checks cover 20 pairs from the
recurrence. An independent bounded scan covers 398,398 feasible signatures
for sorted sides 2 through 9 in dimensions 0 through 8. That small side
range contains no ambiguity. The first example above lies outside it.
Two reducers test all 71 card patterns at each prefix length 1 through
5 and the first-seven cases with an unread suffix. The browser also
checks empty prefixes. No general proof depends on the finite scan.
