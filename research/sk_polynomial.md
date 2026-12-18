# A closed SK program for formal polynomial equality

[Implementation](sk_polynomial.py) · [Use in a proof about primes](prime_rigidity.md)

Does $(x+y)(x-y)=x^2-y^2$ hold? Giving x and y values tests instances. Here the inputs describe the two **formal expressions**. The comparison runs inside SK and has no argument for a numerical value of x or y. It works in the commutative polynomial ring over the integers. In particular $x^2=x$ is rejected even though it agrees at both 0 and 1. Equality here implies equality after any substitution in a commutative ring with identity. The converse at a particular ring need not hold.

## Data and rules

The small front end accepts ASCII names, 0, 1, parentheses and the infix operations `+`, `-` and `*`. It parses syntax without evaluating or expanding it. Distinct names on the two sides receive distinct positions in one common alphabet. Thus the input name `s` is separate from `S` and neither names the built-in combinator. The size of this alphabet sets the arity of the generated comparison program. The arithmetic below uses only SK application.

**One monomial.** Ask a monomial for the exponent at a coordinate. Let $q_i$ select position i. A coordinate $e_j$ feeds a selector a row of Church numerals with 1 at j and 0 elsewhere. The variable at i is represented by the monomial $[e]\,e\,q_i$. The empty product is $K\,0$. For multiplication add exponents pointwise with [Church addition](natural_numbers.py).

```text
Join = [u v e] Plus (u e) (v e)
Same u v = And over j of Equal (u eⱼ) (v eⱼ)
```

The finite conjunction expands at construction time. Each actual exponent comparison runs with the existing [number comparison](number_choice.py). In this representation multiplying by x and then y gives the same answers as multiplying by y and then x. No sorting of variable names inside a monomial is needed.

**One polynomial.** A polynomial is a fold over occurrences of signed monomials. It takes one handler for positive occurrences, one for negative occurrences and a final value.

```text
Empty = [p n z] z
Single = [m p n z] p m z
Add = [a b p n z] a p n (b p n z)
Neg = [a p n] a n p
Row p n b u = b ([v] p (Join u v)) ([v] n (Join u v))
Mul = [a b p n] a (Row p n b) (Row n p b)
```

Negation exchanges the handlers. Each product runs a whole row of the second polynomial for one occurrence of the first. A negative first occurrence exchanges the signs in its row. By structural induction the formal coefficient of any monomial is its number of positive occurrences minus its number of negative ones.

**Testing for zero.** Let True be K and False be K I. For a specific u, count equal monomials of each sign. The code uses Next and I as increment and leave unchanged.

```text
Hit u = [v] Same u v Next I
Skip = K I
Pos p u = p (Hit u) Skip 0
NegCount p u = p Skip (Hit u) 0
Test p = [u z] Equal (Pos p u) (NegCount p u) z False
ZeroTest = [p] p (Test p) (Test p) True
```

Apply ZeroTest to the left side minus the right side. Every occurring monomial is checked, and an absent monomial has coefficient zero automatically. The empty fold returns True. This proves correctness on the generated finite expressions using the laws of the existing Church comparison. Rechecking duplicates costs time, but requires no host-maintained dictionary of coefficients. Distribution can expand a short expression into a very long list. The step budget can give an explicit unknown, never evidence of inequality.

## Replaying a large proof one occurrence at a time

In the [elimination experiment](prime_elimination.md) a single reduction ran out of native workspace. The alternative `check_rows` preserves the same signed expansion, including repetitions. Both sign handlers are now `[u z i] i (Balanced u yes no) z` where `Balanced` compares the same two counts as before. The end of the fold is `K end`. With zero `K` and successor `[i a b] b i`, index zero reads the first comparison and the successor of i reads position i in the tail. By induction a list of length n gives n Boolean reports followed by `end`.

The host asks for successive positions and releases the reduction workspace after each call. The labels `yes`, `no` and `end` are distinct free observation symbols. The SK program computes all comparisons and decides when the list ends. Only reaching the end after all positive answers establishes equality. A negative row suffices for rejection. An exhausted budget or workspace remains unknown. The unsplit zero tester is closed without the final two observation labels.

## Checks

`python3 -B research/sk_polynomial.py --full` compares all 2,704 ordered pairs of the 52 expressions consisting of a single atom from 0, 1, x, y or one binary combination of two such atoms. There are 296 identities, at a total cost of 2,424,689 contractions. The independent oracle uses the grid $\{-1,0,1\}^2$. This is sufficient **for this test family** because each individual degree is at most two, by applying univariate interpolation twice. The main algorithm uses no such grid. Other checks include distinct spellings, distributivity, repeated terms, signed products, unsupported syntax and insufficient fuel.

The zero tester for 1 to 6 names has 892, 1,480, 2,164, 2,944, 3,820 and 4,792 S/K leaves before the input is supplied. These are implementation costs. No minimality claim is made. The program's correctness argument here is external. Its result can justify a rewrite in a separate typed derivation, as described in the [prime application](prime_rigidity.md).

A larger independent test, `python3 -B research/sk_polynomial.py --cubic`, uses **all** ordered expression trees with one through three atoms from the same four choices. There are $4+3\cdot4^2+2\cdot3^2\cdot4^3=1204$ trees. On this family the four distinct integers −1, 0, 1 and 2 in each coordinate suffice by the same interpolation argument for degree at most three. The 1,449,616 ordered comparisons gave 101,576 positive answers and 99 distinct polynomial values, with no disagreement. SK used 1,998,197,256 contractions in total on the large test. Only the external test uses the grid.
