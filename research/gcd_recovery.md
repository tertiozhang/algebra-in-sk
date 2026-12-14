# Recovering cards from their pairwise gcds

[Lesson](../book/en/natural-numbers.md#gcd-recovery) · [Experiment](gcd_recovery.py) · [Existing SK matching term](distinct_representatives.md#the-closed-sk-term)

We know the positive integer $g_{ij}$ on each unordered pair of distinct
positions. The diagonal is unknown. Can we put positive integers $x_i$
at the positions with exactly those gcds? If all labels must be distinct,
how small can the largest label be?

## Four positions suffice to detect every contradiction

Set $b_i$ to the lcm of the entries incident to $i$, using 1 for the
empty lcm. Every realization satisfies $b_i\mid x_i$. On each edge,

$$
g_{ij}\mid\gcd(b_i,b_j)\mid\gcd(x_i,x_j)=g_{ij}.
$$

Thus checking the candidate $b$ is necessary and sufficient. It is the
least realization in the coordinatewise divisibility order.

When a check fails, some prime power divides both $b_i$ and $b_j$
but does not divide $g_{ij}$. An edge at $i$ and one at $j$ each
supply that power. Those two edges and $ij$ already contradict one
another, involving at most four positions. Equivalently, for every
prime power, the edges divisible by that power must form a single
clique on their endpoints, possibly empty.

Three positions cannot suffice in general. Put 2 on the two disjoint
edges $12$ and $34$, and 1 everywhere else. Every triple has labels
2, 2, 1 available on its vertices, with the two even labels at the
ends of its one edge marked 2. All four vertices together must be even.
The obstruction persists if distinct labels are required, since a
triple can use 2, 4, 1.

## All the freedom left in a realization

Assume the check passed. Write $B=\operatorname{lcm}_i b_i$ and
$x_i=b_i u_i$. The complete conditions on the multipliers are

$$
\gcd(u_i,B/b_i)=1,\qquad \gcd(u_i,u_j)=1\quad(i\ne j).
$$

For each prime only a position already attaining the largest exponent
can raise it. Raising a smaller exponent would increase the minimum
on the edge to a largest position. Two largest positions cannot both
raise it. Conversely these rules preserve every pairwise minimum.
They also cover primes absent from the original table.

Equality $x_i=x_j$ forces the common value to be $g_{ij}$, hence
$b_i=b_j=x_i=x_j$. So the only possible collisions are two unchanged
copies of the same base value.

## Distinct labels and a sharp cap

In each class of $s$ identical bases leave one unchanged. Give each
of the remaining $s-1$ positions a single prime multiplier. This loses
no optimum. From any distinct realization we may first restore one
copy in any class having no unchanged member. Then shrink each other
multiplier to any prime factor. The conditions above still hold, and
no new collision is possible. Thus even a huge search over integers
reduces to choosing distinct representatives.

Let $k$ be the total number of copies to change. For each such copy
of $b$, offer the primes $p$ with $p\nmid B/b$. It suffices to keep
the first $k$ on **each** list. If a later prime was used, at most
$k-1$ other copies occupy those earlier choices. An unused earlier
one improves that label. Fresh primes also show that distinctness
alone never prevents existence.

For a proposed cap $H\ge\max b_i$, keep only offers with $bp\le H$.
A matching covering the copies is equivalent to feasibility. A group
of copies with too few different offers certifies failure by
[Hall's theorem](https://academic.oup.com/jlms/article-abstract/s1-10/1/26/2194138).
Binary search over the remaining product thresholds, including the
floor $\max b_i$, finds the optimum. If $k=0$, return the base labels.

### Why taking the first available prime can fail

Use within-pair gcds 9 and 7 and cross-pair gcds 1. The bases are
9, 9, 7, 7 and $B=63$. One 9 may take 2 or 3. One 7 may take 2 or 5.
Greedily giving the larger base 2 forces the other to take 5, costing
35. Reassign 2 to the 7 and let the 9 take 3. This yields 9, 27, 7, 14.
Below 27 both requests require the very same 2.

## SK replay and scope

We reuse [Report](distinct_representatives.md#the-closed-sk-term)
unchanged. The host computes the bases, prime lists and optimum with
an augmenting path algorithm. It encodes 2, 3, 5 by slots 1, 2, 3.
SK independently searches the two graphs on either side of the optimum.

```text
Report [[1],    [1]] [1,2,3]  ⇓ [0,1,2]
Report [[1,2],  [1]] [1,2,3]  ⇓ [1,2,1,0]
```

The leading 0 announces a shortage among requests 1 and 2. After a
leading 1 the entries identify the owner of each slot, with 0 for unused.
These are interpreted list observations. No change to the matching
operator, its equality test or the public interactive examples is needed.

Run `python3 -B research/gcd_recovery.py`. Among the $5^6$ tables on
four positions with entries 1 through 5, 1,540 pass the triangle test
and 865 are realizable. All 1,024 tables on five positions with entries
1 or 2 agree with the four-position test. Independently, every ordered
choice of four distinct labels through 12 gives 432 different tables
in total. Their true minimum caps agree with the algorithm. For four
examples SK checks both the optimum and one less, with a peak of
11,089 steps across eight calls. A budget stop remains unknown.

The deductions are mathematical arguments, the general search is in
Python and the matching replays are finite SK calculations. No priority
claim is intended.
