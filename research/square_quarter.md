# Counting a quartering solver, one SK reduction at a time

[Try the predictions](https://tertiozhang.github.io/algebra-in-sk/#numbers/quarters) · [Textbook](../book/en/natural-numbers.md#two-halvings-in-one-step) · [Code and local checks](square_quarter.py) · [中文推导](../研究日志.md#L3349)

For x² + y² = n we identify solutions up to signs and exchange, taking 0 ≤ x ≤ y. Our [original program](diophantine_squares.md) returns the smallest x (Direct) or the closest pair (Gap), or reports a miss. The [halving transformation](square_descent.md) reversed the order of the solutions. Applying its lift twice gives (2x,2y). Can we keep the goal, dispense with subtraction and let the program decide how far to go?

**Result.** A fixed 542-leaf SK operator does this for every natural target. On n = 4ᵏ, k ≥ 1, the two exact costs, including reading the answer, are

```text
Direct   40n +  50·2ᵏ + k² + 141k +  554
Gap      40n + 146·2ᵏ + k² + 141k + 1404
```

Both are Θ(n). Both original searches require Ω(n√n) contractions on this family. The ratio therefore grows without bound. These statements concern **the value n**, the given unary inputs and fixed programs, and leftmost outermost SK tree reduction without sharing. They say nothing about optimal algorithms for binary inputs or elapsed time.

## The program

A square leaves remainder 0 or 1 on division by four. If a sum of two squares is divisible by four, both numbers are even. Dividing them by two gives a bijection onto the solutions for n/4. Doubling both coordinates restores the answer and preserves their order and the order of their gaps. Empty solution sets correspond as well.

Use the earlier [bracket compiler and arithmetic](diophantine_squares.md). The two named subexpressions Again and Fallback below are inlined inside Body, so r, j and n are bound there. The program receives a solver j and the original numeral, with no exponent or depth argument.

```text
Twice = [xy] Hit (B 2 x) (B 2 y)
Turn  = [tabcd] t b c d (B a N)
Start = [abcd] a 0
Again = [q] r r j q Twice Miss
Fallback = K (j n)
Body = [rjn] n (K (n Turn Start Again Fallback Fallback Fallback)) (Hit 0 0)
Quarter = Body Body
```

Each turn rotates four continuations. A complete turn around the cycle increments the quotient. By induction, `n Turn Start a b c d` passes the quotient to the continuation indexed by the remainder, counting from zero. For positive multiples of four, Again recurses with the smaller target. Other positive inputs go to j unchanged. Zero must stop separately because 0/4 is still zero. The outer test uses the fact that applying the constant function K t a positive number of times gives t. This proves correctness for every n, assuming the original solver's contract. A successful search returns the same first pair. A miss stays a miss.

## Counting the descent

One step contracts one S or K redex. Write `[X]₁` here only for a delayed constant `K X junk`. It takes one head step to expose X, regardless of how large the discarded expression is. The initial positive input is `Nⁿ⁻¹ I`. The quotient delivered to the next call has a different shape, with one pending K at **every** constructor, including zero. Write W(0) = [0]₁ and W(q+1) = [N]₁ W(q). Discarded subtrees may differ.

The following local counts come from open terms. The function `local_rules` checks the residual terms and counts directly. No polynomial fit is involved.

1. `Body r j n` reaches n with two branches in 16 steps. Exposing one outer successor takes 5 steps on the original inputs here, 6 on W. The positive branch reaches n again in 43 more steps, now applied to a delayed Turn, a delayed Start and four continuations.
2. Each successor costs 5, plus 1 for Turn's delay, plus 20 for its rotation. The last I of an original numeral takes 2 in place of 5. For W each successor costs one more and the terminal delayed zero costs 4. Start costs 1 + 12 and supplies a delayed zero.
3. After the rotation, each complete group of four leaves one suspended continuation. If h was the first continuation before rotation, forcing the new continuation on z reaches `h ([N]₁ z)` in 15 steps. Chaining q of these therefore delivers exactly W(q). The successful division branch takes 26 more steps to reach `r (I r) j W(q)` with two handlers still pending. Each handler has three pending K steps. The fallback takes 4 steps to reach j with the current input.
4. Each division puts one extra I around the next self argument. For k divisions the head pays 0, 2, …, 2(k−1) steps for these delays, in total k(k−1). No such delay is forced by the final fallback.

Thus an original 4q takes 16 + 5 + 43 + 26·4q − 3 + 13 + 15q + 26 = 100 + 119q steps to the next recursive head. A later W(4q) takes 16 + 6 + 43 + 27·4q + 4 + 13 + 15q + 26 = 108 + 123q. The last W(1) takes 16 + 6 + 43 + 27 + 4 + 13 + 4 = 113 steps to j. Summing gives

```text
C(k) = 100 + 119·4^(k−1) + Σ_{i=0}^{k−2} (108 + 123·4^i) + 113 + k(k−1)
     = 40·4^k + k² + 107k + 64.
```

## Counting the return

At W(1) both searches return (0,1). To reproduce the constants, give the solver two fresh handler names and stop at the first. Read each returned coordinate separately on fresh variables. The first column below counts steps before the handler. The next two are the costs of the two numeral readings.

| Solver | Handler | Left | Right |
|---|---:|---:|---:|
| Direct | 496 | 6 | 17 |
| Gap | 1,346 | 44 | 75 |

Each pending successful handler takes 3 + 31 = 34 steps to pass the two doubled terms on. On fresh action and seed arguments f and z, `B 2 x f z` reaches `x f (I (x f) z)` in 9 steps. The inner I costs 2 when the seed is reached. The left coordinate has one further delayed K and the right has three. Each old coordinate is therefore read twice. If the two reading costs sum to s, the new sum is 2s + 12 + 14. By induction after k doublings it is (s + 26)·2ᵏ − 26.

Finally `Read` exposes the pair marker in 9 steps and the two numeral heads in 4 and 5. Each seed costs one delayed K, and each action costs one delayed K per use. The numbers are 0 and 2ᵏ, so this adds 20 + 2ᵏ. Combining these terms with C(k) yields the two formulas above.

## Why the original search eventually loses

Put m = 2ᵏ. Both original searches try (0,v) for v from 1 through m/2 before reaching n. Their scores are v² and 2v². Both are at most n/2 throughout this interval. In the [actual comparator](number_choice.py), each score unit forces a turn on each side before the next pair of tails can be compared. Each turn `T u v` uses five head contractions to reach `v (K u v)`. Thus even ignoring numeral construction and every subsequent candidate, the cost is at least 10 times the sum of v² over that interval, which is Ω(m³). Repeated visits get no credit for shared work. The proof uses this specific comparison and search order.

## Keeping a nontrivial choice of solutions

The same growth separation holds along **any fixed positive c times 4ᵏ** with c indivisible by four. The constant c can have several solutions or none. The starting step and all recursive steps through multiples of four are unchanged. The final W(c) costs 86 + 27c + 15⌊c/4⌋ to reach j. Its selected nonzero remainder still forces one suspended continuation per complete group. Thus control costs

```text
40n + k² + 107k + 78 − 14c + 15⌊c/4⌋.
```

For a hit let h and s be the handler cost and sum of the two reading costs at W(c), and x,y the returned numbers. Add h + 34k + (s + 26 + x + y)·2ᵏ − 6. A miss has a fixed cost at W(c) followed by k constant-cost miss branches. All these base costs depend only on c and the goal. The discarded subtrees in W(c) never need evaluation. The lower bound on the old searches works with v up to ⌊√n/2⌋. This proves the growth claim along each such family separately, with no uniform bound on the cost of solving arbitrary c.

For c = 50 the two base pairs are (1,7) and (5,5). Their (h,s) values are (14739, 257) and (5453, 116). In the following formulas n = 50·4ᵏ and k ≥ 1.

```text
Direct   40n + 291·2ᵏ + k² + 141k + 14291
Gap      40n + 152·2ᵏ + k² + 141k +  5005
```

One consequence is easy to miss. At c = 50, Direct spends 139·2ᵏ + 9,286 more steps than Gap. At c = 1 the direction reverses and Gap spends 96·2ᵏ + 850 more. In each family the absolute difference grows without bound, yet the cost ratio tends to one because the common 40n term grows faster.

For n = 200, 800 and 3,200 the counts are respectively 23,015, 47,741 and 145,051 for Direct, and 13,451, 37,899 and 134,653 for Gap. Reproduce the constants and the six runs in Python from the `research/` directory.

```python
from square_quarter import *

w = app(K, ZERO, "z")
for _ in range(50):
    w = app(K, NEXT, "z", w)
for d, h, s, x, y in [(XY, 14739, 257, 1, 7), (GAP, 5453, 116, 5, 5)]:
    a, b = arguments(prefix(app(SEARCH, d, w, "c", "m"), h), "c", 2)
    def read(t, n):
        result = "z"
        for _ in range(n):
            result = "f", result
        return replay(app(t, "f", "z"), result)
    assert read(a, x) + read(b, y) == s
    for k in range(1, 4):
        n = 50 * 4**k
        cost = 40*n + k*k + 141*k + h - 448 + (s+26+x+y) * 2**k
        assert quarter(n, d) == ((x * 2**k, y * 2**k), cost)
```

## Checks and limits

| n | Direct · two halvings per quarter | Direct · Quarter | Gap · two halvings per quarter | Gap · Quarter |
|---:|---:|---:|---:|---:|
| 4 | 1,055 | 956 | 2,293 | 1,998 |
| 16 | 2,431 | 1,680 | 4,825 | 2,914 |
| 64 | 7,325 | 3,946 | 14,331 | 5,564 |
| 256 | 26,683 | 12,174 | 52,125 | 14,560 |

The halving comparator receives depth 2k. The asymptotic lower bound above applies to the **original untransformed searches**. A single change can still cost more. At 50, Direct takes 14,706 steps and Quarter takes 16,264 because the divisibility test falls through.

Run `python3 -B research/square_quarter.py`. Two ordinary tree reducers check the branch and quotient for 0 through 24, compare both goals with an arithmetic oracle for 29 targets, and check the full formulas at k = 1 through 6, including 4,096. The guard is 250,000 contractions, with exhaustion classified as unknown. The replay harness caps the unary input at 4,096 and temporarily adjusts Python's recursion limit to copy the input. The proof has no such bound. Run `node research/check_symbols.js` to verify all twelve browser reductions. The choice of four, the program and the analysis are manual. No claim of a new number-theoretic identity is needed.
