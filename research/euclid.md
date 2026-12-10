# From a common divisor to every reachable integer

[Try the equation](https://tertiozhang.github.io/algebra-in-sk/#numbers/euclid) · [Beginner lesson](../book/en/natural-numbers.md#which-totals-can-we-reach) · [Run the experiment](euclid.py)

Take steps of size 8 or 5 in either direction. Two forward steps of 8 and three backward steps of 5 reach 1. With sizes 12 and 8, no sequence reaches 6. How can one program both construct a solution and justify a rejection?

## A certificate with two checks

For nonnegative a and b, not both zero, compute a positive d and integers x, y. Check that d divides both inputs and that ax + by = d. The first check makes d a common divisor. The second forces every common divisor to divide d. Together they prove d is the greatest common divisor. A linear combination alone is insufficient. For instance 12 + 8 = 20, yet 20 divides neither input.

Write a = qb + r with b positive and 0 ≤ r < b. A divisor of a and b divides r = a − qb. A divisor of b and r divides a = qb + r. Thus the two pairs have exactly the same common divisors. Their integer combinations also coincide, since each pair can be written using the other. Repeating decreases the second entry until it reaches zero. At (a, 0), use a = 1·a − 0·0.

This reproduces the classical construction. Compare [Euclid, Elements VII.2 and its corollary](https://farside.ph.utexas.edu/Books/Euclid/Elements.pdf#page=196) on common measures, and [these notes on the extended algorithm and linear Diophantine equations, §§1.1–1.2](https://www.math.cmu.edu/users/vahagn/lecture_notes/numbertheory.pdf#page=8).

## The sign is a choice of reader

Use natural magnitudes u, v. A call `Euclid a b j l` returns `j d u v` when d = au − bv, or `l d u v` when d = bv − au. The two readers can be arbitrary SK terms. A sign never has to be subtracted from a Church numeral.

Suppose the smaller call on b and r returned d = bu − rv. Substitute r = a − qb to get d = b(u + qv) − av. The new magnitudes are v and u + qv, and the order of subtraction reverses. Starting with the opposite sign gives the opposite result. Hence both readers undergo the same update and exchange places.

```text
Lift  := [qhduv] h d v (A u (B q v))
Pass  := [cjlqr] c r (Lift q l) (Lift q j)
Loop  := [gabjl] b (K (DivMod a b (Pass (g g b) j l))) (j a 1 0)
Euclid := Loop Loop
```

These are bracket abstractions as in [the compiler](clock_bit.py). A and B are Church addition and multiplication. [DivMod](number_division.py) passes its quotient and remainder to a handler. With numeral b, `b (K more) end` selects end at zero and more otherwise. Leftmost outermost reduction discards the unused branch. Expanding `Loop Loop` gives the next recursive call without a third primitive rule. No alternative evaluation strategy is assumed to skip division by zero.

## From a certificate to a solver

The inputs a, b, c are natural numbers including 0. The unknowns are **integers**. If d > 0, every integer combination is a multiple of d. When c = qd, multiply the certificate coefficients by q. Otherwise there is no solution. In particular a negative coefficient is allowed. This does not decide reachability using only forward steps.

```text
Scale  := [hzduvqr] r (K z) (h d (B q u) (B q v))
Finish := [chzduv] d (K (DivMod c d (Scale h z d u v)))
                     (c (K z) (h 0 0 0))
Solve  := [abcjlz] Euclid a b (Finish c j z) (Finish c l z)
```

Here z denotes rejection. When a = b = 0 we set gcd(0,0) = 0 by convention. Only c = 0 works, every pair works then, and the program returns (0,0). There is no largest positive common divisor of two zeros.

For d > 0, given any solution (x₀, y₀), all solutions are

```text
x = x₀ + (b/d)t
y = y₀ − (a/d)t          t any integer
```

Substitution verifies each pair. To see completeness, write A′ = a/d, B′ = b/d. The certificate gives U A′ + V B′ = 1. Differences X, Y between any two solutions satisfy A′X + B′Y = 0. Put t = VX − UY. Then B′t = X and −A′t = Y by substitution. This proof also handles a single zero input without dividing by it.

For 8x + 5y = 31 the program returns (62, −93). Taking t = −12 gives (2, 3). For 12x + 8y = 6 the certificate is 12 − 8 = 4. Since 4 does not divide 6, the solver rejects.

## Reproduction and limits

Run `python3 -B research/euclid.py` and `node research/check_symbols.js`. The construction and proof are manual. The SK terms compute all quotients, remainders, coefficients, scaling and rejection from the original numerals. There is no operator search or table of precomputed answers. The family parameter on the page uses ordinary integer arithmetic after SK has returned a witness.

The two closed terms contain 874 and 1,832 S/K leaves. Two independent normal-order reducers read each magnitude as the number of nested f applications around a fresh x, and agree on the normal form and stopping step. A run beyond 250,000 contractions is unknown. Python checks 256 certificates for 0 ≤ a,b ≤ 15 and 907 equations, including the entire cube 0 ≤ a,b,c ≤ 8. JavaScript independently replays 256 certificates and 1,280 equations for targets 0, 1, 4, 6 and 31. These finite tests support the implementation. The general argument above is a mathematical proof, not machine-checked SK metatheory.
