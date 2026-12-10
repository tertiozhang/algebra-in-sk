# Recovering exact arithmetic from an interval step

The [previous experiment](root_two.md) used a four-move program to narrow rational bounds on √2. We reuse the very same closed term J = Jump and ask a different question. **Which additive actions on pairs can run before or after J with the same result?** The answer gives a multiplication law, a finite calculation of √2 squared, and a way to generate all the natural solutions of a Pell equation.

## One input forces a whole action

Use pairs of natural numbers, including zero, with coordinatewise addition and equality. E = (1,0) and U = (0,1) are the basis pairs. Neither has to represent a positive fraction. L and R from [rational paths](rational_paths.md) only add natural numbers, so their four-step composite still acts on this larger domain.

```text
J(x,y) = (3x+4y, 2x+3y)
J E    = (3,2)
J U    = (4,3)
```

Choose an additive map F. Additivity forces F(0,0) = (0,0) and F(x,y) = x F(E) + y F(U) by repeated addition. Write F(E) = p = (a,b). Try the commutation law **only at E**.

```text
F(J E) = 3p + 2 F(U)
J(F E) = (3a+4b, 2a+3b) = 3p + (4b,2a)
```

Cancel 3p. Doubling is injective on natural pairs, so F(U) must be (2b,a). Call this D(p). Conversely D(x,y) = (2y,x) satisfies D² = 2I and J = 3I + 2D, where I is the identity and sums of maps are pointwise. Thus F = aI + bD commutes with J on every input. Every choice of p works and determines just one action.

This implication requires additivity. The function that fixes E and J E and returns zero everywhere else passes at E. At J E one order gives zero while the other gives J² E = (17,12). The [cyclic-vector argument in the proof of Theorem 4.2](https://arxiv.org/pdf/1607.05838#page=8) gives related background over fields. Above we checked the necessary divisibility directly over the naturals.

## What the program constructs

The [builder](quadratic_actions.py) observes the two basis images of J. For columns (m,n) and (r,m) with n positive and n dividing r, the same equation gives D(a,b) = ((r/n)b,a). Here 4 divided by 2 gives the coefficient 2. The host computes this coefficient and compiles the resulting action with [bracket abstraction](clock_bit.py). The input J came from a search targeting √2, so the radicand was already implicit in the problem.

```text
Pair := [abh] h a b
O    := Pair 0 0
E    := Pair 1 0
U    := Pair 0 1
D    := [p] p ([ab] Pair (B 2 b) a)
```

```text
Add := [pq] p ([ab] q ([cd] Pair (A a c) (A b d)))
Act := [pz] z ([xy] x (Add p) (y (Add (D p)) O))
```

A adds natural numbers. B composes actions and multiplies iteration counts. Write P ≃ Q for equal observed coordinate pairs, or equal outputs on every pair for actions. No global test of SK equality is used.

```text
Act p (Pair x y) ≃ x copies of p plus y copies of D p
Act p E          ≃ p
Act U            ≃ D
B D D E          ≃ Pair 2 0
B D D E K f x    →* f (f x)
```

The second coordinate is zero. Reading the first with K gives the actual numeral two under the iteration test. The first formula expands to

```text
(a,b) · (x,y) = (ax+2by, bx+ay).
```

Composition of additive maps commuting with J stays in this family. The value of the composite at E is Act p q, so uniqueness gives

```text
B (Act p) (Act q) ≃ Act (Act p q).
```

Thus composition is multiplication under this encoding. It is associative, E acts as identity, and the coordinate formula is symmetric and distributes over addition. The assignment (a,b) ↦ a+b√2 preserves both operations. It is injective since unequal second coordinates in an equality would make √2 rational. This gives the commutative semiring ℕ[√2], the nonnegative-coefficient part of the [quadratic integer ring](https://kconrad.math.uconn.edu/math3240s20/handouts/quadratic-integers.pdf). No subtraction or division is assumed.

## What a fraction forgets

```text
Pair 2 3  →D  Pair 6 2  →D  Pair 4 6

2/3       →    6/2       →    4/6
2 + 3√2   →    6 + 2√2   →    4 + 6√2
```

On strictly positive pairs, scaling both entries scales D's output by the same factor, so D descends to the map x ↦ 2/x on positive rationals. It is an involution there. In coefficient arithmetic D² doubles the number. For example, (4,6) and (2,3) agree only in the fraction reading. The zero second coordinate of E also explains why the earlier positive rational domain cannot be used unchanged.

Pair addition does **not** descend to fractions. Adding (1,2) to (1,1) and (2,2) gives 2/3 and 3/4 despite the two starting fractions being equal. The product does descend on positive pairs, by homogeneity in both arguments. Multiplying coefficients by (3,2) is exactly J. On fractions, this gives the same transformation as appending the path of 7/5 in the earlier path product. The two products differ in general.

## All natural solutions of a² − 2b² = 1

Write N(a,b) = a²−2b². Expanding the product gives N(p·q) = N(p)N(q). Since N(3,2) = 1, iterating J on E produces solutions. For the classical result see [Keith Conrad, Pell’s Equation I, Example 5.4](https://kconrad.math.uconn.edu/math3240s20/handouts/pelleqn1.pdf#page=7).

```text
0 Jump E  ⇒  Pair 1 0        1² − 2 × 0² = 1
1 Jump E  ⇒  Pair 3 2        3² − 2 × 2² = 1
2 Jump E  ⇒  Pair 17 12     17² − 2 × 12² = 1
3 Jump E  ⇒  Pair 99 70     99² − 2 × 70² = 1
```

Conversely b = 0 forces E and b = 1 would require a² = 3. For b ≥ 2,

```text
(4/3)² < 2 < (a/b)² = 2 + 1/b² ≤ (3/2)².
```

The unique inverse step is (3a−4b, 3b−2a). Its first entry is positive and its second is nonnegative and strictly smaller than b because a > b. It preserves N. Repeating therefore reaches E. This proves completeness and uniqueness of the exponent without a bound on b. The inverse is used in the proof. The SK generator only needs addition and iteration.

## Check the evidence

Run `python3 -B research/quadratic_actions.py` from the repository root. Among 625 matrices with entries from 0 to 4, the one-input condition accepts 15, exactly the commuting ones. Independent SK reducers check 16 actions, 81 ordered pairs and 27 triples, with at most 500,000 contractions per observation. A timeout is unknown. The first four powers are replayed in SK. An independent integer-square test checks all 100,001 possible second coordinates up to 100,000 and returns eight solutions, agreeing with the recurrence. Run `node research/check_symbols.js` for the seven selectable factors and their 49 ordered combinations.

We chose the carrier, additivity, commutation law and construction method. The two basis readings determine the missing coefficient. The unrestricted statements follow from the proofs above. This is a reconstruction of known mathematics.

[Try both readings](https://tertiozhang.github.io/algebra-in-sk/#numbers/quadratic-actions) · [Beginner lesson](../book/en/natural-numbers.md#how-the-square-root-of-two-gives-exactly-two)
