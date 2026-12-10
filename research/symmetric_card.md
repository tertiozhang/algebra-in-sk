# Which extra polynomial lets us avoid subtraction?

[Beginner's calculation](../book/en/natural-numbers.md#what-should-we-save-besides-the-sum-and-product) · [Run the SK terms](https://tertiozhang.github.io/algebra-in-sk/#numbers/symmetric-card) · [Source](symmetric_card.py)

Let x,y range independently over the natural numbers, including zero. Keep u = x+y and p = xy. For each requested polynomial we may build a finite expression from the stored numbers and natural constants using only addition and multiplication. Reusing a subexpression is allowed. There are no tests, division or implicit subtractions. Equality means agreement on the entire grid, which implies polynomial identity by fixing one variable at a time.

**Theorem.** Among symmetric polynomials Q in x,y with integer coefficients and nonnegative values on this grid, the following three conditions are equivalent.

1. From u,p,Q we can compute every symmetric polynomial with **nonnegative integer coefficients** in x,y.
2. We can compute the three power sums F₂, F₃, F₄, where Fₙ = xⁿ + yⁿ.
3. Q is the squared gap d = (x−y)².

The distinction between coefficients and values matters. No finite collection of symmetric polynomials with nonnegative coefficients suffices, even if we choose them freely. Yet d, with its coefficient −2 on xy, always has a natural value. It is determined by u and p. What changes is the set of calculations the allowed operations can perform.

## Why saving more power sums never finishes the job

The pairs (0,4) and (2,2) have the same sum. The product increases from 0 to 4 while F₂ falls from 16 to 8. Every expression in u,p built with the allowed operations is nondecreasing in p.

More generally, any symmetric polynomial with natural coefficients is a sum of copies of pᵃ and pᵃ Fₖ for k ≥ 1. Collect the diagonal monomials and pair each off-diagonal monomial with its transpose. Each Fₖ is indispensable if every generator must itself have natural coefficients. Expand an expression into a sum of products of generators, ignoring zero products. The only nonempty symmetric subset of the two monomials of Fₖ contains both. Both coefficients are 1, so exactly one product survives. All its factors are homogeneous, since minimum and maximum degrees add and the total has only one degree. Two positive-degree factors would each need a pure x power to produce xᵏ. Symmetry supplies pure y powers too, forcing a mixed monomial in the product. Thus one generator must be Fₖ itself. Likewise, a product giving p can have only monomial factors, and symmetry forces each to be a power of p. This proves the infinite generating family is irredundant and required.

## Sufficiency and a reusable SK operation

Use 0⁰ = 1. Set H₋₁ = 0 and Hₙ = xⁿ + xⁿ⁻¹y + … + yⁿ for n ≥ 0, counting H₀ = 1 once. Multiplication by x−y telescopes to xⁿ⁺¹−yⁿ⁺¹. Consequently

```text
Fₙ₊₂ = p Fₙ + d Hₙ
Hₙ₊₁ = Fₙ₊₁ + p Hₙ₋₁
```

For the first identity expand (x−y)(xⁿ⁺¹−yⁿ⁺¹). For the second remove the two endpoints. Neither calculation divides by the gap, so equal inputs work. The generating family above now gives condition 1. Conversely condition 1 includes the three tests of condition 2.

At step n the four registers are (Fₙ,Hₙ₋₁,Fₙ₊₁,Hₙ). Start at (2,0,u,1). The update takes (a,b,c,e) to (c,e,pa+de,c+pb). Raising both hidden numbers to power n gives another triple of exactly the same kind.

```text
Rₙ(u,p,d) = (Fₙ, pⁿ, d Hₙ₋₁²)
Rₘ(Rₙ(u,p,d)) = Rₘₙ(u,p,d)
```

The third field follows by squaring the telescoping identity, with zero for n = 0. Composition follows on valid triples by raising the underlying pair twice. The [SK implementation](symmetric_card.py) uses a Church numeral for iteration. For each fixed n this unrolls to additions and multiplications. The optional preparation d = u² − 4p uses truncated subtraction once, exact for valid inputs. The output is a numeral by its action on a step and seed, not by its printed syntax. These are identities about values, without a claim about reduction time.

## Necessity, including nonhomogeneous choices

Suppose the three tests pass. A constant or linear Q would have the form bu+e with b,e ≥ 0 and fail the monotonicity test. A Q of degree greater than two cannot occur in an expression for F₂. Indeed the top homogeneous part of Q is nonnegative on every positive integer ray by scaling, and positive on some such ray since it is nonzero. Along that ray every nonzero product of u,p,Q grows with its weighted degree. Higher powers cannot cancel in a sum of these products. This argument also justifies retaining only the top parts in the following comparisons.

So Q has degree two. In an expression for F₂ it can only appear as a positive integer multiple of Q, alongside natural multiples of u², p, u and 1. On the axis y = 0 the quadratic coefficient of Q is a nonnegative integer. If u² occurs, its coefficient already uses the entire x² allowance and contributes 4t² at x=y=t, whereas F₂ gives only 2t². Thus u² is absent, and both the multiplier of Q and its x² coefficient must be 1. The constant term vanishes by evaluating at the origin. Hence

```text
F₂ = Q + k p + l u          (k,l natural)
Q  = d + c p − l u          (c = 2−k)
```

The diagonal forces c ≥ 0, so c is 0, 1 or 2. Write q = d + c p for the leading part. To compare coefficients in d and p one may set y = 1 and let x run through positive integers. The ratios d/p take infinitely many values, enough for homogeneous identities. For odd degree cancel the common u first.

* F₃ = u(d+p). Its only degree-three building blocks are u³ = u(d+4p), up and uq. The coefficient of ud is 1. This excludes u³ and forces one uq, so c ≤ 1.
* If c = 1, then u² = q+3p. Every degree-four product of u,p,q expands with nonnegative coefficients in q,p. But F₄ = d²+4dp+2p² = q²+2qp−p². This excludes c = 1.
* If c = 0, then Q(t,t) = −2lt forces l = 0. Only d remains.

The cutoff is sharp. With Q = d+p the formulas F₂ = Q+p and F₃ = uQ both work. The fourth power supplies a genuinely new obstruction.

## How much do the hypotheses matter?

We can even drop the requirement that Q be symmetric. A nonsymmetric affine Q nonnegative on the grid has nonnegative coefficients. To produce x² without a mixed term we cannot use a product involving u and another positive-degree affine factor, or a multiple of p. Only Q² remains, and it cannot supply both pure squares without a mixed term. For degree at least two the same ray bound applies. In degree two the expression for F₂ is a positive integer multiple of Q plus a symmetric polynomial, so Q must itself be symmetric.

Dropping the polynomial restriction really does change the answer. The absolute gap |x−y| works too, since one multiplication recovers d. It cannot agree with a single polynomial on the whole grid. Restricting to y = 1 would force that polynomial to equal x−1 for infinitely many x, and hence also at x = 0.

## Context and reproduction

For background see [Kališnik and Lešnik on symmetric polynomials over semirings, §3](https://arxiv.org/pdf/1801.08882#page=7) and the [Dickson polynomial composition identity, §2](https://www.algebra.uni-linz.ac.at/~xbx/pub/DA/DA.pdf#page=43). The first coordinate is the classical Dickson power sum with parameter p. The proof above addresses a particular restriction on the additional coordinate. No priority claim is intended. General SK programs, rational coefficients, arbitrary encodings and arbitrary nonnegative-valued target polynomials lie outside the theorem.

Run `python3 -B research/symmetric_card.py`. The program enumerates all top-degree products through degree four after the analytical degree bound, then subtracts attainable coefficient vectors from each target until zero or exhaustion. This finite search checks the elimination, not the initial bound. An independent integer check covers 0 ≤ x,y ≤ 12 and 0 ≤ n ≤ 24. Two SK reducers check 40 complete triples, eight preparations, three compositions and one further sum. The [browser replay](check_symbols.js) compares the same 40 triples against ordinary powers.
