# How many distances can replace an exponent vector?

Consider the [product comparison problem](step_balance.md) for all divisors of a squarefree number with d distinct primes. A vertex is a subset of those primes. Fix m vertices in advance. At each one, sum distances to the k factors on each side. We get one signed difference per vertex. We want **exact equality for every such pair of lists**, including repetitions. No rounding, adaptive queries, alternative encodings or extra observations.

## The first loss of information

| Readings m | Prime directions d = m+1 | Largest k that some choice can handle | First k defeating every choice |
|---:|---:|---:|---:|
| 1 | 2 | 0 | 1 |
| 2 | 3 | 0 | 1 |
| 3 | 4 | 0 | 1 |
| 4 | 5 | 1 | 2 |
| 5 | 6 | 2 | 3 |
| 6 | 7 | 4 | 5 |
| 7 | 8 | 8 | 9 |
| 8 | 9 | 17 | 18 |
| 9 | 10 | 41 | 42 |
| 10 | 11 | 119 | 120 |

The last two upper bounds use a published finite classification. The first eight also have a standalone enumeration below. For an example of how to read the table, ten probes can distinguish all products of 119 factors in eleven directions. At 120 factors **every** choice of ten misses at least one unequal pair. Eleven independent readings then suffice at any length. The pair that fools a test may depend on the test.

These numbers measure channels of exact integers. They do not by themselves imply bit compression or faster execution. An individual answer may range from 0 through kd, and constructing each row can be costly.

## Reduction to a finite integer problem

For a card x and a probe t, use 0/1 coordinates for absent/present primes. Then

```text
d(x,t) = |t| + Σᵢ (1 − 2tᵢ) xᵢ.
```

A list of k cards can realize every exponent total v in {0,…,k}ᵈ. In layer j include precisely those primes with vᵢ ≥ j. Differences of two totals fill the entire box [−k,k]ᵈ of integer vectors. Subtracting the two sets of readings cancels the constants. Thus a fixed sign matrix A works exactly when

```text
Az = 0 and |zᵢ| ≤ k for every i  imply  z = 0.
```

This is the detecting-set question with sign entries and alphabet size k+1, in the framework of [Lindström (1965)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6E7EE9DAABF64BF4DF713B20C87F7C8F/S0008439500054813a.pdf/on_a_combinatorial_problem_in_number_theory.pdf). We use ordinary coordinates for the proof. SK receives only distances.

**Try six directions.** In row i put + in column i and column six and − elsewhere, for i from 1 to 5. A null vector must have the same value u in the first five positions, and then 3u in the last. This excludes all nonzero differences for pairs. For triples, the first card with all six primes and two further copies of the last prime are indistinguishable from three copies of the unit. They have different products. The computation also tests all 729 possible pair totals and 4,096 triple totals.

## Why examining small dependencies is enough

Take a minimal dependent subset of columns. For some s ≤ m there are s+1 such columns of rank s. Keep s independent rows. Their kernel is a line spanned by a primitive integer vector (divide by the gcd), with no zero entries by minimality. By flipping and permuting columns we may sort its absolute coefficients into a positive vector a. Call this a **circuit** here, counting coefficient lists rather than matrices. It is realizable exactly when the sign rows perpendicular to a span dimension s.

Every matrix with more columns than rows has a circuit. A circuit with largest entry H produces a collision at k = H, including when it uses only a subset of the columns. Conversely an s by s+1 realization has **no** earlier collision, since every integer null vector is an integer multiple of a. This proves sharpness at s = m whenever that rank attains the running maximum. For m = 2 a repeated column already gives the claimed obstruction. Equivalently one can extend any smaller realization by copying a row and appending one extra column that differs on those two rows, forcing the new kernel coordinate to vanish.

## Two enumerations

A cofactor vector spans the kernel. Every s by s sign determinant is divisible by 2ˢ⁻¹ (subtract the first row from the others), and is at most s^(s/2) in absolute value by the product of row lengths. Hence each primitive coefficient is bounded by ⌊s^(s/2) / 2ˢ⁻¹⌋.

| s | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bound | 1 | 1 | 1 | 2 | 3 | 6 | 14 | 32 |
| Sorted positive primitive lists | 1 | 0 | 1 | 1 | 4 | 14 | 122 | 3,287 |
| Largest entry at this rank | 1 | — | 1 | 2 | 3 | 5 | 9 | 18 |

