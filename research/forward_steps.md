# Counting forward steps with an infinite SK stream

[Experiment](forward_steps.py) · [Beginner lesson](../book/en/natural-numbers.md#what-if-we-can-only-move-forwards) · [Try the reflection](https://tertiozhang.github.io/algebra-in-sk/#numbers/forward)

For positive step sizes a and b, write R(n) for the number of **nonnegative** solutions of ax + by = n. A solution counts uses of each step. Moving 5 then 8 or 8 then 5 gives the same pair (1,1). At zero the empty walk counts once.

With 5 and 8, the last missing position is 27. In the interval from 0 to 27 exactly one of n and 27 − n is reachable. Replace 27 by 67 and the counts add to two. For instance R(27) = 0 and R(40) = 2. The same series gives both facts.

## How a finite term answers unboundedly many questions

A stream s applied to h passes its head and tail to h. The first projection is K, the second Right = S K. Use the [Church numerals and addition A](../book/en/natural-numbers.md) and [bracket abstraction](clock_bit.py).

```text
Right  := S K
Tail   := [t] t Right
Pad    := [th] h 0 t
Zeros  := [gh] h 0 (g g)
Unit   := [h] h 1 (Zeros Zeros)
Zip    := [gabh] h (A (a K) (b K)) (g g (a Right) (b Right))
Extend := [gdt] Zip Zip t (d Pad (g g d t))
Allow  := Extend Extend
At     := [nt] n Tail t K
```

`Unit` represents 1,0,0,… . Suppose t counts the ways to reach each total before allowing a new step of size d. Write s for `Allow d t`. Unfolding once gives `Zip Zip t (d Pad s)`. This adds t entrywise to s with d leading zeros. The solutions at n split into those using no new step and those from which one new step can be removed. Thus

```text
s(n) = t(n)                   for n < d
s(n) = t(n) + s(n − d)        for n ≥ d
```

For any finite input list of positive sizes, each observation terminates under leftmost outermost reduction. Reading entry n of a zipped stream requires only the two entries at n. The second input either gives zero or requests the same stream at a strictly smaller index. The first input has one fewer step type. Induct on the pair (number of types, index) in lexicographic order, with the finite head or tail projections supplied by the displayed definitions. This argument concerns observations, not normalization of the whole infinite stream. A zero step would remove the decrease and allow arbitrarily many uses. Equal sizes count as separately labelled types.

The same construction in formal power series is S(z) = T(z) + z^d S(z), or S(z) = T(z)/(1 − z^d). The indeterminate z keeps track of position. No numerical convergence assumption is needed. Applying `Allow` repeatedly gives the product of the geometric series, with one factor per step type. Permuting the types preserves every count by relabelling the coordinates.

## Why the counts reflect

Let a,b > 1 be coprime. This proof uses only integer solutions and the [previous shift formula](euclid.md). For each n ≥ 0, write n = ax + by with **0 ≤ x < b** and y an integer. Such a pair exists by Bézout and is unique by reduction modulo b. We have y > −a. Every nonnegative solution is (x + bt, y − at) with 0 ≤ t ≤ ⌊y/a⌋. Consequently R(n) = 1 + ⌊y/a⌋, including zero when y is negative.

For k ≥ 0 let Fₖ = (k+1)ab − a − b. If n lies between 0 and Fₖ, the same normalized coordinates for the reflected position are

```text
Fₖ − n = a(b − 1 − x) + b(ka − 1 − y).
```

Write y = aq + r with 0 ≤ r < a, even when y is negative. The reflected second coordinate is a(k − 1 − q) + (a − 1 − r). Its quotient is k − 1 − q. The two counts therefore sum to **k + 1**.

* R(0) = 1, so R(Fₖ) = k. If n > Fₖ, then by = n − ax > Fₖ − a(b−1) = b(ka−1), forcing y ≥ ka. Every later count exceeds k.
* For k = 0 the entries pair a zero with a one. There are exactly (a−1)(b−1)/2 gaps, with none beyond F₀.
* Adding ab leaves x unchanged and adds a to y. Hence R(n + ab) = R(n) + 1.

These are classical two-coin results and a direct reflection argument. See [Beck and Robins, Theorems 1–3](https://arxiv.org/pdf/math/0204037) for the last positions and gap count, and [Bardomero and Beck](https://arxiv.org/pdf/1901.00554) for generating functions that distinguish representation counts. No priority claim is made for the reflection identity.

## Where the rule stops

A common divisor greater than one leaves infinitely many gaps. With a unit step there are no gaps. For three sizes the SK recurrence still works, but the reflection can fail even with pairwise coprime sizes. Steps 3,4,5 reach every integer from 3 onwards by adding 3 to one of 3,4,5. The last gap is 2. Reflecting 1 gives 1 again and the two counts add to zero, whereas 0 and 2 give one.

## Evidence

Run `python3 -B research/forward_steps.py` and `node research/check_symbols.js`. The recurrence and proof were chosen by hand. No answers or cutoffs are supplied to the SK operator. The closed terms Unit, Allow and At have 54, 522 and 19 S/K leaves. Two normal-order reducers jointly check 157 coefficients, including every position through 67 for 5 and 8. Only the observed numeral, measured by nesting a fresh f around x, is compared. A limit of 500,000 contractions per coefficient gives an unknown on exhaustion.

Separately, explicit pairs for all 156 coprime choices 2 ≤ a < b ≤ 24, through 6ab, check the shift, gap count and 374,630 reflected positions for k = 0,…,4. JavaScript checks 104 SK coefficients against an independent array recurrence. The page enumerates tuples for its tiles and reads the selected counts by SK reduction. The finite tests supplement the general proof.
