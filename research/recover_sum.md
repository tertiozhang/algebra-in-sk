# Recovering addition from one translation

[Change the available answers](https://tertiozhang.github.io/algebra-in-sk/#numbers/recover-sum) · [Reproduce](recover_sum.py) · [Beginner lesson](../book/en/natural-numbers.md#recover-sum)

Keep ordinary multiplication on the nonnegative integers, and let ⊕ be any abelian group law with identity 0 over which multiplication distributes. The only access to this law is a query T(n) = n ⊕ 1. In this setting T is an involution, not the usual successor. We ask about exact algorithms, counting the requested **values of T**, separately from SK contraction counts.

* Four values suffice to verify a proposed sum, and the whole function T uniquely determines ⊕.
* A fixed SK program can find any sum given a total T. The amount of work can depend on the answers.
* Even for 2 ⊕ 3 there is no finite bound on the number of queries that works uniformly over these laws. This holds even if the algorithm can perform arbitrary ordinary computations between queries.

## A verifier with a zero trap

Use the classical formula in [Julia Robinson, *Definability and Decision Problems in Arithmetic*, Theorem 1.1, formula (1)](https://math.umd.edu/~laskow/713/Spring17/juliarobinson.pdf#page=3). The paper also discusses extension to integral domains. For z ≠ 0,

```text
x ⊕ y = z    iff    T(xz) T(yz) = T(z² T(xy)).
```

Expansion and additive cancellation leave (x ⊕ y)z = z². Ordinary multiplication cancels a nonzero z. At z = 0 the test always passes. Instead use x ⊕ y = 0 iff x = y, since [every element cancels itself](prime_addition.md). With x ≠ y, scan positive labels. The unique answer appears after finitely many trials. Cache the value T(xy) conceptually, leaving at most three new questions per trial. SK evaluation can recompute a subterm.

For 2 and 3 only labels coprime to 6 need testing, by the preceding result. Start at 1 and alternate increments of 4 and 2. This skips precisely the multiples of 2 or 3. Testing candidates is different from determining the answer using a bounded number of questions.

<a id="lower-bound"></a>
## Why no uniform query bound exists

Consider the subfamily obtained by giving the ordinary primes all the irreducible polynomial names in F₂[X,Y] exactly once, with 2 named X and 3 named Y. Extend names by multiplication and use polynomial addition, as in the [previous construction](prime_addition.md). The answer is the label of the irreducible X+Y.

Call a nonzero polynomial P **good** here if setting X=Y=t preserves its total degree, meaning that P(t,t) has degree deg P. Both X and Y are good, while X+Y vanishes. Three facts suffice.

1. A product is good exactly when both factors are good. Degrees add before substitution, and degrees after substitution can only decrease. If either substituted factor is zero, so is the product.
2. Adding 1 to a good nonconstant polynomial preserves its highest degree before and after substitution. Treat 0 and 1 separately. T exchanges them.
3. Infinitely many good irreducibles remain after any finite list. For k ≥ 2 use X+Yᵏ. These are monic and linear in X, and t+tᵏ still has degree k.

Answer any finite adaptive sequence of queries as follows. Maintain a finite injective assignment of prime labels to good irreducibles. When a queried positive integer has fresh prime factors, give them fresh good names. Form its polynomial by multiplication, add 1, and factor the result if nonconstant. All factors are good. Give any newly occurring irreducibles unused prime labels, then return the corresponding product. Queries at 0 and 1 have fixed answers. Retain all assignments.

After any finite transcript the label for X+Y is still free. Pick either of two unused primes for it and extend the remaining countably infinite lists bijectively. Both models reproduce the transcript and their answers to 2 ⊕ 3 differ. Their tables can even be made computable by matching the remaining names in a computable enumeration. A purported deterministic algorithm with a uniform bound would have to give one answer for both. If it never asks its next question and never returns, any completion already contradicts termination.

This argument provides different completions for each finite transcript along the constructed path. It does **not** produce one fixed model on which every finite observation fails. A positive witness in a fixed model can be verified with four queries. Nor must the union of the partial assignments along an infinite adversarial path be a full naming.

There is also an expression-level obstruction. Starting with X,Y,0,1, any finite expression using only multiplication and T stays good or zero. It cannot give X+Y even in this specific polynomial example. The black-box argument covers ordinary computations, new labels and adaptive branching in addition to such expressions. It does not apply when the entire representation is disclosed.

## Replay two finite transcripts

Let P=X+Y, R=P+1, U=XY+1. Model A names 5 by P and 7 by R. Model B swaps those two names. Both use 2=X, 3=Y and the following shared assignments.

```text
11 ↦ X+1      13 ↦ Y+1      17 ↦ U
19 ↦ XP+1     23 ↦ YP+1     29 ↦ XR+1     31 ↦ YR+1
37 ↦ R²U+1    41 ↦ X²+X+1
```

The [degree enumeration](prime_addition.py) checks that all named polynomials are distinct irreducibles. It covers all 32,768 polynomials of total degree at most four. Each reducible polynomial in that range occurs as a product of smaller positive degrees, since total degrees add. Thus these partial assignments extend to complete models. These concrete models use P and R explicitly and are separate from the adversarial construction.

Both return 1, 0, 11, 13, 121, 7, 17, 5, 451, 169 on 0 through 9. The following table uses a few more answers. The right side always asks for T(17z²).

| z | Model A | Model B |
|---|---|---|
| 1 | 11 × 13 ≠ 6 | 11 × 13 ≠ 6 |
| 5 | 19 × 23 = 437 | 29 × 31 ≠ 37 |
| 7 | already finished | 19 × 23 = 437 |

## The SK search

All labels are ordinary [Church numerals](natural_numbers.py). B multiplies labels. A is **ordinary addition of counters** for advancing to the next trial. It has no access to the hidden operation ⊕. Equal uses the [existing comparison](strong_divisibility.py). Brackets compile by [abstraction](clock_bit.py).

```text
Found := [a h v] h a
Miss  := K (K (K I))
Entry := [i j r x h] Equal x i (h j) (r x h)
Test  := [t x y w z r]
           t (B x z) ([a] t (B y z) ([b]
             t (B (B z z) w) ([c] Equal (B a b) c (Found z) r)))
Loop  := [g t x y w z i j]
           Test t x y w z (g g t x y w (A z i) j i)
Seek  := [t x y i j]
           Equal x y (Found 0)
             (t (B x y) ([w] Loop Loop t x y w 1 i j))
Sum   := [t x y] Seek t x y 1 1
Pair  := [t] Seek t 2 3 4 2
```

The interface t x h passes the value T(x) to h when known. Entry builds a finite lookup by placing i ↦ j before the rest r. Miss returns the second selector, so `Miss x h yes no` selects no. Found passes the result to yes. A missing entry means the current search cannot continue with those answers. Other deductions from a partial table may still be possible. Exhausting a reduction budget is yet another outcome.

The formulas, proof and models were designed by hand. The host checks the assignments and builds the lookup rows. The closed SK solver receives no polynomial names or binary addition table. It selects candidates, queries values, compares products and continues on failure. The browser independently displays the finite arithmetic alongside the SK result.

Run `python3 -B research/recover_sum.py`. Under both reducers Pair returns 5 and 7 with the full demonstration rows and reports missing information on the common prefix. Removing each of 20 rows in turn identifies 7 and 10 distinct required inputs for this implementation. These counts are not optimality claims. Tests also cover equal arguments with an empty table, unequal arguments with a missing entry, ordinary label zero as an input, and a nonzero pair summing to 1. The lower-bound proof is a mathematical argument, with no claim of priority.
