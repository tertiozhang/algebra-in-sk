# Franklin pairs and a minimal test set for preserved scores

[Move the cells](https://tertiozhang.github.io/algebra-in-sk/#numbers/franklin) · [Beginner lesson and SK definitions](../book/en/natural-numbers.md#why-do-some-staircases-have-no-partner) · [Reproduction](franklin.py)

Franklin’s sign-reversing involution and Euler’s pentagonal number theorem are classical. See [Pak, *Partition bijections, a survey*, §5.2](https://www.math.ucla.edu/~pak/papers/psurvey.pdf#page=30). We implement the involution in SK and ask a separate question about search. How many individual pair equalities suffice to certify every preserved score in a specified family? We give a derivation below without claiming historical priority.

## A reversible move on distinct parts

A strict partition is a descending list of distinct positive integers. Its area `N` is their sum. For a nonempty list let `x` be its largest part, `m` its row count, `b` its smallest part and `d` the length of the longest initial run decreasing by exactly one at each step. Its first hook length is `R=x+m−1`. The empty list is fixed and has area and first hook length 0.

- If `b ≤ d`, remove the last row and add one to the first `b` rows. This is impossible precisely when `b=d=m`. Fix that list.
- If `b > d`, shorten the first `d` rows by one and append a row of length `d`. This is impossible precisely when `d=m` and `b=m+1`. Fix that list too.

To verify the first move, the top `b` rows still form a staircase. A following gap has increased, so the new initial run has length exactly `b`. The new bottom exceeds `b`. If only `b` rows remain, the new bottom is at least `b+2`, since it was already larger than the removed row. The second move now undoes the first.

For the second move any gap after the initial run was at least two, so shortening the run preserves strictness at that boundary. If all rows shorten, the last shortened row must still exceed `d`, explaining the second exception. Otherwise the old bottom stays larger than `d`. In the new list the bottom is `d`, at least `d` rows form a staircase at the top, and there are more than `d` rows. The first move restores the input.

Partners have equal area. One gains a row and loses a cell from the first row, or the reverse. Thus partners also have equal `R` and opposite signs `(-1)^m`. A nonempty fixed list with `k` rows has one of the forms

```text
(2k−1, 2k−2, …, k)      N = k(3k−1)/2,    R = 3k−2
(2k,   2k−1, …, k+1)    N = k(3k+1)/2,    R = 3k−1.
```

## From exceptions to ordinary partition numbers

Let `p(n)` count partitions allowing repeated parts, with `p(0)=1` and `p(n)=0` for negative arguments. For fixed `n>0`, take all pairs consisting of a strict partition D and an ordinary partition L of combined area n. Give the pair the sign of D. Equivalently take an ordinary partition of n and mark any subset of its distinct sizes, removing one copy of each marked size to obtain D and leaving L. Toggling the mark of the smallest size pairs every object with one of opposite sign. The sum is zero.

Instead apply Franklin’s involution to D and keep L. The empty D contributes `p(n)`. The two staircase families give the remaining terms. Rearranging yields

```text
p(n) = Σ_{k≥1} (−1)^(k+1) [p(n−k(3k−1)/2) + p(n−k(3k+1)/2)].
```

Only finitely many terms are nonzero. This explains how cancellation on strict partitions counts partitions with repetitions. The SK implementation moves the diagrams. The integer recurrence is checked separately in Python.

## Which scores can survive every move?

Fix a bound `M ≥ 7`. Use all strict lists satisfying `2 ≤ x ≤ M` and `1 ≤ m ≤ M−1`. Test only pairs with both members inside this domain. The two omitted nonempty diagrams with largest part at most M are the isolated singleton `(1)` and the full staircase `(M,…,1)` whose partner would leave the box.

Allow arbitrary rational tables `A`, `B` and `f` with a score

```text
S(λ) = A(x) + B(m) + Σ_{i=2}^m f(λᵢ).
```

Thus the first row and the row count each have their own table. All remaining rows share one table. A test asks whether this score agrees on **one specified pair**.

**Result.** Every preserved score in this class is `α N + β R + γ` on the domain. Exactly `3M−8` pair tests suffice in the worst case and fewer cannot certify preservation. There is no restriction on the three constants. Arbitrary functions of the entire diagram are outside the score class.

### A sufficient list

Give the member that loses a row in each test. Write `ΔA(x)=A(x+1)−A(x)` and similarly for B.

1. Test `(x,1)` for `2 ≤ x ≤ M−1`. These `M−2` tests imply `ΔA(x)=f(1)+ΔB(1)=c`. Test also `(m,m−1,…,1)` for `3 ≤ m ≤ M−1`. These `M−3` tests imply `ΔB(m−1)=c−f(1)`. Both tables have constant increments on their ranges.
2. Test `(x,x−1,2)` for `4 ≤ x ≤ M−1`. Cancelling the known changes to A and B gives `f(x)−f(x−1)=f(2)−f(1)=t`. These `M−4` checks leave a possible jump between 2 and 3.
3. Test `(6,5,4,3) ↔ (7,6,5)`. It gives `f(3)−f(1)=f(6)−f(4)=2t`. Now `f(j)=f(1)+(j−1)t` for every `1 ≤ j ≤ M−1`.

The last test matters. Count rows of length at least three **below the first row**. This score passes the first two groups. It changes from 3 to 2 on the last pair.

Substituting the three tables gives

```text
S(λ) = t N + (c−t) R + A(2) + B(1) − 2c.
```

All such scores are preserved. This proves sufficiency and gives the same classification without an upper bound for `x ≥ 2`, by taking larger boxes. For that unbounded statement the tests apply for all indices in the indicated families.

### Why fewer pair tests cannot work

There are `3(M−1)` independent input entries before imposing any equations, one table each on `x=2,…,M`, `m=1,…,M−1` and `j=1,…,M−1`. The preserving **tables** have exactly five free parameters `A(2),B(1),f(1),c,t`. Different tables may represent the same score, which is why this count exceeds three. Each tested pair supplies at most one independent linear equation. The codimension is `3(M−1)−5=3M−8`. Even an adaptive test using only equality answers must supply at least that many on its all-pass branch. Otherwise a nonpreserving table could still give exactly those answers.

For comparison, orient a nonfixed pair so that its bottom row of length `s` moves up. The largest part `x` on this side is at most `M−1`. Its first `s` rows are forced, as is the bottom `s`. The remaining parts form an arbitrary subset of `s+1,…,x−s`. Hence `x ≥ 2s` and the total number of pairs is

```text
Σ_{s=1}^{floor((M−1)/2)} Σ_{x=2s}^{M−1} 2^(x−2s)
  = Σ_{s=1}^{floor((M−1)/2)} (2^(M−2s)−1).
```

At `M=13`, 31 tests replace 2,724. At `M=100`, 292 replace 422,550,200,076,076,467,165,567,735,075. The latter total comes from the formula. Only the 292 chosen equations were constructed for that bound. The saving concerns the number of probes under this score model, with no claim about arbitrary predicates or wall-clock speed.

## Evidence and limits

Run `python3 -B research/franklin.py` and `node research/check_symbols.js`. The program verifies all 31,583 strict partitions of areas 0 through 50, including the empty partition, and groups their signed sums by both area and first hook. It compares the ordinary recurrence through 400 with independent counting by allowed part sizes. Exact elimination checks the rank of the proposed tests against all internal pairs for every bound from 7 to 13 and checks independence at 100.

The terms are hand-built. Inputs are ordered strict lists and outputs are compared in order, with no sorting. Two reducers check 81 inputs including both directions of every proposed test at bound 7. They also reduce the direct composition `Pair (Pair l)` without decoding between applications. The peak is 22,796 contractions in a 500,000-step budget per observation. Exhaustion would mean unknown. The browser presents seven examples, including both exceptional shapes. These finite checks accompany the general arguments above.
