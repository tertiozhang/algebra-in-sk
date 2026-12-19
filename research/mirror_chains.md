# Divisor chains preserved by taking complementary divisors

For $N=\prod_i p_i^{e_i}$ with distinct primes and positive exponents,
give a divisor level equal to its number of prime factors counted with
multiplicity. Put $H=\sum e_i$. A **symmetric chain** here has consecutive
steps multiplying by one prime, and its endpoint levels sum to $H$.
We ask for a partition of the divisors into such chains.

The classical [de Bruijn, van Ebbenhorst Tengbergen and Kruyswijk
construction (1951)](https://pure.tue.nl/ws/files/4373475/597494.pdf)
gives symmetric chains for every $N$. We impose one extra condition.
Replacing every entry $d$ of a chain by $N/d$ and reversing the order
must produce a chain of the **same partition**. Two chains may exchange
places. All input prime powers are supplied.

## Results

- The singleton $N=1$ and all prime powers work.
- With at least two distinct primes the only possible exponent multisets are

$$
(2^a-1,\ \underbrace{2h,\ldots,2h}_{2^a\ \mathrm{copies}}),
\qquad a,h\ge1.
$$

- For $a=1$ this condition is sufficient for **every** $h$. We give
  the chains and a closed SK term computing a divisor's chain label.
  This settles all cases with at most four distinct primes.
- For $a=2$ the program also constructs and checks partitions for
  $h=1,2,3$. Sufficiency for the remaining parameters is unresolved here.

The smallest example with several distinct primes is
$180=5\cdot2^2\cdot3^2$. For three primes the least exponents are
$1,2,2$, and putting the larger exponents on the smaller primes
minimizes the product. Even the product of the first five primes
exceeds 180.

These are results of this investigation. No priority claim is made.

## Why the shape is forced

The unique chain through 1 ends at $N$, so it must be sent to itself.
Its word of prime multipliers must be a palindrome. At most one $e_i$
can be odd. This filter alone misses failures such as $36=2^2 3^2$.

No second chain can be sent to itself. For even $H$ every such chain
would have to contain the single divisor with exponents $e_i/2$ at
its center. For odd $H$ every such chain would require a middle edge
whose two exponent vectors sum to $e$ and differ by one unit. There
is only one such edge, in the coordinate with odd exponent. The chain
through 1 already uses that vertex or edge.

Consequently every level has odd size. The long chain contributes one
point and the remaining chains occur in pairs with identical level
ranges. For 36 the sizes are $1,2,3,2,1$, so no partition works.

**Extract the exponents from parity.** Write $[m]=1+X+\cdots+X^{m-1}$
and $m_i=e_i+1$. Reducing the level counts modulo two gives

$$
\prod_i[m_i]=[H+1]\quad\text{in }\mathbb F_2[X].
$$

For odd $v$, the identity
$[2^t v]=(1+X)^{2^t-1}[v]^{2^t}$ follows by repeated squaring.
The factor $[v]$ is nonzero at 1. Thus the multiplicity at 1 detects
$t$ when there is only one even length $m_i$.

We need one elementary uniqueness fact. Products of $[v]$ for odd
$v>1$ determine their multisets, even modulo two. After clearing the
denominators $1+X$ on both sides, each product consists of factors
$1+X^v$ with odd $v$, now including 1. Write each multiplicity in
binary. A bit at position $j$ gives the factor $1+X^{2^jv}$.
All resulting degrees on one side are distinct by unique extraction
of powers of two. Cancel common factors. If anything remained, the
smallest remaining positive degree would occur on only one side of
the equality. This is impossible. Reading the bits back proves the fact.

If all $m_i$ are odd, $H+1$ is odd and uniqueness permits at most
one nontrivial length. Otherwise write the only even length as
$2^a v$ with $v$ odd. Multiplicity at 1 forces $H+1=2^a u$ with
$u$ odd. After removing the factors at 1, we have

$$
[v]^{2^a}\prod_{m_i\ \mathrm{odd}}[m_i]=[u]^{2^a}.
$$

If $v>1$, it must equal $u$ and no other length is possible. With
several primes we therefore have $v=1$ and exactly $2^a$ odd lengths,
all equal to $u=2h+1$. This proves necessity. Conversely all the listed
shapes pass both numerical tests by the same identity. Passing these
tests alone does not construct the chains.

## The entire three-prime family

Let $N=pq^{2h}s^{2h}$. Work with coordinates $(x,y,z)$ of the three
exponents. A letter in a path word increases the corresponding
coordinate by one. Complementation is
$C(x,y,z)=(1-x,2h-y,2h-z)$. The height is $4h+1$.

Use the following starting vectors and words. A zero power means
no step. For every row with $r>0$ also take the reversed complement
of its path. The integer $r$ is the starting level.

| $r$ | Start | Word |
|---|---|---|
| $0$ | $(0,0,0)$ | $z^h y^h x y^h z^h$ |
| $1\le r\le h$ | $(0,r,0)$ | $z^{h-r} y^h z^{h+1} y^{h-r}$ |
| $r=h+t$, $1\le t\le h$ | $(0,t-1,h+1)$ | $z^{h-t} y^{h-t+1}$ |

All words stay within the box and have length $4h+1-2r$.
The first path is fixed. Every other displayed path has $x=0$
throughout, and its partner has $x=1$ throughout.

**Why they tile.** It suffices to cover the lower half
$x+y+z\le2h$ once, since complementation exchanges the halves.
On this half the following table gives the start level directly.

| Slice | Condition | $r$ |
|---|---|---|
| $x=0$ | $z\le h$ | $\min(y,h-z)$ |
| $x=0$ | $z>h$ | $h+y+1$ |
| $x=1$ | $y<h$ | $\min(z+1,h-y)$ |
| $x=1$ | $y\ge h$ | $h+z+1$ |

For the first row, fixing $r$ gives the segment $y=r$ from $z=0$
to $h-r$, followed by $z=h-r$ from $y=r$ to $h+r$. This includes
the lower half of the long path at $r=0$. The second row fixes
$y=t-1$ and runs from $z=h+1$ to $2h-t+1$.

For the third row, fixing $r$ first gives $z=r-1$ from $y=0$
to $h-r$, then $y=h-r$ from $z=r-1$ to $h+r-1$. The fourth row
fixes $z=t-1$ and runs from $y=h$ to $2h-t$. These last two
descriptions are exactly the lower halves of the partner paths.
Each vertex therefore belongs to a unique chain. There are $4h+1$
chains, one long chain and $2h$ pairs.

**SK computation.** The term `RANK` uses the original exponent of
$p$ as a selector, with `K` for 0 and `K (S K K)` for 1. It folds
upper vertices to the lower half using $C$ and applies the table.
The host keeps the original selector. If the returned level is zero,
there is one chain. Otherwise that selector distinguishes the partners.
No table of divisors is needed for a single query. The interactive page
groups all returned labels to draw [the chains](https://tertiozhang.github.io/algebra-in-sk/#numbers/mirror-chains).
[Lesson 66](../book/en/primes.md#mirror-chains) gives the definitions.

## How the finite search works

The original small search paired paths in the lower half. Reading
where they turn led to the formulas above. Searching all paths
becomes expensive, so the [replay](mirror_chains.py) uses matchings.

For odd height $2m+1$, pair two vertices $u,v$ at level $m$ if
$u$ is immediately below $C(v)$. The middle vertex of the long
lower path pairs with itself. For every other pair this gives two
reflected middle edges. Now extend paths **downward** one level at a time.

At each step use a graph on the active lower endpoints and the vertices
of the next lower level. Join an endpoint to each immediate predecessor.
Also join each pair of partner endpoints to one another. In a perfect
matching this extra edge stops both paths together. Otherwise they
both extend. The single long path must always extend. All new vertices
are matched, and no two paths can take the same vertex. At the bottom,
join each lower path to the reversed complement of its partner.

A first attempt branching on the least available degree exhausted
50,000 states on $(3,4,4,4,4)$. The final program tries short alternating
path searches with several deterministic vertex orders. Failure would
be inconclusive. Every success is independently checked for exact
coverage, unit steps, symmetric endpoint levels and membership of all
reflected paths.

| Exponents | Divisors | Chains |
|---|---:|---:|
| 3, 2, 2, 2, 2 | 324 | 61 |
| 3, 4, 4, 4, 4 | 2,500 | 313 |
| 3, 6, 6, 6, 6 | 9,604 | 885 |

Run `python3 -B research/mirror_chains.py`. It also compares the shape
test to direct polynomial parity and the palindrome condition for
48,620 exponent multisets of size 0 through 9 with entries 1 through 9.
The path construction is audited through $h=20$ and the two SK reducers
check every label through $h=8$. The general proofs are external
mathematics. The larger matching examples are host constructions.
