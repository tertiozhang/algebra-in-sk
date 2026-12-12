# Longest intervals without a coprime integer

For a positive integer m, start at 1, list the integers coprime to m through m, and add m+1 as the next endpoint. Record the distances between successive entries in their cyclic order. Call this word W(m). It includes the return across the end of the period. The greatest distance is Jacobsthal's function J(m). The longest run of integers each sharing a factor greater than one with m has length J(m)−1. The same primes divide m and its radical, so their sets of coprime integers agree point for point.

Hagedorn gives these definitions and values for products of consecutive primes. Holt and Rudd study the recursion obtained by adjoining a prime to a cycle of gaps in Eratosthenes' sieve. Here we reconstruct the closure argument for any fresh prime and implement it as SK folds that count gap lengths and return a witness. [Hagedorn](https://hagedorn.pages.tcnj.edu/files/2022/08/Jacobsthal.pdf) · [Holt and Rudd](https://arxiv.org/abs/1408.6002)

## A certificate from one old period

Let q be a prime not dividing m. For each old gap d starting at x, mark it as a cut if q does not divide d. There is at least one cut, since the gaps sum to m. Starting with each cut, add its own length, all subsequent non-cut lengths, and the next cut length. If there is only one cut, count it a second time at the end. Call the resulting span v. Then

- The largest span is J(mq).
- Each cut contributes one new gap of its span's length per period mq.
- Each old gap d also contributes q−2 intact copies if it is a cut, or q−1 if it is not. Contributions of the same length add.

**Proof.** Consider the copies obtained by translating the old integers by t·m for 0 ≤ t < q. Every old endpoint is divisible by q in exactly one copy, since m is invertible modulo q. Neighboring endpoints are divisible by q in the same copy exactly when q divides the distance between them. At a cut starting at x, erase its right endpoint u=x+d by taking t congruent to −u/m modulo q. The point x survives. The erased endpoints continue until the next cut, whose right endpoint survives. This gives a new gap from x+tm to x+tm+v. The cyclic word can be read on the entire integer line, including when the cluster wraps past the chosen period.

Every gap with erased points inside has a unique first erased point after its surviving left endpoint. Hence each such gap is counted exactly once by these cuts. For an old gap to stay intact, both endpoints must survive. Their forbidden copies coincide for a non-cut and are distinct for a cut, which proves the intact counts. Every old gap is contained in at least one of the listed spans, so none of the intact gaps can exceed their maximum. This gives the upper bound as well as a location attaining it. As checks on the histogram, its counts sum to |W(m)|(q−1), and its length-weighted counts sum to mq.

**Consequence.** If q divides none of the old distances, every span is the sum of two neighbors. In particular, for fixed m every fresh prime outside the finite set of prime divisors of the old distances gives the same maximum. To evaluate the exceptional candidates one needs the cyclic order of the old gaps. For an arbitrary cyclic list, sorting loses information needed by the neighbor rule. For example, 2,2,4,4 and 2,4,2,4 have the same counts but different maximum neighbor sums (8 and 6). These two short lists illustrate the loss of order; neither is asserted to be W(12). The algorithm requires one old word, which can itself be large.

## All primes for the starting number 70

The old distances from 1, including the wrap back to 71, are

```text
2 6 2 2 4 2 4 4 2 2 2 4 2 2 2 4 4 2 4 2 2 6 2 2
```

The old distances have maximum 6. Neighbor sums 4, 6 and 8 occur 8, 10 and 6 times. This determines the maximum for all primes q in three cases.

| Prime q | J(70q) | Longest run | Reason |
| --- | ---: | ---: | --- |
| 2, 5 or 7 | 6 | 5 | Its multiples were already crossed out. |
| 3 | 10 | 9 | Only the two gaps of length 6 are non-cuts. Each extends to 2+6+2=10. |
| Every other prime | 8 | 7 | Every edge is a cut. The largest neighbor sum is 8. |

