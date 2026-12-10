# Finding the worst stopping point without trying every prefix

[Eight actions in the browser](https://tertiozhang.github.io/algebra-in-sk/#numbers/prefixes) · [Beginner example](../book/en/natural-numbers.md#what-if-we-stop-after-five-actions) · [Program](number_prefixes.py) · [Chinese proof](../研究日志.md#L3056)

Use the [positive arithmetic grammar and cost model](number_towers.md) from the full-read comparison. The expressions start with `I = S K K`, then use successor, addition, multiplication or direct application `u v` for v raised to u. Expand abbreviations and count leftmost outermost SK steps on unshared trees. Give the result fresh f and x. This time we may stop as soon as k outer copies of f appear, including when k is the entire answer. The remaining term is allowed to differ.

**Result.** For two expressions X and Y of the same value, we can decide whether changing Y to X ever costs more at any stopping point in any one-hole expression of this grammar. Check the direct prefixes and use the same finite family of power towers as for full reads. Each tower needs only one minimum calculation. The final list of actions need never be constructed.

## How a complete comparison can miss a loss

Let `B = S (K S) K`, `N = S B`, `A = B S (B B)`, `2 = N I` and `3 = N 2`. Take the two 27-leaf threes from the [previous proof](number_towers.md).

```text
P = N (A (I I) I)       ( 5, 17, 2)
Q = B I (B 3 I)         (17,  7, 4)
```

The numbers record the steps to reveal each successive f. For full results P never costs more. With `P 2` and `Q 2`, the two totals at the fourth action are 52 and 58, at the fifth 83 and 81, and at the eighth 96 and 96. At the fifth action the three costs have been paid 1, 2 and 3 times. The difference Q minus P is `12 − 10 × 2 + 2 × 3 = −2`.

## Minimize over every prefix of the last power

Write δ for the profile of Y minus that of X. Propagate it through any inner powers by the [profile recurrence](number_profiles.py), using zeros for the common base costs. Let the resulting vector be d of length m. For the final base b ≥ 2 and a stop at `1 ≤ k ≤ b^m`, cost i occurs at output positions 0, `b^(m−i)`, `2 b^(m−i)` and so on, counting positions from zero. Its multiplicity among the first k actions is

```text
wᵢ = 1 + floor((k−1) / b^(m−i)).
```

Write `k−1 = Σ_{j=1..m} aⱼ b^(m−j)`. Each digit can range independently from 0 to b−1. Substitution and exchanging the two finite sums give

```text
difference(k) = Σᵢ dᵢ + Σ_{j=1..m−1} aⱼ Sⱼ
Sⱼ = dⱼ + b dⱼ₊₁ + … + b^(m−1−j) dₘ₋₁.
```

The units digit never contributes. Choose b−1 wherever S is negative, and zero elsewhere, including at ties. This yields both the minimum and the earliest position attaining it. A single backward pass takes O(m) integer operations. The integers can grow with m and b. Digits here index stopping positions in a proof. The SK representation of a number is unchanged.

For the two threes at base two, `S₁ = −6` and `S₂ = 2`. Thus `k−1 = 1 × 4 + 0 × 2 + 0`. Append the same 1,021 actions by adding a common numeral to each three before exponentiation. The new differences are the old ones followed by 1,021 zeros. The earliest worst stop moves to `2^1023 + 1` among `2^1024` actions, with the same two-step deficit. Only the short difference vector is used.

## Why the finite list still suffices

1. **Reduction to towers.** At the root replace the all-ones weights by k ones followed by zeros. Any allowed equally spaced slice of this row is again a prefix, possibly empty. The [slice identity](number_towers.md#how-to-reduce-an-arbitrary-expression-to-powers) is linear and works for arbitrary input weights. Its induction therefore gives a sum of tower prefixes. Empty prefixes contribute zero. An exponent with base one gives constant weights, a multiple of a complete direct read. A negative sum requires at least one negative tower prefix.
2. **A tempting shortcut fails.** With just one action requested, even a large final base gives weights all equal to one. The full-read growth bound cannot be applied directly to these weights.
3. **Separate the first copy.** For a nonempty prefix of the last power write `w = 1 + v` coordinate by coordinate. Here `vᵢ = floor((k−1)/b^(m−i)) ≥ 0` and `vᵢ₊₁ ≥ b vᵢ`. After pulling both parts back through the inner powers, the ones give the complete comparison of the shorter tower with the last base removed. The remainder has the same growth bound q as the full tower. Indeed, the [grouping argument](number_towers.md#why-a-finite-search-suffices-for-any-given-pair) uses only nonnegative weights satisfying the adjacent inequalities, so zeros are allowed.
4. **Cut off the remainder.** Test every direct prefix separately. For a positive last nonzero difference, compute the previous threshold R making all suffix evaluations at R nonnegative. If q ≥ R, the remainder contributes a nonnegative difference. A negative prefix would force a negative complete shorter tower. Remove outer layers as necessary until reaching a tested tower or the direct read. Thus the same enumeration of q < R suffices. If δ vanishes, every cost ties. A negative last nonzero difference already has a full single-power counterexample, so minimizing over that base also gives a witness.

## Why even a single layer of early stops is insufficient

```text
X = A (I (3 I)) (A (3 I) (B I (B I I)))
Y = A ((2 2) I) (A (B I (I (I I))) (I (I (2 I))))
```

Both have 78 leaves and represent three. Their profiles are (33, 31, 14) and (51, 25, 15), giving δ = (18, −6, 1) and R = 6. All complete comparisons favor X. All direct and single-power prefixes are safe too. The minimum differences for bases 2, 3, 4, 5 are 9, 7, 7, 9. For larger bases every digit coefficient is nonnegative.

In `(z 2) 2` the inner profile difference is `(13, 0, 1, 0, −5, 0, 1, 0)`. The negative coefficients have indices 1 through 4. Hence `k−1 = 128+64+32+16 = 240`. At action 241, X takes 4,394 steps and Y takes 4,392. At action 256 they finish in 4,558 and 4,559 steps. The earliest worst stop and the first loss are different. The first loss occurs at action 225.

## A slower middle action can still be safe

The two 20-leaf terms `U = N (B I 2)` and `V = B 3 I` have profiles (5, 11, 2) and (11, 7, 4). U spends four more steps on its second action. Yet the direct cumulative differences V minus U are 6, 2 and 4. The threshold for δ = (6, −4, 2) is just two, which every nonempty tower reaches. Thus changing V to U is safe even if we may stop anywhere.

Run `python3 -B research/number_prefixes.py`. The two tree reducers verify the small examples. Explicit scans over 1,174,923 stopping positions check 1,878 minima and their earliest locations. In the 32-leaf census for three, 4,957 of 54,336 ordered profile pairs allow replacement at every prefix. The code raises an unknown result if an intermediate profile would exceed 100,000 entries. The proof assumes unbounded finite resources and does not address arbitrary SK consumers or other evaluation orders.
