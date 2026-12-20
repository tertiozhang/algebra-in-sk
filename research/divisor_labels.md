# Divisor counts on anonymous divisor cards

[First example](../book/en/primes.md#divisor-labels) · [Program](divisor_labels.py) · [Compare two decks](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-levels)

A hidden positive integer N has one card for each **proper** positive
divisor d, including 1 if N > 1. The card shows only $\tau(d)$, its own
number of positive divisors. Cover labels above k but keep all the cards.
The observer knows the deck size. Can we recover the multiset of exponents
of N? We never ask for the names of its primes.

**Exact boundary.** For every integer $k\ge2$ the smallest ambiguous deck
has $M(k)-1$ cards, where

$$M(k)=\min_{x,y\ge1,\ xy\ge k} x(x+1)y(y+1)$$

over integers x,y. Some larger decks still have a unique answer.
For example when the card count plus one is prime there is only one
possible exponent. With no labels covered the answer is always unique.

## What a prefix reveals

Write $N=\prod_i p_i^{e_i}$ and $b_i=e_i+1$. A divisor corresponds to
choosing one integer from 1 through $b_i$ for each i. Its label is the
product of the choices. The missing card for N would have label
$T=\prod_i b_i$, known as the number of cards plus one. Restore it when
computing frequencies $H_j$ (if $j=T$). This includes the empty deck.

Define $R_j$ as the number of lengths $b_i\ge j$ for $j\ge2$.
The first few rules are

$$R_2=H_2,\quad R_3=H_3,\quad R_4=H_4-\binom{R_2}{2},\quad
R_5=H_5,\quad R_6=H_6-R_3(R_2-1).$$

In the last correction, if $R_2=0$ the correction is zero.
For label 6 a single choice of 6 competes with a 3 and a 2 on different
axes. Choose the 3 first. Its axis was also eligible for the 2.

Generally list the unordered factorizations of j into factors at least 2.
The singleton contributes $R_j$. In every other factorization take groups
of equal factors in descending order. For m copies of d after u larger
factors, choose $\binom{\max(0,R_d-u)}{m}$ axes. Every previously used
axis is eligible for d. Multiply these group counts, then subtract the
contributions of all nonsingleton factorizations from $H_j$. Only proper
factors of j occur as inputs. For background on enumerating unordered
factorizations see [Yaqubi and Mirzavaziri](https://arxiv.org/abs/1412.0392).
The reconstruction and bounds here are proved directly, without a priority claim.

Thus knowing $H_1,\ldots,H_k$ is equivalent to knowing all the lengths
truncated to $\min(b_i,k)$. Indeed $R_j-R_{j+1}$ counts lengths exactly j,
and $R_k$ counts the unresolved lengths. Conversely no choice above k
can contribute to a visible label. With all labels visible no length
exceeds T. For a given deck, divide T by the product of the recovered
short lengths. All possible completions are precisely the unordered
factorizations of the quotient into $R_k$ factors at least k.

## How the first ambiguity arises

Two distinct completions need at least two unresolved lengths. With
two, write $ad=bc$ with $k\le a<b\le c<d$. Let $x=\gcd(a,b)$ and
$a=xy,\ b=xv$ with y and v coprime. Then $c=uy,\ d=uv$ for some u.
We have $u>x$ and $v>y$, so the product is at least
$x(x+1)y(y+1)$. Equality is attainable for every x,y with $xy\ge k$
by comparing

$$\{xy,(x+1)(y+1)\}\quad\text{and}\quad\{x(y+1),(x+1)y\}.$$

Both have the same product and their smallest entries differ. Sort
the second pair as needed. Adding any known short lengths can only
increase T. Three or more unresolved lengths give at least $k^3$,
larger than the candidate $2k(k+1)$ for k at least 3. For k = 2,
three lengths below product 12 can only be 2,2,2 and four already
give at least 16. This proves the boundary for every k.

| Read through k | First T | Lengths of the two shapes |
|---:|---:|---|
| 2 | 12 | (2,6) and (3,4) |
| 3 | 24 | (3,8) and (4,6) |
| 4 | 36 | (4,9) and (6,6) |
| 5 | 60 | (5,12) and (6,10) |
| 11 or 12 | 240 | (12,20) and (15,16) |

The last line illustrates why insisting on $xy=k$ can miss the optimum.
At k = 11 a product of 11 forces x,y to be 1,11 and gives 264.
The product 12 wins instead. The two decks agree even on label 12.

## How fast does the boundary grow?

For a fixed x use the smallest allowed y. By symmetry with $x\le y$
we need only $x\le\lceil\sqrt{k}\rceil$, since two larger entries can
both be reduced to that ceiling. This reduces the search to at most
$\lceil\sqrt{k}\rceil$ candidates without enumerating decks.

In fact $M(k)=k^2+2k^{3/2}+O(k^{5/4})$. Write $P=xy$ and $s=x+y$.
Then $P(P+s+1)\ge k(k+2\sqrt{k}+1)$. For an upper bound choose
$s=\lceil2\sqrt{k}\rceil$. Among integer pairs of that sum start at
the most balanced pair, with product $\lfloor s^2/4\rfloor\ge k$.
Move one unit from the smaller to the larger until the next move would
take the product below k. The initial excess is $O(\sqrt{k})$ and
each move increases the distance from the midpoint by one. Since
$P=s^2/4-(x-s/2)^2$, the last acceptable distance is $O(k^{1/4})$.
The next decrement is twice that distance plus one. Hence
$P=k+O(k^{1/4})$, giving the stated upper bound.

## Checks and division of work

Run `python3 -B research/divisor_labels.py`. The host enumerates unordered
factorizations of each requested j and compiles its correction to SK
from multiplication, truncated subtraction and binomial coefficients.
The latter use $\binom{n}{m}=\sum_{i<n}\binom{i}{m-1}$ for m at least 2.
The host passes earlier SK answers to the next term. Prime labels need
only the identity. Valid histograms are promised. Truncated subtraction
is not a test for inconsistent data.

An independent enumeration of length tuples with T from 2 to 240
finds 1,142 shapes. It counts product tuples directly, checks the decoded
tails through 12 with two reducers and finds the same first collisions
for every k from 2 to 12. Peak cost was 14,877 contractions for one rule
within a 200,000-step budget. The browser uses the rules through 6.
All general proofs and the minimization over x,y are external.