For q=3 the old points 1, 3, 9, 11 lose their middle two entries. All nine integers 2 through 10 share a factor with 210. The histogram at distances 2, 4, 6, 8, 10 is (15,15,14,2,2). For q=11 a translated certificate has endpoints 141 and 149. The seven interior integers each share a factor with 770. The histogram at distances 2, 4, 6, 8 is (135,71,28,6).

## Closed SK terms

Juxtaposition means application. Brackets are the repository's bracket abstraction into S and K. The carrier is the finite Scott list of positive Church numerals. Read equality of finite numeral lists after observing them with fresh symbols. Use the existing `Visible` (coprimality), `Test d q yes no` (q divides d), `Le`, `Equal`, predecessor `P`, successor `N`, addition, pairs and right fold. A list literal expands with `Cons` and `Nil`. All of these names and the following definitions expand to pure SK. [Executable terms](coprime_gaps.py)

```text
Scan   := [m f x d] Visible m x (Cons d (f (N x) 1)) (f (N x) (N d))
Wheel  := [m] m (Scan m) (K (K Nil)) 2 1
Stop   := [q d u] Test d q (Plus d u) d
Run    := [q w] Fold (Stop q) 0 w
Step   := [q h j d f x] f (Plus x d)
            ([u a] Test d q
               (Pair (Plus d u) (h d (P q) a))
               (Pair d (j x d (Plus d u) (h d (P (P q)) a))))
Events := [q w h j z] Fold (Step q h j) (K (Pair (Run q w) z)) w 1 Right

Triple := [b x u h] h b x u
Ignore := [d c a] a
Best   := [x d v t] t ([b y a] Le b v (Triple v x (Plus x d)) (Triple b y a))
Cert   := [q w] Events q w Ignore Best (Triple 0 0 0)
Report := [q w] Cert q w ([b x u] [b,x,u])
Try    := [m q b f x u] Test u q [x,Plus x b] (f (Plus x m) (Plus u m))
Place  := [m q b x u] q (Try m q b) (K (K Nil)) x u
Locate := [m q w] Cert q w (Place m q)
Freq   := [q w n] Events q w
            ([d c a] Equal d n (Plus c a) a)
            ([x d v a] Equal v n (N a) a) 0
```

`Run` supplies the initial right-hand sum for the wrap around the end of the list. `Step` visits a left coordinate x and hands its successor coordinate to the suffix. The suffix returns both the distance through its first cut and its accumulated answer. The caller selects how to use each event. `Report` keeps the earliest cut of maximal width and returns [width, base left endpoint, first base endpoint to erase]. `Locate` tries at most q translations and delivers the actual two surviving endpoints. `Freq` counts how many times a requested distance occurs. The multiplicity q−1 or q−2 is discarded when reading only the maximum.

A finite observation illustrates this last distinction. In W(70) the largest old distance is 6. Seven successor layers on an unresolved tail suffice for every divisibility test to reject that input as a divisor. In `Report (N⁷ u) W(70)` the tail disappears and the result is [8,1,3]. The same happens for the productive term `More` with unbounded successor layers. This proves independence of the substituted tail for this observation. A fresh **finite prime** is required to interpret the result as a claim about J(70q) and to locate the corresponding interval. [Divisibility by finite observation](number_divisibility.py)

## Reproduction and bounds

Run `python3 -B research/coprime_gaps.py`. The Python reference constructs old words by gcd, computes their one-prime lifts and independently compares the entire histogram against a direct gcd traversal of the enlarged period for 1,181 pairs (1 ≤ m ≤ 180, q one of the first eight primes, q ∤ m). The endpoints and every interior integer are checked, including the one-cut case m=1. A separate case q=1,000,000,007 avoids enumerating the enlarged period.

Two S/K reducers replay the construction of W(m) through m=6, small lifts and individual frequencies, and the certificates, locations and peak frequencies for (70,3) and (70,11). The initial 24 gaps for 70 are supplied as explicit input. The small example also composes generation and reading inside the calculus. The open-tail and unbounded-input runs are separate. A 500,000-step limit applies to each finite observation. The recurrence and proof were chosen by hand. The reducers compute its branches and witnesses. The proof covers all fresh primes, while the direct comparisons cover only the displayed finite range.
