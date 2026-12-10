# The smallest denominator for a prescribed decimal period

[Begin with period 12](../book/en/natural-numbers.md#how-do-we-make-a-decimal-repeat-every-twelve-places) · [Compare constructions](https://tertiozhang.github.io/algebra-in-sk/#numbers/repetends) · [Run the search](repetends.py)

Let M(n) be the smallest integer m ≥ 2 for which 1/m has **least** decimal period n ≥ 1. Use the ordinary expansion with terminating decimals assigned period zero. The sequence is [OEIS A003060](https://oeis.org/A003060). For background on remainders and order see [Leavitt, A theorem on repeating decimals](https://digitalcommons.unl.edu/mathfacpub/48/). The search and proof below are self-contained. We make no claim of priority.

## From digits to return times

Strip factors 2 and 5 from m, leaving u. After enough decimal places the fraction left to expand has reduced denominator u. Indeed, after j steps its denominator is m/gcd(m,10ʲ). For u = 1 the expansion terminates. Otherwise the remaining numerator is a unit modulo u, so its return time is the least t > 0 with 10ᵗ ≡ 1 modulo u. Distinct remainders represent distinct residual fractions. Thus u itself works and a minimum has no factors 2 or 5.

Write ord(m) for this return time on moduli m > 1 coprime to 10. The positive return times are exactly its multiples, by division with remainder in the exponent. In particular ord(m) ≤ m−1, since multiplying by 10 permutes the nonzero residues and the orbit starts at 1. The modulus 10ⁿ−1 always has order n by size. Existence is immediate. M(1) = 3.

For any list of eligible moduli, return modulo their least common multiple means return modulo every member. Hence

```text
ord(lcm(m₁,…,mⱼ)) = lcm(ord(m₁),…,ord(mⱼ)).
```

For pairwise coprime moduli the inner lcm is their product. **Their orders can overlap.** Period 12 can be obtained with 27 × 101 from orders 3 and 4. Orders 6 and 4 make it cheaper, at 7 × 101 = 707. The [chapter](../book/en/natural-numbers.md#how-do-we-make-a-decimal-repeat-every-twelve-places) proves minimality directly using the factorization of twelve nines.

## A small set of requirements

For n > 1 factor only the target n = ∏ pᵢ^eᵢ. Write Qᵢ = pᵢ^eᵢ and let w be the number of distinct primes. First require 10ⁿ ≡ 1 modulo a candidate m. This makes ord(m) divide n. Then m supplies requirement i exactly when

```text
10^(n/pᵢ) ≢ 1 (mod m).
```

Removing one copy of pᵢ from n breaks the return precisely when Qᵢ divides the order. A collection of candidates supplies all requirements exactly when their combined return time is n.

Split an optimal denominator into its distinct prime-power components. Every component must supply at least one requirement supplied by no other component. Otherwise dropping it leaves the order unchanged and reduces the denominator. There are at most w components. Assign every requirement to one supplier, keeping one private requirement per component. These assignments partition the requirements, even if the actual orders overlap.

## Finding the candidates without factoring 10ⁿ−1

Fix a denominator budget H. For a nonempty group S put A = ∏ Qᵢ over i in S. A supplier must exceed A. For a component of an optimum within budget, the product of the other components must have order divisible by n/A. If S is proper, that product is at least n/A + 1. Thus the supplier is at most

```text
H                                     when S is the full set,
floor(H / (n/A + 1))                  otherwise.
```

Only two lists need scanning within these bounds.

1. The progression 1 + kA for positive k. Skip moduli sharing a factor with 10.
2. Powers of primes dividing n other than 2 and 5.

To see completeness, consider a prime power qᵃ in a minimum with q not dividing n. If t = ord(q), then ord(qᵃ) is a multiple of t and divides t q^(a−1). The latter follows by repeatedly raising a number congruent to 1 modulo qʲ to its q-th power, gaining at least one factor of q by the binomial theorem. The order also divides n, hence it equals t. Replacing qᵃ by q preserves the period, so a = 1 at a minimum. Since t divides q−1 by Fermat’s theorem, A divides q−1. Primes dividing n need the second list. For example, order 3 first occurs at 27, which is not 1 modulo 3.

The first list may include composites. Keep them if the modular tests pass. Primality tests on this list are unnecessary.

## Why minimizing the product is safe

For each S keep the cheapest passing candidate in its lists, or infinity if none passes. Minimize the product of these prices over all partitions. The recurrence selects a group containing the first remaining requirement and recurses on its complement. The empty set costs 1. Products above H are discarded.

If the true minimum is within H, its assignment above proves that the computed product is no larger. Conversely, the **lcm** of any selected witnesses has period n and is at most their product. This remains true even for composite witnesses sharing factors. Consequently a finite winning product equals M(n) and equals the lcm of its witnesses. A miss proves only M(n) > H.

There are 2ʷ subset states and at most 3ʷ group choices across them. Each progression has at most floor(H/n) entries by the complementary bound. The exceptional list has at most w floor(log₂ H) entries. The code caches modular tests across groups within a budget. These counts exclude factoring n, arithmetic on large integers and repeated budgets. No bound polynomial in the digit length of n is implied.

## Two contrasting certificates

**n = 360,360.** The target has six requirements, 8, 9, 5, 7, 11 and 13. The moduli 937, 71 and 23 have orders 936, 35 and 22. Their product is 1,530,121 and the lcm of the orders is 360,360. A fresh call to `below(360360,1530120)` rules out every smaller denominator using 146 distinct moduli. Each may need several modular powers. Starting from twice the target and doubling through 2,882,880 uses 377 modulus checks summed across budgets, including repeated moduli. A direct remainder loop on the winning denominator verifies the first return independently.

**n = 19.** Twelve doubled budgets end at 77,824 without a hit. Here a different certificate settles the problem. For a prime n > 3 put R = (10ⁿ−1)/9. It is coprime to 9 since its digit sum is n. Every eligible denominator divides 9R. The part dividing 9 has order 1, so a denominator with order n must use a prime factor of R. Every prime factor of R has order n, since its order divides the prime n and cannot be 1. Thus the smallest such prime is the answer.

For n = 19 the number R consists of nineteen ones. Verify

```text
R−1 = 2 × 3² × 5 × 7 × 11 × 13 × 19 × 37 × 52579 × 333667.
```

The code factors R−1 by trial division. It checks 3^(R−1) ≡ 1 modulo R and 3^((R−1)/q) ≢ 1 for each distinct prime q above. Thus 3 has order R−1 modulo R. Its powers exhaust all nonzero residues, making every one a unit. This proves R prime and M(19) = R. See also [OEIS A004023](https://oeis.org/A004023). Failure of a proposed witness alone would be inconclusive.

## Execution boundary

The [textbook](../book/en/natural-numbers.md#how-do-we-make-a-decimal-repeat-every-twelve-places) defines the SK terms. `Cycle` uses the quotient as the next decimal digit and passes the remainder back into the same operation. `Safe` restricts it to m ≥ 2 coprime to 10, returning the supplied fallback otherwise. It preserves leading zeros. `Join` computes the least common multiple of two positive lengths. Numerical equality means the same number of iterations on fresh symbols. Lists are compared digit by digit in order.

Run `python3 -B research/repetends.py` and `node research/check_symbols.js`. The Python search, factorization, modular tests and proofs are external to SK. We supplied the encoding and programs by hand. The search generated the denominators. The direct oracle follows all 1,999 denominators from 2 to 2,000, including terminating and mixed expansions. It finds 356 distinct positive periods and checks the bounded search for every target from 1 to 2,000, including all misses.

Two reducers replay 11 individual cycles, eight rejected inputs and the period calculations for nine targets. The host counts list lengths and feeds them as numerals to `Join`. The largest observation took 76,422 steps with a 500,000-step limit. Direct reduction on the composite 451 hit a recursion limit in an early run. Its separate components 11 and 41 give periods 2 and 5. A resource limit supplies no counterexample. The browser runs the SK component calculations, then uses ordinary division for the final displayed fraction. A separate integer check verifies all nine minima and two larger constructions.
