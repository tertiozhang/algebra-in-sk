# Least integers with a prescribed number of divisors

Let M(d) denote the smallest positive integer with exactly d positive divisors, for d ≥ 1. Existence follows from the example 2^(d−1). The single positive divisor of 1 is 1. This experiment reconstructs a classical inverse problem and studies the point at which increasing the divisor count requires giving up a factor already bought. [Grost, *The Smallest Number with a Given Number of Divisors*](https://doi.org/10.2307/2315183) · [Sequence A005179](https://oeis.org/A005179)

## A finite search for any positive count

If a prime q has exponent a, a divisor chooses between 0 and a copies independently. Thus d is the product of the widths a+1. In a minimum the primes are consecutive starting at 2, since replacing a used prime by a smaller unused prime lowers the number and preserves its divisor count. The exponents must decrease weakly: for q < r and a < b, moving exponent b onto q lowers the product by a factor of (r/q)^(b−a).

It suffices to enumerate the multiplicative partitions of d, listing factors at least two in descending order. Assign their values minus one to the successive primes. Every legal integer has a representative no larger than itself in this list. Distinct lists give distinct integers by unique factorization. For d = 8 the widths (2,2,2), (4,2), (8) give 30, 24, 128. Splitting every width into primes misses the minimum. For d = 12 the widths (12), (6,2), (4,3), (3,2,2) give 2048, 96, 72, 60. The program searches width lists, without scanning the integers below 2048.

## When each increase has a price

Fix a prime p and prescribe d = p^k, including k = 0. Each width at a prime q must be p^h for some height h ≥ 0. The heights sum to k. Adding one level changes the exponent of q from p^h−1 to p^(h+1)−1. It multiplies the integer by

```text
(q^(p^h))^(p−1).
```

Call q^(p^h) the label of that level. For any one prime q the labels q, q^p, q^(p²), … grow strictly. Labels from different primes are distinct. Every assignment of heights therefore selects exactly k labels, taking an initial segment for each q. Conversely every such selection gives exactly p^k divisors. Since the k smallest labels in the whole ordered union already have this initial-segment property, they uniquely minimize the product. M(p^k) is their product raised to p−1. This is Grost’s prime-power formula (Theorem 4); Ramanujan treated p=2. [Grost](https://doi.org/10.2307/2315183) · [Ramanujan, *Highly Composite Numbers*, equation (249)](https://ramanujan.sirinudi.org/Volumes/published/ram15.pdf#page=62) · [Statement and attribution](https://oeis.org/A005179/internal)

A proposed answer can be certified by one comparison once its heights are known. Compare the largest last-used label with the smallest next-unused label, including the first unused prime. Give an empty selection largest label 1. If the former is smaller, the selection is precisely the first k labels. If the former is larger, its prime differs from the prime of the omitted label. Removing one terminal level and appending the omitted level preserves the divisor count and strictly decreases the integer. For 30 and p=2 the comparison is 5 against 4. Exchanging them gives 30 × 4/5 = 24.

The first upgrade of an existing prime occurs at label 2^p. All earlier labels are primes. Writing π(x) for the number of primes up to x, the first upgrade has position π(2^p)+1, counted from one. For p=3 the first five labels are 2, 3, 5, 7, 8. The smallest integer with 3^5 = 243 divisors is (2 × 3 × 5 × 7 × 8)² = 2,822,400. This uses 2 again before buying 11.

## Where divisibility of successive minima fails

For fixed p the selected labels form nested prefixes, so M(p^k) divides M(p^(k+1)). A different claim would allow every earlier count d and every prime multiplier p. Ordered by the **larger divisor count**, the first failure is 80 dividing 240:

| Divisor count | Minimizing widths | Minimum |
|---|---|---:|
| 80 | 5, 4, 2, 2 | 15,120 = 2⁴ × 3³ × 5 × 7 |
| 240 | 5, 3, 2, 2, 2, 2 | 720,720 = 2⁴ × 3² × 5 × 7 × 11 × 13 |

The larger minimum has lost one factor of three. There are 12 possible width lists for 80 and 38 for 240. The finite first-failure statement uses all multiplicative partitions for counts 1 through 240 and all single-prime steps between them. Any divisibility relation among smaller counts factors into these steps. An independent divisor sieve through 720,720 checks the first occurrence of both displayed minima. This result describes the beginning of the sequence; no classification of all mixed failures is claimed.

## Closed SK terms

Application associates to the left. The bracket compiler eliminates named variables. Numerals act by iteration, B composes actions and multiplies numerals, P is predecessor, Pair x t sends x and t to a reader, and Right selects the tail. Scan Scan h q calls h with the first prime at or above q (here q ≥ 2). Div passes quotient and remainder to its handler. For a positive Church exponent p, the application p x represents x^p. The equality used for integers is equality of their iteration counts. The stream is observed only through finite prefixes.

```text
Smaller := [xy] Le x y x y
Try := [grvqhtj] Div r j ([ub] IsZero b (g g u j (B v ((P j) q)) (Scan Scan I (N q)) h (t (N j))) (t (N j)))
Search := [grcvqhz] IsZero (P r) (h v z) ((P (Smaller r c)) (Try g r v q h) (K z) 2)
Each := [dhz] Search Search d d 1 2 h z
Least := [d] Each d Smaller ((P d) 2)
Merge := [gpqt] Scan Scan ([v] Le v (p (t K)) (Pair v (g g p (N v) t)) (Pair (p (t K)) (g g p v (t Right)))) q
Seed := [gp] Pair 2 (Merge Merge p 3 (g g p))
Offers := Seed Seed
TakeStep := [hgt] t ([xu] h x (g u))
Use := [pnhz] n (TakeStep h) (K z) (Offers p)
Prefix := [pn] Use p n Cons Nil
Minimum := [pn] (P p) (Use p n B 1)
```

Each d h z folds the candidates using the caller's operation h and initial value z. Search keeps a residual count r, a maximum allowed width c, the current product v, and the next prime q. It tries widths from 2 through min(r,c), dividing the residual exactly before descending. Each descent divides a positive residual by at least two. Least uses the valid bound 2^(d−1). Only positive d is in its domain.

Offers p is one finite expression for an infinite sorted stream. Its first entry, 2, can be read immediately. The remaining entries merge the fresh primes starting at 3 with the p-th powers of this **same stream**. Before each comparison, the number of stream entries already emitted is one plus the numbers of fresh primes and upgrades emitted after the initial 2. Each previous upgrade advances the power input exactly once, so its present head always refers to an entry already emitted. Fresh primes and powers have no ties, and below any bound there are only finitely many of either, so each finite request terminates under normal-order reduction. The prime tester starts inside SK and takes the pending comparison as its continuation. Replacing that with a standalone next-prime value caused the prefix [2,3,5,7,8] to exhaust the 500,000-step budget in the first implementation. Repeated evaluation of the unevaluated prime search can be avoided by performing the comparison inside its success continuation. The timeout only records an unknown reading for the former implementation.

## Reproduction and scope

Run `python3 -B research/least_divisor_counts.py`. The general SK fold and minimum were read independently for every d from 1 through 9. Two reducers agreed on 18 readings, with at most 102,426 steps. They also agreed on 17 finite stream prefixes and 10 complete numeral readings, with respective maxima of 33,507 and 127,824 steps. Each observation had a budget of 500,000. At larger sizes the browser multiplies the returned SK labels to display the decimal minimum.

For counts 1 through 240 a divisor sieve through 720,720 checked each predicted minimum inside the bound and confirmed absence below the bound for the remaining counts. Additive partitions of k independently supplied all candidates for 36 prime-power cases (p = 2, 3, 5, 7 and 0 ≤ k ≤ 8). There were 512 additional checks of the exchange criterion, including unused prime positions. The mathematical constructions, proofs and encodings were chosen by hand. The SK terms enumerate admissible widths, choose smaller products, and generate primes and stream entries by reduction. The stream theorem applies to prime p and unbounded nonnegative k. The first mixed failure is a finite exhaustive computation. [Source](least_divisor_counts.py) · [Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/least-divisor-counts)
