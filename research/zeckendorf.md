# Count every shortest Fibonacci sum by reading its gaps

[Try the two SK terms](https://tertiozhang.github.io/algebra-in-sk/#numbers/fibonacci) · [First calculation](../book/en/natural-numbers.md#how-many-shortest-sums-are-there) · [Source and independent checks](zeckendorf.py)

Let w₀ = 1, w₁ = 2 and wᵢ₊₂ = wᵢ + wᵢ₊₁. A representation of n ≥ 0 is a finite multiset of these positive weights. Repetition is allowed, order is ignored, and length counts summands. Write a representation as a sorted list of **indices**, so [0,3,5] means 1 + 5 + 13.

**Result.** If the shortest length is m ≥ 1, there are at most wₘ₋₁ shortest representations. This bound is attained for every m. Two counters suffice to find the exact number from the gaps in the standard list. For zero the empty sum is the only answer.

## Why normalization gives a minimum

A standard list has strictly increasing indices with gaps at least two. Lists restricted to indices below k give every integer in [0,wₖ) exactly once. This holds for k = 0,1. For k ≥ 2, lists omitting k−1 fill [0,wₖ₋₁). Those using it omit k−2 and fill [wₖ₋₁,wₖ₋₁+wₖ₋₂). The intervals meet without overlap. This proves existence and uniqueness and justifies choosing the largest weight that fits.

Use the following local replacements on multisets of indices.

```text
(i,i+1) → (i+2)
(0,0)   → (1)
(1,1)   → (0,2)
(i,i)   → (i−2,i+1)     for i ≥ 2
```

Each preserves n. Each strictly increases the sum of the **squares of the weights**, bounded by n². A merge gains twice the product. A replacement of two equal weights x by x−d and x+d gains 2d². Thus every order of moves stops. A terminal list is standard, and no move increases length. The standard list is therefore shortest even among sums allowing repetitions.

This is the setting of [Baird-Smith et al., Definition 1.1 and Theorem 1.2](https://arxiv.org/pdf/1809.04881#page=2), with indices shifted down one. See also [Cordwell et al., Theorem 1.1](https://arxiv.org/pdf/1608.08764#page=2) for summand minimality in a wider class. The counting argument below is self-contained. We make no priority claim.

## Read every shortest sum in one direction

From a shortest list, normalization cannot use a merge. Reverse the remaining moves from the standard list. They contract (i,i+3) to (i+2,i+2) or (0,2) to (1,1). Every result still has minimum length. Thus the shortest sum is unique precisely when the standard list has neither a gap of three nor the pair (0,2).

**Why adjacent slots suffice.** A shortest list cannot contain consecutive indices or two zeros, since either would allow a merge. Inside an interval of width three between eligible endpoints, each interior index would be consecutive to one endpoint. The same holds for (0,2). So the endpoints can be chosen in neighboring slots, using the last copy on the left and the first on the right. A contraction stays within their interval, keeping the list sorted.

**Why no right-to-left pass is needed.** Label an edge by the slot of its left endpoint. Immediately after contracting edge p, edge p−1 cannot contract. An ordinary contraction increases the gap on its left by two. That gap was zero or at least two. A new gap of two would have to start at index zero to qualify, which would require two zeros before the move. The special contraction already starts at the first slot. Consecutive moves on the very same edge are also impossible.

Any adjacent inversion in a sequence of edge labels must therefore involve disjoint slots. Interchange the two moves. Both are still legal and produce the same result. Sorting this way yields strictly increasing edge labels, since a repeated label would become consecutive. Two different increasing selections yield different lists. At the first edge where they disagree, its left slot changes on exactly one path and is never touched again. We have a bijection, so counting such selections counts multisets exactly once.

## The two counters

At an original pair of neighboring slots with indices i < j, let a count prefixes that skipped the previous edge and b count those that took it. Start at (1,0). The current left index is i in the first case and i−1 in the second. The right index is still j. Skipping always gives a+b. Taking gives

| Original pair | New b | Reason |
|---|---:|---|
| gap 3 or (0,2) | a | eligible before shifting |
| any other gap 2 | b | shifting creates a gap of three |
| gap ≥ 4 | 0 | too far apart |

Return a+b after the last edge. For 19 the indices [0,3,5] give (1,0) → (1,1) → (2,1). Counting only the original opportunities would miss the last of these sums.

```text
1 + 5 + 13    3 + 3 + 13    3 + 8 + 8
```

A gap of at least four resets b to zero. Consequently blocks separated by such gaps have independent choices and their counts multiply.

**Sharp bound.** Always a ≥ b ≥ 0. The next state is bounded coordinatewise by (a+b,a), an increasing function of the coordinates. Taking gaps of three everywhere realizes that upper bound at every step. Starting from (1,0), the totals for m = 1,2,3,… are exactly 1,2,3,5,8,… . For example [0,3,6,9] gives 116 and five shortest sums. In contrast, [0,3,5,7,…] with m terms gives exactly m choices since each subsequent gap of two keeps b = 1. Thus every positive count occurs.

## Why the SK adder terminates

`AddFib` folds insertions from the right of the first list into a standard second list. To insert i before head j and tail t, keep both when i+1 < j, merge when i+1 = j, and use the equal-pair rule when i = j. In the latter case the carried i+1 lies below every index in t. It can only stay or merge upward. Any leftover low index max(0,i−2) for i ≥ 1 is therefore separated by at least two. For i > j, insert i into t, then reinsert j into the result. Just prepending j can leave a collision.

For termination use lexicographic induction on (total weight n, n² minus the sum of squared weights, incoming index i). A merge or equal-pair rewrite decreases the first or second component of the recursive call. For i > j the inner call omits j. The outer call has unchanged n, no smaller sum of squares, and a smaller incoming index. Each insertion thus terminates and uses only the proved replacements and reordering. This concerns the algorithm and observation of finite lists, without requiring strong normalization of untyped SK.

`AddFib` and `CountFib` use Scott lists of Church indices. Read the result by folding the list and applying each numeral to a fresh step and a seed. The second term consumes the first term's output directly. Two counters describe the mathematical algorithm. This does not assert constant space or linear reduction time for an unshared SK tree.

Run `python3 -B research/zeckendorf.py`. Independent unbounded change by denomination checks lengths and counts through 150,000, with all minimizers reconstructed through 4,096. Two reducers check 263 sums and counts under a 500,000-step budget per observation. Exhaustion is unknown. `node research/check_symbols.js` checks all 961 input pairs on the page. The browser prepares inputs and lists witnesses separately from the SK calculation.
