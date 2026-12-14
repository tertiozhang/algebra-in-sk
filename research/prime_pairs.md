# How many pairs can share a stock of primes?

[First lesson](../book/en/natural-numbers.md#prime-pairs) · [Checks](prime_pairs.py) · [When the actual gcds are known](gcd_recovery.md)

Take $m\ge2$ disjoint pairs of cards. The two cards in each pair
must be coprime. Any two from different pairs must have a common
factor greater than 1. Count distinct primes across all cards, and
also on any one card. We minimize these costs, not the numbers printed
on the cards.

## From a graph to arithmetic

Draw an edge for every **noncoprime** pair of cards. All cards carrying
a particular prime form a clique, a set with every pair joined. These
cliques cover all edges. Conversely, give each covering clique a fresh
prime and multiply the incident primes at each vertex, using 1 for an
empty product. Thus for an arbitrary pattern the least number of primes
is exactly the edge clique cover number, allowing repeated labels and 1.
Exponents cannot help. This is the arithmetic reading of
[Erdős, Goodman and Pósa's set intersection representation](https://old.renyi.hu/~p_erdos/1966-21.pdf).

For our pattern the graph is complete except for a perfect matching.
Every card has a nonempty set of primes. Its partner distinguishes it
from every card outside its pair, so all labels are automatically distinct.

## Two budgets, one formula

Let $k\ge2$ be the global budget and $d\ge1$ the budget on each card.
Put $h=\min(k,2d)$ and $t=\lfloor h/2\rfloor$. The pattern is possible
exactly when

$$
m\le {h-1\choose t-1}.
$$

A bound of 1 simply excludes every $m\ge2$. A lone pair with no
cross requirements is a separate trivial case.

**Construction.** Use $h$ primes. Take every $t$-subset containing
the first prime and pair it with its complement. First sides intersect
at the first prime. Distinct first sides have equal size and neither
contains the other, so both cross intersections are nonempty.
Their union has size at most $2t-1<h$, so the two complements also
intersect. Each card needs at most $\lceil h/2\rceil\le d$ primes.
Use as many pairs as required.

**Global upper bound.** Put $s=\lfloor k/2\rfloor$. Choose the smaller
side from each pair, breaking ties arbitrarily. These sets intersect
pairwise and form an antichain. Inclusion in another chosen set would
make the first set disjoint from that other set's partner.

Raise all the sets to size $s$ while preserving these properties.
At each step enlarge the entire smallest level, say size $j<s$, to
distinct immediate supersets. Each set has $k-j$ choices and each
choice has at most $j+1$ predecessors, so every subfamily has at least
as many choices as members. [Hall's theorem](https://academic.oup.com/jlms/article-abstract/s1-10/1/26/2194138)
gives the assignment. A new set cannot lie inside a larger old one,
since its predecessor would already have done so. Intersection persists.

In a circular arrangement of the $k$ primes at most $s$ consecutive
blocks of length $s$ can belong to this family. If one starts at 0,
any other meeting it starts at $1,\dots,s-1$ or $1-s,\dots,-1$.
For each $1\le i<s$, starts $i$ and $i-s$ give disjoint blocks.
So at most one of each pair is available. In a uniform random order
the expected count is $km/{k\choose s}$, giving
$m\le {k-1\choose s-1}$. Equivalently, after extending each pair
to a partition, the four cross intersections are the four required
patterns in a binary covering array of strength two. See
[Theorem 3.6 and its references to Katona and Kleitman–Spencer](https://arxiv.org/pdf/1111.0587#page=6).

**Local upper bound.** For each pair of prime sets $A_i,B_i$, in a
random linear order consider the event that every element of $A_i$
precedes every element of $B_i$, or vice versa. Its probability is
$2/{|A_i|+|B_i|\choose |A_i|}$. Two pairs cannot both be separated.
Take a prime on the early side of one and the late side of the other,
and a second prime on the opposite two sides. Each must precede the
other. This gives the [Bollobás set-pairs bound](https://web.vu.lt/mif/s.jukna/EC_Book_2nd/Bollobas.pdf)
applied to both orientations,

$$
\sum_i \frac{2}{\binom{|A_i|+|B_i|}{|A_i|}}\le1,
\qquad m\le\tfrac12{2d\choose d}={2d-1\choose d-1}.
$$

Use the global bound when $k\le2d$ and the local bound otherwise.
The construction meets the relevant bound in either case. In particular,
if the smallest feasible global budget is $k_*$, the smallest local
budget is $\lceil k_*/2\rceil$ and the two minima can be attained together.

## No uniform limit on the size of a contradiction

With exact pairwise gcds, feasibility without a prime budget is determined
by groups of at most four cards. With just the coprimality pattern and
a **global prime budget**, take one more pair than the global bound.
The whole pattern is impossible. Remove any one card and use the optimal
construction on the intact pairs. Give the unpaired card the product
of all $k$ primes. It now meets every other card. All smaller induced
patterns are feasible by restriction. For $k\ge4$ this even works
with distinct labels. The smallest witness in this family therefore
has unbounded size as $k$ grows. This statement concerns a budget
that varies across instances. Without any budget every pattern works.

## Checks

Run `python3 -B research/prime_pairs.py`. For each $2\le k\le6$ and
$1\le d\le k$ the host searches families of compatible unordered pairs
of disjoint nonempty prime sets. Enlarge each union to size $h$ first.
While it is smaller, there is an unused prime and a side with room.
This preserves every cross intersection. Color the remaining candidates
so that compatible pairs have different colors. Each color can supply
at most one candidate. A branch stops when even this bound cannot beat
the best family. The search does not use the formula as a cutoff.

For $k=4,5$, Python constructs labels for the one-card deletions.
The existing SK terms `Equal (Gcd a b) 1` independently read all 57
pairs of labels as Church numerals, matching both the prescribed pattern
and integer gcd calculations. The largest replay takes 112,079 steps.
A budget stop at 500,000 would remain unknown. The proof is external
mathematical reasoning. No new primitive or interactive operator is
needed and no priority claim is made.
