# All prime elements of ℕ[√2]

Put t = √2 and S = {a+bt | a,b ∈ ℕ}, with zero included in ℕ. Use the [previous SK representation](quadratic_actions.md) by ordered pairs. The irrationality of t makes equality coordinatewise. Multiplication is

```text
(a,b)(c,d) = (ac+2bd, ad+bc).
```

We say z divides x when x = zw for some **w in S**. Every nonzero element is at least 1 as a real number, so 1 is the only unit. An irreducible is a nonzero nonunit whose factorizations into two elements always contain a unit. A prime element is a nonzero nonunit dividing at least one factor of every product it divides. Primes are irreducible by cancellation.

**Classification.** The primes in S are t and exactly those ordinary primes p with remainder 3 or 5 on division by 8. In particular, 7 remains irreducible but loses primality.

## Which ordinary primes survive?

An integer p > 0 divides a pair exactly when it divides both coordinates. If an odd natural prime p factors in S, the radical coefficient ad+bc must vanish. Nonnegative coefficients force both factors to be integers or both to be multiples of t. The second case gives an even integer. Thus p stays irreducible. In contrast 2 = t².

For an odd prime p suppose 2 has no square root modulo p. If p divides (a,b)(c,d), then

```text
ac+2bd ≡ ad+bc ≡ 0   (mod p).
```

Eliminating d and c respectively gives (a²−2b²)c ≡ (a²−2b²)d ≡ 0. If a,b are not both zero modulo p, a²−2b² cannot vanish. Otherwise b would be invertible modulo p and a/b would square to 2. Hence p divides both c and d, proving primality.

If a square root exists, take its odd representative r from the two roots between 1 and p−1. Set u = (p−r)/2. Then 2u² ≡ 1 modulo p and ru+1 is a positive multiple of p. Write h = (ru+1)/p. We obtain

```text
(r+t)(1+ut) = (r+2u) + (ru+1)t = p(1+ht).
```

Neither factor on the left is divisible by p, since each has a coordinate 1. Moreover **all four factors are irreducible**. A constant coefficient of 1 forces ac = 1 and bd = 0, hence one factor is 1. For r+t the equation ad+bc = 1 gives ad = 1, bc = 0 up to interchanging factors. Thus a = d = 1. Either b = 0 and the first factor is 1, or c = 0 and r = 2b, contrary to oddness. The two factorizations are distinct even after reordering, since only one contains a pure integer.

