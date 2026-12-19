# Free choice at the middle, constrained choices one level down

[Previous theorem](chain_tickets.md) · [Lesson 68](../book/en/primes.md#middle-pairs) · [Program](middle_pairs.py)

Take a number with five distinct named primes and exponent vector
$E=(3,b,b,b,b)$, $b=2h\ge2$. A divisor is an exponent vector, its rank
is the sum of its entries, and $C(x)=E-x$. We require a partition into
chains increasing by one prime per step, with endpoint ranks summing to
$4b+3$. Reversing each chain and applying $C$ must preserve the family.
The [classical result on divisor chains](https://pure.tue.nl/ws/files/4373475/597494.pdf)
concerns symmetric chains without this extra requirement.

Write $k=2b+1$. Each chain crosses from rank $k$ to rank $k+1$.
A **central pairing** is an involution $P$ on rank $k$ with
$x\le C(P(x))$ coordinatewise and fixed point $(1,h,h,h,h)$.
It specifies the central edges $x\to C(P(x))$. This is the only possible
fixed point since the sum of the two endpoints of a fixed edge is $E$.
The chain through 1 must be fixed.

* For **$b=2$**, all 716,160 central pairings extend to complete partitions.
  This is a finite computer-assisted result, counting pairings, not partitions.
* For **every even $b\ge2$**, any central pairing has 24 distinct relabellings
  of the four equal-exponent coordinates. Also, given any such pairing,
  there are choices of the correct number of pairs to stop immediately
  that cannot extend. The second fact contrasts with the two-row case.
* Whether every central pairing extends for larger $b$ is open here.
  No claim of priority is made.

## Why all 24 relabellings are distinct

Suppose a nonidentity permutation commutes with the central edges. Taking
a power, we can assume it is a transposition, a product of two disjoint
transpositions, or a three-cycle. The edges give an equivariant bijection
from lower to upper middle rank, hence a bijection on fixed vertices.
A fixed vertex has equal entries along each moved cycle. An edge between
fixed vertices cannot increment a moved coordinate. Thus the bijection
must preserve each choice of values on the moved cycles.

Choose those values to leave a small deficit $d$ from the maximum sum
of the unmoved coordinates at the lower middle rank. The upper rank
requires deficit $d-1$ in the same coordinates.

| Cycles | Chosen common values | Unmoved ceilings | Lower deficit |
|---|---|---|---:|
| one swap | 0 | $3,b,b$ | 2 |
| two swaps | $h-1,h$ | $3$ | 0 |
| three-cycle | $a=\lceil(b-2)/3\rceil$ | $3,b$ | $2-b+3a$ |

In every row $0\le d\le2$, so ceilings do not constrain the deficits.
With $s$ unmoved coordinates there are $\binom{d+s-1}{s-1}$ ways
to distribute a nonnegative deficit and no ways for a negative one.
The lower count is strictly larger in each row, a contradiction.

## Checking every central pairing at b = 2

The lower widths are $1,5,15,31,49,61$. Remove the forced fixed point.
On the remaining vertices join $x$ and $y$ if $x+y\le E$. Pick an
unpaired vertex with the fewest remaining neighbours and branch over
all of them. Distinct branches assign different partners to the same
vertex. This exhausts the pairings without repetitions. The program
checks that their union is exactly 29,840 disjoint orbits of size 24.

For one representative per orbit the program constructs five certificates.
From rank $j$ to rank $j-1$, each upper vertex either stops or is sent
to a covered lower vertex. The checker requires all of the following.

1. Every lower vertex is reached once, by a legal edge.
2. A stopped vertex has a distinct partner that also stops.
3. The partner of every continuing vertex continues. Their images
   inherit the partnership, with the fixed vertex still fixed.

Each continuing arm acquires a new bottom. These checks imply by induction
that the paired arms have equal length, the fixed arm reaches rank zero,
and all lower vertices occur exactly once. Append the reversed complement
of the partner arm to each arm. This covers the upper half once, uses the
prescribed middle edges, and gives symmetric endpoints. Relabelling
transports these certificates to each orbit. The matching routine is a
heuristic for finding witnesses. Failure to find one would leave the
case unresolved. All representatives passed.

## Six obstructions at the first descent

Let $c_j$ count quadruples in $[0,b]^4$ summing to $2b-j$. By symmetry
the middle width is $c_0+2c_1+c_2$ and the preceding width is
$c_0+c_1+c_2+c_3$. The number of pairs that must stop is

$$
(c_1-c_3)/2=4b-2.
$$

Indeed $c_j=\binom{2b-j+3}{3}-4\binom{b-j+2}{3}$ for $j=1,3$ by
excluding a coordinate above $b$, with a binomial coefficient zero when
the top is too small. No two coordinates can exceed the ceiling.

Take $u=(0,b,b,0,0)$ at rank $k-1$. It has just three immediate successors,
obtained by incrementing coordinate 1, 4 or 5. None is fixed. No two can
pair since their sum exceeds $E$. Stopping these three pairs strands $u$.
The quota is at least six, and we can fill the remaining positions with
arbitrary other pairs. Permuting the last four coordinates gives six
such tests. This shows that a locally valid middle pairing and a correct
stopping quota alone are insufficient.

The six triples have a simple overlap pattern. Successors of different
corners are distinct since $b\ge2$. Two successors with first coordinates
summing to less than 2 cannot pair, since their sum must be $E$ minus
one unit. The only possible shared decision comes from two first-coordinate
increments on complementary corners. There are three disjoint opportunities
for this to occur. Call the number used $r$.

For $b=2$ there are 30 pairs and six stops. One forbidden triple is
contained in $\binom{27}{3}$ stop sets. Two triples together use five
pairs if they overlap, otherwise six. Three triples need at least eight.
Thus exactly $6\binom{27}{3}-25r-(15-r)$ stop sets violate at least
one of the six tests.

| $r$ | Central pairings | Rejected sets per pairing |
|---:|---:|---:|
| 0 | 35,712 | 17,535 |
| 1 | 218,496 | 17,511 |
| 2 | 337,728 | 17,487 |
| 3 | 124,224 | 17,463 |

Summed over labelled pairings this excludes 12,527,466,624 of
425,237,904,000 choices. Surviving sets can still have other conflicts.
This is a count of excluded choices, not a timing measurement.

## How SK rules out partially specified choices

Give each pair one unknown selector. A continuing pair gets `K`, a
stopping pair gets `K (S K K)`. A corner with choices `a,b,c` becomes
`a rest (b rest (c rest reject))`. The same selector appears wherever
that pair occurs. Nest the six tests with final continuation `accept`.
These two output names are distinct free observations.

For the first representative of each overlap pattern, `symbolic_count`
uses [demand](require_idempotence.py) to request only the next selector
needed in reduction. If the head is already `reject`, every completion
fails. With $t$ assigned pairs and $s$ stops the whole branch accounts
for $\binom{30-t}{6-s}$ choices. The host handles the branching and
binomial counts. Exhausting reduction fuel would abort the count as
unknown. All four counts agree with direct inclusion-exclusion and the
formula. The program also checks all eight single-clause assignments
with two reducers. The symmetry proof, central enumeration and matching
certificates are external to SK.

Run `python3 -B research/middle_pairs.py` from the project root.
