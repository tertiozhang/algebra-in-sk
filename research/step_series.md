# How often can the first step be recovered?

[Enumerate shapes](step_shapes.py) · [Compute the series](step_series.py) · [Reconstruction](missing_step.md) · [Question counts](step_probes.md)

On n named states there are $n^n$ possible moves. Let $P_n$ count
distinct pairs $(F^2,F^3)$, and $U_n$ those with a unique preimage.
The same numerator answers two different probability questions.

| n | Unique given a uniformly chosen feasible pair | Unique given a uniformly chosen move |
|---:|---:|---:|
| 5 | 75.07% | 42.88% |
| 10 | 48.98% | 13.01% |
| 17 | 27.94% | 2.58% |
| 20 | 22.00% | 1.30% |
| 50 | 2.03% | 0.00133% |
| 100 | 0.0385% | $1.39\times10^{-10}$ as a probability |

The first column of probabilities is $U_n/P_n$, the second $U_n/n^n$.
Picking a move weights each pair by the number of answers it admits.
Both fractions decay exponentially, at different rates. These
probabilities use labeled functions. Sampling SK syntax by size or
preferring simple programs would give a different distribution.

## Turn the two rows into one decorated map

The forced part $h:Y\to Y$ and the sets $U_z$ of outsiders with
$A(x)=z$ determine both rows. Indeed $A|_Y=h^2$ and $B=hA$.
Write $m_z=|U_z|$. A child of z is a predecessor under h. A leaf has
no children. Write $r_z$ for the number of leaf children. The exact
conditions on the decorations are

* $m_z\ge1$ at a leaf, so it occurs in the image of A,
* $m_z\ge r_z$ elsewhere, for the [required intermediate states](missing_step.md).

These conditions suffice for every point of Y to occur. If there is
no grandchild, all children are leaves or there are none. Either
condition then supplies an outsider. Thus a decorated map satisfying
these tests is equivalent to one feasible pair. It does not choose
a particular root F.

**Quotient by simultaneous renaming.** A connected component of h
is a directed cycle with an unordered collection of incoming trees
at each vertex. Give each vertex weight $1+m_z$. A cycle vertex
already has a nonleaf predecessor on the cycle. Generate trees and
cyclic words by total weight, keeping one rotation of each word.
Reflections need not preserve arrow direction. Every outside group
can be permuted in $m_z!$ ways. Multiply these factors by all
subtree symmetries, factorials of multiplicities of identical child
trees, and the number of rotations fixing the word. These exhaust
the symmetries because a relabeling preserves the image of A and
therefore h. A connected shape of weight n contributes $n!$ divided
by its symmetry count in labeled pairs.

For connected counts $c_j$ the arbitrary set of components has
$a_0=1$ and $a_n=\sum_j\binom{n-1}{j-1}c_j a_{n-j}$ by choosing the
component of the first label. Weight each connected pair by its
[number of answers](step_counts.md) to count all moves. Components
cannot exchange arrows in a solution by the reconstruction proof.
The weighted total must be $n^n$. Requiring each component to be
unique counts unique pairs. Requiring equality of the two query
costs counts pairs where adaptation cannot help, since both costs
are sums of local charges and the differences are nonnegative.

| n | Connected shapes | Labeled pairs | Unique | Pairs with a strict query saving |
|---:|---:|---:|---:|---:|
| 5 | 11 | 1,785 | 1,340 | 60 |
| 7 | 52 | 345,541 | 216,552 | 20,370 |
| 10 | 651 | 2,655,855,910 | 1,300,876,650 | 241,881,660 |
| 17 | 311,266 | 76,469,504,628,223,399,905 | 21,366,320,285,120,098,592 | 12,873,371,885,382,162,432 |

## Direct counting without listing the shapes