For p = 7 this is exactly the example in [Gotti, Graia, Han and Liang, Proposition 3.3, Case 1](https://arxiv.org/pdf/2607.22669#page=6). We use it as a reproduction. The parameter u gives the construction for every such odd prime. We make no priority claim.

### Why the cycle has length eight

The [second supplement to quadratic reciprocity](https://e.math.cornell.edu/people/belk/numbertheory/FiniteFields.pdf#page=6) says 2 is a square modulo an odd prime precisely for p ≡ 1 or 7 modulo 8. Here is a short verification. Put m = (p−1)/2. Reduce 2,4,…,2m to signed residues in [−m,m]. Their absolute values are a permutation of 1 through m, because 2i ≡ ±2j implies i = j in this range. The number of negative signs is m − ⌊p/4⌋. Multiply the residues and cancel m! to obtain 2ᵐ ≡ (−1)^(m − ⌊p/4⌋). The sign is positive exactly for residues 1 and 7. The nonzero squares are exactly the solutions of xᵐ = 1 in the field modulo p. Fermat's theorem puts all m distinct nonzero squares among the roots, and a polynomial of degree m has at most m roots.

## No other primes

The element t divides a+bt exactly when a is even. Since ac+2bd has the parity of ac, t is prime. A pure multiple bt with b > 1 is reducible.

Now fix z = a+bt with both a,b positive. Choose u = max(2a,4b). We will construct X in S with z dividing X² but not X. Use ordinary real arithmetic to derive the identities, and check which coefficients belong to S.

```text
X = z(u−t) = (au−2b) + (bu−a)t
X²/z = z(u−t)²
     = [a(u²+2)−4bu] + [b(u²+2)−2au]t.
```

Both coefficients of X are positive. In the last line au ≥ 4b and bu ≥ 2a keep the coefficients positive as well. But X/z = u−t has a negative coefficient, so it cannot have a representation in S. Thus no mixed element is prime. For example, with a = b = 1 the two SK products give

```text
(2 + 3√2)² = 22 + 12√2 = (1 + √2)(2 + 10√2)
(1 + √2)(4 − √2) = 2 + 3√2
```

Allowing signed coefficients would change divisibility. In particular 1+t would become a unit with inverse t−1. The list above concerns S only.

## From a theorem to two SK programs

The theorem selects an answer in eight positions. We supply a **known natural prime** to Stays. On composite inputs the cycle has no promised meaning.

```text
Head  := [abcdefgh] a
Turn  := [tabcdefgh] t b c d e f g h a
Stays := [pyn] p Turn Head n n n y n y n n

Stays 2 yes no  →* no
Stays 3 yes no  →* yes
Stays 7 yes no  →* no
Stays 11 yes no →* yes
```

A second program constructs witnesses. Use [the book's](../book/en/natural-numbers.md) Test for divisibility, B for multiplication, P for predecessor and N for successor. Try tests one u and calls the continuation g only on failure. Seek uses the integer quotient of p by 2 as an iteration count and returns 0 if no candidate succeeds.

```text
Try     := [pgu] Test (P (B 2 (B u u))) p u (g (N u))
Seek    := [p] (DivMod p 2 K) (Try p) (K 0) 1
Factors := [puh] h (Pair ((B 2 u) P p) 1) (Pair 1 u)
```

For odd p the positive range 1 through (p−1)/2 gives one candidate for each odd r = p−2u. This is how the search over four coefficients reduces to a single bounded variable. Factors requires a positive result from Seek. Handle 2 separately by t². No coefficient search is needed to decide primality.

```text
2 × 1² − 1 = 1
2 × 2² − 1 = 7

Seek 7                   ⇒ 2
Factors 7 2 h            ⇒ h (Pair 3 1) (Pair 1 2)
Factors 7 (Seek 7) Act   ⇒ Pair 7 7
```

```text
Hit := [pzyn] z ([ab] Test a p (Test b p y n) n)
X   := Pair 3 1
Y   := Pair 1 2
```

```text
Act X Y             ⇒ Pair (3 × 1 + 2 × 1 × 2) (3 × 2 + 1 × 1)
                    ⇒ Pair 7 7
Hit 7 X yes no         →* no
Hit 7 Y yes no         →* no
Hit 7 (Act X Y) yes no →* yes

(3 + √2)(1 + 2√2) = 7 + 7√2 = 7(1 + √2)
```

The math, representation, cycle and one-variable reduction were supplied by hand. The SK search computes u, builds the factors and checks divisibility. The browser reads the factor pairs, uses their coordinates as SK inputs again, and checks the other product after dividing both output coordinates by p. The Python test also passes Seek directly to Factors for 7.

## Reproduce

Run `python3 -B research/quadratic_primes.py`. Two reduction implementations check all 25 primes through 97 with Stays, all nine primes through 23 with Seek and three odd certificates. The budget is 500,000 contractions per observation. Exhaustion means unknown. Separate integer tests check square roots for all 430 primes through 3,000 and reconstruct 210 odd witnesses. They also examine every nonzero residue pair against every other at primes through 13, and test the mixed construction on 4,096 inputs. These finite checks support the implementation. The proofs establish the unbounded statements.

Run `node research/check_symbols.js` for the nine picker choices, including the special case 2 and both products in the mixed example.

[Try the classification](https://tertiozhang.github.io/algebra-in-sk/#numbers/quadratic-primes) · [Beginner lesson](../book/en/natural-numbers.md#is-seven-still-prime)
