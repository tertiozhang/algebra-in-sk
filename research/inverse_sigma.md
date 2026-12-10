# Inverting the sum of divisors

[Try the two tests](https://tertiozhang.github.io/algebra-in-sk/#numbers/divisor-sums) · [First calculation](../book/en/natural-numbers.md#can-a-divisor-sum-recover-the-number) · [Search and replay](inverse_sigma.py)

Let σ(n) sum the positive divisors of n, including 1 and n. An inverse query asks for **all** positive integers n with σ(n) = m. For example, 31 has two preimages, 16 and 25. The target 21 has none.

There is an infinite family of targets on which a small test completely replaces the search. Suppose **m is odd** and q−1 is a power of two for every prime q dividing m. Repetitions are allowed in the input. Then precisely six targets have preimages, each unique.

| Target m | All preimages n | Exponent returned by SK |
|---:|---:|---:|
| 1 | 1 | 0 |
| 3 | 2 | 1 |
| 15 | 8 | 3 |
| 255 | 128 | 7 |
| 65535 | 32768 | 15 |
| 4294967295 | 2147483648 | 31 |

The oddness restriction matters. The prime 2 has 2−1 = 2⁰, and σ(3) = 4 would already violate this list.

## From a factorization to a search

For a prime p put G(p,e) = 1+p+⋯+pᵉ. Every divisor chooses an exponent independently for each distinct prime in n. Expanding the product gives σ(n) = ∏ G(p,e) over the exact prime powers in n. The empty product is 1.

A [factorization record](prime_readings.py) accepts a reader h and multiplies the results of h p e by composition B. On Church numerals the reader `[pe] e p` recovers pᵉ. Change the reader to `[pe] e ([t] N (B p t)) I`. Starting at 1, its iteration t ↦ pt+1 gives G(p,e) by induction. The same record now computes σ(n).

To invert an arbitrary positive target m, take each divisor d > 1 of m. If G(p,e) = d, then 2^(e+1) ≤ d+1. For each e ≥ 1 in this bound, G(p,e) increases strictly with the integer base p ≥ 2. Use integer binary search, verify equality and require a prime base. The upper endpoint 2^ceil(bit_length(d)/e) has e-th power greater than d. Keep all successes, even when the same d has several different prime bases.

Choose a block only if d divides the remaining target, then divide by d. Choose bases in strictly increasing order. Stop successfully at remainder 1. This loses no independent prime choice and forbids both permutations and repeated primes. The pair (remainder, last prime) determines every possible suffix, so the search can reuse it. This approach is related to [Alekseyev's inversion of multiplicative functions, §5.2](https://cs.uwaterloo.ca/journals/JIS/VOL19/Alekseyev/alek5.pdf#page=7).

For 21 the only usable blocks are G(2,1) = 3 and G(2,2) = 7. They cannot coexist. In fact σ(8) = 15. For 31 the two blocks G(2,4) and G(5,2) each solve the whole problem.

## Two filters before searching for a base

**Parity.** If e is even, d must be odd. If e is odd and d is odd, the base must be 2, so d must equal 2^(e+1)−1.

**Odd prime factors of the length.** For every odd prime ℓ dividing e+1, some prime q dividing d must satisfy ℓ | q−1.

To prove this, group the e+1 terms into consecutive blocks of length ℓ. Then H = 1+p+⋯+p^(ℓ−1) divides d. For any prime q dividing H we have p^ℓ ≡ 1 modulo q. If p is not 1 modulo q, its multiplicative order is ℓ since ℓ is prime. Multiplication by p partitions the nonzero residues into cycles of length ℓ, so ℓ divides q−1.

Could every prime divisor of H divide p−1? Then H ≡ ℓ modulo each such prime, forcing q = ℓ. Write p = 1+ℓt. Modulo ℓ² the sum is

```text
H ≡ ℓ + ℓt (0+1+⋯+ℓ−1) ≡ ℓ   (mod ℓ²).
```

The last step uses oddness of ℓ. Thus H contains only one copy of ℓ, whereas H > ℓ. This contradiction proves the filter. Both tests are necessary conditions. Survivors still need exact verification.

## Why the list ends even if there are more Fermat primes

An odd prime q = 2^s+1 must have s a power of two. If s has an odd factor j > 1, then X+1 divides X^j+1 with X = 2^(s/j). Write Fᵢ = 2^(2^i)+1 for the Fermat numbers.

On the restricted domain, no odd prime ℓ divides any q−1. The second filter forces every length e+1 to be a power of two. For e ≥ 1 this length is even, and the first filter forces p = 2. There can be only one such prime block. Including n = 1 as k = 0 gives

```text
e = 2^k−1,    n = 2^e,    m = 2^(2^k)−1 = F₀ F₁ ⋯ Fₖ₋₁.
```

The product identity follows by repeatedly factoring a difference of squares. Trial division confirms that F₀ through F₄ are the primes 3, 5, 17, 257 and 65537. But [Euler's factor 641](https://arxiv.org/pdf/math/0501118#page=2) divides F₅ = 641 × 6700417. The prime 641 has 641−1 = 640, divisible by 5. Every k ≥ 6 includes this obstruction. Later Fermat primes, if any, cannot change the answer. Each surviving product gives the stated solution, and m = 2n−1 makes it unique.

## The restricted inverse in SK

The six Church numerals (a,b,c,d,e,r) give the multiplicities of F₀,…,F₄ and the combined multiplicity of all later Fermat primes. This representation assumes the domain above. It does not test arbitrary inputs for primality. The [lesson](../book/en/natural-numbers.md#can-a-divisor-sum-recover-the-number) gives the exact bracket abstractions.

Read r first. Any positive r gives None. Otherwise read the five counts from right to left. The state for a suffix of j ones followed by zeros is Some(2^j−1), initially Some(0). A one maps the exponent u to 2u+1. A zero preserves Some(0) and rejects a positive exponent. Any count of at least two rejects. None is absorbing. This proves the invariant on every suffix. The selector for a count iterates the shift (x,y,z) ↦ (y,z,z) starting from the first projection, so all counts above one pick the same alternative. A successful result stores the exponent u. Applying u to the Church numeral 2 gives the full number if needed.

## A geometric consequence

By the [Gauss–Wantzel criterion, Theorem 9.25](https://www.math.stonybrook.edu/~aknapp/books/basic-alg/b-alg-Ch9-sample.pdf#page=24), an odd m ≥ 3 is the side count of a regular polygon constructible with straightedge and compass exactly when m is a product of distinct Fermat primes. See also [Wantzel's 1837 paper](https://www.numdam.org/item/JMPA_1837_1_2__366_0.pdf). Thus the intersection with divisor sums is **3, 15, 255, 65535 and 4294967295**. Constructibility permits gaps. The divisor sum condition forbids them. A regular 17-gon is constructible, yet 17 is absent from the range of σ. The argument concerns odd side counts only.

## Verification and scope

Run `python3 -B research/inverse_sigma.py`. A divisor sieve agrees on every inverse set through m = 5000. Since σ(n) ≥ n, this sieve has a complete input bound. There are 1317 nonempty sets in that range. Across distinct d ≤ 5000 the exponent bound gives 46834 pairs (d,e), parity retains 23423 and the odd prime filter leaves 13964. An unfiltered search gives the same blocks. These are candidate counts, without a timing claim.

Python factors targets, searches for general preimages and supplies prime records. Two SK reducers check 26 records, all 729 vectors with entries in {0,1,2}, and three larger-count tests. The observers distinguish None from Some(0) and read numerals as f layers ending at a fresh x. Each observation has a limit of 500000 contractions, with exhaustion treated as unknown. The largest count-vector observation in the grid used 1183. The proofs and polygon criterion are external mathematics. No novelty claim is made.