Use exponential generating functions, where a count of n labeled
objects contributes $x^n/n!$. An unordered set of structures of
series D gives $\exp D$. A directed cycle with entries C gives
$\sum_{j\ge1} C^j/j$ by dividing ordered lists by their j rotations.
Thus a set of such cycles gives $1/(1-C)$. These are standard labeled
constructions, see [Flajolet and Sedgewick, Analytic Combinatorics](https://algo.inria.fr/flajolet/Publications/book061023.pdf).
The following restrictions implement this particular observation problem.

### All feasible pairs

Let $L=x(e^x-1)$ represent a leaf with a nonempty group of outsiders.
Set

$$
H=\sum_{m\ge0}\frac{x^m}{m!}\sum_{j=0}^m\frac{L^j}{j!}.
$$

This chooses m outsiders and up to m leaf children. Other incoming
trees have nonleaf roots. If D is their series and C is a decorated
cycle vertex, then $C=x H e^D$. Away from the cycle a nonleaf must
have a child, so $D=C-xe^x$. Consequently

$$
C=x H e^{C-xe^x},\qquad \sum P_n x^n/n!=(1-C)^{-1}.
$$

For efficient computation use $L^j/j!=x^j\sum_i S(i,j)x^i/i!$
where the Stirling numbers partition i labels into j nonempty sets.

### Unique pairs

Apply the [zero-question criterion](step_probes.md) by requiring every
charge to vanish. At a nonleaf with zero slack allow at most one leaf
child, with exactly one outsider if present. A nonleaf with positive
slack must be unary with a nonleaf child. Two such positive-slack
nonleaves cannot be adjacent, except a self-loop with one outsider
and no other child. A unary vertex with a single leaf child and
positive slack would require at least one question, so it is excluded.

Let $D_0$ count noncycle nonleaf roots with zero slack, D all
noncycle nonleaf roots, and $C_0$ zero-slack cycle entries. Then

$$
D_0=x((1+xL)e^D-1),\quad D=(1+L)D_0,\quad C_0=x+D_0.
$$

Here the L multiplying $D_0$ represents a unary root with a nonempty
outside group. On a cycle containing a zero-slack entry, each such
entry can be followed by at most one positive-slack unary entry.
Package these as blocks $W=C_0(1+L)$. The exceptional singleton
cycles have series $x^2$ and may occur independently. Thus

$$
W=x(1+L)(1+xL)e^{W-x(1+L)},\qquad
\sum U_n x^n/n!=e^{x^2}/(1-W).
$$

Both implicit equations determine their coefficients successively
because of the outer factor x. The code works with integers in the
exponential basis, using the derivative of an exponential for its
coefficient recurrence.

## Exponential rates

Write both equations as $w=G(x)e^{w-a(x)}$, with
$(G,a)=(xH,xe^x)$ or $(x(1+L)(1+xL),x(1+L))$. Let $\rho$ be the
first positive solution of $G(x)e^{1-a(x)}=1$ in each case.

For $0<x\le1/2$ the first factor $G e^{-a}$ increases, since
$H'\ge H$ (differentiate the exponential tails in the j-first sum)
and $1/x+1>e^x(1+x)$. The second increases since $a<1$ and both
$a e^{-a}$ and $1+xL$ increase. Rational bounds in the code give

$$
0.4273946546<\rho_P<0.4273946547,\qquad
0.4626653930<\rho_U<0.4626653931.
$$

These are the radii of the respective counting series. Below the
threshold the smaller positive solution w is less than one and at
least a, since $G\ge a$ and $a<1$. Iterating $D=G e^D-a$ from zero
has nonnegative coefficients ($G-a$ is nonnegative coefficientwise),
stabilizes each coefficient, and is bounded at that x by $w-a$.
The geometric series therefore converges. Immediately above the
threshold a finite sum would give a real solution of $we^{-w}>1/e$,
which is impossible.

For $b_n=[x^n] (1-w)^{-1}$, splitting sequences of positive-size
blocks at total size j shows $b_{j+k}\ge b_j b_k$. All $b_n$ are
positive. Superadditivity of the logarithms gives an actual nth-root
limit $1/\rho$. The extra factor $e^{x^2}$ preserves this limit by
the lower bound from its constant term and the unchanged radius.
Stirling's formula now gives

$$
\lim (U_n/P_n)^{1/n}=\rho_P/\rho_U\approx0.92377,\qquad
\lim (U_n/n^n)^{1/n}=1/(e\rho_U)\approx0.79513.
$$

These are asymptotic nth-root rates. No finite-n ratio is assumed.

## Reproduce

Run `python3 -B research/step_series.py --limit 500 --shapes 17`.
This computes the counts through 500, checks the two rational brackets
with positive Taylor series and explicit tails, and compares both
series through 17 with the independent enumeration of connected shapes.
For $0\le t\le1$ the omitted exponential tail after degree k is at
most twice the next term. For H the remaining inner sum is below 3.
The weighted shape totals also recover $n^n$ through 17. The default
test uses smaller bounds. These are host computations and mathematical
proofs about maps that can be represented by finite SK selector tables.
There is no priority claim.
