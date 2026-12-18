# How many moves are hidden between observations?

[Code](step_counts.py) · [Two- and three-step reconstruction](missing_step.md)

Fix the labeled maps $A=F^2$ and $B=F^3$. All compatible F have
identical powers from time two onward. Even infinitely many such
observations leave the following four moves indistinguishable.

```text
A = 00001   B = 00000

rank 0   00013
rank 1   00102
rank 2   00112
rank 3   00113
```

Count **functions on labeled points**, so different SK programs for
the same function count once. For an arbitrary feasible pair we can
count, condition on additional arrows, and recover the move at any
given rank using polynomially many integer operations.

## A sharp bound over all pairs

On n points the maximum is

$$
M(n)=\sum_{j=0}^{n-1}\binom{n-1}{j} j^{n-1-j}.
$$

Use $0^0=1$. For $n\ge3$ only pairs constant at the same point achieve
this bound. For $n=2$ each feasible pair has one answer.

**Attainment.** With A and B constant at r, the root r is fixed.
Choose j of the other points to point directly to r. Each remaining
point chooses one of those j as its destination. This counts labeled
rooted trees of height at most two with a specified root. The tree
count is known. Compare [OEIS A216255](https://oeis.org/A216255)
by summing a row and dividing by the n choices for its root.

**Upper bound.** Fix $Y=A(X)$ and $h=F|_Y$ as in the reconstruction.
For each nonempty $C_z=h^{-1}(z)$ in Y pick its least member as
default. Choose $r=\min Y$, which is itself a default. Here is an
injection from the answers for this pair into answers for the constant
pair at r.

* In the code send all of Y to r.
* Keep each arrow from an outsider to another outsider.
* For an outsider t pointing into Y, send it to r if some outsider
  points to t, or if its target is the default of $C_{A(t)}$.
  Otherwise keep its target.

Every code reaches r in two steps. Indeed, any outsider t used as
a destination must point into Y since $F(t)=A(x)$ for a predecessor
x. Its code points to r. To decode, restore h. For any outsider t
with an incoming arrow, that arrow was retained, so read $F(t)=A(x)$
from it. For each remaining outsider, a coded r means the default.
All other arrows decode literally. In particular, a retained nondefault
cannot be r. For $|Y|>1$ a point of Y other than r is forced to go
directly to r in every code. When $n\ge3$ some height-two tree sends
it via a third point. Hence the bound is strict. If $|Y|=1$ the
constant pair is forced.

## Counting one specified pair

Use the [same lists](missing_step.md). An outsider in $U_z$ either
goes directly to $y\in C_z$ or goes to an outsider that goes to z.
Let $m_z=|U_z|$ and let $t_y$ count the outsiders **pointing directly
to y**. All those outsiders belong to $U_{h(y)}$. With the counts
fixed, write $u=\sum_{y\in C_z}t_y$. The number of ways to fill $U_z$ is

$$
\binom{m_z}{u}\frac{u!}{\prod_{y\in C_z}t_y!}\ t_z^{m_z-u}
\qquad (u\le m_z).
$$

First choose the direct slots in every list and assign their targets.
The remaining slots now have named destinations available. Each
can choose independently, even on a cycle, since the direct slots are
disjoint from the remaining slots. Multiply over z and sum over counts.

To avoid enumerating all vectors at once, process leaves of h towards
their cycles. A child y supplies a vector indexed by $t_y$. Combine
groups of children by the labeled convolution

$$
(p*q)_u=\sum_{i+j=u}\binom{u}{i}p_i q_j
$$

truncated to $m_z$. The initial vector is $[1]$. Finish a vertex by
summing $\binom{m_z}{u}p_u t_z^{m_z-u}$ over u for each possible
$t_z$ from 0 to $m_{h(z)}$. Only the cyclic vertices remain.
At each one hold out its unique cyclic predecessor. For i direct
slots assigned to that predecessor, choose the slots in
$\binom{m_z}{i}$ ways and finish with $m_z-i$ slots. The resulting
matrix has row i and column $t_z$. Multiply in forward cycle order
and take the trace, including for a self-loop. This sums over exactly
the indices shared at adjacent vertices and closes the last index.
Multiply over components. Each vector and matrix dimension is at
most $n+1$, so even a loose bound of $O(n^4)$ integer operations
suffices for one count with precomputed binomials. The implementation
uses `math.comb` on demand.

**Additional clues.** Pinning $F(x)=t$ with both points outside Y
also pins $F(t)=A(x)$, which lies inside Y. Reject conflicting
requirements, wrong forced arrows and wrong two-step values.
Remove fixed slots from their respective lists. In the power factor
only, add the number of already fixed direct arrows to z to $t_z$.
This counts completions with those exact clues. The exponent still
counts only free slots. Rank and unrank use these counts as sizes
of consecutive lexicographic blocks. For 30 points and the constant
pair there are 735,452,644,411,097,903,203,941,148 moves. The test
retrieves number $10^{20}$ (starting at zero) and recovers its rank
without generating the preceding moves.

## An SK operator for the maximum

Allow k additional named destinations that already lead to the root.
Write $E_m(k)$ for the count on m remaining points. Inspect one
distinguished point. It can lead to the root, to an existing destination,
or to one of m others that must itself lead to the root.

$$
E_0(k)=1,\qquad
E_{m+1}(k)=E_m(k+1)+kE_m(k)+mE_{m-1}(k+1).
$$

At $m=0$ the last term contributes zero. $M(n)=E_{n-1}(0)$.
Using the [iteration numerals](natural_numbers.py), store **functions**
in the state. Brackets denote abstraction into S and K.

```text
Base       = [g] g 0 (K 1) (K 0)
Update m f p x = Plus (f (Next x)) (Plus (Times x (f x)) (Times m (p (Next x))))
Shift t g  = t ([m f p] g (Next m) (Update m f p) f)
Bound m x  = m Shift Base ([i f p] f x)
```

Inductively the state holds m, $E_m$ and $E_{m-1}$, with a dummy
zero function initially. `Bound` has 219 S/K leaves. The host implements
the general conditional count and indexing. The SK term computes
the extremal count, without reading the host counts.

## Reproduce

`python3 -B research/step_counts.py` checks the injection and counts
against all moves through six states, every partial assignment including
inconsistent ones for every feasible pair through four, and rank in
both directions for all moves through five. It also reduces `Bound`
for $k=0$ through nine states and $k=1,2,3$ through six.
The nine-state answer 41,393 takes 1,560,084 ordinary contractions.
A ten-state unary replay hit the native workspace limit in a separate
trial. Its status was unknown, even though the host formula gives
293,608. The checks support the proofs and make no priority claim.
