# Naming primes by the smallest family of lights that cannot all be on

Erase the labels from the multiplication table of the positive integers. The unit is still recognizable, and so are the primes, the nonunits that cannot be written as products of two nonunits. Any permutation of the primes extends by multiplication to a symmetry. Even marking the squarefree numbers leaves all these symmetries intact.

Move the mark back by one position. Give each n a lamp that is on precisely when n + 1 is squarefree. After this setup, the observer has multiplication, equality and the lamp predicate L. The observer has no successor operation, order or numerical labels.

## A question that can be posed without labels

Pick any prime element p. Find the smallest number of distinct multipliers a such that

- t must be a positive integer with p not dividing t,
- every lamp L(at) must be on,
- no t can meet all these requirements at once.

Call the set of multipliers a **blocking family** and its minimum possible size w(p). The restriction on t uses multiplication alone. It says there is no u with pu = t.

**Theorem.** For the squarefree lamp, w(p) = p(p − 1). In particular the widths 2, 6 and 20 identify the elements normally called 2, 3 and 5. Every automorphism of this marked multiplication table fixes every element.

There is a more general statement. Assign each prime q an arbitrary integer e(q) ≥ 2. Turn on L(n) exactly when no q raised to its assigned power divides n + 1. Put P = p^e(p). Then

$$
w(p) = \varphi(P) = p^{e(p)-1}(p-1).
$$

A family blocks precisely when its multipliers represent every unit residue modulo P. A minimum family contains exactly one representative of each such residue and nothing else.

## Why other primes cannot conspire to lower the minimum

A multiplier divisible by p never gives a multiple of p in at + 1. Every other a excludes exactly one unit residue of t modulo P, the solution of at ≡ −1 modulo P. Multipliers from different unit residues exclude different residues. Cover them all and every admissible t fails.

For the converse, suppose a family A of size m misses a unit residue r of t. We show that infinitely many t in that residue work globally. The empty family is immediate. Otherwise choose an integer Y ≥ p with Y > 2m. Use the Chinese remainder theorem to choose a positive progression t = t₀ + Dj satisfying

- t ≡ r modulo P,
- t ≡ 0 modulo every prime q ≤ Y other than p.

Take D equal to P times the product of those other small primes. The condition at p is already satisfied. At each other small prime, at + 1 is congruent to 1.

Now take 0 ≤ j < N. For each a and prime q > Y it suffices to discard j for which q² divides at + 1, since every forbidden power is at least a square. If q divides a, nothing is discarded. Otherwise q is coprime to aD, so at most N/q² + 1 indices are discarded. Any such prime satisfies q² ≤ max(A)(t₀ + DN) + 1. Thus the total discarded is at most

$$
mN\sum_{h>Y}h^{-2} + m\sqrt{\max(A)(t_0+DN)+1}
\ \le\ mN/Y + O_{A,D,t_0}(\sqrt N).
$$

The first term is less than N/2 and the second is sublinear. The number of survivors grows without bound. This proves both directions. The argument uses the convergence of the square tail. Replacing the forbidden powers by first powers would invalidate that step.

## What the width recovers

The largest prime divisor of w(p) is p itself, since all prime divisors of p − 1 are smaller. Its multiplicity in the width is e(p) − 1. Even an unknown, nonconstant assignment of powers can therefore be recovered along with the prime names. Fixing the primes fixes all products.

The blocking test recovers more structure. Among a and b coprime to p, two **distinct** multipliers are congruent modulo P exactly when no minimum blocking family contains both. Equal residues waste one slot. Different residues can always be extended to a complete set of representatives.

The same width survives finitely many incorrect lamp values if we replace “no solutions” by “only finitely many solutions.” For a fixed finite family, each changed lamp can affect at most one t per multiplier. The proof above gives either zero or infinitely many solutions before the changes. This variant uses a finiteness test.

For each fixed width m the original test has a first-order formulation. Quantify m distinct multipliers, exclude a common t, and rule out smaller sizes. This gives individual definitions for each prime and hence for each fixed integer. In a promised copy of the standard marked structure the identification with ordinary integers is unique, so the usual addition transported along it is unique as well. This does not supply a single first-order definition of addition, select among arbitrary semiring laws or decide infinite satisfiability by finite sampling. Any finite sample of elements can be fixed by interchanging two primes absent from all their factorizations.

## Removing one multiplier

For p = 3 and squares, take A = {1, 2, 4, 5, 7, 8}. Remove 5. Only t ≡ 7 modulo 9 can work because 5 × 7 + 1 = 36. The first trial t = 7 fails twice. We have 8 divisible by 4 and 50 divisible by 25. At t = 16 the five successors are 17, 33, 65, 113 and 129. All are squarefree. Stopping at 15 leaves the question open.

[Try a deletion](https://tertiozhang.github.io/algebra-in-sk/#numbers/successor-lamps) or run `python3 -B research/successor_lamps.py` from the repository root.

## What was executed

The lamp, the theorem and the sieve argument are human choices. The [experiment](successor_lamps.py) groups candidate multipliers from 1 through 2P by their blocked columns, dropping empty rows and merging duplicates. Each remaining column has a unique owner. This forces the cover without enumerating subsets. For each t in increasing order up to 2,000, only deletion of its owner can succeed. A separate host check tests every possible base d ≥ 2 with d^k ≤ at + 1 for the uniform exponent k. The program finds the first witness for every deletion in these examples.

| p | k | Width | Largest first witness across deletions |
|---|---|---|---|
| 2 | 2 | 2 | 3 |
| 3 | 2 | 6 | 16 |
| 5 | 2 | 20 | 1,056 |
| 2 | 3 | 4 | 7 |
| 3 | 3 | 18 | 100 |

With Church numerals, `B = S (K S) K` composes iterators. The local SK test `[w a t] w (B a t)` advances a P-position dial by at steps from position zero. Only position P − 1 signals a hit. See the [four-position expansion](../book/en/primes.md#successor-lamps).

The two reducers replay 780 local cells. For the first two rows of the table they also check every multiplier at every first witness against the five prime squares with bases 2, 3, 5, 7 and 11. These 200 additional tests suffice there because at + 1 ≤ 129. Peak cost is 58,436 contractions within a budget of 100,000 per test. For the remaining rows global checks use host arithmetic. The infinite argument above is an external proof.

## Context

[Julia Robinson, `1](https://www.math.umd.edu/~laskow/713/Spring17/juliarobinson.pdf#page=3) treats prime permutations and defines addition using multiplication with the full successor operation. Here only a unary predicate is available. For classical work on patterns avoiding prime powers see [Mirsky (1948)](https://doi.org/10.1112/plms/s2-50.7.497). The proof here is self-contained and makes no priority claim.
