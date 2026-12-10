# Can two cells meet in one equation?

[Interactive examples](https://tertiozhang.github.io/algebra-in-sk/#numbers/stars) · [Lesson](../book/en/natural-numbers.md#can-two-cells-meet-in-one-equation) · [Construction and checks](square_stars.py) · [中文推导](../研究日志.md#L3704)

Take a positive modulus m and ordered cells A = (x,y), B = (p,q) modulo m. For X²+Y² = n with 0 ≤ X ≤ Y, XY returns the pair with least X and Gap the pair with least Y−X. Each choice is unique. Call A and B **directly linked** if some single n gives XY in A and Gap in B, in that order. The [component count](square_moduli.md) concerns chains of links. Here we determine every individual link.

**Theorem.** With N(x,y) = x²+y², the exact test is

```text
D = gcd(m, 2x, 2y, 2p, 2q)
mD divides N(A) − N(B).
```

Thus the relation is symmetric even though the searches play different roles. Reversing the roles may require another n. The test needs no factorization. Every component has a center directly linked to all its cells. Two links suffice whenever any chain exists.

For example, modulo 25 the cells (0,0) and (5,0) have equal norms modulo 25 but the test requires 125 to divide 25. Both link to (1,7), of norm 50, since each test with that cell requires only 25. The program gives two explicit equations using the following records.

```text
(X, Y, P, Q) at the start        number of Lift steps
(11450, 45225, 28951, 36582)     30
( 1905,  2850,  2226,  2607)     30
```

## Necessity and reduction to primitive data

Replacing x by x+ma changes its square by m(2xa+ma²), divisible by mD. The same holds for all four coordinates. Equal integer norms therefore imply the test, independently of the chosen representatives.

Conversely let g = gcd(m,x,y,p,q), M = m/g. Divide all coordinates by g, reusing their lower-case names. Now gcd(M,x,y,p,q) = 1. Since D = g gcd(M,2), the reduced norms agree modulo M gcd(M,2). We construct an equal-norm seed for these reduced cells, restore g, then use the earlier SK recurrence to make the two pairs extremal.

## Make a primitive matrix

For odd M, add M where needed to give x,y,p,q the parities odd, even, even, odd. For even M the norms agree modulo 4, so each pair has one odd entry or both pairs have two odd entries. The all-even case contradicts primitivity.

When each pair has one odd entry and x,p have the same parity, turn the second pair to (q,−p). Record ε = i to undo this rotation later. Otherwise ε = 1. Set e = 2 for four odd entries and e = 1 otherwise. We need the norms to agree modulo 2Me.

* For e = 1 they already do, by the parity choice when M is odd and by the hypothesis otherwise.
* For e = 2 and M twice an odd number, both norms are 2 modulo 8. Together with agreement modulo 2M this gives agreement modulo 4M.
* For e = 2 and 4 dividing M, if necessary add M to x. Its square changes by 2Mx+M², exactly 2M modulo 4M.

Form the following integer matrix modulo L = 2M/e.

```text
        1  [ x+p   y+q ]
T   =   —  [           ]       det T = (N(B) − N(A)) / e² ≡ 0 mod L
        e  [ y−q   p−x ]
```

Here A and B denote the adjusted pairs. No prime dividing L divides every entry. An odd such prime would divide M and all four coordinates by adding and subtracting entries. At 2 the entries are odd for e = 1. For e = 2 the diagonal entries sum to the odd number p.

## Split the matrix without factoring L

A single entry need not be invertible. For instance the rows (2,0) and (3,0) modulo 6 admit no such entry. We want a row usable at every prime at once.

Call the rows A₀,B₀. Start t at L. While gcd(t, gcd(L,A₀₁,A₀₂)) exceeds one, divide t by that gcd. At every prime dividing L where A₀ vanishes, t is now nonzero and B₀ is nonzero. At every other such prime t vanishes. Hence R = A₀ + tB₀ = (u,v) has gcd(L,u,v) = 1. In the example t = 3 gives R = (5,0) modulo 6.

Choose a Bézout column c with R c = 1 modulo L. Since the determinant of R,B₀ vanishes, B₀ = (B₀ c)R by expanding both coordinates. With s = B₀ c and r = 1−ts we have

```text
T ≡ [ r ] [ u  v ]   mod L.
    [ s ]
```

This elementary two-row argument is all we need. For related work on matrix lifting over more general rings see [Călugăreanu, Pop and Vasiu](https://arxiv.org/abs/2404.17656). We make no priority claim.

## Recover two sorted pairs

Take representatives u,v,r,s in [0,L). Set h = u+iv and z = r+is. The two complex integers we want are

```text
e h z / 2                 ε e h conjugate(z) / 2.
```

Indeed, before undoing the turn, their doubled coordinates are e times (ur−vs, vr+us, ur+vs, vr−us). By the matrix congruence these are (2x,2y,2p,2q) modulo eL = 2M. They are even, so exact integer division gives the required residues modulo M. Conjugation and rotation preserve the norm.

To put both products inside the sorted quadrant, replace h,z by h+tLH,z+tLZ using these directions.

| ε | H | Z | HZ = ε H conjugate(Z) |
|---|---|---|---|
| 1 | 1+2i | 1 | 1+2i |
| i | 3+i | 1+i | 2+4i |

Try t = 0,1,2,4,8,16 in order. At 16 success is guaranteed. Before scaling by e/2, divide the products by L². Each differs from its leading term by less than 16√2(√10+√2)+2 < 106, since the original factors divided by L have length below √2. Both the leading real part and the leading excess of imaginary over real part are at least 256. Even twice the error bound is smaller. Restore the common factor g. The resulting seed has coordinates O(gM²), hence O(m²).

## From a seed to a test

Apply the [Pell step](square_moduli.md#1-make-two-representations-extremal-while-preserving-their-cells).

```text
w = P+Q+2Y
Lift (X,Y,P,Q) = (X, 3Y+2(P+Q), P+w, Q+w)
```

The step preserves equal norms, X and Q−P. Stop counting as soon as X² < 2Y+1 and (Q−P)² < 2(P+Q)+1. These inequalities force the two minima by the next-square argument, using 2n = (P+Q)²+(Q−P)² for Gap. They remain true thereafter. Round the count up to a multiple of the seed's period modulo m. The step permutes the triples (Y,P,Q) modulo m, so the period is at most m³. Zero steps suffice if the seed already passes.

Both Y and P+Q grow at least threefold each step, so the first inequalities take O(log(m+1)) steps. The seed and rounded step count together take O(log(m+1)) bits in binary. This is a description length. Expanding the target, encoding Church numerals and reading their SK values can cost far more.

## One center per component

Use the [prime-power labels](square_moduli.md#3-the-local-classes). In each component choose a cell minimizing gcd(m,x,y), breaking ties lexicographically.

* At a prime ℓ congruent to 3 modulo 4, two cells in the component share the capped common exponent k of ℓ. If ℓ has exponent a in m and k < a, the primitive norms agree modulo ℓ^(a−k). Restoring ℓ²ᵏ gives precision a+k, exactly what mD requires locally. At 2 there is one extra digit, giving a+k+1. When k = a both norms vanish modulo ℓ^(2a).
* At ℓ congruent to 1 modulo 4 only the norm modulo ℓᵃ is fixed. With α² = −1 modulo ℓᵃ, the invertible coordinates (x+αy,x−αy) can be set to (1,N) for any prescribed norm N. This removes any common factor ℓ. Combine these choices by the Chinese remainder theorem while keeping the other prime powers unchanged. A minimizing cell therefore has no such common factor. In a comparison with that center, ℓ contributes nothing to D.

Every noncenter can now be tested against its center. The m²−C(m) targets are distinct because a fixed target determines its two cells. This attains the [lower bound](square_moduli.md) for testing arbitrary Boolean labels by pairwise comparisons. It minimizes the number of tests, with no guarantee on the largest target or the first counterexample.

**When is every component complete?** Exactly when m has no squared prime divisor ℓ² with ℓ ≡ 1 modulo 4. If such primes occur only to exponent one, the sole extra case is two cells both zero modulo ℓ, whose norms already agree modulo ℓ². Conversely if ℓ² divides m, (0,0) and (m/ℓ,0) share all labels but mD = m²/ℓ does not divide m²/ℓ². Their distance is exactly two.

## Reproduction and limits

Run `python3 -B research/square_stars.py` and `node research/check_symbols.js` from the repository root.

* For m = 1 through 16, independent enumeration of modular Gaussian products and rotated conjugates agrees with the test on 243,848 ordered cell pairs. Every positive case is also constructed and checked.
* For m = 1 through 32 the audit checks the criterion for complete components. At m = 25 there are 240 unordered pairs in the same component with no direct link.
* For m = 1 through 64 the audit expands 86,832 center comparisons, checks residues, equal norms, both strict inequalities and distinct targets within each modulus. The 600 targets for m = 25 reach 56 decimal digits.
* For m = 4 the record ((11,49,29,41),2) yields (11,1673,1177,1189) at n = 2,799,050. Two Python reducers and the browser implementation check the pure SK recurrence including readout in 26,607 steps. Seed construction, period selection and large integer checks run outside SK. The cost excludes searching from n. A reduction budget overrun would leave a result unknown.

The problem, construction and proofs were chosen by hand. These finite checks exercise the implementation. The argument above covers every positive modulus for the two specified selection rules.
