# Two maps on every integer partition

[Try all partitions through 10](https://tertiozhang.github.io/algebra-in-sk/#numbers/partitions) · [Beginner lesson](../book/en/natural-numbers.md#how-can-two-rules-give-the-same-count) · [Source and tests](partitions.py)

A partition is a finite multiset of positive integers. Its weight is their sum. The empty partition has weight zero. Two lists represent the same partition when each positive integer occurs equally often in both. This preserves multiplicity and forgets order. Equality of sums alone would identify 3 with 2 + 1.

For each partition P we compute two other partitions of the same weight.

* **Pack** merges equal parts until no two are equal.
* **OddParts** splits each even part into two halves until every part is odd.

For example, 3 + 3 + 2 + 1 gives 6 + 2 + 1 under Pack and 3 + 3 + 1 + 1 + 1 under OddParts. The four starting partitions in this family result from choosing either 6 or 3 + 3 and independently either 2 + 1 or 1 + 1 + 1.

## Count the whole set

```text
More := [gd] Allow d (g (N d))
Part := [n] At n (n More (K Unit) 1)
```

Use the previous [infinite series](forward_steps.md). The Church numeral n supplies both a bound and an index. Applying More n times starting at the constant Unit function, then supplying 1, gives Allow 1 (Allow 2 (… (Allow n Unit)…)). No positive part larger than n can occur. At therefore reads the ordinary partition number p(n) from this finite product of infinite series. For zero the product is empty and p(0) = 1. Neither enumeration of partitions nor a stored table supplies the count to Part.

## Change a partition

The notation uses [bracket abstraction](clock_bit.py), Church addition A, composition B, [three-way choice C](number_choice.py) and [division with remainder](number_division.py). Each input list is represented by the following Scott constructors. The implementation calls OddParts `ODD` locally.

```text
Nil    := [ch] h
Cons   := [xtch] c x t
Act    := [gflxt] f x (g g f l t)
Each   := [gflt] t (Act g f l) l
Fold   := Each Each

Place  := [gxyu] C x y (Cons x (Cons y u))
                       (g g (A x x) u)
                       (Cons y (g g x u))
Insert := [gxt] t (Place g x) (Cons x Nil)
Pack   := Fold (Insert Insert) Nil

Halve    := [gxqr] r (K (Cons x)) (B (g g q) (g g q))
Split    := [gx] DivMod x 2 (Halve g x)
OddParts := Fold (Split Split) Nil
```

Each nonempty list calls the first handler with its head and tail. The empty list selects the second argument. Fold replaces the empty list by l and each constructor by f. In Pack, the recursively processed tail is strictly increasing. When inserting x in front of y, place x immediately if smaller, insert twice x into the remaining tail on equality, or preserve y and continue if x is greater. Every recursive insertion has a shorter tail. In the collision case all remaining parts and the new part exceed the removed y, so the ordering invariant holds.

For OddParts, the result of processing one part x is itself a function on a list. If x is odd it prepends x. If x = 2q, it composes the function for q with itself. Each q is positive and smaller than x, so the recursion terminates. Zero as a part would invalidate this argument. In both constructions, permuting the input preserves the output multiset by the argument below.

## Why only the outer map matters

Write each part uniquely as d times a power of two, for odd d. For each d let m(d) count how many copies of d would result from fully splitting all parts in that family. Thus 12 contributes four copies of 3. Both operations preserve every m(d).

The odd representative is prescribed by these counts. A distinct representative is also forced. In the family of d, the presence of d is determined by the parity of m(d). Remove that possible copy and halve all remaining parts. The same question now has total ⌊m(d)/2⌋ in units of d. Induction gives uniqueness. Merging terminates because each merge reduces the number of parts. Every possible merge order therefore has the same result.

It follows that the two maps restrict to inverse bijections between the odd and distinct partitions. This is the classical theorem of [Euler, chapter XVI, §326](https://www.17centurymaths.com/contents/euler/introductiontoanalysisvolone/ch16vol1.pdf#page=12) with the [Glaisher bijection described by Nyirenda, pp. 241–242](https://ajc.maths.uq.edu.au/pdf/71/ajc_v71_p241.pdf). We make no novelty claim for the mathematical statements.

On **all** partitions they do more. With F ∘ G applying G first, we have F ∘ G = F for every choice of F and G among these two maps. Hence they form a two-element left-zero semigroup under composition. They differ on the partition 2. The table below is on partitions of all weights together.

| Outer map ↓ / inner map → | Pack | OddParts |
|---|---|---|
| Pack | Pack | Pack |
| OddParts | OddParts | OddParts |

This equality is sensitive to representation. On the raw input list [3,3,2,1], OddParts yields [3,3,1,1,1], while OddParts after Pack yields [1,1,1,3,3]. Those lists differ as sequences. The multiset equivalence is compatible with both maps, since equal multisets have identical m(d) values.

## How many inputs share a row?

Let b(m) count partitions of m into powers of two, including 1. Within one odd family d, dividing each part by d gives exactly such a partition of m(d). The choices in different families are independent. Thus the number of inputs in a row is the product of b(m(d)) over the occupied families. The empty product is 1.

We have b(0) = 1. For m positive, removing a 1 from partitions that contain it gives b(m−1) choices. If no 1 occurs, all parts are even and halving gives b(m/2) additional choices for even m only. At weight 9 the eight row sizes in increasing order are 1, 1, 2, 2, 4, 4, 6 and 10. Their sum is 30.

## What was checked

Run `python3 -B research/partitions.py` and `node research/check_symbols.js`. The construction and proofs are manual. Part, Pack and OddParts compile to 623, 814 and 626 S/K leaves. Two independent normal-order reducers compare normal forms and stopping times. The observers read each numeral by counting f applications around a fresh x. The budget is 500,000 contractions per observation. Exhaustion means unknown.

For n from 0 through 10 the independent enumeration contains 139 partitions in 43 families. Python checks both individual maps and all 556 compositions without sorting or decoding the intermediate lists. JavaScript independently checks the counts, both mixed compositions and all row sizes. The browser enumerates the menu and groups the SK results, sorting the final lists for display. These bounded checks complement the general proofs.
