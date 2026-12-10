# Wythoff pairs and the exact inputs needed to recognize a shift

[Try a row](https://tertiozhang.github.io/algebra-in-sk/#numbers/wythoff) · [SK definitions and worked examples](../book/en/natural-numbers.md#can-we-find-pair-1000-without-listing-the-first-999) · [Replay](wythoff.py) · [中文](../研究日志.md#L7882)

Take the least unused positive integer in row n and pair it with the integer n steps ahead. We will construct both entries directly. Then we ask a different question. If a candidate has the order and iteration laws of the construction, how much of its table do we still need to read?

## A carry that survives shifting

Use the canonical sum with weights W₀ = 1, W₁ = 2, Wᵢ₊₂ = Wᵢ₊₁ + Wᵢ. Positions increase strictly with gaps of at least two. The empty list encodes 0. Let U raise every position by one. Superscripts on functions denote iteration.

The largest possible sum below position i is Wᵢ − 1, by induction splitting on the use of i − 1. Hence the largest differing position decides order, and U is strictly increasing. The recurrence immediately gives

```text
U²(x) = U(x) + x.
```

There is also a restricted rule for adding 1.

```text
U(U(x) + 1) = U²(x) + 2.
```

Insert position 0 into the shifted list. If 1 is present, combine 0 and 1 into 2. If 3 is present, combine 2 and 3 into 4, and continue. Each new position was absent because the preceding one was present in a canonical list. The same sequence of carries works one position higher, where the inserted weight is 2. The restriction matters. For instance U(1 + 1) = 3 while U(1) + 2 = 4.

## Partition and random access

The image of U consists of the lists omitting position 0. Its complement consists of all lists with a 0 followed by a twice-shifted list. Write T(z) = 1 + U²(z) for their values, z ≥ 0. Adding one to both parts partitions the positive integers. With x = n − 1 this gives the two columns

```text
aₙ = 1 + U(x)
bₙ = 1 + T(x) = 2 + U²(x) = U(aₙ)
bₙ − aₙ = 1 + x = n.
```

Both columns increase. No later entry can fall below the current left entry, so it is the least unused number. Since the right column is exactly the shift of the left column, the least occupied position is even on the left and odd on the right. Indeed a list beginning at 0 can only be on the left, and removing a shift switches sides. This proves that `Mate` pairs the two columns in both directions. Zero is outside the pairing and `Mate Nil` returns `Nil`.

For a separate arithmetic check put φ = (1 + √5)/2. The two sequences ⌊nφ⌋ and ⌊nφ²⌋ have gap n. Through each integer m ≥ 0 their combined count with multiplicity is

```text
⌊(m + 1)/φ⌋ + ⌊(m + 1)/φ²⌋ = m.
```

The arguments are nonintegral and sum to m + 1. Successive counts differ by one, proving unique coverage and hence the same greedy rule. In particular U(x) = ⌊(x + 1)φ⌋ − 1 and T(z) = ⌊(z + 1)φ²⌋ − 1. The Python check uses integer square roots. The SK terms only use lists and operations on positions.

The pairing and shift are classical. See [Horadam, *Wythoff Pairs*, §4](https://www.mathstat.dal.ca/FQ/Scanned/16-2/horadam.pdf#page=3) and [Kimberling, *The Zeckendorf Array Equals the Wythoff Array*, §2](https://www.fq.math.ca/Scanned/33-1/kimberling.pdf#page=2). The arguments below concern a particular observation model. We make no claim of historical priority.

## Exactly which point queries are necessary?

Let F map nonnegative integers to nonnegative integers. Assume **on the entire domain** that F is strictly increasing and F(F(x)) = F(x) + x. A query reads one value F(t). We want to certify agreement with U from 0 through M. The unique least sufficient set of inputs is

```text
{ T(z) ≤ M | z ≥ 1 }.
```

In words, check the canonical lists containing 0 and at least one more position. For M ≥ 1 the count is ⌊(M + 2)/φ²⌋ − 1, by the formula for T. For M = 0 there are no tests.

**Sufficiency.** Injectivity at F(F(0)) = F(0) forces F(0) = 0. Put k = F(1). The equation excludes k = 1 and gives F(k) = k + 1. Increasing by at least one at every step from 1 to k gives k + 1 ≥ k + (k − 1), hence k = 2. In particular F(x) > x for x > 0. Now argue in increasing order. Each remaining untested t > 1 is U(s) for some 0 < s < t. By induction F(s) = t, forcing F(t) = t + s = U(t).

**Necessity.** We can change the value at any one listed input while keeping both global laws and every other answer. Here is the full compatibility criterion for simultaneous changes of this kind. Given any set D of positive labels, put

```text
F_D(x) = U(x) − 1    if x = T(z) with z in D
       = U(x)        otherwise.
```

The gap immediately before each edited t is U(t) − U(t − 1) = 2 by the carry rule applied to U(z). Thus F_D is strictly increasing. At an unedited x its first result U(x) cannot be a test input. At an edited t = T(z),

```text
F_D(t) = U³(z) + 1 = T(U(z))
U(T(U(z))) = U⁴(z) + 2 = t + F_D(t).
```

The second call therefore misses by one exactly when U(z) is also in D. This proves that the equation holds everywhere precisely when D contains no pair z, U(z). Every singleton works. Even an adaptive procedure following U's answers must ask about each listed point, since querying any other inputs, including larger ones, cannot distinguish its singleton alternative. The same lower bound holds among SK implementations, using `Edit (Single l)` with the fixed list l encoding z. This does not assume all subsets D are computable.

As an infinite example, take D to be the left column, implemented by `Edit Side`. Its shift lies entirely in the right column. Taking every positive label instead fails already at 4, since labels 1 and 2 edit inputs 4 and 6. Then F(4) = 6 and F(6) = 9, violating 4 + 6 = 10. The failed term is a counterexample only.

## Counting all possible prefixes

Let Δ(i) = F(i + 1) − F(i). Subtracting consecutive equations gives

```text
sum of Δ(j) over F(i) ≤ j < F(i + 1) = Δ(i) + 1.
```

The sum contains Δ(i) positive integers. Exactly one is 2 and the others are 1. The intervals cover all indices, so the only possible gaps are 1 and 2. We have F(Wᵢ) = Wᵢ₊₁ by induction from F(1) = 2. Thus the block of gaps at indices [Wᵢ, Wᵢ₊₁) determines the next block by replacing each 1 by 2 and each 2 independently by 12 or 21. Start with Δ(0) = 2 and the first block Δ(1) = 1. Conversely, the length and sum of each replacement enforce the interval identity, which recovers the functional equation by summing from 0. Choices always extend and their boundaries can be read from the preceding block.

Write f₀ = 0, f₁ = 1 for the usual Fibonacci sequence. Block i contains fᵢ twos and fᵢ₊₁ entries by the replacement rule. A prefix through M = Wₕ₊₁ uses the choices in blocks 0 through h − 1. Their number is fₕ₊₁ − 1, giving 2 raised to that power distinct prefixes. At M = 34 this gives 4096. This count covers **all** admissible prefixes. Of the separately enumerated 4096 subsets of the first twelve edit labels, only 780 preserve the equation. Single downward edits do not provide independent coordinates for all solutions.

## Reproduction and scope

Run `python3 -B research/wythoff.py`. It compares 50,000 greedy rows against the arithmetic formula and canonical positions. A separate search branches on gaps and records each forced future value F(F(i)). It obtains 2, 4, 16, 128 and 4096 prefixes at endpoints 5, 8, 13, 21 and 34. The edit audit compares the full set of failed inputs with the criterion for each subset of labels 1 through 12.

The hand-built SK terms take canonical lists as inputs, including the list for n − 1 when fetching a row. Two reducers compare 289 observations by reading Church positions in list order, with a limit of 500,000 steps per observation. These checks exercise the implementations. The all-input arguments above use mathematics outside SK. Point-query minimality assumes the two global laws in advance and does not cover inspection of source terms or different kinds of observations.
