# Skipping the intermediate row of a double power

[Three numerals in the textbook](../book/en/natural-numbers.md#what-can-one-extra-step-change) · [Code](number_prefix_blocks.py) · [Chinese proof](../研究日志.md#L3144)

The [prefix comparison](number_prefixes.md) chooses the worst stopping point in a power without writing its output. It can still run out of space one layer earlier. Here we remove that expansion for **both** layers of `(z b) c`, which represents `c^(b^n)` when z represents n and b,c ≥ 2.

We keep the same model. A positive numeral is built from one, successor, sum, product and power. Its profile counts leftmost outermost SK steps between successive visible f's in a full read with fresh f and x, without sharing or prior normalization. Let δ be the profile of the second numeral minus that of the first, of common length n. A negative prefix difference means the first took longer. We compute the minimum difference and the earliest position attaining it. The returned integers may have compact symbolic descriptions.

## Why a tie at the finish matters

For the [three 84-leaf expressions](../book/en/natural-numbers.md#what-can-one-extra-step-change), the two difference vectors are `(17,−6,1)` and `(18,−6,1)`. Denote the first entry by a. With b = c = 2 the inner row of differences is

```text
d = (a−5, 0, 1, 0, −5, 0, 1, 0).
```

Let D(k) be the outer cost difference at action k, and F = D(256) = a−17. The first minimum occurs at 241, where D is a−20.

Applying successor to both numerals prepends zero to δ. This repeats d twice. With p successors the row consists of R = 2^p copies of d. Express k−1 in R digits of base 256, including leading zeros. For digit v, let H be the integer formed by the preceding digits, with H = 0 at the start. Each copy contributes

```text
D(v+1) + H F.
```

Indeed, the multiplicity of entry i in this copy is one plus the quotient of k−1 by the corresponding power of two, rounded down. Lower digits drop out. The digit v supplies `1 + floor(v / 2^(8−i))` and the digits before it supply `H 2^i`. Summing against d gives the stated formula. This also proves the row rule in the textbook.

* For a = 17, F = 0. Each digit can independently be 240 at the earliest minimum. With M = 8R the minimum is `−3R` at `k = 1 + 240(256^R−1)/255 = (16 × 2^M + 1)/17`. The complete reads still tie.
* For a = 18, F = 1. Each digit except the last adds at least its own value v through later H terms. For v < 16 all negative digit coefficients in the [single-power formula](number_prefixes.md#minimize-over-every-prefix-of-the-last-power) are inactive, so `D(v+1) ≥ 10`. For v ≥ 16, `D(v+1) + v ≥ −2 + 16 > 10`. Thus every nonfinal digit is best set to zero. The last is 240, giving `10R−12` at k = 241.

The threshold for both vectors and any number of leading zeros is six. The [finite list](number_towers.md#why-a-finite-search-suffices-for-any-given-pair) needs only the direct read, bases 2 through 5 and the double power (2,2). The direct prefixes are nonnegative. For a single base t the minimum is `a−5 + (t−1) min(0,t−6)`. Prepending zeros adds only positive suffix coefficients, since `a−6t+t² > 0`. Hence for a = 18 even one successor makes replacement safe at every stop in every allowed expression. For a = 17 the double power still witnesses a loss, which doubles with each successor.

## General two-layer algorithm

Write M = b^n and let d denote the unexpanded inner row. Its entry j contains δᵢ precisely when `b^(n−i)` divides j. Put `B = Σ δᵢ b^i = Σ dⱼ`. From the outside of the final power, read the row backwards. Start at u₀ = 0 and compute

```text
uᵣ = c uᵣ₋₁ + d[M−r]                    1 ≤ r < M
minimum = B + (c−1) Σ min(0,uᵣ)
k−1 = (c−1) Σ_{uᵣ<0} c^r.
```

The last line gives digits in order from the units upwards. The units digit is zero. These are the previous prefix equations with the index reversed.

For `r > 0` let h be the largest integer for which `b^h` divides r. Then `d[M−r] = eₕ`, the sum of the last h entries of δ. In particular e₀ = 0. This divisibility test works for composite b as well.

### When a whole block repeats

Suppose the first L = b^h states, including u₀, have been processed. The next b−1 blocks of length L have the same internal inputs as the first block, since adding a multiple of L preserves the divisibility of each internal index by lower powers of b. Each new block starts with the same input eₕ. If `c u_{L−1} + eₕ = 0`, every block starts at the original zero. Multiply both signed sums by b, repeat the digit recipe b times and keep the previous final state.

### When the sign cannot change again

Set `T = max(|B|, Σ |δᵢ|)`. As soon as `|uᵣ| > T`, every later state keeps that sign, since c ≥ 2 and each input has magnitude at most T. Fill the remaining digits with zero for positive states or c−1 for negative states.

For positive escape the negative sum is already complete. For negative escape the minimum is strictly negative because this one charge exceeds |B|. To retain its exact value symbolically, subtract the known positive charges from the full difference F. The full read uses every digit at its maximum, so

```text
minimum = F − (c−1) Σ max(0,uᵣ)
F = Σᵢ δᵢ (c^M − 1) / (c^(b^(n−i)) − 1).
```

The quotient is the geometric sum over all copies of entry i. The code keeps a flag and an offset relative to F. Expansion is optional.

### Why the scan stays short

If the next block starts with nonzero x, compare its states with the first block. At offset j in the new region, the difference from the matching first-block state is

```text
x (c^j + c^(j−L) + … + c^(j mod L)).
```

Each new block injects the same x into the difference, and each internal step multiplies it by c. Its magnitude is at least `c^j`. While both states stay within ±T it is also at most 2T. Thus even a nonrepeating stage scans at most `H = bit_length(2T)+1` entries before the stage ends or the sign is fixed. The last completed nonrepeating stage processed `(b−1)L ≤ H` new entries and ended at length `bL ≤ 2H`. All earlier scans fit inside that length. Allowing one unfinished stage gives **at most 3H explicit updates** in addition to the n block tests. This counts operations on integers of varying size. Computing a divisibility index can itself take several divisions.

## Checks and limits

Run `python3 -B research/number_prefix_blocks.py`. The script checks 35,145 two-layer cases against the explicit algorithm, including the earliest minimizing stop and both kinds of symbolic cost. Two independent reducers replay the three threes and their successors, through 65,536 actions each for the latter. With 1,021 successors, the tie case uses six explicit updates and five recipe instructions after reading the input. It never writes the `2^1024` intermediate entries.

The comparison routine `safe` uses this method on the outermost two powers. For three or more layers it may still materialize earlier profiles and raises an unknown result above 100,000 entries by default. When the previous threshold is at most 26 no such earlier layer is needed, since three layers already give a growth bound of at least 26. The theorem concerns SK step counts for this arithmetic grammar. General SK contexts and elapsed time are outside its scope.
