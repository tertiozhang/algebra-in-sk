# A prime-power criterion for keeping every rotation at minimum cost

[Lesson 70](../book/en/primes.md#rotation-paths) · [Program](rotation_paths.py) · [Interactive ring](https://tertiozhang.github.io/algebra-in-sk/#numbers/rotation-paths)

Place $n\ge2$ distinct primes on a ring, each with $b\ge1$ copies.
At level $k$ a product is a vector of exponents in $[0,b]^n$ summing to
$k$. A move increments one entry. Keep a nonempty set of products closed
under rotation of the prime names. The cost is the number of distinct
products retained, with no charge for duplicate rotations. We require
each product to have a successor in the next set and each successor to
have a predecessor. Several products may share one successor.

This question arose from [a choice that breaks symmetry](prime_symmetry.md).
The object counted here differs from the [earlier count of full-period
necklaces](necklace_layers.md). Here we want small orbits connected by
single moves. Edges between consecutive levels also appear in the
[necklace poset literature](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v19i1p26).
We make no priority claim.

**Result.** The minimum at level $k$ is $n/\gcd(n,k)$. One path meets
all these separate minima if and only if $n$ is a prime power. This is
independent of the copy limit $b$. For $n=8,b=1$ there are 128 optimal
orders but exactly one sequence of retained sets. For $n=9,b=1$ there
are 1,296 orders and two sequences of sets.

## Each level separately

Every closed set is a union of orbits, so a minimum set consists of
one orbit. If exactly $h$ rotations fix a vector, it consists of $h$
equal blocks. Thus $h$ divides both $n$ and $k$. Taking
$h=\gcd(n,k)$, distribute $k/h$ copies over a block of length $n/h$
and repeat it. The capacity suffices since $k\le nb$. A larger stabilizer
is impossible. The number of distinct rotations is $n/h$.

One edge between two orbits already gives every element on both sides
a neighbour, by rotating that edge. It also lets us continue from any
chosen representative. Thus minimum sets at successive levels are
compatible precisely when they lift to a single path of labelled vectors.
At a multiple of $n$ the only minimum is a constant vector. Between
successive constant vectors each coordinate increases exactly once.
It suffices to solve one round with $b=1$.

## Why two prime factors conflict

Let $R$ and $S$ be nonidentity rotations fixing consecutive vectors
$x$ and $y=x+e_i$, respectively. Since rotations commute,

$$
(1-R)(1-S)e_i=(1-R)(1-S)(y-x)=0 .
$$

But in $e_i-e_{Ri}-e_{Si}+e_{RSi}$ the coefficient at $i$ is at least
one. No consecutive pair can both have nontrivial rotational symmetry.

If distinct primes $p,q$ divide $n$, choose $1\le k<pq$ with
$k=0\bmod p$ and $k=-1\bmod q$. In fact $k+1<pq$, since $p$ cannot
divide $pq-1$. At both ranks the minimum is strictly below $n$.
The required symmetries conflict. At $n=6$ this is just the failure
of an opposite pair to fit inside an alternating triple.

## A construction for prime powers

Write $n=p^e$. Start with the word $[0]$. At each round concatenate
$p$ copies of the old word, replacing $x$ in copy $i$ by $px+i$
for $0\le i<p$. For $n=8$ the result is $0,4,2,6,1,5,3,7$.
This reverses the order of the $e$ base-$p$ digits of successive indices,
including leading zeros. The binary permutation is familiar from
[Hinze's work on bit reversal](https://www.cambridge.org/core/journals/journal-of-functional-programming/article/perfect-trees-and-bitreversal-permutations/AD88A8EA0B024153C58AC1C30C6E278E).

Every aligned block of $p^j$ consecutive entries in this word is one
residue class modulo $n/p^j$, since only the last $j$ digits of the
input indices vary. A prefix of length divisible by $p^j$ is a union
of these classes. Taking $p^j=\gcd(n,k)$ proves optimality at every
prefix. Repeating the order handles arbitrary $b$.

## Orders versus sets of answers

Count one round first. Write $n=pm$. Each minimum prefix of length
divisible by $p$ is a union of whole fibres of the projection modulo
$m$. Thus each consecutive group of $p$ moves fills exactly one fibre.
The order of the fibres is optimal on $m$ places, since a union of
whole fibres has the same number of rotations as the projected set.
Between these checkpoints every vector has full orbit size, as the
rank is coprime to $p$. All $p!$ orders within a fibre work. Hence

$$
W(n)=(p!)^m W(m)=(p!)^{(n-1)/(p-1)},\qquad W(1)=1 .
$$

Now count sequences of retained sets. Let $C_p$ count paths of vertex
orbits on a ring of $p$ places. It can be computed by summing over
distinct predecessor orbits, starting with 1 at the empty set. Put
$F(n)$ for the corresponding number of optimal paths of vertex orbits.

A partial fibre identifies both the already filled fibres and the
particular fibre being filled. Up to rotation this specifies an **edge
orbit** of the projected path on $m$ places. It also specifies the orbit
of the subset inside that fibre, since shifts by $m$ rotate its $p$
places independently of the projected configuration. Conversely these
two data determine the whole orbit. Indeed any rotation aligning the
projected edges can be followed by a shift by a multiple of $m$ to
align the partial fibres. A path inside the fibre can be lifted one
move at a time. Thus there are $C_p^m$ independent inner choices for
each path of projected edge orbits.

Each projected edge has trivial stabilizer because it identifies the
unique position just added. Given a representative at rank $k$, a
prescribed outgoing edge orbit can therefore be lifted in exactly
$\gcd(m,k)$ ways, the size of the stabilizer of that representative.
Every optimal path of projected edge orbits lifts to exactly

$$
\prod_{k=0}^{m-1}\gcd(m,k)
=p^{m/p+m/p^2+\cdots+1}=p^{(m-1)/(p-1)}
$$

labelled orders (empty exponent sum for $m=1$). Dividing $W(m)$ by
this number gives

$$
F(n)=((p-1)!)^{(m-1)/(p-1)} C_p^m .
$$

For $b$ rounds the counts are $W(n)^b$ and $F(n)^b$, since the
constant vectors separate independent rounds. In particular $C_2=C_3=1$.
For every prime $p\ge5$ two different distances between the first two
positions already give different paths, and any order works on $p$
positions. Thus the minimum sequence of sets is unique exactly for
powers of two and for $n=3$.

## Beyond a ring

The simultaneous-minimum criterion even holds for any finite group
of order $n\ge2$ acting on its own positions by left multiplication.
The general statement concerns attainability. The cyclic counting
formulas above need not carry over.

For an orbit to have fewer than $n$ elements its representative must
be invariant under a nontrivial subgroup. Suppose consecutive vectors
$x,y$ are invariant under subgroups $A,B$ of orders at least two.
Form a bipartite multigraph with one side the cosets $Ag$ and the
other the cosets $Bg$, with edge $g$ between the two containing it.
Each vertex on the first side has one value of $x$, and each on the
second has one value of $y$. The endpoint values agree on every edge
except the position just incremented. This exceptional edge would have
to be a bridge. Right translations act transitively on edges, so all
edges would be bridges. A finite multigraph of minimum degree at least
two has a cycle (possibly a parallel pair). This is impossible.

At the consecutive ranks chosen above, Cauchy's theorem supplies
subgroups of orders $p$ and $q$. Unions of their cosets give orbits
smaller than $n$ at the respective ranks. Hence simultaneous minima
fail here too. Conversely a group of order $p^e$ has a nested series
of subgroups of sizes $1,p,\ldots,p^e$ (see [Conrad on subgroup
series](https://kconrad.math.uconn.edu/blurbs/grouptheory/subgpseries1.pdf)).
Order the positions by recursively listing the cosets of each smaller
subgroup inside each larger coset. Every prefix of size divisible by
$p^j$ is invariant under the subgroup of size $p^j$. A stabilizer
acts freely on positions, so its size divides the exponent sum and
$n$. The same lower bound is attained at every rank.

## SK and independent tests

The human-chosen construction `PLAN` in [rotation_paths.py](rotation_paths.py)
is the closed term `RingPlan` in the lesson. A Church numeral iterates
list expansion. Another numeral runs a continuation over the copies.
`ShowRing` exposes the entries on free names supplied after abstraction.
The browser computes this order by SK reduction and forms the rotation
sets in JavaScript. The six-place comparisons are separate hand-picked
examples. The program assumes a prime base and does not test primality.

Run `python3 -B research/rotation_paths.py`. Direct enumeration groups
vectors into orbits and then counts compatible paths by dynamic programming.
It checks $b=1$ through $n=16$, $b=2$ through 9 and $b=3$ through 6.
For the count of labelled paths it sums over all predecessors of one
representative. For paths of orbits it counts each predecessor orbit
once. The base counts $C_p$ are inputs to the formula test. The checks
also include the regular actions of the triangle, square and pentagon
symmetry groups. Two reducers replay eleven orders, including sizes
25, 27 and 32. The general proofs and the orbit counting are outside SK.
