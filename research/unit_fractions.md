# Two unit fractions and an inverse divisor problem

[First calculations](../book/en/natural-numbers.md#can-one-more-split-give-a-smaller-denominator) · [Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/unit-fractions) · [Executable checks](unit_fractions.py)

Let H(n) count solutions of 1/n = 1/x + 1/y in positive integers with x ≤ y, including x = y. Write D(h) for the least n with **exactly** h solutions. D(121) = 2¹²⁰ and D(122) = 1680. In fact the ratios D(h+1)/D(h) and D(h)/D(h+1) are both unbounded.

## Two ways to read the same solution

Clearing fractions gives (x−n)(y−n) = n². Both factors are positive. Choose a divisor d of n² with d ≤ n and take x = n+d and y = n+n²/d. The middle divisor d = n gives the sole equal pair. With τ the positive divisor count,

```text
2H(n) − 1 = τ(n²) = ∏ (2e + 1)
```

where e runs over the exponents in the prime factorization of n. At n = 1 the product is empty and equals 1. For a direct computational check, x must satisfy n < x ≤ 2n, and y is forced to be nx/(x−n).

There is a second construction using only addition and multiplication after choosing the inputs. Reduce x/y to a/b and write x = ga, y = gb. Then gab = n(a+b) and gcd(ab,a+b) = 1. Thus ab divides n. Put c = n/(ab), so g = c(a+b). Conversely

```text
n = cab,    x = ca(a+b),    y = cb(a+b),    1 ≤ a ≤ b,    gcd(a,b) = 1
```

gives a solution and recovers its unique reduced ratio. A prime of exponent e in n has 2e+1 choices. Give between one and e copies to either a or b, or leave all in c. Any unused copies go to c. Requiring gcd(c,ab) = 1 would discard, for instance, (c,a,b) = (2,2,3) for n = 12. Of the ordered choices, only a = b = 1 is fixed by the swap.

## What SK evaluates

The numeral m acts on f and x by applying f exactly m times to x. Read equality on the resulting normal forms with fresh f and x. Using the [list fold](partitions.py) and [arithmetic terms](natural_numbers.py), bracket abstraction compiles the following definitions to closed trees.

```text
Side  := [cab] B (B c a) (Plus a b)
Step  := [et] Plus t (B e (N (Plus t t)))
Count := [l] N (Fold Step 0 l)
```

Multiplication B and addition Plus give the two denominators by exchanging a and b in Side. If t counts unequal unordered pairs for a suffix of the exponent list, adding a prime gives (2e+1)(2t+1) ordered pairs. Removing the equal pair and dividing by two gives t+e(2t+1). The empty suffix has t = 0. Induction proves Count for every finite list of positive exponents of distinct primes. The observer never needs to build the numeral for 2¹²⁰ to evaluate Count [120]. In this representation even the identities of the primes have disappeared.

Python factors the input, generates reduced ratios, and searches for minima. The proofs of completeness and minimality are mathematical arguments outside the reducer. A reduction budget overrun is unknown and stops verification.

## Inverting the count and pruning whole branches

Set M = 2h−1. Every h ≥ 1 is attainable by taking n = 2^(h−1). For h = 1 the empty factorization gives D(1) = 1. For h > 1 take all unordered factorizations M = q₁⋯qₖ into odd integers ≥ 3, allowing composite parts. Each part prescribes an exponent eᵢ = (qᵢ−1)/2. Use the first k primes p₁,…,pₖ in order, and take the qᵢ in decreasing order with ties allowed. Replacing a prime by a smaller unused prime can only help. Moving a larger exponent u from a larger prime b to a smaller prime a with exponent v < u multiplies the cost by (a/b)^(u−v) < 1. Thus minimizing ∏pᵢ^eᵢ over these lists is exact.

The following comparison works before a list is complete. Write L = Ω(M), counting prime factors with multiplicity. Suppose part q at prime p splits as q = rs with r,s > 1. Any completion using k parts has k ≤ L−1, so its first unused prime P is at most p_L. Keep r at p, give s to P, and leave all other parts alone. The cost ratio is

```text
new / old = p^((r−rs)/2) P^((s−1)/2) = (P / p^r)^((s−1)/2).
```

If p^r > p_L this gives a cheaper valid construction for **every** completion, even before sorting it. Discard the branch. Take r to be the largest proper divisor of q. The implementation short-circuits the power comparison when even 2^r exceeds p_L. Surviving branches still have to compete.

## The first time full splitting loses

For odd M < 243 = 3⁵ there are at most four prime factors. Any composite part admits r ≥ 3, so p^r ≥ 8 > 7 ≥ p_L whenever such a part exists. Full splitting is optimal throughout. At 243 a part ≥ 27 admits r ≥ 9. A part 9 on a prime ≥ 3 has p³ ≥ 27. Both exceed p₅ = 11, leaving only two possibilities.

| Parts of 243 | Exponents | Candidate n |
|---|---|---|
| 3, 3, 3, 3, 3 | 1, 1, 1, 1, 1 | 2 × 3 × 5 × 7 × 11 = 2310 |
| 9, 3, 3, 3 | 4, 1, 1, 1 | 16 × 3 × 5 × 7 = 1680 |

Combining two threes replaces a factor 11 by 8. At the preceding target, M = 241 is prime, forcing the sole exponent 120. The contrast relies on exact counts. A lower bound on the number of pairs gives a nondecreasing minimum.

## No fixed bound on the jumps

For any odd prime p let h = (p+1)/2. Then D(h) = 2^((p−1)/2).

* If p ≡ 1 modulo 3, then p+2 = 3 × ((p+2)/3). The two parts give D(h+1) ≤ 3 × 2^((p−1)/6), so D(h)/D(h+1) ≥ 2^((p−1)/3)/3.
* If p ≡ 2 modulo 3 and p ≥ 11, use p−2 = 3 × ((p−2)/3). Then D(h−1) ≤ 3 × 2^((p−5)/6), so D(h)/D(h−1) ≥ 2^((p+1)/3)/3.

Both classes of primes are infinite. For a finite list of primes in the first class let A be three times their product. Any prime divisor r of A²+A+1 is new and different from 3. Modulo r, A³ = 1 but A ≠ 1, since otherwise r would divide 3. Multiplying the nonzero residues by A permutes them in cycles of length three, so 3 divides r−1. For a list in the second class, three times their product minus one must have a prime factor congruent to 2 modulo 3, and none of the listed primes divides it. Hence each ratio can exceed any proposed bound.

## Reproduction and scope

Run `python3 -B research/unit_fractions.py`. The direct scan and reduced ratios give the same 11,751 pairs for 1 ≤ n ≤ 1000, including multiplicity checks. Two SK reducers replay 112 denominator observations through n = 16 and 61 distinct exponent lists including the interactive targets. For 1 ≤ h ≤ 5000 the unpruned and pruned searches agree on every minimum, comparing 19,475 and 5,028 complete lists respectively. Full splitting loses at h = 122, 365, 608, 1094, 1823 and 3281 in that range. These counts measure completed candidates, with no timing claim.

The reciprocal identity and inverse divisor problem are established mathematics. See [R. Potůček on sums and differences of reciprocals](https://fvt.unob.cz/wp-content/uploads/sites/3/2025/09/WSEAS_2025_Potucek.pdf), [M. E. Grost on the smallest number with a prescribed divisor count](https://doi.org/10.2307/2315183) and [R. Brown on when full splitting works](https://doi.org/10.1016/j.jnt.2005.04.004). In the notation of [OEIS A005179](https://oeis.org/A005179), D(h)² = A005179(2h−1), since any integer with an odd divisor count is a square. The arguments above are included for reproducibility. No priority claim is made.
