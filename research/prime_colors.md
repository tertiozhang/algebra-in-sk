# One independent bit per prime stops working at 1089

[Try to beat the limit](https://tertiozhang.github.io/algebra-in-sk/#numbers/prime-colors) · [Program](prime_colors.py) · [Lesson](../book/en/natural-numbers.md#prime-colors)

## Question

Pool the factors of two neighbors. At each prime p let an arbitrary binary function $b_p$ see **only** its exponent $v_p(n(n+1))$. Keep the labeled outputs, with no indication of which neighbor contributed a factor. Can a decoder tell whether **n** is prime?

Fix the functions before receiving n. They need not be uniform, periodic, computable, or the states of an online counter. The decoder can use all outputs together. Flipping a whole column leaves every equality unchanged, so absent primes can be taken to report zero. No input length, tower or extra hint accompanies the word.

* For $1\le n\le 1088$, yes. Report 1 for every positive exponent except for counts 3, 4 and 5 at prime 2 and counts 2 and 5 at prime 3. Group the 1088 resulting words. No word occurs in both classes. This finite verification gives a decoder by lookup.
* At 1089, every rule loses. This still holds on removing 1. On $2\le n\le1089$, **twelve** prime/composite comparisons are necessary and sufficient to refute all rules by collisions.

For the displayed rule 109 and 1089 both report exactly 2, 5, 11 and 109. Turning on the light for $3^2$ separates them but makes 5 and 9 agree. This example alone would not rule out changing other lights too.

## A contradiction one can check by hand

Write A, B, C, D for columns 2, 3, 5, 11. Subscripts are exponents, including zero. Normalize $B_0=C_0=D_0=0$. Since all products are even, use $A_1$ as the reference for A. Each row must have at least one **unequal** pair on the right. All omitted coordinates agree exactly, including primes larger than 11.

| Prime | Composite | Pairs of bits that can distinguish them |
|---:|---:|---|
| 5 | 9 | B₁ B₂ |
| 3 | 4 | B₀ B₁ or C₀ C₁ |
| 5 | 4 | A₁ A₂ or B₀ B₁ |
| 19 | 75 | B₀ B₁ or C₁ C₂ |
| 2 | 24 | A₁ A₃ or C₀ C₂ |
| 3 | 24 | A₂ A₃ or C₀ C₂ |
| 109 | 1089 | B₀ B₂ or D₁ D₂ |
| 37 | 703 | A₁ A₆ or D₀ D₁ |
| 17 | 1088 | A₁ A₆ or D₀ D₂ |
| 7 | 63 | A₃ A₆ or B₀ B₂ |
| 13 | 90 | B₀ B₂ or C₀ C₁ |
| 5 | 24 | A₁ A₃ or C₁ C₂ |

The first row gives $B_1\ne B_2$. Exactly one of them is zero.

1. If $B_1=0$, the next three rows force $C_1=1$, $A_1\ne A_2$, and $C_2=0$. Comparing 2 and 3 separately with 24 forces $A_3$ to differ from **both** possible bits.
2. If $B_2=0$, comparing 109 with 1089 forces $D_1\ne D_2$. Hence one D bit is zero and the next two comparisons force $A_1\ne A_6$. Now 7 against 63 implies $A_3\ne A_6$, hence $A_3=A_1$. Comparing 13 with 90 forces $C_1=1$. Comparing 2 with 24 forces $C_2=1$. The last row fails.

This is a proof on all functions. The number 1089 arose by searching for the first inconsistent prefix. The lower side of the threshold only needs the explicit rule and a finite check.

## How the search got down to twelve

For each prime/nonprime pair the constraint is a disjunction of bit differences. In exploratory searches we propagated single remaining differences, branched on unresolved bits and removed redundant constraints. This suggested a small set of exponents. The reproducible search fixes nine contrasts, relative to the reference of the same column.

```text
A₂ A₃ A₆    B₁ B₂    C₁ C₂    D₁ D₂
```

Group records by the exact exponents outside this list and the references. Within each group, encode all 512 assignments in parallel as a bit mask. A pair covers an assignment when it collides. Drop masks contained in others. Branch on an uncovered assignment with few available pairs and memoize remaining obligations. This restricted search finds twelve pairs. Restricting the search alone could not prove optimality.

**Independent lower certificate.** The sixteen integers in `WITNESSES` specify sixteen legal encoders. Bit i, counting from the least significant bit at zero, specifies the response at `SLOTS[i]`. Every other positive count reports 1. The program groups all 1088 inputs from 2 through 1089 by each encoder's output and joins opposite classes in each group. Only 58 different pairs catch any witness. If a pair catches the subset X, it leaves the other witnesses to be caught by further comparisons. For a remaining set R choose any member r and compute

```text
cost(∅) = 0
cost(R) = 1 + min { cost(R minus X) : r belongs to X }.
```

The result on all sixteen witnesses is 12. This proves the lower bound even for comparisons consulting arbitrary primes and counts. The witness list was found by restricting the search to 21 adjustable bits, choosing difficult rules and deleting dispensable ones. Any valid list proving the lower bound suffices. The check does not rely on replaying this exploratory choice. The bound counts a fixed list of comparisons within the stated interval, not inputs, bits, or proof length.

## An adaptive SK counterexample

A second search minimizes the worst number of single contrast questions for the selected twelve pairs. Stop when some pair covers every remaining assignment. Otherwise split on each as-yet varying bit and minimize one plus the worse child cost. The optimal worst depth is five for this interface. The chosen tree has fourteen leaves. Let `qᵢ` select field i from nine fields, and `rⱼ` select witness j from twelve.

```text
True = K                 False = K (S K K)
Read bits = [q] q b₁ … b₉
Leaf j = K rⱼ
Branch i L R = [h] h qᵢ (L h) (R h)
```

The compiled selector has 578 S/K leaves, excluding the input reader and output labels. All 512 settings were replayed with the two reducers. The browser also runs the SK selector before separately multiplying out the chosen pair's records. Factorization of the small inputs, constraint discovery, minimization and checking are host computations. No speedup for testing a supplied integer is claimed. This is about what survives a particular loss of information. We make no claim of priority.

```sh
python3 -B research/prime_colors.py
```
