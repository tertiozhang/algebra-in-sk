# How often does one square suffice?

[Try five examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/windows) · [Lesson](../book/en/natural-numbers.md#what-if-the-first-check-tells-us-too-little) · [Enumeration and tests](square_windows.py) · [中文推导](../研究日志.md#L3836)

For a solvable equation x²+y² = n, 0 ≤ x ≤ y, let (x,y) be the answer with least x and (p,q) the answer with least gap. Put s = p+q and d = q−p. Both answers are unique. The [previous construction](square_rewind.md) certifies their optimality by testing x² < 2y+1 and d² < 2s+1. These sufficient inequalities amount to y = ⌊√n⌋ and s = ⌊√(2n)⌋.

They can fail on a correct answer. At n = 169 the complete SK searches return (0,13) and (5,12). The largest possible sum 18 leaves 338−18² = 14, which cannot be a squared gap. Trying 17 leaves 49. This proves that gap 7 wins. A failure at 18 eliminated just one candidate sum.

## Result

Try the h largest possible squares on each side, starting from ⌊√n⌋ and ⌊√(2n)⌋ and decreasing the roots by one. Count a target once if **both** scans succeed. Write Wₕ(N) for this count over 0 ≤ n ≤ N. The equivalent condition is

```text
1 + max(⌊√n⌋ − y, ⌊√(2n)⌋ − s) ≤ h.
```

In the first scan a square remainder gives x. In the second, 2n = s²+d² implies that s,d have the same parity, so (s−d)/2 and (s+d)/2 are integers. Keep x ≤ y and d ≤ s. A larger y minimizes x, and a larger s minimizes d. Consequently the first match on each side is conclusive. A scan ending early without a match leaves the question open.

**Theorem.** For any fixed positive integer h,

```text
Wₕ(N) = Θ(√N log N).
```

More generally Wₕ(N) = O(h√N log(2N)) uniformly for N ≥ 1 and 1 ≤ h ≤ √N. In particular a fixed number of checks certifies a vanishing fraction even of solvable targets. The proof supplies an exhaustive algorithm for these targets without scanning n up to N.

## Compress the entire interval with one inverse power

Use the [reversible Pell matrix](square_rewind.md#one-sk-operation-two-directions) on (x,y,p,q). For λ = 3+2√2 write a+b√2 = λʲ, j ≥ 0. The forward map preserves x and d and sends (y,s) to (ay+bs, 2by+as). Its inverse replaces b by −b. Both maps preserve equality of the norms, including on signed integer inputs. The parity of s and d agrees after either map since a is odd.

For a successful target write y = √n−u and s = √(2n)−v. Both u and v lie in [0,h). The inverse y-coordinate is

```text
y₀ = ay − bs = √n / λʲ − au + bv.
```

This is the cancellation that makes the search small. The two terms of size about a√n cancel to leave a term of size about √n/a and an error of size O(ah). In integer arithmetic we have

```text
H = ⌊√N⌋
−ah < y₀ ≤ √N/(a+b) + bh
|y₀| ≤ max(ah−1, ⌊H/(a+b)⌋ + bh)
x² ≤ 2hH.
```

For the last bound put f = ⌊√n⌋. Then x² ≤ f²+2f−y² ≤ 2f+(h−1)·2f. The implementation minimizes the displayed integer width over powers, stopping once the increasing term ah−1 reaches the incumbent.

Choose, for the proof, the first a ≥ N^(1/4)/√h. Each step multiplies a by at most seven. Thus x and |y₀| are O(√h N^(1/4)). The other two signed coordinates have the same squared length and obey the same order bound. No sorting of absolute values is allowed in this inverse step. For example, at j = 2 the valid quadruple (3,7,3,7) for n = 58 comes from (3,−1,−1,3). Replacing the negatives by their absolute values changes the forward result.

The program groups signed pairs p₀ ≤ q₀ by squared length, joins them to all (x,y₀) in the indicated box, applies the same forward power to each quadruple, and filters for the original range, sorting constraints and window. The order p₀ ≤ q₀ is safe because d was preserved. Wider windows may contain multiple successes at the same n. Keep the smallest first coordinate and the largest smaller coordinate of the second pair independently. At fixed norm increasing the smaller coordinate decreases the gap. These operations recover the two extrema. Every valid pair of answers has an inverse image in the box, and every retained pair passes the forward checks.

## Count pairs of equal length

Let E(R) count ordered pairs of signed integer vectors A,B of equal Euclidean length at most R. We use E(R) = Θ(R² log R) as R grows. This is the classical second moment of two-square representation counts, summed up to R². For background see [Sitaramaiah and Subbarao](https://www.math.ualberta.ca/~subbarao/documents/Subbarao3.pdf) and [the circle problem notes, Theorem 2](https://websites.umich.edu/lagarias/575chomework/circleprob.pdf). Here is a self-contained estimate.

**Upper bound.** The case A+B = 0 costs O(R²). Otherwise write A+B = t w with t positive and w primitive, meaning that its coordinates are coprime. The identity (A+B)·(A−B) = 0 forces A−B to be an integer multiple of the quarter-turn of w. If the largest absolute coordinate of w is r, there are at most 8r directions and O((R/r)²) choices of the two multiples for 1 ≤ r ≤ 2R, including zero for the second. Summing gives O(R² log R).

**Lower bound.** For each dyadic r with 2 ≤ r ≤ R/4, use primitive positive w in [1,r]² with largest coordinate above r/2. There are at least r²/18 of them. Indeed at most r² Σ_{j≥2} j⁻² pairs have a common factor, and the sum is at most 1/4 + 1/9 + 1/3 = 25/36 by integral comparison. The smaller square removes another r²/4. For positive t,k ≤ ⌊R/(2r)⌋ take

```text
A = t w + k w⊥
B = t w − k w⊥.
```

Both lengths are at most R. The sum and difference recover w,t,k uniquely. Each scale gives Ω(R²) pairs and the scales are disjoint. This proves the lower bound. Taking absolute values and sorting each vector loses at most a factor of 64 in the count of ordered pairs.

## Transfer the estimate back to targets

The inverse box injects each successful n into a pair counted by E(C√h N^(1/4)) for an absolute C. This proves the upper estimate and bounds the number of candidate quadruples visited by the algorithm. Grouping by length uses O(h√N) positions and pairs. With constant-time bucket access the arithmetic work before sorting the output is O(h√N log(2N)). Integers have O(log(2N)) bits. These are arithmetic counts outside the SK reducer.

For the reverse inequality, take **all** sorted nonnegative pairs of equal positive norm at most R². Use the same j for the entire set, the first with a ≥ R. As in the [height bound](square_rewind.md#why-a-logarithmic-number-of-steps-suffices), y,s ≥ 1, y ≤ R, y ≤ s ≤ 2y, x ≤ y and d² ≤ 2y². The new y and s are at least y², so both one-square checks succeed. The new y is at most 21R². Consequently n ≤ 442R⁴. The forward power is injective and each successful n uniquely determines its two extrema. Distinct starting quadruples therefore give distinct targets. Taking R = ⌊(N/442)^(1/4)⌋ gives Ω(√N log N) targets already for h = 1, hence for every fixed h ≥ 1.

There are Ω(N) signed lattice points in the disk of radius √N. By Cauchy–Schwarz and the upper bound for E(√N), they realize Ω(N/log N) distinct norms. The fraction of solvable targets passing a fixed window is therefore O(log² N / √N), tending to zero.

## A stronger obstruction for short proofs

Let Tₕ(m) be the least cutoff demonstrating every compatible ordered residue request modulo m using width h. The [request count](square_rewind.md#how-many-ordered-requests-can-any-method-realize) is at least 3m³/4. Each n supplies at most one request. For fixed h the theorem gives

```text
3m³/4 ≤ Wₕ(Tₕ(m)) = O(√Tₕ(m) log Tₕ(m)).
```

The [previous construction](square_rewind.md) supplies one-square witnesses by O(m⁸), so log Tₕ(m) = O(log m) as m grows. Thus Tₕ(m) = Ω(m⁶ / log² m). This improves the earlier fourth-power obstruction for that certificate and remains true for any fixed window. It does not bound unrestricted searches from below by the same amount. A set of center comparisons for testing Boolean labels is also a different task.

## Reproduction

Run `python3 -B research/square_windows.py` and `node research/check_symbols.js`. The equations, two search orders, proof and enumeration method were chosen by hand. Programs generate the targets and compare the results.

* A lattice scan through one million finds 216,342 solvable targets including zero. Exactly 3,044 pass both one-square checks. The first missed target where the two searches return distinct pairs is 169. The compressed scan through one billion gives 131,522 targets using a = 99, b = 70, x ≤ 251 and |y₀| ≤ 257.
* The implementation checks the compressed result against an independent lattice scan through one million for widths 1, 2, 3, 4 and 8. Smaller cases also use direct descending scans at each n.
* Modulo 12 all 1,782 compatible requests occur in the unrestricted scan and the width-one scan. The first unrestricted hit survives for only 308 requests. For (10,9) and (6,11) the first n is 5,245 with (22,69) and (42,59). Width four suffices. Width one first works at 100,835,605 with (118,10041) and (7074,7127).

| Width | Successes through 10⁶ | Earliest hits retained, mod 12 | Last n needed to test Boolean agreement, mod 12 |
|---:|---:|---:|---:|
| 1 | 3,044 | 308 | 26,912 |
| 2 | 6,440 | 538 | 4,810 |
| 4 | 13,924 | 839 | 2,873 |
| 8 | 25,496 | 1,146 | 2,533 |
| 101 | 141,101 | 1,782 | 2,533 |

The last column uses the existing component test on the selected targets in increasing order. For comparison, the unrestricted cutoff for Boolean agreement is 2,533. Retaining all individual earliest hits asks more.

The complete XY and Gap searches for 9, 18, 25, 36 and 169 run under two Python SK reducers and the JavaScript reducer. At 169 the costs with readout are 27,917 and 224,951 contractions. A reduction budget overrun remains unknown. The window checks, the compressed enumeration and the large counts use external integer arithmetic. No claim of historical priority is intended.

### Independent check through one billion

Run this from `research/`. It generates only the 5,317,590 pairs passing the first side, then tests the second side by integer square roots. The direct loop never uses an inverse power. Matching and removing every result checks both completeness and uniqueness of the output for this interval.

```python
from math import isqrt
from square_windows import compressed
cap = 10**9
remaining = compressed(cap)
checked = matched = 0
for y in range(isqrt(cap)+1):
    for x in range(min(y, isqrt(2*y), isqrt(cap-y*y))+1):
        checked += 1
        n = y*y+x*x
        s = isqrt(2*n)
        d = isqrt(2*n-s*s)
        if d <= s and s*s+d*d == 2*n:
            assert remaining.pop(n) == ((x,y), ((s-d)//2,(s+d)//2))
            matched += 1
assert not remaining
print(checked, matched)
```

The check prints `5317590 131522`.
