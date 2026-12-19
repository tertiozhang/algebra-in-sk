# An edge bound with a gap for prime-pair rules

[Lesson 76](../book/en/primes.md#edge-bound) · [Seven graphs](https://tertiozhang.github.io/algebra-in-sk/#numbers/edge-bound) · [Program](edge_bound.py) · [Unrestricted rules](overlap_weight.md)

Let each of $m\ge1$ distinct divisors be a product of **two different
primes**. Keep the positive integers divisible by at least one divisor.
Write $M$ for the LCM of the rules. As in the preceding experiment,
merge equal intersections in inclusion and exclusion. What coefficient
$c_M$ multiplies the indicator of the multiples of $M$?

Make a simple graph $G$ whose vertices are the primes that occur.
Each rule joins its two primes. There are no isolated vertices in the
initial graph. The number of available primes is unrestricted.

## The answer for a fixed number of rules

Write $m=3k+r$ with $0\le r<3$. Then

$$
|c_M|\le 2^k,\qquad
|c_M|\ne 2^k\ \Longrightarrow\ |c_M|\le \tfrac34\,2^k.
$$

Here are **all** ways to attain the first bound up to renaming primes.
All components in each description are disjoint.

| Remainder | Components |
|---|---|
| 0 | $k$ triangles |
| 1 | $k$ triangles and one edge |
| 2 | $k$ triangles and either two separate edges or a two-edge path |
| 2 with $k\ge1$ | $k-1$ triangles and a diamond (four mutually joined vertices with one edge removed) |

For $k\ge2$ the second bound is also attained. Start with $k$
triangles and $r$ separate edges. Replace two triangles by the
complete graph on four vertices. It has six edges and score $1-4=-3$
in place of $(-2)^2=4$. In particular nine rules admit magnitudes
eight and six but never seven. The interval property for unrestricted
divisors no longer holds.

## Turn intersections into independent sets

An independent set contains no pair joined by an edge. Include the
empty choice. Put

$$
F(G)=\sum_{A\text{ independent}}(-1)^{|A|},\qquad
c_M=(-1)^{|V(G)|+1} F(G).
$$

To see the second identity, a group of edges has LCM $M$ exactly when
it touches every vertex. Its sign is minus $(-1)$ raised to the
number of edges selected. Enforce coverage by inclusion and exclusion
over the vertices missed. For a set $T$ required to be missed, sum
over all subsets of edges in the remaining graph. This alternating
sum vanishes unless no edge remains, when it is one. Thus $V\setminus T$
must be independent. Replacing $T$ by its complement gives the sign above.

The score $F(G)$ is the independence polynomial at $-1$. Its vertex
recurrence and the forest case are classical. See Levit and Mandrescu,
[The independence polynomial of a graph at −1](https://arxiv.org/abs/0904.4819).
For a related extremal question based on the number of vertices, see
Adamaszek, [Extremal problems related to Betti numbers of flag complexes](https://arxiv.org/abs/1109.4775).
We give a direct proof in terms of the edge count. No priority claim
is made.

## A local calculation

Keep isolated vertices during recursive calls. Write $N[v]$ for a
vertex $v$ together with all its neighbours. Choices that skip or
take $v$ give

$$
F(G)=F(G-v)-F(G-N[v]).
$$

The empty graph on no vertices scores one. An isolated vertex cancels
every choice with its partner, giving zero. Independent choices in
separate components give a product. In particular a forest always
scores 0 or $\pm1$. Indeed if a leaf has neighbour $w$, deleting $w$
leaves the leaf isolated, so only $-F(G-N[w])$ survives. Continue until
an isolated vertex or the empty graph appears. This also decides
vanishing for forests without enumerating independent sets.

## Proof of the bound, gap and equality cases

Induct on the number of vertices. Use $B(m)=2^{\lfloor m/3\rfloor}$.
The empty graph is extremal at zero edges, and a nonempty graph
with an isolated vertex has score zero. For a disconnected graph,
multiply the component bounds. If the component edge counts have
remainders modulo three adding to at least three, their bounds already
multiply to at most $B(m)/2$. Otherwise their product is $B(m)$,
and falling short in any component gives at most $3B(m)/4$ by
induction. Thus it suffices to classify connected extremizers and
combine them with the sum of remainders at most two.

**Maximum degree at most two.** A connected graph is a path or a
cycle. On paths with $j$ vertices, write $P_j$ for the score.
The first values are $P_0=1,P_1=0$ and
$P_j=P_{j-1}-P_{j-2}$ for $j\ge2$. The values repeat every six
steps. A cycle of length $j\ge3$ scores $P_{j-1}-P_{j-3}$.
A triangle scores $-2$, cycles of lengths four and five have
magnitude one, and longer cycles have magnitude at most two.
Consequently the only connected maximizers here are a single edge,
a two-edge path and a triangle. All other magnitudes are at most
half the bound.

**A vertex of degree at least three.** Pick such a vertex $v$,
let its degree be $d$, and put $H=G-N[v]$. The first branch $G-v$
loses $d$ edges, hence contributes at most $B(m)/2$ in magnitude.
If it has an isolated vertex, its contribution is zero and the other
branch is also bounded by $B(m)/2$. Otherwise every neighbour of $v$
still has an incident edge in $G-v$. Let $t$ count edges of $G-v$
incident to at least one such neighbour. We have $t\ge\lceil d/2\rceil$.
The second branch loses $d+t$ edges, so if $d+t\ge6$ the two
magnitudes sum to at most $B(m)/2+B(m)/4$.

Only $d=3,t=2$ remains. Two edges must touch all three neighbours.
There are exactly two possibilities.

* The edges form a path on the three neighbours. They cannot connect
  to a further vertex. By connectedness $G$ is the diamond. Deletion
  leaves a two-edge path, closed-neighbourhood deletion leaves the
  empty graph, and the score is $-1-1=-2$ at five edges.
* One edge joins two neighbours. The third neighbour is attached to
  a vertex $w$ of $H$. In $G-v$ there is a separate single edge
  of score $-1$ and a leaf on $w$. The leaf calculation cancels
  that sign and gives $F(G-v)=F(H-N_H[w])$. If $w$ is isolated in
  $H$, then $F(H)=0$. Otherwise deleting its closed neighbourhood
  removes at least one more edge beyond the five already lost.
  Thus the first branch is bounded by $B(m)/4$ in this latter case
  and the second by $B(m)/2$.

This proves the gap and exhausts the connected cases. The component
rule gives exactly the four rows of the table.

## What runs in SK

The host recursively selects a component split, a leaf reduction or a
vertex deletion. It memoizes by the remaining vertex set. It compiles
an expression using zero, one, sign reversal, subtraction and product,
including the final sign adjustment. The numerical outcome is never
fed to the compiler. Structural simplifications remove many branches
but the recurrence can still have exponential cost.

The operators reuse [signed actions](stream_integers.py). A positive
step uses $p$ and a negative one $d$. Reversing the arguments
negates the value. Concatenation adds values. To multiply, each
positive step runs the second program and each negative step runs
its reverse in sign. These action identities follow by induction on
the word. In bracket notation the main operations are

```text
EdgeOne   = [p d x] p x
EdgeNeg   = [u p d] u d p
EdgeSub   = [u v p d x] u p d (v d p x)
EdgeTimes = [u v p d] u (v p d) (v d p)
```

The compiler uses addition with a negated operand for subtraction.
The [lesson](../book/en/primes.md#edge-bound) expands a triangle
by subtraction and two triangles by multiplication. The program
obtained from the graph runs on a nine-place SK dial. Its two
rotations are inverses, so only the signed total modulo nine matters.
For every displayed example $m\le7$, so the bound certifies a unique
integer from $-4$ to $4$. For larger magnitudes this dial alone would
be ambiguous. The graph proof and compilation strategy are external.
The SK reductions calculate the seven coefficients.

Run `python3 -B research/edge_bound.py`. Independent enumeration of all
vertex subsets checks the recurrence, the gap and the equality test on
all 33,867 labelled simple graphs with one through six vertices,
including isolated vertices. There are 94 equality cases in this
finite check. The two sharp constructions are tested for $2\le k\le9$
and all remainders. For the seven examples we also compare the
[LCM union calculation](overlap_weight.py) with the graph formula and
the SK dial. The web test instead enumerates edge subsets. The SK
limit is 50,000 contractions per example. None ran out of steps.
