# Seven branch states, 25 transformations and four tests

[Lesson 77](../book/en/primes.md#tree-states) · [Add a new parent](https://tertiozhang.github.io/algebra-in-sk/#numbers/tree-states) · [Search and verification](tree_states.py) · [Prime-pair coefficients](edge_bound.md)

Use one vertex per distinct prime and one edge per prime-pair rule.
Restrict the graph to a tree with a chosen root. The observable is
the inclusion-exclusion coefficient of the full LCM. Give a single
vertex with no rules score zero. In each graft we use disjoint trees,
renaming primes as needed.

Let `.` be a single vertex. Write `(xy)` for joining the roots by an
edge and keeping the root of $x$. Every rooted tree can be built this
way by attaching its branches one at a time. A **context** is such
an expression with exactly one vertex placeholder `?`, into which an
entire rooted tree can be substituted. We compare scores after every
such substitution or attachment. Prime names, the LCM itself, other
coefficients, reduction cost and arbitrary SK observations are outside
this equivalence.

## A complete test for replacing a branch

Recall $F(T)=\sum_I(-1)^{|I|}$ over independent vertex sets, including
the empty set. For a tree with $n$ vertices and root $r$, define

$$
(a,b)=(-1)^{n+1}\big(F(T-r),F(T-N[r])\big).
$$

Here $N[r]$ includes the root and all its neighbours. The current
score is $a-b$ by the [previous proof](edge_bound.md). This pair is
a signed version of the rooted bracket of Cutler and Kahl,
[A note on the values of independence polynomials at −1, pp. 2–3](https://arxiv.org/pdf/1410.7726#page=2).
We use their bookkeeping with the sign adjusted for the arithmetic
observable. No priority claim is made.

A point has pair $(1,1)$. For rooted trees with pairs $(a,b)$ and
$(c,d)$, grafting the second onto the first gives

$$
(a,b)*(c,d)=\big(a(d-c),-bc\big).
$$

Deleting the first root leaves the whole second tree. Deleting its
closed neighbourhood leaves the second tree minus its root. The
independent-set sums multiply across disjoint parts. Combining the
two size signs introduces the minus sign in both products before
simplification.

A new parent thus acts by $R(a,b)=(b-a,-a)$, with $R^3=1$. The
score after one new parent is $b$. So **two scores recover the pair**
by adding the scores for $a$ and taking the second score for $b$.
Equal pairs agree after all further grafts by the formula. Unequal
pairs are distinguished by the tree itself or by one parent.

Both entries and their difference lie in $\{-1,0,1\}$ by the forest
argument in the preceding proof. This leaves seven possible pairs.
Each occurs, so every compositional summary that always predicts the
score needs at least seven distinct states.

| State | Pair | Now | One parent | Smallest example | Vertices |
|---|---|---:|---:|---|---:|
| A | (1,1) | 0 | 1 | `.` | 1 |
| B | (0,−1) | 1 | −1 | `(..)` | 2 |
| C | (−1,0) | −1 | 0 | `(.(..))` | 3 |
| D | (−1,−1) | 0 | −1 | `(.(.((..).)))` | 5 |
| E | (0,1) | −1 | 1 | `((..).)` | 3 |
| F | (1,0) | 1 | 0 | `(.((..).))` | 4 |
| G | (0,0) | 0 | 0 | `((..)(..))` | 4 |

C and E are the same three-vertex path rooted differently. The rules
6 and 15 have score −1. Adding 14 at one end gives score 0, while
adding 21 at the middle gives +1. Forgetting the root would merge these
cases. G, by contrast, absorbs every graft on either side.

## What a tree with one hole can do

Use column vectors and put $D_s=\operatorname{diag}(s_1,s_2)$.
A hole on the left of a graft with a fixed tree $y$ gives $D_{Ry}$.
A hole on the right with fixed $x$ gives $D_xR$. Following the unique
path from the hole therefore gives a product of $R$ and the seven
diagonal maps. Conversely $R$ is obtained by adding a parent, and
every $D_s$ is available since $R$ permutes the states.

The nonzero states are the two unit vectors and their sum, with
both signs. They occupy three lines. The rotation cycles the lines.
The seven diagonal maps consist of zero, the two signed identities
and both signs of the two coordinate projections. This gives exactly:

* six invertible maps $\pm R^i$ for $0\le i<3$,
* eighteen maps of rank one $\pm R^i P R^j$ for $0\le i,j<3$,
  where $P(a,b)=(a,0)$,
* one zero map.

Indeed the other coordinate projection is obtained by rotating the
image and kernel of $P$ independently, then choosing the sign.
To check the scale, each nonzero state is sent to zero or a nonzero
state. On a fixed image line this leaves just the two possible signs.
Products stay on the list since $P R^i P$ is zero or $\pm P$.
The nine image-kernel choices distinguish the nine unsigned rank-one
maps. The states span the plane, so distinct matrices act differently
on at least one reachable input. This proves completeness for contexts
of arbitrary size.

## Can we identify a hidden context by trying it?

In one test supply a tree and observe the final score. A known outer
context may be added before observing it. Each trial uses the unknown
context once. Four tests suffice and are sometimes necessary, even
if later tests depend on earlier outcomes.

For sufficiency, use A and B as inputs. On each, observe the output
with and without an extra parent. This determines two output vectors.
A and B are linearly independent, so the matrix is determined.

For necessity, the known outer context followed by scoring gives a
linear functional. It is either zero or vanishes on just one of the
three lines, since this is true of the score and is preserved by
precomposition with every matrix on the list. With a nonzero input
and nonzero functional, **13 maps give zero**. These consist of the
zero map, two invertible maps taking the input line to the functional's
kernel, six rank-one maps killing the input, and four other rank-one
maps with image in the kernel. A trivial test leaves all 25. After
a zero result two further tests can separate at most nine cases.
So three trials cannot suffice. A finite cross-check from `research/`:

```python
from tree_states import STATES, CONTEXTS, score
from collections import Counter

assert all(Counter(score(f[i]) for f in CONTEXTS) == {-1: 6, 0: 13, 1: 6}
           for i in range(6))
assert len({tuple(value for a, b in f[:2] for value in (a-b, b))
            for f in CONTEXTS}) == 25
```

## Search, compression and SK reduction

The pair formula and the choice to represent a state by a seven-way
selector are supplied by hand. The program closes the singleton under
grafting, retaining the least vertex cost per pair. It then closes the
identity context under grafting a known tree to either side, retaining
the least number of added vertices per transformation. Equal effects
are interchangeable and costs add, so replacing a subexpression by a
cheaper representative cannot spoil a solution. At a fixed point,
induction on the expression proves minimality. There are finitely many
states and costs decrease strictly whenever an existing entry changes.

| Least added vertices | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Transformations | 1 | 2 | 5 | 8 | 6 | 2 | 1 |

Thus every branch has a representative with at most five vertices and
every context with at most six added vertices. Both bounds are tight.
The last context can be written `(D(.?))` using the representative D
above. It acts as $-R^2$. The bounds refer to vertices in this grammar,
not to SK leaf counts.

The table is compiled into one closed SK term `Graft`. Replace every
dot by `TreeA` and every pair by an application of `Graft` to its two
subtrees. This uses only tree syntax. The host need not decide how to
prune leaves or compute any subtree scores. The [lesson](../book/en/primes.md#tree-states)
gives all definitions. The G row directly returns G without consulting
the right input. In particular `Graft TreeG unfilled` normalizes to
`TreeG` even with an open name. Absorption on the other side follows
for all seven states, without claiming that an arbitrary open left
argument will reduce.

Run `python3 -B research/tree_states.py`. All 49 pairs reduce to their
actual closed selector normal forms. The program tests all 25 smallest
contexts on all seven representative trees through SK. Separately it
enumerates 626 ordered expressions through eight vertices, comparing
their SK states and scores with the recurrence and the previous graph
algorithm. Enumeration of 1,275 expressions with one marked position
through six added vertices checks every minimum cost. All reductions
finished within 50,000 steps per call. The general proofs above are
external mathematical arguments.
