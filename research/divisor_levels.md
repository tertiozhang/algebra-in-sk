# Recovering divisibility from an unordered bag of level sizes

[Beginner lesson](../book/en/natural-numbers.md#what-if-we-erase-the-divisors) · [Reveal one level at a time](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-levels) · [Executable checks](divisor_levels.py)

Take the positive divisors of a positive integer, ordered by divisibility. A step goes upward with no divisor strictly in between. Level 0 contains 1. Delete every edge and every label, then shuffle the **sizes** of all levels, retaining repetitions. Even this bag determines the order up to isomorphism.

For example, the bag {3,1,2,1,2} gives the row (1,2,3,2,1), hence the exponents (2,2). The order is a three-by-three grid. The primes could be 2 and 3, or 5 and 11. Their values are gone.

## Why shuffling is harmless

Write n as a product of distinct primes with positive exponents e₁,…,eᵣ. For n = 1 the list is empty. Unique factorization identifies each divisor with one vector of integers between 0 and eᵢ in coordinate i. Divisibility means coordinatewise comparison. A cover increases one coordinate by one. The height D is the sum of the eᵢ, so the bag has D+1 entries. A divisor on level j has j prime factors with repetition. For the classical setup by degree see [de Bruijn, van Ebbenhorst Tengbergen and Kruyswijk, *On the set of divisors of a number*](https://pure.tue.nl/ws/portalfiles/portal/4373475/597494.pdf#page=2). We give the reconstruction argument here and make no priority claim.

The coefficient of Xʲ in W(X) = ∏ᵢ (1 + X + … + X^(eᵢ)) is the size wⱼ of level j. Each tuple of choices contributes once. Replacing each coordinate aᵢ by eᵢ−aᵢ proves symmetry.

The row increases weakly to the middle. Start at (1) and multiply by one factor at a time. Let the old symmetric row a have degree L, with zeros beyond either end. The factor for exponent e gives the sliding sum bⱼ = aⱼ+…+aⱼ₋ₑ. Its successive difference is aⱼ−aⱼ₋ₑ₋₁. When 2j ≤ L+e, index j is at least as close to L/2 as j−e−1 is. The old row therefore makes this difference nonnegative. This proves the induction, including plateaus.

Sort the bag in increasing order and fill positions 0,D,1,D−1,…, using each position once. Symmetry and the increasing first half prove this recovers the row.

## What one more count tells us

For D > 0, w₁ = r. Start with r unrestricted coordinates. The forecast series is T = (1−X)⁻ʳ. Before reading level j ≥ 2, coordinates with true upper bounds below j−1 have already been capped correctly. Others remain unrestricted. A tuple of sum j can violate a remaining bound only by putting all j units on a single coordinate whose bound is j−1. Each such coordinate loses exactly one tuple. Thus

```text
c = coefficient of X^j in T − wⱼ
T ← T (1−X^j)^c
```

Emit c copies of j−1. Each correction replaces an unrestricted factor by 1+X+…+X^(j−1), so coefficients stay nonnegative. This proves the invariant. Feed through level D+1 of size zero and even a single prime power emits its exponent. The output multiset reconstructs the product of chains and hence the unlabeled order. Conversely an order isomorphism preserves the levels. No search over primes or over partitions is needed.

This requires the promise that the sizes come from a divisor order. For instance (1,2,4,2,1) is symmetric and increases to the middle, but two primes allow only three products on level 2. Even a legitimate row need not identify an arbitrary graded order. Two chains of three steps sharing just their endpoints give (1,2,2,1), as does 12, yet they have two and three edges respectively between the middle levels.

## The exact stopping rule with a known height

Suppose levels through j ≥ 1 are known. Two lists share this prefix exactly when they have the same r and multiset E of exponents below j. Necessity follows from the correction rule. Conversely every bound ≥ j has the same effect through degree j.

Let k = r−|E| and s = D−sum(E)−kj. The possible tails are k copies of j plus any nondecreasing list of k nonnegative integers totaling s. There is one completion for each partition of s into at most k positive parts, padding with zeros. For a valid prefix, completion is unique exactly when **k ≤ 1 or s ≤ 1**. Otherwise the extras (0,…,0,s) and (0,…,1,s−1) give different witnesses.

Reading through j = ⌊D/2⌋ always suffices. If k ≥ 2 then s ≤ D−2j ≤ 1. Degrees 0 and 1 need only the height. For D = 2 or 3, (D) and (1,D−1) separate at level 1. For D ≥ 4 put m = ⌊D/2⌋. The lists (m−1,D−m+1) and (m,D−m) agree through m−1 and differ at m. This lower bound concerns **prefixes**. It does not cover arbitrary queries such as asking for a middle coefficient first.

Keeping only D, r and the total number of divisors loses information. The lists (1,5,5) and (2,2,7) both give D = 11, r = 3 and 72 divisors. Level 2 has five choices in the first case and six in the second. Enumeration finds no such collision for D < 11.

## From one SK program to another

[Streams](forward_steps.py) represent T by successive coefficients. Reading entry j forces only a finite prefix. [Lists](partitions.py) hold the recovered exponents. See the [lesson](../book/en/natural-numbers.md#what-if-we-erase-the-divisors) for the terms. Recover takes r and a right fold of w₂,w₃,… . Each step emits c copies of the current exponent and passes the corrected series to the next step. Natural subtraction truncates at zero, which is exact by the invariant on promised input. Power h folds the complete list into a product of the factors heᵢ+1 to count the positive divisors of nʰ, including h = 0. The empty product is 1.

Run `python3 -B research/divisor_levels.py` and `node research/check_symbols.js`. The formulas and proofs were designed by hand. Python independently constructs cover edges for 1 through 1,000. All 2,714 partitions of degrees 0 through 20 give 39,179 prefix classes counted separately by degree and cutoff. Checks compare actual class sizes against the partition formula and verify sorted reconstruction and both stopping bounds.

Two reducers check 10 full inverse runs, 21 prefixes and 5 direct compositions into Power. Equality is by list entries and their Church readings on fresh f,x. A separate attempt with exponents (2,2,2) and row (1,3,6,7,6,3,1) exhausted the 500,000-contraction limit when given all levels and the trailing zero. This full run remains unknown. Its prefix through level 3 succeeds. The browser suite checks 17 prefixes of eight examples. JavaScript supplies the visible counts, finishes the list from the height when unique, and re-encodes it for Power. These staged checks and the five direct compositions are separate. The algorithm assumes supplied level sizes. It does not factor an integer from its digits.
