# Can a sum be known before its terms?

[First calculations](../book/en/natural-numbers.md#can-we-add-two-unnamed-primes) · [Try the marks](https://tertiozhang.github.io/algebra-in-sk/#numbers/factorial-marks) · [SK source](factorial_marks.py)

Take an isomorphic copy of the positive integers ordered by divisibility. Put one kind of mark on a subset of the factorials n! for n ≥ 1. No labels, indices, density or bound on the gaps are given. The promise that every marked point is a factorial matters.

**Every infinite selection fixes the numerical names of all points and hence fixes addition. Every finite selection leaves multiple additions.** There is no inclusion-minimal sufficient selection. Even when all factorials are marked, no single first-order formula in divisibility and this unary predicate defines addition on the original points. Below we distinguish these assertions from an algorithm with additional access to finite intervals.

## Recognizing a prime without its name

The [previous result](divisibility_product.md) identifies atoms with primes. Above each atom p the points having only that atom below them form the chain p, p², … . For a marked point f, the number of these points dividing f gives its height on that chain. This count needs no numerical name.

If f = n!, its height is

```text
hₚ(n) = ⌊n/p⌋ + ⌊n/p²⌋ + ⌊n/p³⌋ + …
```

Indeed each multiple of p contributes once, each multiple of p² once more, and so on. This is [Legendre's formula, equation (1.1)](https://www.math.tulane.edu/`vhm/papers_html/padic-final.pdf#page=1). In particular p < q implies hₚ(n) ≥ h_q(n) separately at **every** mark. The following deductions are supplied with proofs, without a claim of priority.

For any finite collection of observations put Tₚ = Σ hₚ(n) over those marks. Equal totals imply identical rows of heights because all differences have the same sign. A product of the marked numbers would have exactly these totals as exponents. There is no need to construct it. The total preserves the entire ambiguity about prime names, although it need not preserve the original observations.

An atom has a unique name exactly when its total is positive and unshared. Its one-based prime rank is one plus the number of strictly larger totals. The calculation must include **all** atoms appearing in any observed mark. Atoms outside that finite support have total zero and are interchangeable. More generally the allowed permutations are exactly the independent permutations inside the equal-total blocks. For necessity, every automorphism preserves the marked chain and fixes its members individually because the chain is well ordered. Conversely any permutation within a block fixes every marked point. Even if the choice of indices is unknown, distinct positive factorials have strictly increasing total numbers of prime factors with repetition, an intrinsic order height. An isomorphism cannot send one factorial to a different factorial.

## How long can two primes tie?

For p < q the last integer n at which hₚ(n) = h_q(n) is

```text
L(p,q) = p ⌈p/(q−p)⌉ − 1.
```

For n < p² only the first floors contribute. They both equal j exactly on jq ≤ n ≤ (j+1)p−1. Such an interval exists just when j(q−p) ≤ p−1. The last endpoint is the displayed value and is less than p². For p² ≤ n < q² the second term strictly favors p. For n ≥ q² we already have n/p−n/q ≥ q(q−p)/p > 1. Thus no later tie is possible. A **first** separation can be misleading. The heights for 5 and 7 differ at 5!, tie again at 7! and 14!, and are forever different from 15! on.

For any given p, comparison with its immediate prime neighbors suffices. Once n ≥ p², the height of p is strictly between those of its neighbors, with just the upper neighbor needed at 2. Any unbounded selection supplies such a mark. The algorithm tests for a unique positive total directly and can stop earlier. Every finite selection, by contrast, misses infinitely many primes. Exchanging two of them p < q fixes all marks and fixes 1 and p−1, but changes their sum p. Transport ordinary addition by this exchange to get a different compatible addition.

## What can be computed without resolving names?

Assign nonnegative integer weights wᵢ to the anonymous prime atoms, only finitely many nonzero. The **numerical value** of their weighted sum is determined exactly when weights are constant in every tied block. A swap within a block changes the sum by ±(wᵢ−wⱼ)(pᵢ−pⱼ). Conversely constant weights make the contribution of a block independent of its ordering. The infinite zero-height block must have weight zero throughout.

For two distinct atoms this means both are individually known, or they comprise one complete positive block of size two. At 7! the heights 4,2,1,1 leave the last two names unresolved. The joint sum is prime number three plus prime number four, or 12. The original point for 12 is fixed as well, since its only prime factors are the already identified 2 and 3. At 5! the analogous tied sum is 3+5 = 8. A tie of three does not permit selecting just two. Repeating the very same unknown input twice does not resolve it.

Distinguish a numerical output from its point in the original diagram. A known positive integer has a uniquely located point exactly when its prime exponents are constant on each block, by the same permutation argument. For example, at 7! the two known primes 2 and 3 have numerical sum 5, but neither of the tied points can be singled out as 5. The demo reports numerical outputs.

## SK realization and access assumptions

Given a stream of distinct marked points together with their **complete finite lower intervals** and a way to align common atoms, each input point can be factored into anonymous atoms by reading its own finite lower interval. Observe more marks until each required name is known. The rank test itself certifies when to stop. For an infinite selection and finite inputs this terminates. To return a point from a numerical answer, continue until the primes of the answer are also located and use the order coordinates. If actual point identifiers must be returned, one can search an enumeration with complete finite lower intervals for the unique matching vector. These access assumptions go beyond isolated yes/no comparisons.

The host extracts rows from the order, chooses the observed marks and packages lists of Church numerals. The SK terms see no factorial indices, numerical prime labels or prime table. `Locate` counts larger totals and withholds a tied or zero rank. `AtPrime` starts at 1 and repeatedly finds the next prime by trial division. For each candidate n ≥ 2, `Trial` advances the divisor from 2 until a proper divisor is found or n itself is reached. The outer scan terminates by infinitude of primes. `Name` combines these operations. `Value` multiplies a list of optional names, one per occurrence, and `Add` adds two known values. `Joint` reads two **distinct** atoms with all remaining rows supplied separately. On tied totals it removes both rows, tests for a third tie and adds the primes at the two consecutive ranks. The [lesson](../book/en/natural-numbers.md#can-we-add-two-unnamed-primes) gives the abbreviations. `None` denotes insufficient information, never a failed reduction.

## Why a fixed first-order formula still cannot do it

Fix any quantifier depth r and finitely many named parameters. Choose a prime p outside their supports. A point consists of a p-exponent and a cofactor coprime to p, ordered componentwise. The p-exponent jumps by L from (pᴸ−1)! to (pᴸ)!. Choose L sufficiently large. Between those two exponent levels is an arbitrarily long open interval containing **no** p-exponent of any factorial.

Write u for the lower endpoint. Choose c and c+1 deep inside this gap with at least 2ʳ unused positions on both sides. Choose a = ⌊c/2⌋ and b = c−a, both below u for large L since u ≥ p^(L−1)−1. Compare the triples of pure powers with exponents (a,b,c) and (a,b,c+1). Only the first satisfies multiplication.

Keep all exponent levels outside the gap fixed. Within the gap match the two middle choices and use the [finite-round interval argument](divisibility_product.md#two-limits-on-recovery). With h rounds left, corresponding open intervals have equal sizes or at least 2ʰ−1 spare positions on each side. Copy short distances to an endpoint and otherwise leave at least 2^(h−1)−1 positions on each side. Copy the cofactor exactly. Marked membership agrees since every position moved is inside the empty gap. All atomic comparisons agree at depth zero, so induction on formulas proves indistinguishability through depth r. This excludes a uniform first-order multiplication formula for **any** subset of factorial marks.

If addition were definable, 1 and least common multiples already are, and the equation x²+x = lcm(x,x+1) would define squaring. The equation (x+y)² = x²+y²+z+z would then define z = xy, a contradiction. The reconstruction uses unbounded counting. The argument concerns definitions on the original points, not every possible interpretation of arithmetic on other objects.

## Checks

Run `python3 -B research/factorial_marks.py` and `node research/check_symbols.js`. Human deductions supply the method. No autonomous discovery claim is made. The last tie is checked by accumulating factors directly for all 300 prime pairs through 97. All 1,024 subsets of 2! through 11! and 120 permutations of their five possible primes give 122,880 comparisons of row and total symmetries.

Two reducers check the first seven generated primes, 28 ranks and names, 112 separate sums including repeated inputs, and 42 distinct pairs over the seven nonempty selections from 5!, 7!, 9!. Four pairs resolve only jointly. Extra checks cover unseen atoms, a three-way tie, the empty product, 5+7 = 2×2×3 and reuse of the resulting 12. Each observation has a 500,000-contraction budget. The web suite checks all 42 pairs with the generated terms. Its labels A through D are presentation choices.
