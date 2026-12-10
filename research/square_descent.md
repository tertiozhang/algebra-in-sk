# Halve the target, swap the goal

[Try the program](https://tertiozhang.github.io/algebra-in-sk/#numbers/descent) · [Textbook](../book/en/natural-numbers.md#can-a-smaller-equation-take-more-work) · [Code](square_descent.py) · [中文推导](../研究日志.md#L3289)

Can a program change the equation **and still return the very same first solution**? Our [two searches](diophantine_squares.md) order the pairs 0 ≤ x ≤ y with x² + y² = n in opposite ways. Direct chooses the smallest x. Gap chooses the smallest y−x. At a fixed n, as x increases, y decreases, so Gap chooses the largest x.

For example, Direct at 50 wants (1,7). Direct at 25 gives (0,5). Taking the difference and sum gives (5,5), a valid solution of 50 that fails the first-answer requirement. Gap at 25 gives (3,4), which lifts to (1,7).

## Deriving a map from its constraints

We chose to look for an integer linear map M multiplying every squared length by a fixed positive integer c, with output in the same sector 0 ≤ x ≤ y. The two columns must be perpendicular and each have squared length c. This follows by matching the coefficients of x², xy and y². The second column (p,q), the image of (0,1), must have 0 ≤ p ≤ q. Only (q,−p) and (−q,p) are possible first columns. Checking the image of (1,1) suffices, since every point in the sector is x(1,1) + (y−x)(0,1).

This even classifies the possibilities. The first orientation requires p+q ≤ q−p, hence p = 0. The second needs p−q ≥ 0, hence p = q. Thus only a scalar multiple of the identity or of T(x,y) = (y−x,y+x) survives. The code bounds p by ⌊√(c/2)⌋, solves for q and checks the two orientations. At c = 2 it finds T alone and compiles both rows to SK. The template and target factor were chosen by hand.

**Coverage requires a separate proof.** At c = 5 there is no map of this form. At c = 25 multiplying both entries by five satisfies the shape test but misses (3,4) above n = 1. Neither result excludes other kinds of algorithms.

## Why two works

Write R(n) for the sorted pairs, in increasing order of x. Expanding the squares gives

```text
(y−x)² + (y+x)² = 2(x²+y²).
```

Any (u,v) in R(2n) has entries of the same parity, since squaring preserves parity. Its unique inverse ((v−u)/2,(v+u)/2) is integral, ordered, nonnegative and in R(n). Thus T is a bijection. Its first entry y−x decreases strictly as x increases in R(n). In particular

```text
map T R(n) = reverse R(2n)
T(T(x,y)) = (2x,2y)
```

This includes empty lists, a single pair and n = 0. The arithmetic is elementary. For historical context on sums of two squares see [Euler, E228](https://scholarlycommons.pacific.edu/euler-works/228/). We make no priority claim for the identity or the change of variables.

## An operator that takes a solver as input

Use the [previous notation and bracket compiler](diophantine_squares.md). N is successor, P is predecessor with P 0 = 0 in the numeral reading, A adds, and B composes. A solver j takes two decoders a,b in opposite orders of preference, then n. Its output chooses a handler for a pair or a fallback for a miss. All brackets are eliminated before running.

```text
Base = ([jab] j a) Search
Lift = [xy] Hit (x P y) (A x y)
Seed = [eo] e 0
Step = [teo] t o (B e N)
H    = [jabn] n Step Seed ([q] j b a q Lift Miss) (K (j a b n))
```

Applying P exactly x times to y computes y−x on the sector. The following are action laws, with q represented by q successors on zero. Supplying `o` instead of `e` changes an even state to an odd one. Supplying `B e N` instead of `o` changes an odd state to an even one, adding one to the count.

```text
(2q)   Step Seed e o   →* e q
(2q+1) Step Seed e o   →* o q
```

Hence `H j` passes an odd problem straight to j. For even n it invokes j at n/2 with its two decoders swapped, then calls Lift or returns Miss. The bijection and order reversal prove by induction that `k H Base a b n` returns the required first solution for any natural k, with a,b either XY,Gap or Gap,XY. The induction decreases k even at zero. A depth is a number of wrappers, not a promise of that many successful divisions. The outer k is itself an SK numeral acting on a program.

A deliberately less direct implementation computes the quotient again. Compare these inline definitions, using the original tree reducer without sharing.

```text
Half(n) = n Step Seed I I
Split   = [jabn] n Step Seed (K (j b a Half(n) Lift Miss)) (K (j a b n))
```

Split discards the counter already available in the even branch. Its replacement, a division expression, may be copied inside the search. H forwards the accumulating count. They implement the same mathematical transformation. H has 223 S/K leaves, Split has 303. These are the wrapper sizes alone.

## Results and limits

| Target and goal | Original | Split × 1 | H × 1 | H × 2 | H × 3 | H × 4 | H × 5 | H × 6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 50, smallest x | 14,706 | 15,559 | 8,947 | 9,480 | 10,013 | 10,546 | 11,079 | 11,612 |
| 64, closest | 95,194 | 35,583 | 19,958 | 17,100 | 7,710 | 11,504 | 9,120 | 14,331 |

At 64 the six successive halves end at 1. Three layers stop at 8. They use fewer steps than six for this goal. Each lift incurs arithmetic and readout costs. The minimum in a row applies only to the listed programs.

Run `python3 -B research/square_descent.py`. A separate arithmetic enumeration checks the reversed lists for n = 0 through 1,024. Two normal-order SK reducers check both branch and quotient at 0 through 16, the two failed no-swap controls at 50, and 432 complete searches across 27 targets (0 through 20, 25, 32, 40, 50, 64 and 100), two goals, and eight programs. Each run checks the final form and step count with the [same reader](diophantine_squares.py). The baseline calls Search directly. The other counts include the Church depth, transformation, search, restoration and readout. Exceeding 250,000 steps means unknown. No timeout was needed to reject a candidate.

Of the 16 even targets, H at depth one beats the original on 11 for Direct and 14 for Gap. Split wins on 3 and 10 respectively. The [browser](../docs/symbols.js) reduces the programs itself for seven targets. The short explanation of the first halving separately runs the smaller equation and is excluded from the table. Run `node research/check_symbols.js` to cross-check all 112 table entries. No speed claim is made for arbitrary targets, other numeral encodings, reduction with sharing or wall-clock time.
