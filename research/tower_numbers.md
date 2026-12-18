# Same zero, same predecessor, different arithmetic

[Reproduce](tower_numbers.py) · [Two-sided versus one-sided inverses](action_monoids.md) · [The equations that led here](identity_words.md)

Fix ordinary SK reduction, with no η rule, no access to the syntax of an argument and no oracle for its normal form. A representation uses the displayed closed terms. To realize an operation, a **single finite SK term** applied to every tuple of input numerals must be convertible to the numeral for the required answer. We allow reductions anywhere. We use normal order to prove a limitation that applies to all strategies, by confluence and [normalization of leftmost-outermost SK reduction](https://ir.cwi.nl/pub/5468/5468D.pdf#page=23).

```text
Z = I = S K K
P = S I (K I)                  P n   →* n I
C = S (K (S I)) K              C x f →* f x

T₀ = Z      Tₙ₊₁ = K Tₙ
R₀ = Z      Rₙ₊₁ = C Rₙ
```

Both use `P Z →* Z`, `P (K x) →* x` and `P (C x) →* x`, including the two open equations. The same P acts as saturated predecessor on both systems. K takes one letter and C seven. Each system has infinitely many distinct numerals. The T terms are distinct normal forms. A fold below distinguishes the R terms.

**Prior result.** The lambda translation of T is exactly the example in [Karim Nour, *A conjecture on numeral systems*, Theorem 2](https://arxiv.org/pdf/0905.0755#page=4), attributed there to Exercise 6.8.21 of Barendregt. It uses the same successor and predecessor and proves the absence of a zero test by a head argument. We recovered that example in SK and then worked out the decision-tree characterization below, its converse compiler and the comparison to R. No priority claim is made for the classification.

## What can be computed on T?

**Unary classification.** Exactly the constants and functions of this form are realizable. Choose integers k,r ≥ 0, choose the first k values arbitrarily subject to each being at least r, then use

```text
f(n) = r + n − k    for all n ≥ k.
```

In particular every bounded numerical result is constant. Doubling and parity are impossible. No general conversion to R exists. Nevertheless any finite list of initial values can be fitted exactly by taking r = 0.

**Several arguments.** A complete description for every finite arity is a finite decision tree.

* A leaf returns a constant natural number.
* A node picks one remaining input n, a threshold k and a number r of outer K layers. At n ≥ k it must immediately return r + n − k, independently of the other inputs.
* For each n < k there is a separate subtree using the remaining inputs. Add r to that subtree's result.

A decision path never needs to ask the same input twice. This description characterizes **existence** of a program. It does not decide totality of an arbitrary supplied term.

### Necessity

Start the purported total program on fresh variables instead of numerals. Perform head reduction. Steps before the first demand for a variable remain valid after every substitution. They cannot continue forever, since normal order must finish on each numerical tuple.

Count the outer layers as follows. A rigid K with one argument is one forced layer. Continue with its argument. A rigid S with two arguments can only represent I at this level, by the promised numerical output. Hence the answer is constant if this happens before asking any input. No other rigid primitive shape is compatible with a numeral. Infinitely many forced K layers are impossible, as even the all-zero input has a finite answer.

Otherwise the program has reached, under r layers, a free input applied to k arguments, say `x a₁ … aₖ`. These arguments may mention every input, duplicate x or diverge. For x = Tₙ with n ≥ k, each K discards one argument. What remains is exactly Tₙ₋ₖ. All dependence on the other inputs has disappeared. For each smaller n substitute that concrete numeral into this inner expression. The outer K layers cannot be removed. The inner expression must be total on the remaining inputs and produce the residual numeral. Induction on the number of inputs proves the claim.

### Sufficiency

Write `K^j u` for j nested wrappers, starting at u. To implement a node, let H₀,…,Hₖ₋₁ be the subprogram expressions on the remaining arguments. Return

```text
K^r (x (K^(k−1) H₀) (K^(k−2) H₁) … (K^0 Hₖ₋₁)).
```

At input n < k, the first n arguments disappear, I selects the next one, and its wrappers discard all remaining arguments. At n ≥ k the previously derived formula applies. The notation also covers k = 0. Abstract all inputs to obtain a closed SK term.

### Consequences

* Addition on T cannot be realized. Whichever argument is first requested, sufficiently large values of it would erase all dependence on the other. The same obstruction applies to multiplication, minimum and maximum. Fixing a single addend in advance is possible.
* Even a zero test with arbitrary free result tags t and f is impossible. Before inspecting a numerical input a fixed free tag would give a constant choice. Once the input is demanded with k arguments, a numeral taller than k leaves a K wrapper, never either tag. Equivalently, instantiate the two tags with T₀ and T₁ to contradict the bounded unary classification.
* Each **particular pair** of tower heights can be distinguished. Given n < m use a node with m+1 branches returning a first tag except at m where it returns the other. No behavior on the larger heights is required of this test. Pairwise distinction is strictly weaker than one uniform zero test.
* Every finite rectangular addition sample extends to a total SK program on T. Use a node with one branch per row, then one per column, r = 0 throughout. For the 16 by 16 example all 256 sums agree. The 7,529-leaf program returns T₀ at (16,0). Increasing the rectangle moves the failure. No finite set of positive input/output examples can rule out this kind of fit.

## Arithmetic on R

Use bracket abstraction, as in [the compiler](clock_bit.py). All names below expand to closed SK terms.

```text
Test n t f = n (K I) (K f) t
Step u n f a = Test n a (f (u u (P n) f a))
Fold = Step Step
Add n m = Fold n C m
```

Check `Test I t f →* t` and `Test (C x) t f →* f`. In the first case the unused argument, which can contain the recursive call, is discarded. In the second case P recovers x. Thus `Fold Rₙ f a = fⁿ(a)` by induction for arbitrary f and a. This gives addition and the one-way conversion `Fold Rₙ K I = Tₙ`. A conversion back would give a zero test on T by composition with Test. This impossibility concerns a uniform term over these inputs, without a supplied bound or auxiliary size information.

## Scope and checks

The constructors are human choices motivated by the same one-sided identity. The classification is a mathematical proof about SK terms. The script checks 484 compiled unary programs on 4,608 inputs, their open tails, 136 pairs of distinct towers, five finite addition grids including out-of-range inputs, and R addition through 12 in both arguments. In the displayed implementation R addition has 157 leaves and `3 + 4` takes 328 primitive contractions to normal form.

```sh
python3 -B research/tower_numbers.py
```

The two structures with zero, predecessor and successor are isomorphic. Relative to the same ambient language of SK application, their possible numerical extensions differ. Changing the encoding, the equality criterion or the interface changes the question.
