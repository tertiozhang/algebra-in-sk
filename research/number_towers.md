# When is it safe to replace one numeral by another?

[First example](../book/en/natural-numbers.md#how-many-checks-are-enough) · [Reproduction script](number_towers.py) · [Chinese research log](../研究日志.md#L2970)

Fix `I = S K K`, `B = S (K S) K`, `N = S B` and `A = B S (B B)`. Build positive numerals with `I`, `N u`, `A u v`, `B u v` and `u v`. These mean one, successor, addition, multiplication and a power with u as exponent and v as base. Append fresh f and x. Count leftmost outermost S and K reductions on an unshared tree until we have all of `f^n x`. The cost profile records the steps taken to expose each successive f.

**Result.** Given two expressions X and Y for the same positive integer n, we can decide whether substituting X for Y ever costs more in any one-hole expression of this grammar. A finite list of power towers, chosen from the two cost profiles, suffices. A failed comparison gives a concrete expression. The number and size of the tests can be large.

This concerns a specified arithmetic grammar and full results. Partial observations, other SK contexts, tree size and execution time are separate questions.

## One example of why the tests must change

Write `2 = N I`, `3 = N 2`. Let J be J₉, nine right-associated copies of I, where `J₁ = I` and `Jᵢ₊₁ = I Jᵢ`.

```text
X = A J          (A ((2 2) I) (B I (B I I)))
Y = A ((2 (2 2)) I) (A (3 (I I)) (I (I (2 I))))
```

Both represent three and have 89 leaves. Their profiles are (31, 51, 14) and (208, 37, 15). When cubing any positive integer b, Y takes `(b−7)² + 128` extra steps. Even after putting the result of cubing two in the exponent of two, X still wins. Change only the outer base to three and Y wins.

| Expression with z = X or Y | Result | X | Y |
|---|---:|---:|---:|
| z | 3 | 96 | 260 |
| z 2 | 8 | 238 | 391 |
| (z 2) 2 | 256 | 4,896 | 4,920 |
| (z 2) 3 | 6,561 | 66,126 | 65,975 |

## How to reduce an arbitrary expression to powers

Let δ be the profile of Y minus that of X. Every complete comparison has the form `Σ wᵢ δᵢ`. The weights count how often each cost is paid. They start at all ones at the root. Follow the path from the root to the hole. The [profile recurrence](number_profiles.py) gives these rules, with indices starting at zero.

* Successor and addition take contiguous slices. For a product of values m and b the left weights are `w[ib]` and the right weights are `Σ_{i<m} w[ib+j]`.
* For a power with exponent m and base b, the base weights are `Σ_{i<m} Σ_{k<b^i} w[(kb+j)b^(m−1−i)]`. Each level i has `b^i` copies of the base, whose successive actions start one block of `b^(m−1−i)` outputs apart.
* The exponent weights are `E(m,b,w)[i] = Σ_{k<b^i} w[k b^(m−i)]`. Each copy of the i-th exponent cost occurs at the beginning of its block of outputs.

All operations except E take sums of slices `w[a+d i]` of length n, with **a + dn ≤ len(w)** and d ≥ 1. The final selected entry still has a full block of d positions including itself. This extra space matters.

Call a weight vector a tower if it comes from `((z b₁) b₂) …` with all bases at least two. The empty tower gives all ones. We show that every allowed slice of a tower is a sum of towers on the shorter input. Use induction on height. For the empty tower this is immediate. For a tower starting with base b, write its weights as `E(m,b,w)` with w from the remaining tower. Take the slice with parameters a, d, n. Set `D = b^d`, `s = b^(m−a−dn)`. For each `0 ≤ l < b^a`, form a slice of length `D^n` given by

```text
w_l[t] = w[l b^(m−a) + s t]
E(m,b,w)[a+d i] = Σ_l E(n,D,w_l)[i]
```

To check the second line, write the summation index uniquely as `k = l D^i + r` with `0 ≤ r < D^i`. Each slice fits because `s D^n = b^(m−a)`. By induction each `w_l` is a sum of towers. Applying E prepends D to each one. This proves the claim.

Now follow any path to a hole. An E step prepends a base to each tower, or gives constant weights when b = 1. All other steps preserve sums of towers by the slice result. Thus **a negative comparison always has a witness consisting solely of powers**. Conversely each tower is an allowed expression.

## Why a finite search suffices for any given pair

If δ is zero, every cost agrees. If its last nonzero entry is negative, a single sufficiently large base gives a negative comparison. A base strictly larger than the sum of positive entries and at least two suffices, since the negative leading term then outweighs all lower powers.

Otherwise choose an integer R ≥ 1 for which all suffixes `sᵢ = δᵢ + R sᵢ₊₁`, starting with zero beyond the end, are nonnegative. Each nonzero suffix polynomial has positive leading coefficient, so such an R exists. Once this holds, increasing R preserves it by backward induction. For weights with `wᵢ₊₁ ≥ R wᵢ` we get

```text
Σ wᵢ δᵢ = w₀ s₀ + Σ_{i≥1} (wᵢ − R wᵢ₋₁) sᵢ ≥ 0.
```

Start with growth bound q = 1 for the empty tower. When prepending b ≥ 2, the new bound is

```text
q' = 1 + q^b + q^(2b) + … + q^((b−1)b).
```

In consecutive rows of E, each old position is followed by b−1 new positions spaced `b^(m−i−1) ≥ b` apart. Their weights together with the old one are at least q' times the old weight. These groups partition the new row. Thus q' bounds every adjacent ratio from below. It is at least b, strictly larger than q and increasing in b. Stop the branch when q reaches R. Both branching and depth are finite. Towers that remain can be evaluated exactly with integer arithmetic.

For the 89-leaf pair R = 14. The list consists of the empty tower, bases 2 through 13, and the two towers (2,2) and (2,3), written from the inside out. Only (2,3) gives a negative difference. For the [27-leaf pair](../book/en/natural-numbers.md#how-many-checks-are-enough), R = 5, so the empty tower and bases 2, 3 and 4 suffice.

## Why a fixed list of wins cannot work

Every integer difference vector is realizable by equal-length numerals. For t representing one, the two wrappers `B I (B I t)` and `(2 I) (I t)` both add 14 leaves and preserve one. They add 12 and 13 steps respectively. Repeat them in opposite choices on the two sides to realize any signed difference in one position. Join the positions with the same addition tree on both sides. Addition concatenates profiles with equal overhead, preserving every difference.

Take any finite list of contexts for three. Choose an integer t ≥ 2 so large that `k = 1+t²` exceeds `2w₁/w₀` for every listed weight vector. Realize `δ = (k²+1, −2k, 1)`. The first term already covers the second for each listed test. Every single base b also gives `(b−k)²+1 > 0`. But `(z 2) t` has weights `(1, 1+t⁴, (1+t⁴)k)` and gives `k²+1−k(1+t⁴) < 0`.

This rules out certifying replacement merely by winning a fixed finite menu, even supplemented by all single powers. It does not rule out reconstructing the profile from exact numerical costs or comparing a bounded collection of candidate terms.

## Reproduce

Run `python3 -B research/number_towers.py` from the repository root. The script checks the slice identity, growth bounds, concrete SK replays, and 54,336 ordered comparisons of distinct same-length profiles for three through 32 leaves. The proof allows unbounded finite arithmetic. The script raises an explicit unknown result if it would have to materialize an intermediate profile longer than its limit of 100,000 entries. A resource limit cannot certify a substitution.
