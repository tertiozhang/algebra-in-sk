# Borrow one point to save many

[Space model and optimizer](eraser_space.md) · [Replay](eraser_saving.py)

In a reflected pair of erasers, `h = J U` satisfies `h² x = g(x)` for every original point x. Suppose a square root of g on X exists. Compare the cheapest reflected implementations with and without requiring h(X) to stay inside X. In both cases count **all** auxiliary points, including any that h borrows and every mirror copy. Exclude the common empty state in both counts.

**Sharp result.** For n original points the greatest possible saving from relaxing the requirement is

```text
max(0, floor((n−11)/6)).
```

Equivalently, saving s ≥ 1 points requires at least **6s + 11** original points. One borrowed point always suffices for the extremal examples. This concerns the half step J U. The actual move U always takes X outside itself.

## The first example

Make A and B fixed points. Take five of each kind of input below, indexed from 1 to 5.

```text
Lᵢ → A          Dᵢ → Cᵢ → B
```

There are 17 points. In the following table, the cost is the number of extra half-step points plus the number of distinct outputs of h on its whole domain. Each such output needs a mirror copy.

| Half step | Borrowed | Copies | Total |
|---|---:|---:|---:|
| Stay inside | 0 | 12 | 12 |
| Allow a departure | 1 | 10 | 11 |

Try the first h. Exchange A and B and send `Dᵢ → Lᵢ → Cᵢ → A`. Squaring gives exactly the input table. For the second h fix A and B, send all Lᵢ to A, and use

```text
D₃ → D₁ → C₃ → C₁ → B
D₄ → D₂ → C₄ → C₂ → B
D₅ → extra → C₅ → B
```

Only one extra point is borrowed. No Lᵢ and only two Dᵢ need copies. Below we prove that both totals are optimal. The [SK implementation](eraser_slots.py) uses the same Write, Mirror and Swap for both choices.

## Why a smaller table cannot work

Use the [image formula](eraser_space.md#search-only-on-the-image). Write R = g(X), r = |R| and ℓ = r − |g(R)|. For a choice w on C within R let

```text
c = r − |C|               d = r − |w(C)|
k = fresh points          q = r + d + k
```

Here d = t + k in the notation of that formula. The full cost is minimized after matching all available outside inputs. Restricting to k = 0 is valid for the no-departure minimum. In that case C = R and the construction gives an ordinary square root on X. Conversely every root on X induces such a choice.

A second application of w can lose at most as many image points as the first. Indeed points missing from w²(C) within w(C) need distinct preimages in C outside w(C). Thus

```text
|g(R)| ≥ |w²(C)| ≥ 2|w(C)| − |C|,      ℓ ≤ 2d − c.
```

If ℓ = 2d then C = R, and w sends the d points outside w(R) bijectively to w(R) outside g(R). Each of those targets has at least one preimage in X outside R because it belongs to R but not g(R). All d demands can be met, so k = 0. Consequently a strict improvement through departure needs **d ≥ floor(ℓ/2)+1** and **k ≥ 1**.

Write the minimum without borrowing as r + t₀. Then t₀ ≤ ℓ because w(R) contains g(R). A positive saving s satisfies

```text
s ≤ t₀ − floor(ℓ/2) − 2 ≤ ceil(t₀/2) − 2.
```

So t₀ ≥ 2s + 3. For an optimal internal root h₀, its image has r + t₀ points. Each of the t₀ image points outside R needs a distinct preimage outside h₀(X), since `h₀²(X) = R`. Hence n ≥ r + 2t₀.

Finally **r ≥ t₀ + 2** in any strict example. Otherwise w(R) has just one point A and g is constant on R. Every point of R except A must have had an outside match to a demand at A. Choose two of them, b and c, possible since t₀ ≥ 5. Set w(c) = b and keep every other arrow going to A. Its square on R is unchanged. The demand at b has an outside match because b is in R outside g(R). All demands still pointing to A have ample supply. This gives a cheaper internal solution, a contradiction.

Together the bounds give `n ≥ 3t₀ + 2 ≥ 6s + 11`.

## Reaching the bound at every size

Take `a = s+1` and `m = 2a+1`. Replace five by m in the first construction. This gives `n = 3m+2` and `r = m+2`. Add any further inputs pointing to A, if needed. The internal h₀ sends added inputs to B. The alternative h₁ sends them to A.

There are only two possibilities for an internal root on A and B. A square root must permute these two fixed points, since it commutes with its square.

* If it exchanges them, every Cᵢ goes to A. Indeed its next step must be B, and no Cⱼ can go to B, since that would give it square A. Thus its image on R has size two. The construction with `Dᵢ → Lᵢ → Cᵢ → A` attains cost r + m.
* If it fixes them, each Cᵢ goes directly to B or to a Cⱼ that goes to B. Among the C points let b be the number reached from another C. They require at least b distinct sources outside those b, so b ≤ a. There are m−b demands, and none can be met at B. Only the b reached C points offer a supply, one each. Since m−b > b an internal solution is impossible.

Hence the minimum without borrowing is `r + m = 4s + 8`. For h₁ fix A and B, send all Lᵢ to A and form

```text
Dᵢ₊ₐ → Dᵢ → Cᵢ₊ₐ → Cᵢ → B        1 ≤ i ≤ a
Dₘ → extra → Cₘ → B
```

Its image consists of R, the first a points Dᵢ and the extra point. The cost is `r + a + 2 = 3s + 8`. For the first six sizes starting at 6s+11, the lower bound forbids a larger saving. For arbitrary additional padding the bound in terms of t₀ above already gives the same conclusion. This proves sharpness.

## How we found it

An initial scan of maps up to relabeling through 13 points found no tradeoff. We changed the search variables to the action on R and the supply at each point. For a fixed action on R, supplies beyond the maximum possible demand at a point cannot improve the match there. Exploring those truncated capacities exposed the two fixed points with five branches. The derivation above, independent of that scan, gives the exact first size.

```sh
python3 -B research/eraser_saving.py
python3 -B research/eraser_saving.py --shapes 13
```

The default checks the inequalities through five points, 600 explicit witnesses (s from 1 to 100, padding from 0 to 5), and both optima by the full image search on selected first and second cases. At 17 points it compares 1,108 core choices. It replays both realizations with closed SK terms, 106 and 103 checks respectively. The optional scan generates multisets of cycles decorated with unordered rooted trees. It compares minimizing (borrowed, total) lexicographically to minimizing (total, borrowed). The theorem concerns tables with an internal root.

## Why the image search matters

As a separate control, take a fixed point with m children, one of which has a single child of its own. This is an n = m+2 point map of rank two. The [optimizer](eraser_space.py) examines three choices on R. The control that branches on every original point counts

```text
1 + Σₖ binom(m,k) (k+1)^(m−k)
  + Σₖ binom(m−1,k−1) (m−k) (k+1)^(m−k−1).
```

The first sum uses k = 0,…,m, the second 1,…,m−1. The initial 1 omits everything. Otherwise the fixed point is present. Choose k children mapping straight to it under the partial root. Other children are omitted or sent to one of those k. To include the grandchild, its parent must be among the k and one of the other m−k children must map to that parent. Choose that child as the grandchild's intermediate point.

At n = 13 the control finished with 101,388,034 choices. At 15 the control run was interrupted. The formula gives 8,743,263,650, not a measured runtime. The code checks the count directly through ten points. No claim of polynomial worst-case complexity follows.
