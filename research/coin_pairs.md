# From a rational path to exact neighboring coin counts

[Program](coin_pairs.py) · [Choose the counts](https://tertiozhang.github.io/algebra-in-sk/#numbers/coin-pairs) · [中文](../book/zh/natural-numbers.md#coin-pairs) · [English](../book/en/natural-numbers.md#coin-pairs)

For b ≥ 2 let H(n) count ways to make n using coins of values 1,b,b²,…
with **at most b of each**. Coins of a given value are indistinguishable.
Set H(−1)=0 and H(0)=1. The output at index t ≥ 1 is the ordered pair
P(t) = (H(t−1),H(t)). The two entries must agree exactly with the requested
counts. P(0) = (0,1) is the initial state.

This reconstructs the binary case of [Calkin and Wilf, *Recounting the
Rationals*](https://doi.org/10.1080/00029890.2000.12005205) using the
[existing rational actions](rational_paths.md). For the general recurrence
see [Dilcher and Ericksen, equations (18)–(19)](https://cs.uwaterloo.ca/journals/JIS/VOL22/Dilcher/dilcher44.pdf#page=7),
where s_b(n) = H(n−1). We derive an inverse for exact counts and a search
for the earliest occurrence. No priority claim is made.

## A third action changes the range

To make bn, the number of unit coins must be zero or b. After choosing
them, divide the remaining denominations and total by b. To make bn+r
with 0 < r < b, the number of units must be r. Thus

    H(bn)   = H(n−1) + H(n)
    H(bn+r) = H(n)                   (0 < r < b).

For P(n) = (a,c) this gives the following digit actions, read most
significant digit first.

| Digit appended to n | Action | P(bn+digit) |
|---|---|---|
| 0 | L | (a,a+c) |
| 1 | R | (a+c,c) |
| 2 through b−1 | Copy | (c,c) |

All nonzero leading digits take the initial state to (1,1). Once both
entries are positive, L gives a smaller first entry, R a larger one and
Copy equal entries. L and R preserve the gcd. Copy preserves the exact
second entry, even when it exceeds one.

For a target (a,c) of positive integers, undo the larger entry by
subtracting the smaller. Record 0 if the second was larger, 1 if the first
was larger. The sum decreases strictly. Reverse the recorded digits to
get a forced suffix S(a,c). The stopping pair is (d,d) with d=gcd(a,c).

* **b=2.** Each coprime pair appears exactly once, at the canonical index
  word `1` followed by S. A common divisor greater than one is impossible.
* **b≥3.** Every positive pair appears infinitely often. A direct witness
  is `1`, then d−1 zeros, then `2`, then S. The zeros make (1,d), and the
  copy makes (d,d). Insert any number of extra copies just after the
  initial 1 to obtain distinct indices. The index t is positive,
  allowing a lower total of zero.

For instance 2/3 and 4/6 specify the same [rational program](rational_paths.md).
Both suffixes are `10`. Only the first pair can be realized with binary
coins. In base three, `10210` gives

    (0,1) → (1,1) → (1,2) → (2,2) → (4,2) → (4,6).

The word represents 102 in decimal. The requested totals are 101 and 102.

## Earliest occurrence without scanning totals

Fix b≥3. Order canonical words by length and then lexicographically,
equivalently by their represented indices. Let M(d) be the earliest
word with second count d, permitting the empty word for zero. Let E(d)
be the earliest positive index word with pair (d,d), and A(a,c) the
earliest word for a pair. Juxtaposition means concatenation.

    M(1) = empty             E(1) = 1
    E(d) = M(d) 2                              for d > 1
    A(a,c) = E(gcd(a,c)) S(a,c)
    M(d) = min { A(i,d) : 1 ≤ i < d }         for d > 1

An equal pair with d>1 must end in a copy. Among those digits 2 is least.
The earlier prefix must have second count d. For an unequal pair the
suffix is forced, and appending a fixed suffix preserves word order.
Finally a first visit to second count d>1 must end in L, since all other
moves leave this count unchanged. L makes the first count strictly smaller,
so the minimum above is exhaustive. Each recursive call uses gcd(i,d)<d.
Memoization through d needs at most d(d−1)/2 trial pairs, besides the
cost of producing, comparing and storing their words. All optimal words
use only 0,1,2. The same strings work in every base b≥3, though their
numerical values change.

**Why an earlier copy can matter.** With only digits 0,1, the first
second count 6 requires a coprime first count below 6, hence 1 or 5.
The earliest word is `100000`. Allowing a copy inside the prefix gives
`10020`, with states (1,1), (1,2), (1,3), (3,3), (3,6). In base three
this moves the first visit from index 243 to 87. The first (6,6) is
therefore `100202` at 263, versus 731 for the direct construction.
Minimizing the digit word is distinct from minimizing SK reduction steps.

## What runs in SK?

The same higher-order word is applied to three different sets of
instructions. On free symbols it spells the word, on the coin actions
it produces a pair, and on the arithmetic actions x ↦ bx+i it produces
the index. Canonical words need only three digits. For arbitrary higher
bases the forward **count** test collapses digits ≥2 to 2, a substitution
that would corrupt an index readout.

    Empty       = [l r c] I
    Appendᵢ w   = [l r c z] actionᵢ (w l r c z)
    Counts w    = w L R Copy (Pair 0 1)
    Extend p w  = [l r c z] Path p l r (w l r c z)
    Seed d      = [l r c z] c ((Pred d) l (r z))
    Solve p     = Extend p (Seed (p Gcd))

Here action₀=l, action₁=r, action₂=c. The [program](coin_pairs.py) uses
bracket abstraction, the existing Euclidean gcd and the existing Path term.
The direct `Counts (Solve p)` route consumes a raw target pair and has no
intermediate host decoding. The optimized route uses a host search for E(d),
then lets SK extend that prefix and check both counts. The browser receives
eight precomputed roots and runs both constructions, with a host gcd for
the root lookup. No search for the SK definitions is claimed.

## Evidence

Run `python3 -B research/coin_pairs.py`. A host computation multiplying
finite series independently checks 10,000 adjacent pairs per base in
2,3,4,5,7 and checks earliest visits in those windows. It finds 10,000,
875, 201, 94 and 43 distinct pairs respectively. Larger counts may first
occur beyond the window. The general arguments above establish existence
and minimality without a cutoff.

The SK checks cover 400 forward pairs, all 64 ordered targets from 1
through 8 in both directions, and selected numeric indices. Four composed
binary index readings exceeded 500,000 steps and were retried with a
2,000,000 limit. Across 704 observations the largest final attempt took
1,517,135 contractions. No unknown remained.
