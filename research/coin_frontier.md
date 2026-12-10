# A finite table for two change-making problems

[First calculation](../book/en/natural-numbers.md#how-can-one-table-solve-two-addition-puzzles) · [Swap the columns](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-frontier) · [Program and checks](coin_frontier.py)

Fix a finite set A of k ≥ 2 distinct positive integers, with largest member b. Repetitions are unlimited. Let L(n) be the fewest pieces from A summing to n, with L(0) = 0 and L(n) = ∞ when n is unreachable. We allow redundant sizes and a common divisor. The reflected set is A′ = {b} ∪ {b−a : a in A, a < b}.

For A = {3,8,10}, the reflected sizes are {2,7,10}. With two slots of capacity ten, the target 12 would leave 8 unused. Both can be made separately, 12 with four threes and 8 with four twos. Neither fits two slots. The point of the table is to remember **which amounts can occur together**.

## Record used and unused capacity together

A slot contributes (a,b−a) when filled with a and (0,b) when empty. The full piece b contributes (b,0). An arrangement of h slots gives a pair (x,y) with x+y = hb. The second coordinate is the total in the reflected problem. Reflection swaps an empty slot with a full one.

Group attainable pairs by x modulo b. Inside a row, discard a pair if another distinct pair is no larger in either coordinate. Both differences are multiples of b. Adding full and empty slots reconstructs the discarded pair, and the same replacement works after any further additions. A surviving pair is minimal in the coordinatewise order. Call the list of all survivors the frontier. Reversing the coordinates gives exactly the frontier for A′, with row r moving to row −r mod b.

For n ≥ 0, the formula for the minimum is

```text
L(n) = min { (n+y)/b : (x,y) retained, x ≤ n, b divides n+y }.
```

Every eligible pair can be extended by (n−x)/b full pieces. Conversely a shortest representation gives an attainable pair (n,bL(n)−n), which dominates a retained one. This proves the formula, with an empty minimum read as ∞. A budget of h slots suffices exactly when some eligible pair also has y ≤ hb−n. Interchanging the coordinates gives the opposite minimum. In particular the first x in each nonempty row decides ordinary reachability by a single comparison. Missing rows are precisely the residues not divisible by gcd(A), since a finite additive submonoid of a cyclic group is a subgroup.

Here is the entire row for remainder 2 modulo 10 with A = {3,8,10}.

| Used x | Unused y | A shortest sum | Reflected sum |
|---:|---:|---|---|
| 12 | 28 | 3+3+3+3 | 7+7+7+7 |
| 22 | 18 | 3+3+8+8 | 7+7+2+2 |
| 32 | 8 | 8+8+8+8 | 2+2+2+2 |

Keeping just the endpoints would get both first reachable values right. It would overestimate L(22) as 5. In general every retained pair is necessary for this table format. At its own target x, an earlier entry in the row has strictly larger y, and a later entry is too large to use.

## Constructing the table and checking a proposed answer

Start from (0,0) and extend accepted pairs by the k−1 sizes below b, processing complete levels in order of the number of slots. A replacement that strictly improves at least one coordinate without increasing the other has smaller coordinate sum and hence occurs earlier. When such a replacement exists, skip the prefix and all its continuations. Equal pairs also need only one representative. A retained pair cannot contain a full or empty slot. Removing one would strictly improve one coordinate while preserving the row and the other coordinate.

A finite candidate can be checked independently of the search order.

1. Require the origin, valid nonnegative coordinates, correct residues and x+y divisible by b. Within each row x increases strictly and y decreases strictly.
2. Every nonzero pair must have a predecessor in the table after removing one actual piece.
3. Every one-piece extension of every entry must dominate or equal an entry in its new row.

Condition 2 proves attainability by decreasing the slot count. Condition 3 proves coverage by induction on a word of pieces. Empty slots preserve coverage automatically. With condition 1 this gives exactly the frontier. The checks reject both an omitted middle entry and a fictitious (12,8) substituted for the three entries above.

## A sharp bound without guessing a search depth

A retained pair has at most **b−k+1 pieces**. Order the pieces arbitrarily and read the successive prefix sums modulo b, including zero. A repeated residue would give a nonempty block summing to a multiple of b. Removing it strictly improves the used amount without increasing the unused amount.

Furthermore, no prefix of length j ≥ 2 can have the residue of a size c < b in A. Its total would be c+tb with 0 ≤ t ≤ j−1. Its unused amount is (j−t)b−c ≥ b−c. Replacing the entire prefix by c improves at least one coordinate, a contradiction. Thus after the first piece only the b−k residues outside {0} ∪ (A without b) are available, each at most once. This proves termination as well as the bound.

Write X for the largest retained x. The exact failures of L(n+b) = L(n)+1 for nonnegative n are the values **x−b for retained x ≥ b**, using ∞+1 = ∞. At such a point a new entry becomes available and strictly decreases the required deficit or makes a previously unreachable residue attainable at this size. At every other step the eligible entries stay unchanged. Consequently

```text
X ≤ (b−1)(b−k+1)
L(n+b) = L(n)+1 whenever n > (b−1)(b−k+1)−b.
```

The bound on X is sharp for every 2 ≤ k ≤ b. Take {1,…,k−2} ∪ {b−1,b}. Use b−k+1 copies of b−1. Their total deficit is b−k+1. Every smaller denomination alone has larger deficit. A dominating pair cannot use any such piece or an empty slot. The congruence forces exactly b−k+1 copies of b−1, and a full slot would make the total larger. This proves sharpness, including k = 2. For k = b no nonnegative failure remains.

## Count every failure of the two separate reachability tests

In a nonempty row write the frontier as (x₀,y₀), …, (xₛ,yₛ). Consider pairs (n,d) in this row with n+d = hb. The two unbounded tests only require n ≥ x₀ and d ≥ yₛ. For xᵢ ≤ n < xᵢ₊₁ the true requirement is d ≥ yᵢ. Thus the false positives are disjoint rectangles in steps of b.

```text
xᵢ ≤ n < xᵢ₊₁,   yₛ ≤ d < yᵢ,    n ≡ xᵢ and d ≡ yᵢ (mod b)
count in rectangle i = ((xᵢ₊₁−xᵢ)/b) ((yᵢ−yₛ)/b)
last failing slot count in it = (xᵢ₊₁+yᵢ)/b − 2
```

The last formula uses the upper corner (xᵢ₊₁−b, yᵢ−b). Take the maximum over adjacent entries in all rows. With no such entries there are no false positives. For {3,8,10} the 18 retained pairs give 10 false positives over **all** slot counts. The last occur at h = 4, for totals 15 and 25. At h ≥ 5 the two separate tests suffice. A different threshold controls the minimum-length recurrence. Its last failure is at n = 25 since X = 35.

## Context and reproduction

The reflection and the eventual structure of iterated sumsets are classical. See [Granville and Walker, Theorem 1](https://arxiv.org/pdf/2006.01041#page=2) for a sharp uniform result with coprime generators, after adjoining zero. For the role of the largest denomination in change-making see [Chan and He, Lemma 4.1](https://arxiv.org/pdf/2110.02503#page=6). [Barron, O’Neill and Pelayo, Theorem 4.3](https://arxiv.org/pdf/1409.3425#page=11) treats minimum factorization lengths for minimal generating sets. The local certificate and bounds above are proved directly. No priority claim is intended.

Run `python3 -B research/coin_frontier.py` and `node research/check_symbols.js`. Python builds the table, verifies the three conditions and compares against direct dynamic programming for all 1,013 sets with 2 ≤ b ≤ 10 and at least two sizes. Each test uses totals through 2b² and slot counts through 2b. These ranges contain the proved bounds. The SK query uses only a selector, b, the target and a list of numerical pairs. Two reducers check 180 queries. The browser builds the table separately and checks 1,614 oriented queries across five sets. A missing answer is encoded separately from zero. The observation budget is 500,000 reductions, with exhaustion treated as unknown.
