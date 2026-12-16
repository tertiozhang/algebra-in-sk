# One move from the best product

[Program](distinct_product.py) · [Try a total](https://tertiozhang.github.io/algebra-in-sk/#numbers/distinct-product) · [中文](../book/zh/natural-numbers.md#distinct-product) · [English](../book/en/natural-numbers.md#distinct-product)

Fix a positive integer n. A partition is a **set** of positive integers
summing to n. Order is ignored and one part is permitted. The score is the
product. Second place means the largest score strictly below the maximum.
There is no second place for 1 or 2.

The maximum reproduces [Tomislav Došlić, Theorem 3.1](https://cs.uwaterloo.ca/journals/JIS/VOL8/Doslic/doslic33.pdf#page=3).
We give a local proof, invert the rules to list at most six candidates for
second place and classify the ties. No claim of priority for these deductions.

## Four improving moves

Only use a move when all new parts are distinct and absent from the
untouched parts. Every move preserves the total.

| Move | Replace | With | Increase in the affected product |
|---|---|---|---:|
| A | 1 and the largest part h > 1 | h+1 | 1 |
| B | x < y, y−x ≥ 3 | x+1, y−1 | y−x−1 |
| C | x ≥ 5 | 2, x−2 | x−4 |
| D | 4, 6 | 2, 3, 5 | 6 |

For example {4,6} blocks B by a collision at 5 and blocks C by a
collision at 4. It would be a false stopping point without D.

**Why all paths give the same winner.** Increasing scores and finitely
many partitions imply termination. Apart from {1}, a terminal set cannot
contain 1. Between its endpoints at most one integer is missing. Otherwise
use the occupied position just before the first hole and the occupied
position just after the last for B.

* Minimum ≥ 5 allows C.
* Minimum 4 allows C on 5 if present. With another part but no 5, the
  one-hole bound forces 6 and D applies. Only {4} survives here.
* Minimum 3 permits a consecutive interval, or an interval missing just
  the penultimate integer. For any earlier hole g, split g+2 into 2 and g.
* Minimum 2 permits a consecutive interval or one internal hole.

Conversely none of these surviving forms admits a move. In particular
C needs an absent 2 and an absent position two steps below its target.
The following rows list exactly the surviving forms, once each.
Write Tₘ = m(m+1)/2. For m ≥ 2 put n = Tₘ−1+r where 0 ≤ r ≤ m.

    0 ≤ r < m     {2,…,m+1} except m+1−r
        r = m     {3,…,m} together with m+2

Take {3,…,2} to be empty. The first line walks the omitted position
down to 2. The second includes the exceptional singleton {4}. Sums run
from Tₘ−1 through Tₘ₊₁−2, so adjacent rows neither overlap nor leave a
gap. Each total has one terminal set. Any choice of legal moves must reach
it, proving strict optimality and uniqueness.

## The reverse search

Every runner-up admits an improving move. Its destination must be the
winner, since there is no intermediate score. Thus it suffices to reverse
**one** move from the winner W. Test all the following legal replacements.

| Reverse | Candidate | Score divided by the maximum |
|---|---|---|
| A | h=max W becomes 1, h−1 | (h−1)/h |
| B | i < j become i−1, j+1 | (1−1/i)(1+1/j) |
| C | 2 and x > 2 become x+2 | 1/2+1/x |
| D | 2,3,5 become 4,6 | 4/5 |

**Six suffice.** In reverse B, i must start a consecutive run and j must
end one. At most two runs give at most three choices. In reverse C, x+2
must be beyond the maximum or equal to the single hole. Thus x is h−1,
h, or the hole minus two, at most three choices. Reverse D requires both
4 and 6 absent and 5 present, so its only possible winner is {2,3,5}.
If reverse A applies to a nonsingleton, the second run is a singleton
and B has at most two choices. Also h−1 is missing, leaving at most two
choices for C. The total is at most six in all cases. At n=22 the winner
{2,3,4,6,7} admits three B and three C moves, so this bound on the list
is attained. It is not a lower bound on all possible algorithms.

## Exactly five ties

The ratios in the table also let us settle all sizes, without extrapolating
from the experiment. Use h for the maximum and g for an internal hole.

1. **No hole.** For {2,…,h}, h ≥ 3, the smallest legal x in reverse C
   gives the unique largest ratio. Even x=h beats B on 2,h. For {3,…,h}
   with at least two terms, only B on the endpoints is available. The
   singleton cases are immediate.
2. **At least two parts above g.** The minimum must be 2. B on
   g+1,h gives a ratio strictly above g/(g+1), and strictly beats B on
   2,h. The remaining B inside the left run, if legal, has ratio at most
   2/3. For g=3 or 4, reverse C requires x ≥ 4 and yields at most 3/4.
   For g ≥ 5 it gives at most 5/6. Neither A nor D applies. The best
   predecessor is unique.
3. **Just one part above g.** Now g=h−1. For h ≥ 7, A gives at least
   6/7. C gives at most 5/6. B must start at 2 or 3 and end at h−2 or h,
   giving at most (2/3)(6/5)=4/5. D cannot apply. For h ≤ 6 the possible
   sets give exactly the following comparisons. The last column lists
   every remaining candidate score, including repetitions.

| n | Winner | Tied second places | Second score | Lower candidates |
|---:|---|---|---:|---|
| 6 | 2+4 | 1+2+3 and 6 | 6 | 5 |
| 8 | 3+5 | 1+3+4 and 2+6 | 12 | none |
| 10 | 2+3+5 | 1+2+3+4 and 4+6 | 24 | 21, 20, 18 |
| 13 | 3+4+6 | 1+3+4+5 and 2+5+6 | 60 | 56 |
| 15 | 2+3+4+6 | 1+2+3+4+5 and 4+5+6 | 120 | 96, 90, 84 |

## From a finite term to an unbounded sequence

The hand-written SK generator uses Church numbers and Scott lists.
`WALK` starts with descending t = [m,…,2] and empty ascending y.
It emits reverse(t) followed by y, then removes the head of t, adds one
to it and prepends it to y. After r moves the omitted position is m+1−r.
Once t is empty the walk emits y and continues with the extra list
[3,…,m,m+2]. The next row prepends m+1 to the original t. Two seed
entries at indices 0 and 1 align the stream, with index 0 used as padding.
`BEST n` uses n to advance the stream. `MAX n` folds multiplication over
its answer. No host-supplied square root, row number or gap occurs in
these SK expressions.

**Division of work.** Ordinary mathematics proves the rules. Python
chooses the constructors and computes the reverse search. The SK stream
constructs the winner and can multiply it. The page takes the winning
parts from SK and compares candidate products in JavaScript using BigInt.
It also reduces `MAX` through n=20. There is no general SK runtime claim.

Run `python3 -B research/distinct_product.py`. The host checks all 11,382
distinct partitions through 42 and 63,901 directed moves in both directions.
An independent descending-sum dynamic program verifies the top two scores
and their multiplicities through 1,000. For a fixed next part, multiplication
by it preserves score order, so only the best two distinct scores per sum
are needed. Each part can enter at most once. At n=500 the count is
732,986,521,245,024 and the reverse list has six entries. Two SK reducers
agree on 67 lists (1 through 64, 100, 200, 500) and 20 products, with
peaks of 102,681 and 61,599 steps respectively. No unknowns.
