# Factorization when the factors must leave remainder one

Let Hₘ be the positive integers congruent to 1 modulo m, with ordinary multiplication (m ≥ 2). The unit is 1. An atom is an element greater than 1 that has no product decomposition into two nonunits of Hₘ. Count factorizations up to permutation, keeping multiplicities. Every nonunit factors into atoms by descent. The unit has exactly one factorization, the empty one. These are Hilbert monoids in the literature on arithmetical congruence monoids. [Banister, Chaika, Chapman and Meyerson (2007)](https://www.impan.pl/shop/publication/transaction/download/product/87241) · [Baginski, Chapman and Schaeffer, definition of Hₘ](https://www.numdam.org/item/JTNB_2008__20_1_45_0.pdf)

## Modulo four: all lengths agree

In an ordinary prime factorization of an element of H₄, the primes congruent to 1 are forced single atoms. The remaining primes are all 3 modulo 4 and occur in even total number. Any two of them multiply to 1 modulo 4. Thus every remaining atom is a pair, and every pairing works. If u counts the first kind and v counts the second, every internal factorization has length u + v/2. This is half-factoriality.

There is a unique factorization precisely when v ≤ 2 or all but at most one of those v primes have the same value. These conditions force every pair. Conversely if v ≥ 4 and a repeated prime a has maximum multiplicity with at least two other entries b,c, the pairs (a,a),(b,c) can be switched to (a,b),(a,c), even when b = c. If every prime occurs once, four distinct primes allow the same kind of switch. Ordinary unique prime factorization distinguishes the two multisets of paired products.

An ambiguous number must therefore have at least four primes of residue 3, at least two of them greater than 3. The least possible product is 3²·7² = **441**, which indeed equals both 9·49 and 21·21. The three factors 9, 21 and 49 are atoms in H₄.

## Modulo five: the first disagreement in length

A prime congruent to 1 is again a forced singleton. Call the other prime residues A = 2, B = 3 and C = 4. The full list of possible residue patterns of the remaining atoms is

```text
AB, CC, AAC, BBC, AAAA, BBBB.
```

An A and a B already multiply to 1 modulo 5, as do two C's. If only A's or only B's remain, exactly four are needed. With one C and one other kind, exactly two of that kind are needed. Each displayed pattern works and no proper nonempty subproduct in it returns to residue 1.

Give each ordinary prime of type A or B weight 1/4, each C weight 1/2 and each residue-1 prime weight 1. Let W be the sum of the weights of all ordinary prime factors with multiplicity. All atoms have weight 1 except AB, which has weight 1/2. In a factorization containing t atoms of pattern AB the length is therefore W + t/2. Unequal lengths require t to differ by at least two.

If C occurs, an unequal-length witness consequently needs at least two A's, two B's and one C. The smallest possible primes of these types are 2, 3 and 19. Exactly the pattern AABBC has residue 4 and cannot itself be in H₅. There must be another prime, giving a lower bound 2·2²·3²·19 = 1368. If C is absent, the counts of A and B left after removing the t mixed atoms must each be multiples of four. Different t must then differ by at least four. The number is at least 2⁴·3⁴ = **1296**, and this bound is attained:

```text
1296 = 16 × 81 = 6 × 6 × 6 × 6.
```

For every nonunit in H₅ the longest factorization is at most twice the shortest. Indeed the residue-1 factors are fixed, and every other atom uses between two and four ordinary primes. The example attains ratio two, giving the exact elasticity.

## One family explains both phenomena

Fix distinct ordinary primes p,q whose residues modulo m are inverse to one another. Let h ≥ 2 be the multiplicative order of p, the first positive exponent returning it to 1 modulo m. On numbers with prime factors drawn from {p,q} the only possible atoms are **pʰ, qʰ and pq**. A mixed product contains pq, and a pure prime power first enters the monoid at exponent h. For nonnegative a,b, the number pᵃqᵇ belongs to Hₘ precisely when a ≡ b modulo h.

If r is their common remainder, write a = hA+r and b = hB+r. With the three counts ordered as (pure p, pure q, mixed), the complete, repetition-free list of factorizations is

```text
(A−j, B−j, r+hj),    0 ≤ j ≤ min(A,B).
```

Indeed any mixed count z must leave both exponents nonnegative and divisible by h. These are all and only the possibilities. One step replaces a pure power of each prime with h mixed atoms, so successive lengths differ by h−2. Along (pq)ᵏ there are floor(k/h)+1 factorizations. The set of lengths can consist of a single integer even when this count is arbitrarily large.

## What the SK program computes

The input to `Solve m p a b` is exponent data under the stated promise on p,q. The second prime is needed only to interpret the returned actions as integers. `Order m p` computes h in SK by repeated modular multiplication. Two calls to `DivMod` find the quotients and remainders. Unequal remainders give the empty list. On equality `Walk` starts at (A,B,r) and makes exactly one row per legal exchange. This avoids trying all divisors or all groupings of the ordinary primes. It does not assert a linear bound on SK reduction time.

A row `Pack x y z` accepts three actions and a seed. Successor in all three slots reads the atom count. To recover a, add h for the first action, do nothing for the second and add one for each mixed atom; exchanging the first two actions recovers b. Distinct factorizations have different count triples. Equality of their products is equality of the two recovered ordinary-prime exponents. The construction and proof are explicit. We make no priority claim for the factorization results.

Run `python3 -B research/hilbert_factors.py`. Independent divisor recursion exhausts every permitted number through 5,000 in H₄ and H₅, including every split into nonunits up to the square root and all unordered products of the resulting atoms. It checks the uniqueness and length criteria, witnesses and residue patterns. It also compares the two-prime theorem with full integer factorization on an exponent grid 0 through 5 for each of three prime pairs. Two reducers independently check 93 observations, including unequal remainders, the empty product, all three orders, numerical readouts and the modular-order entry point. The largest observation needed 13,762 reductions within the 500,000-step limit. The two-prime enumerator uses the supplied prime representation; the proofs for H₄ and H₅ above concern the entire monoids. [Source](hilbert_factors.py) · [Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/hilbert-factors)