[Python](corner_probes.py) enumerates the sorted lists through s = 7. Fix the final sign positive. The negative subset of the first s entries has to sum to half the total. A subset polynomial counts rows before fraction-free rank testing.

* [Direct reference](corner_audit.c) visits every one of the 273,438,880 sorted nine-tuples of integers 1 through 32. It uses subset multiplicities and tests 7,140,432 ranks modulo 101.
* [Elimination](corner_circuits.c) visits 12,620,256 sorted seven-entry prefixes. Write their sum as U and the last two entries as b ≤ H. Fix the last sign negative. To have full rank, the signs of b must include both choices, or two columns are proportional. For prefix negative sums i and j this gives U−2i = H+b and U−2j = H−b. Hence **b = j−i and H = U−i−j**. All prefixes with nontrivial gcd can be dropped since it would also divide b and H. This leaves 5,356,592 rank tests modulo 37.

Dropping the last column preserves rank since its coefficient is nonzero. A nonzero square minor of size s is a power of two times a nonzero integer of absolute value at most 32, so neither modular test loses a full-rank witness. The two sorted outputs agree entry by entry. Python also reconstructs independent rows over the integers for every survivor.

## Replacing a larger enumeration with an existing classification

Here is another expression for the obstruction. Focus on the coefficient H of one distinguished column of a rank-s circuit.

1. Flip columns to make the first row positive. Subtract each other row from it and divide by two to obtain affine coordinates in {0,1}ˢ⁻¹, keeping the first all-ones row. These invertible row changes preserve the relation. Column flips preserve absolute coefficients.
2. The remaining s points are affinely independent. Reflect coordinates to put one of them at zero. The others form the columns of an invertible binary matrix D of order s−1. Write x for the distinguished point.
3. H is exactly the **least positive q for which qD⁻¹x is integral**. The coordinate at zero is forced by the affine sum and is then integral too. This is the order of x in ℤˢ⁻¹ / Dℤˢ⁻¹. It divides the last Smith invariant of D.

For s = 9, 10 we use [Živković, *Classification of small (0,1) matrices*](https://poincare.matf.bg.ac.rs/~ezivkovm/publications/01classif.pdf), Tables 2, A.3 and A.5. At orders 8 and 9 the largest determinants in absolute value are 56 and 144. A noncyclic quotient therefore has last invariant at most 28 and 72 respectively. The largest **cyclic** orders in the tables are 42 and 120. This gives the two upper bounds without assuming every cyclic group has a generator among the binary points.

To meet the bounds we searched sign matrices by flipping entries that did not reduce the absolute determinant, then tried extra sign columns and divided the signed minors by their gcd. The heuristic is dispensable. Check the following certificates directly by selecting independent sign rows perpendicular to each list.

```text
m =  8     1  2  3  4  5  6  7 10 18
m =  9     2  5  6  8  9 15 16 19 22 42
m = 10     3  4 16 18 25 27 44 64 65 78 120
```

For the last list, [the script](corner_probes.py) builds these ten rows, with − meaning the probe contains that prime.

```text
--+-+++---+
--++-----++
-+----++--+
-+-++---+-+
-++--+--+-+
+-----+-+-+
+--+-+-+--+
++---+---++
+++-+--+--+
++++-++---+
```

The two products at length 120 use the layers of this list and 120 unit cards. [SK Merge](step_balance.md) returns the same ten counts on both sides, `720 840 840 720 720 840 720 720 600 480`. Delete the final layer and one unit. Now all ten counts differ by one in absolute value. These are replays of two examples. The universal result for 119 comes from the kernel proof. Applying the same idea to a nonsquarefree box would require bounds k hᵢ in place of k.

The small maxima resemble the threshold weights in [Schoenborn and Stanke, Table 1](https://www.kybernetika.cz/content/1980/2/159/paper.pdf#page=12). We did not use this resemblance as a proof or establish equivalence to threshold optimization. No priority claim is made for the finite values.

## Reproduce

```sh
python3 -B research/corner_probes.py
mkdir -p build
cc -std=c11 -O3 research/corner_circuits.c -o build/corner-circuits
cc -std=c11 -O3 research/corner_audit.c -o build/corner-audit
python3 -B research/corner_probes.py --full build/corner-circuits build/corner-audit
```

The ordinary run checks through rank seven and replays the larger witnesses. The optional run compares both rank-eight enumerations. Neither run recomputes the published Smith tables.
