# Naming primes from imperfect abundance marks

[Experiment](abundant_marks.py) · [Try a flipped mark](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-marks) · [First example](../book/en/primes.md#abundant-marks)

Take the divisibility order of the positive integers without numerical labels.
Only squarefree points carry a bit. The intended bit is 1 when the sum of
all positive divisors exceeds twice the point. This is the usual abundant
number test. The observer receives neither sums nor sizes.

**Two boundaries.** Even an unknown finite number of flipped bits leaves
the prime order definable. Yet if marks are only supplied for products of
at most k distinct primes, every fixed finite k leaves an infinite tail of
interchangeable primes, even with perfect data.

## Reading the order

Atoms above 1 are primes. Squarefree points are joins of distinct atoms,
recognizable because no interval from 1 to a divisor is a chain of length
three points or more. For disjoint supports write mx for the join. All of
this uses just the order. The proof uses numerical coordinates outside it.

For squarefree m put $A(m)=\sigma(m)/m=\prod_{r\mid m,\ r\text{ prime}}(1+1/r)$
by expanding the possible subsets. A common squarefree base m missing
primes p and q gives a **vote** for p < q if mp is marked and mq is not.
With clean data this forces $1+1/p>1+1/q$.

More generally use a fixed, possibly unknown threshold t in place of 2.
For any $t>4/3$ and $p<q$, the open interval

$$\max(1,t/(1+1/p)) < A(m) < t/(1+1/q)$$

is nonempty since $q\ge3$. We can hit it avoiding any finite set of primes.
Indeed the partial products of $1+1/r$ over primes r are unbounded.
Write each integer uniquely as a square times a squarefree integer. The
harmonic sum up to N is then at most the product for primes up to N times
$\sum_{j\ge1}j^{-2}\le2$. Removing finitely many factors still leaves
unbounded products. Start far enough out that each factor is smaller
than the ratio of the interval endpoints. Stop on first strictly exceeding
the lower endpoint. This proves the required strict upper bound as well.
This is an elementary version of the prime product argument. For related
threshold questions see [On primitive abundant numbers](https://doi.org/10.1017/S1446788700019819).

Thus even with finitely many errors the following **one formula** works
for every such t. For every point z there must exist a nonunit squarefree
m coprime to z, p and q giving a vote for p < q. Coprimality means having
no common atom. For the forward direction also avoid all primes in the
finitely many corrupted points. For the converse choose z divisible by all
of those points. Then no allowed m can occur in a corrupted query because
m has at least one prime factor. A reverse vote is impossible.

This bound is sharp for recovery with finite errors. Below 4/3, all
squarefree products containing 2 or 3 are marked, so exchanging these two
primes preserves the data. At exactly 4/3 the only discrepancy under the
exchange is on the two singleton points. Flipping the bit at 3 suffices
to create symmetry. With clean data at equality, 2 alone has a marked
singleton and the other primes are ordered by the same argument.

The prime order has no nonidentity order automorphism. Its ranks fix all
prime labels, hence all numbers by their prime-power chains. This gives
rigidity. We do not claim a first-order definition of addition here, or a
terminating algorithm for unbounded unknown corruption.

## How large must a marked product be?

Return to t = 2. For $A(m)<2$ a new prime p makes mp abundant exactly when

$$p < A(m)/(2-A(m)).$$

If $A(m)\ge2$, every fresh prime works. Let $B_k$ be the largest ratio
strictly below 2 among bases with at most k factors. It exists even though
there is no cutoff on the primes. At a prefix with value v below 2 and
h slots left, try increasing fresh primes r in order. Every extension
starting at r or later is bounded by $v(1+1/r)^h$. Record v itself.
With h positive some sufficiently large r improves v while staying below
2. By induction on h each earlier recursive call finishes. Once improved,
the upper bound eventually falls to or below the record. Prune there.
A branch already at 2 can never return below it. All comparisons are exact.

| Max factors in a marked point | Best base factors | B | Strict cutoff B/(2−B) | Separated primes |
|---:|---|---|---:|---|
| 3 | 2, 5 | 9/5 | 9 | 7 and 11 |
| 4 | 2, 5, 11 | 108/55 | 54 | 53 and 59 |
| 5 | 2, 5, 11, 59 | 1296/649 | 648 | 647 and 653 |
| 6 | 2, 5, 11, 61, 479 | 642816/321409 | 321408 | 321403 and 321413 |

Every permutation of primes at or above the cutoff preserves the restricted
marks. A swap changes only products containing exactly one swapped prime,
and the other factors are a common base. This bound does not imply that
every smaller prime has been identified. For example 59 and 61 cannot
be separated with four factors, but with five use base 2·5·17·31, whose
cutoff is 2592/43. The optimal five-factor base also defeats the greedy
extension of the previous winner by 653, which gives only 847584/423797.

## What the SK term decides

For a known budget of one wrong point take three distinct bases missing
both queried primes. The six products are distinct. Two votes suffice
for soundness, and a triple of true witnesses exists by the interval proof.
With a known bound b use 2b+1 true witnesses and require b+1 votes.
Searching triples in both directions therefore terminates for distinct
primes with an effective enumeration of admissible bases and readable bits.

```text
T = K    F = S K
Vote = [x y] x (y F T) F
Maj  = [a b c] a (b T c) (b c F)
Panel = [a b c d e f] Maj (Vote a b) (Vote c d) (Vote e f)
```

Run `python3 -B research/abundant_marks.py`. The host constructs sample
witnesses with known labels, searches for the optimal bases and checks
their ratios against direct divisor sums. The SK term only consumes six
bits. A negative panel is inconclusive. Two reducers replay all 64 inputs
within 166 contractions each. The general proof and the optimization are
external. No priority claim is made.
