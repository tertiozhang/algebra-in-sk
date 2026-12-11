# Eight prime factors, three exponent tests

[Try the three plans](https://tertiozhang.github.io/algebra-in-sk/#numbers/carmichael) · [Start with a remainder game](../book/en/natural-numbers.md#how-can-three-questions-separate-eight-prime-factors) · [Run the experiment](carmichael.py)

For the squarefree number

    n = 52,249,191,673,861 = 7 × 13 × 19 × 31 × 61 × 109 × 271 × 541

a single coprime base and **any divisibility chain** of positive exponents leave some factors together. At base 2, three separately chosen exponents suffice. The distinction comes from what we allow ourselves to ask.

## What counts as an answer?

Fix a unit a modulo n. A question at e gives g(e) = gcd(n, a^e − 1). Start with the block n. Replace each current block b by gcd(b,g(e)) and the quotient of b by that gcd, omitting ones. We count only distinctions made by membership in these divisors. Trial division or other ways to split a remaining block are outside the model.

For a prime p dividing n let t be the multiplicative order of a modulo p, the first positive exponent returning 1. Dividing e by t shows that a^e gives 1 exactly when t divides e. Since n is squarefree, g(e) is the product of precisely those primes. Two primes stay together exactly when they have identical answers at every exponent asked.

This explains why the last question of a Fermat test can hide all the factors. By [Korselt’s criterion, Theorem 2](https://mathcircle.berkeley.edu/sites/default/files/handouts/2024/carmichaelkorselt.pdf#page=1), a composite n satisfies a^n ≡ a modulo n for all integers a exactly when n is squarefree and p−1 divides n−1 for every prime divisor p. Indeed a repeated p fails at a = p modulo p². A generator modulo each p forces the divisibility. Conversely, modulo each p the identity follows from Fermat’s little theorem for nonzero residues and directly for zero. Combine the residues by the Chinese remainder theorem. For units this gives g(n−1) = n.

## Why a chain can fail

Let L be the least common multiple of the numbers p−1. Every t divides L. Replacing e by gcd(e,L) preserves all answers and preserves divisibility between successive questions. Delete duplicates, add 1 and L and refine each gap into single prime multiplications. Refinement can only distinguish more primes.

Along such a chain each row changes from no to yes at most once. Its first yes completely determines the row. There are 1 + Ω(L) positions, where Ω counts prime factors with repetition. Here L = 540 = 2² × 3³ × 5 and n−1 = 540 × 96,757,762,359. Even with the best choice of a there are only seven positions for eight primes.

At base 2, enumerating the 60 distinct permutations of the six multipliers gives an even smaller maximum of five blocks. One maximizing chain is 1, 5, 15, 45, 135, 270, 540. If we allow two bases on the same chain, 1, 2, 4, 12, 36, 108, 540 works. In ascending prime order the zero-based first returns are

    base 5   3  2  4  3  6  5  5  6
    base 6   1  3  4  3  6  5  6  4

All eight columns differ. Thus two bases are necessary and sufficient under the shared-chain restriction for this n.

### An exact criterion when the base is free

For any squarefree n > 1, assign to each prime p dividing n the set

    D(p) = {1} ∪ {q^j dividing p−1, with q prime and j ≥ 1}.

**A single unit and a single divisibility chain separate all prime factors exactly when these sets admit distinct representatives.**

Label the start by 1. Label the j-th multiplication by q with q^j. If the first yes occurs there, the order divides the new exponent but did not divide the preceding one. Its q-part must therefore be exactly q^j. The label belongs to D(p). Distinct first returns require distinct labels.

Conversely, choose distinct labels r(p). In the cyclic group of units modulo p, raise a generator to (p−1)/r(p) to obtain order r(p). Combine these local choices into one unit by the Chinese remainder theorem. In every fully refined chain from 1 to L the first yes for p occurs at its chosen label. The chosen labels are distinct. This proves sufficiency, including order 1 at the start.

Equivalently, by [Hall’s theorem](https://academic.oup.com/jlms/article-abstract/s1-10/1/26/2194138), each subset of primes needs at least as many available labels in its union as it has members. The script checks an augmenting-path matching algorithm against all subset inequalities on 1,023 nonempty subfamilies of ten test primes. The argument above covers arbitrary finite squarefree inputs. It assumes a factorization to design the base.

## Three independent questions

At base 2 the first returns and answers are

| Prime | Order | 36 | 60 | 270 |
|---:|---:|---:|---:|---:|
| 7 | 3 | 1 | 1 | 1 |
| 13 | 12 | 1 | 1 | 0 |
| 19 | 18 | 1 | 0 | 1 |
| 31 | 5 | 0 | 1 | 1 |
| 61 | 60 | 0 | 1 | 0 |
| 109 | 36 | 1 | 0 | 0 |
| 271 | 135 | 0 | 0 | 1 |
| 541 | 540 | 0 | 0 | 0 |

The gcds are 188461, 172081 and 1117333. The successive partitions, written as products within blocks, are

    188461, 277241401
    91, 1891, 2071, 146611
    7, 13, 19, 31, 61, 109, 271, 541

Each question can at most double the number of blocks. Three are optimal. Given n, base 2 and L, `plans` searches the proper divisors of L, using gcd splits without consulting the factor list. A partial plan that fails to double the count cannot reach eight blocks in three tests. Exactly two unordered triples of these divisors work, (36,60,270) and (60,108,270). This counts the questions in the final plan. Discovering the plan, finding a period and verifying primality have separate costs.

## Where the example and the SK terms come from

We chose the obstruction and searched for a witness. For each even M through 540, consider primes p = d+1 for divisors d of M with gcd(p,M) = 1. Seek a subset with product 1 modulo M and more than 1 + Ω(M) members. Then Korselt applies and L divides M. After each candidate, keep only the least product at each pair (residue, cardinality). Future choices are the same for each prefix with that pair, and multiplying by the same positive factors preserves the ordering. The first successful M in this search is 540. This makes no assertion about the smallest possible n.

The Python host performs construction, modular arithmetic, matching, plan search and order extraction. The [seven definitions in the lesson](../book/en/natural-numbers.md#how-can-three-questions-separate-eight-prime-factors) compile to S, K and application. `Back t` is an operation answering a divisibility question. `Both` consumes two operations and produces a new one. On natural exponents its action on positive periods u, v agrees with `Back (lcm(u,v))`, by the defining property of the least common multiple. `Mask` reads all answers. `When` counts multiplications up to the first hit or returns one past the final position.

Run `python3 -B research/carmichael.py` and `node research/check_symbols.js` from the repository root. Two SK reducers check 30 observations using the list or numeral readout, with a 500,000-step budget per observation. The browser implementation compares 50 prime rows across ten plans with independent modular arithmetic. The general arguments above are external mathematical proofs.

Related work includes [constructing Carmichael numbers via subset products](https://arxiv.org/abs/1203.6664) and [order signatures in strong pseudoprime searches](https://arxiv.org/pdf/1509.00864#page=3). We study the stated divisor-membership model and make no priority claim.
